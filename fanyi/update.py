"""Check whether a newer download has been published, and install it.

The Windows installer, the Mac packages and the Android app fetch the new package themselves,
compare it with the checksum GitHub publishes for it and install it; settings and keys are kept.
A pip installation updates itself with pip.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from . import BUILD, CHANNEL, RELEASE_REPO, __version__
from .engine import TranslationError

# package -> (release tag, file to download, what to do with it)
CHANNELS = {
    "windows": ("desktop-latest", "fanyi-setup.exe", "下载后双击 fanyi-setup.exe，照提示装一遍就更新了，设置和密钥都会保留。"),
    "windows-portable": ("desktop-latest", "fanyi.exe", "下载新的 fanyi.exe，替换掉原来那个；设置和密钥都会保留。替换前先在这里点“退出 fanyi”。"),
    "mac": ("desktop-latest", "fanyi-mac.dmg", "下载后打开 fanyi-mac.dmg，把 fanyi 拖进“应用程序”并选择“替换”；设置和密钥都会保留。替换前先在这里点“退出 fanyi”。"),
    "mac-intel": ("desktop-latest", "fanyi-mac-intel.dmg", "下载后打开 fanyi-mac-intel.dmg，把 fanyi 拖进“应用程序”并选择“替换”；设置和密钥都会保留。替换前先在这里点“退出 fanyi”。"),
    "android": ("android-latest", "fanyi.apk", "下载后点开 fanyi.apk 安装，会直接覆盖旧版，设置和密钥都会保留。"),
    "ios": ("ios-latest", "fanyi-unsigned.ipa", "iPhone 版要用电脑重新签名安装，见说明文档。"),
    "": ("desktop-latest", "", ""),
}
STAMP = re.compile(r"fanyi-version:\s*([\d.]+)\s+build\s+(\d+)")
SELF_INSTALL = ("windows", "mac", "mac-intel", "android")      # packages that can replace themselves
NOTES = re.compile(r"<!-- changes -->(.*?)<!-- /changes -->", re.S)
# The publisher's own second copy of the downloads, named in the release notes: an https address (or this machine, for a rehearsal).
MIRROR = re.compile(r"^fanyi-mirror:\s*(https://[^\s]+|http://(?:127\.0\.0\.1|localhost)[^\s]*)\s*$", re.M)


def own_mirror(remember: str | None = None) -> str:
    """The publisher's mirror as last read from the release notes. Given a value, it is remembered for the day
    GitHub cannot be reached."""
    from . import config

    cfg = config.load()
    seen = str(cfg.get("mirror_seen") or "")
    if remember is not None and remember != seen and remember:
        cfg["mirror_seen"] = seen = remember
        try:
            config.save(cfg)
        except OSError:
            pass
    return seen.rstrip("/")


def _read(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "fanyi-updater"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)


def api() -> str:
    """Where releases are read from. The automated builds point this at a stand-in to rehearse an update."""
    return (os.environ.get("FANYI_RELEASE_API") or "https://api.github.com").rstrip("/")


def folder() -> Path:
    """Where a downloaded package is kept until it is installed."""
    from . import config

    return Path(os.environ.get("FANYI_DATA") or config.config_path().parent) / "update"


def _ver(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v)[:3])


def label(version: str = __version__, build: int = BUILD) -> str:
    return f"{version}（第 {build} 次构建）" if build else version


def page() -> str:
    return f"https://github.com/{RELEASE_REPO}/releases" if RELEASE_REPO else ""


def check() -> dict:
    """What is installed, what is published, and where to get it."""
    tag, asset, how = CHANNELS.get(CHANNEL, CHANNELS[""])
    out = {"current": label(), "latest": "", "newer": False, "error": "", "url": "", "page": page(), "how": how, "pip": not CHANNEL,
           "file": asset, "size": 0, "sha256": "", "install": False, "notes": "", "signer": "", "mirrors": mirrors(), "mirror": "", "via": ""}
    if not RELEASE_REPO:
        out["error"] = "还没有设置发布地址，暂时无法在线检查更新。"
        return out
    try:
        release = _read(f"{api()}/repos/{RELEASE_REPO}/releases/tags/{tag}")
    except Exception as e:
        release = None
        if own_mirror():                                # GitHub cannot be reached: the publisher's own mirror carries the same page
            try:
                release = _read(f"{own_mirror()}/{tag}.json")
                out["via"] = "mirror"
            except Exception:
                release = None
        if release is None:
            out["error"] = f"连不上发布页面，没能检查更新（{type(e).__name__}）。可以过一会儿再试，或者直接打开下载页面看看。"
            return out
    body = release.get("body") or ""
    m = MIRROR.search(body)
    out["mirror"] = own_mirror(m.group(1).rstrip("/") if m and not out["via"] else None)
    # A package can have a version line of its own (a Mac package carried over from an earlier build).
    m = re.search(rf"fanyi-version-{re.escape(CHANNEL)}:\s*([\d.]+)\s+build\s+(\d+)", body) if CHANNEL else None
    m = m or STAMP.search(body)
    if not m:
        out["error"] = "发布页面上没有找到版本号，没能判断有没有新版本。可以直接打开下载页面看看。"
        return out
    version, build = m.group(1), int(m.group(2))
    out["latest"] = label(version, build if CHANNEL else 0)
    # A package is compared by version and build; a pip installation only knows its version.
    out["newer"] = (_ver(version), build) > (_ver(__version__), BUILD) if CHANNEL else _ver(version) > _ver(__version__)
    m = NOTES.search(body)
    out["notes"] = m.group(1).strip() if m else ""
    m = re.search(r"fanyi-signer:\s*([0-9a-fA-F]{64})", body)
    out["signer"] = m.group(1).lower() if m else ""           # Android: who signed the published app
    if asset:
        found = next((a for a in release.get("assets") or [] if a.get("name") == asset), None)
        out["url"] = (found or {}).get("browser_download_url", "") or page()
        if found:
            out["size"] = int(found.get("size") or 0)
            digest = str(found.get("digest") or "")
            out["sha256"] = digest[7:].lower() if digest.startswith("sha256:") else ""
            out["install"] = CHANNEL in SELF_INSTALL
    return out


SLOW = (20, 16 * 1024)     # a route that has run this many seconds below this many bytes a second gives way to the next one


def mirrors() -> list[str]:
    """The backup download routes the user has set: addresses that a file's own address is appended to
    (or that hold {url} where it goes). They belong to somebody else, so see routes()."""
    from . import config

    raw = os.environ.get("FANYI_MIRRORS")
    if raw is None:
        raw = config.load().get("mirrors") or ""
    if isinstance(raw, list):
        raw = " ".join(str(x) for x in raw)
    out = []
    for m in re.split(r"[\s,，；;]+", str(raw)):
        local = re.match(r"http://(127\.0\.0\.1|localhost)[:/]", m)          # a rehearsal on this machine
        if (m.startswith("https://") or local) and m not in out:
            out.append(m)
    return out[:5]


def routes(url: str, sha256: str, own: str = "") -> list[str]:
    """Where a package may be fetched from: the publisher first, then the publisher's own mirror, then the
    backup routes the user has set. Anything but the first is only used for a file whose checksum the
    publisher gave, so that whatever arrives is compared with what was published and thrown away if it differs."""
    out = [url]
    if sha256 and url.startswith(("https://", "http://")):
        if own:
            out.append(own.rstrip("/") + "/" + url.rsplit("/", 1)[-1])
        out += [m.replace("{url}", url) if "{url}" in m else m + url for m in mirrors()]
    return list(dict.fromkeys(out))


def fetch(url, dst: Path, size: int = 0, sha256: str = "", progress=None, tries: int = 4, note=None) -> Path:
    """Download to `dst` from `url`, or from the first of several addresses that delivers. A broken
    connection is picked up where it stopped, and the finished file must have the published size and
    checksum, or it is thrown away."""
    urls = [url] if isinstance(url, str) else list(url)
    # every address once, giving up early on one that crawls; then every address again, patiently
    order = urls * max(2, -(-tries // len(urls)))
    part = dst.with_name(dst.name + ".part")
    dst.parent.mkdir(parents=True, exist_ok=True)
    last, tries = "", len(order)
    for attempt, url in enumerate(order):
        hurry = len(urls) > 1 and attempt < len(urls)
        if note and len(urls) > 1 and attempt:
            note("正在换一条线路下载…" if url != order[attempt - 1] else "再试一次…")
        have = part.stat().st_size if part.exists() else 0
        if size and have > size:
            part.unlink()
            have = 0
        try:
            if not (size and have == size):
                req = urllib.request.Request(url, headers={"User-Agent": "fanyi-updater", **({"Range": f"bytes={have}-"} if have else {})})
                with urllib.request.urlopen(req, timeout=30) as r:
                    if have and r.status != 206:              # the server sent the whole file again
                        have = 0
                    total = size or have + int(r.headers.get("Content-Length") or 0)
                    began, first = time.time(), have
                    with open(part, "ab" if have else "wb") as f:
                        while True:
                            block = r.read(64 * 1024)
                            if not block:
                                break
                            f.write(block)
                            have += len(block)
                            if progress:
                                progress(have, total)
                            spent = time.time() - began
                            if hurry and spent > SLOW[0] and (have - first) / spent < SLOW[1]:
                                raise OSError("this route is too slow")
            if size and have != size:
                raise OSError(f"got {have} of {size} bytes")
            if sha256:
                h = hashlib.sha256()
                with open(part, "rb") as f:
                    for block in iter(lambda: f.read(1024 * 1024), b""):
                        h.update(block)
                if h.hexdigest() != sha256:
                    part.unlink()
                    raise OSError("the file does not match the published checksum")
            os.replace(part, dst)
            return dst
        except urllib.error.HTTPError as e:
            if e.code == 416 and part.exists():               # what we have is not a prefix of the file
                part.unlink()
            last = f"HTTP {e.code}"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        if attempt + 1 < tries:                           # another route is tried at once, the same one after a pause
            time.sleep(1 if order[attempt + 1] != url else min(1 + attempt * 2, 7))
    raise TranslationError(f"新版本没能下载下来（{last}）。可以过一会儿再试；已经下载的部分会保留，下次接着下。"
                           + ("" if len(urls) > 1 else "如果总是下载不动，可以在“设置 → 更新”里填一条备用下载线路。"))


def app_bundle() -> Path | None:
    """The fanyi.app this process runs from (macOS package), or None."""
    exe = Path(sys.executable).resolve()
    return exe.parents[2] if getattr(sys, "frozen", False) and exe.parent.name == "MacOS" and exe.parents[2].suffix == ".app" else None


def _run(cmd: list[str], timeout: int = 180) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def _detached(cmd: list[str]) -> None:
    opts = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL, "close_fds": True,
            "env": dict(os.environ, PYINSTALLER_RESET_ENVIRONMENT="1")}
    if sys.platform == "win32":
        opts["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000   # detached, own group, no console window
    else:
        opts["start_new_session"] = True
    subprocess.Popen(cmd, **opts)


def _install_windows(package: Path) -> None:
    """Run the installer without questions. It stops this copy, replaces the files and starts fanyi again."""
    log = package.with_name("install.log")
    _detached([str(package), "/VERYSILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/SP-", "/relaunch=1", f"/LOG={log}"])


MAC_SWAP = r"""#!/bin/sh
# Replace the installed fanyi.app by the copy that was checked, then start it again.
new="$1"; app="$2"; pid="$3"; work="$4"
exec >>"$work/install.log" 2>&1
sleep 1          # let the page hear that the update is about to happen
echo "$(date) swapping $app (server $pid)"
kill "$pid" 2>/dev/null
i=0; while kill -0 "$pid" 2>/dev/null && [ $i -lt 40 ]; do sleep 0.25; i=$((i+1)); done
kill -9 "$pid" 2>/dev/null
old="$work/old.app"; rm -rf "$old"
if mv "$app" "$old"; then
  if mv "$new" "$app"; then rm -rf "$old"; echo "replaced"; else mv "$old" "$app"; echo "could not put the new copy in place: kept the old one"; fi
else
  echo "could not move the old copy away: kept it"
fi
"$app/Contents/MacOS/fanyi" --background
echo "$(date) started again: $?"
"""


def _install_mac(package: Path, say) -> None:
    """Copy the app out of the disk image, check it, and hand over to a small script that swaps the two."""
    app = app_bundle()
    if app is None or "/AppTranslocation/" in str(app) or str(app).startswith("/Volumes/") or not os.access(app.parent, os.W_OK):
        raise TranslationError("fanyi 现在不在“应用程序”文件夹里，或者那个位置不让改，所以没法自动替换。请打开下载好的文件手动安装：" + str(package))
    work = package.parent
    mnt, new = work / "mnt", work / "fanyi.app"
    _run(["hdiutil", "detach", str(mnt), "-force"])
    _run(["rm", "-rf", str(new)])
    mnt.mkdir(parents=True, exist_ok=True)
    say("正在打开安装包…")
    r = _run(["hdiutil", "attach", str(package), "-nobrowse", "-readonly", "-mountpoint", str(mnt)])
    if r.returncode:
        raise TranslationError("安装包打不开：" + (r.stderr.strip().splitlines() or ["未知错误"])[-1])
    try:
        r = _run(["cp", "-R", str(mnt / "fanyi.app"), str(new)])
    finally:
        _run(["hdiutil", "detach", str(mnt), "-force"])
    if r.returncode:
        raise TranslationError("没能把新版本复制出来：" + (r.stderr.strip().splitlines() or ["未知错误"])[-1])
    _run(["xattr", "-dr", "com.apple.quarantine", str(new)])
    say("正在检查新版本…")
    if _run(["codesign", "--verify", "--deep", str(new)]).returncode:
        raise TranslationError("新版本的签名不完整，没有安装。请稍后再试。")
    # The new copy must pass its own checks before it replaces the one that works.
    test = work / "selftest.txt"
    r = _run([str(new / "Contents" / "MacOS" / "fanyi"), "--selftest", str(test)], 240)
    if r.returncode:
        raise TranslationError("新版本没有通过自检，没有安装，现在的版本保持不变。")
    script = work / "swap.sh"
    script.write_text(MAC_SWAP, encoding="utf-8")
    _detached(["/bin/sh", str(script), str(new), str(app), str(os.getpid()), str(work)])


def install(send=None) -> dict:
    """Fetch the newer package for this device, check it and install it.

    Returns {"restart": True} when fanyi is about to be replaced and started again (computers),
    or {"apk": path} for the Android app, which hands the file to the system installer."""
    def say(text: str) -> None:
        if send:
            send({"note": text})

    info = check()
    if info["error"]:
        raise TranslationError(info["error"])
    if not info["newer"]:
        return {"message": f"已经是最新版本（{info['current']}）。"}
    if not info["install"] or not info["url"]:
        raise TranslationError("这个版本不能自动安装：请点“下载新版本”。" + info["how"])
    if not info["sha256"] and CHANNEL != "android":
        # Android checks who signed the package before it installs anything; a computer installs what it is given.
        raise TranslationError("发布页面这次没有公布安装包的校验值，为了安全不自动安装。请点“下载新版本”手动安装。" + info["how"])
    work = folder()
    work.mkdir(parents=True, exist_ok=True)
    package = work / info["file"]
    part = work / (info["file"] + ".part")
    if package.exists():                            # downloaded before: checked again below instead of fetched again
        os.replace(package, part)
    for old in work.iterdir():                      # leftovers of an earlier update
        if old != part and old.is_file():
            old.unlink()
    last = [0.0]

    def progress(done: int, total: int) -> None:
        if send and (time.time() - last[0] > 0.25 or done == total):
            last[0] = time.time()
            send({"got": done, "total": total})

    say("正在下载新版本…")
    fetch(routes(info["url"], info["sha256"], info["mirror"]), package, info["size"], info["sha256"], progress, note=say)
    if CHANNEL == "android":
        return {"apk": str(package), "signer": info["signer"], "latest": info["latest"]}
    if CHANNEL == "windows":
        say("正在安装，装好后会自动重新打开…")
        _install_windows(package)
    else:
        _install_mac(package, say)
        say("正在替换旧版本，马上重新打开…")
    return {"restart": True, "latest": info["latest"]}


def run() -> str:
    """Update a pip installation. A downloaded package is updated by install()."""
    info = check()
    if info["error"]:
        raise TranslationError(info["error"])
    if not info["newer"]:
        return f"已经是最新版本（{info['current']}）。"
    if CHANNEL:
        raise TranslationError("这是下载安装的版本：请点“下载新版本”，" + info["how"])
    src = f"git+https://github.com/{RELEASE_REPO}"
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", src], capture_output=True, text=True)
    if r.returncode:
        raise TranslationError("更新失败：" + (r.stderr.strip().splitlines() or ["未知错误"])[-1])
    return f"已更新到 {info['latest']}，重新启动 fanyi 后生效。"
