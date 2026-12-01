"""A stand-in for the GitHub release page, used by the automated builds to rehearse "update now".

    python desktop/fake_release.py PORT FILE [FILE ...] [--signer HEX] [--drop N] [--version "99.0.0 build 1"]

It publishes the given files as a release that is newer than any installed fanyi, with the size
and checksum of each, and serves them. With --drop N the first N downloads of every file are cut
off halfway, to prove that a broken download is picked up where it stopped.
It also plays a backup route: /mirror/<the file's address> serves the same file (a wrong one of the
same size with BAD_MIRROR set), and with DEAD set the release's own downloads fail.
Point fanyi at it with FANYI_RELEASE_API=http://127.0.0.1:PORT.
"""

from __future__ import annotations

import hashlib
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

FILES: dict[str, Path] = {}
DROPS: dict[str, int] = {}
SIGNER = ""
VERSION = "99.0.0 build 1"
LOG: list[str] = []
DEAD = False            # the publisher's own downloads fail
MIRROR_LINE = ""        # "fanyi-mirror: <address>" as the mirror workflow adds it to the notes
BAD_MIRROR = False      # the backup route sends something else


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        LOG.append(fmt % args)
        print("release:", fmt % args, self.headers.get("Range") or "", flush=True)

    def do_GET(self):
        if "/releases/tags/" in self.path:
            base = f"http://{self.headers.get('Host')}"
            body = "说明\n\n<!-- changes -->\n- 演练用的新版本\n- 第二条变化\n<!-- /changes -->\n\n" + f"fanyi-version: {VERSION}\n" + (MIRROR_LINE + "\n" if MIRROR_LINE else "") + (f"fanyi-signer: {SIGNER}\n" if SIGNER else "")
            assets = [{"name": n, "size": p.stat().st_size, "digest": "sha256:" + digest(p), "browser_download_url": f"{base}/dl/{n}"} for n, p in FILES.items()]
            data = json.dumps({"tag_name": self.path.rsplit("/", 1)[-1], "body": body, "assets": assets}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            return self.wfile.write(data)
        name = self.path.rsplit("/", 1)[-1]
        path = FILES.get(name)
        mirror = self.path.startswith("/mirror/")
        if not (self.path.startswith("/dl/") or mirror) or path is None or (DEAD and not mirror):
            self.send_response(503 if path is not None and DEAD else 404)
            self.send_header("Content-Length", "0")
            return self.end_headers()
        size = path.stat().st_size
        if mirror and BAD_MIRROR:                        # a file of the right size that is not the published one
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(size))
            self.end_headers()
            return self.wfile.write(b"x" * size)
        start = 0
        rng = self.headers.get("Range") or ""
        if rng.startswith("bytes="):
            start = int(rng[6:].split("-")[0] or 0)
        if start >= size:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.send_header("Content-Length", "0")
            return self.end_headers()
        self.send_response(206 if start else 200)
        if start:
            self.send_header("Content-Range", f"bytes {start}-{size - 1}/{size}")
        self.send_header("Content-Type", "application/octet-stream")
        self.send_header("Content-Length", str(size - start))
        self.end_headers()
        cut = None
        if DROPS.get(name, 0) > 0:
            DROPS[name] -= 1
            cut = start + (size - start) // 2
        with open(path, "rb") as f:
            f.seek(start)
            sent = start
            while True:
                block = f.read(256 * 1024)
                if not block:
                    break
                if cut is not None and sent + len(block) > cut:
                    self.wfile.write(block[:max(0, cut - sent)])
                    self.wfile.flush()
                    self.close_connection = True
                    return self.connection.close()       # the line goes dead in the middle of the file
                self.wfile.write(block)
                sent += len(block)


class Server(ThreadingHTTPServer):
    def server_bind(self):
        # The standard class also looks up this machine's network name here, which takes half a minute on a Mac.
        import socketserver

        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]


def serve(port: int, files: list[str], signer: str = "", drop: int = 0, version: str = "") -> ThreadingHTTPServer:
    global SIGNER, VERSION
    FILES.clear()
    DROPS.clear()
    for f in files:
        FILES[Path(f).name] = Path(f)
        DROPS[Path(f).name] = drop
    SIGNER, VERSION = signer, version or "99.0.0 build 1"
    return Server(("0.0.0.0", port), Handler)


if __name__ == "__main__":
    args = sys.argv[1:]
    opts = {"--signer": "", "--drop": "0", "--version": ""}
    for key in opts:
        if key in args:
            i = args.index(key)
            opts[key] = args[i + 1]
            del args[i:i + 2]
    httpd = serve(int(args[0]), args[1:], opts["--signer"], int(opts["--drop"]), opts["--version"])
    print(f"release: serving {sorted(FILES)} on port {args[0]}", flush=True)
    httpd.serve_forever()
