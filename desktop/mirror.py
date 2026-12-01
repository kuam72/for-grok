"""Copies everything a user downloads to a second place the owner controls, for where GitHub is slow or blocked.

    python desktop/mirror.py OUT_DIR

It reads the three release pages, downloads the packages (each compared with the checksum on its page) and writes
into OUT_DIR:

    index.html                 the download page (site/index.html)
    desktop-latest.json ...    what the release page says, with the packages' addresses pointing at the mirror
    fanyi-setup.exe ...        the packages

Then, when the owner has given the build a bucket (any S3-compatible storage: Alibaba OSS, Tencent COS, Qiniu,
Cloudflare R2 ...), OUT_DIR is uploaded to it with the `aws` command. From the environment:

    MIRROR_PUBLIC_URL   where the bucket is reached by the public, e.g. https://dl.example.com/fanyi  (required)
    MIRROR_ENDPOINT     the storage service, e.g. https://oss-cn-hangzhou.aliyuncs.com
    MIRROR_BUCKET       the bucket, optionally with a folder: my-bucket/fanyi
    MIRROR_KEY_ID, MIRROR_KEY_SECRET   an access key that may write to it
    MIRROR_REGION       optional; MIRROR_STYLE "path" for services that want the bucket in the path (default "virtual")

Without MIRROR_PUBLIC_URL nothing is done. Without a bucket the folder is only prepared (used by the tests).
The app and the download page find the mirror through a line `fanyi-mirror: <address>` in the release notes,
which the workflow adds. The upload has only been run against a stand-in storage service, not a real one.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
TAGS = ["desktop-latest", "android-latest", "ios-latest"]


def get(url: str, dst: Path | None = None) -> bytes:
    head = {"Accept": "application/vnd.github+json", "User-Agent": "fanyi-mirror"}
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):       # the build's own token, so that the build is not turned away for asking too often
        head["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=head)
    with urllib.request.urlopen(req, timeout=60) as r:
        if dst is None:
            return r.read()
        with open(dst, "wb") as f:
            shutil.copyfileobj(r, f, 1 << 20)
    return b""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def build(out: Path, public: str) -> list[str]:
    """Fill `out` with the packages, the pages' data and the download page. Returns the names written."""
    from fanyi import update

    wanted = {(tag, name) for tag, name, _ in update.CHANNELS.values() if name}
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for tag in TAGS:
        release = json.loads(get(f"{update.api()}/repos/{update.RELEASE_REPO}/releases/tags/{tag}"))
        assets = []
        for a in release.get("assets") or []:
            if (tag, a.get("name")) not in wanted:
                continue
            dst = out / a["name"]
            digest = str(a.get("digest") or "")
            if not (dst.exists() and digest == "sha256:" + sha256(dst)):
                get(a["browser_download_url"], dst)
            if digest.startswith("sha256:") and digest != "sha256:" + sha256(dst):
                dst.unlink()
                raise SystemExit(f"{a['name']} does not match the checksum on its release page; nothing was uploaded")
            assets.append({"name": a["name"], "size": dst.stat().st_size, "digest": digest or "sha256:" + sha256(dst),
                           "updated_at": a.get("updated_at") or "", "browser_download_url": f"{public}/{a['name']}"})
            made.append(a["name"])
        (out / f"{tag}.json").write_text(json.dumps({"tag_name": tag, "body": release.get("body") or "", "assets": assets}, ensure_ascii=False), encoding="utf-8")
        made.append(f"{tag}.json")
    shutil.copyfile(ROOT / "site" / "index.html", out / "index.html")
    made.append("index.html")
    return made


def upload(out: Path) -> bool:
    """Send the folder to the bucket. False: no bucket has been given."""
    env = os.environ
    bucket, key, secret = env.get("MIRROR_BUCKET", ""), env.get("MIRROR_KEY_ID", ""), env.get("MIRROR_KEY_SECRET", "")
    if not (bucket and key and secret):
        return False
    home = out.parent / "aws-home"
    home.mkdir(exist_ok=True)
    (home / "config").write_text("[default]\ns3 =\n    addressing_style = " + (env.get("MIRROR_STYLE") or "virtual") + "\n", encoding="utf-8")
    run = {**env, "AWS_ACCESS_KEY_ID": key, "AWS_SECRET_ACCESS_KEY": secret, "AWS_DEFAULT_REGION": env.get("MIRROR_REGION") or "us-east-1",
           "AWS_CONFIG_FILE": str(home / "config"), "AWS_EC2_METADATA_DISABLED": "true",
           "AWS_REQUEST_CHECKSUM_CALCULATION": "when_required", "AWS_RESPONSE_CHECKSUM_VALIDATION": "when_required"}
    where = ["--endpoint-url", env["MIRROR_ENDPOINT"]] if env.get("MIRROR_ENDPOINT") else []
    # the packages first, the pages' data and the page last: a visitor never sees a version whose package is not there yet
    for pattern in (["--exclude", "*.json", "--exclude", "*.html"], ["--exclude", "*", "--include", "*.json", "--include", "*.html"]):
        subprocess.run(["aws", "s3", "sync", str(out), f"s3://{bucket.strip('/')}", "--no-progress", "--only-show-errors", *pattern, *where], check=True, env=run)
    return True


def main() -> int:
    public = (os.environ.get("MIRROR_PUBLIC_URL") or "").rstrip("/")
    if not public:
        print("no mirror: MIRROR_PUBLIC_URL is not set")
        return 0
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "mirror-out")
    made = build(out, public)
    print("prepared:", ", ".join(made))
    print("uploaded to the bucket" if upload(out) else "not uploaded: no bucket has been given (MIRROR_BUCKET, MIRROR_KEY_ID, MIRROR_KEY_SECRET)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
