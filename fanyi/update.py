"""Check for a newer release on GitHub and install it."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.request

from . import RELEASE_REPO, __version__
from .engine import TranslationError


def _ver(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v)[:3])


def check() -> dict:
    """{"current", "latest", "newer", "error"} for the configured GitHub repository."""
    out = {"current": __version__, "latest": "", "newer": False, "error": ""}
    if not RELEASE_REPO:
        out["error"] = "还没有设置发布地址，暂时无法在线检查更新。"
        return out
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{RELEASE_REPO}/releases/latest",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "fanyi-updater"},
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            out["latest"] = json.load(r).get("tag_name", "").lstrip("v")
        out["newer"] = bool(out["latest"]) and _ver(out["latest"]) > _ver(__version__)
    except Exception as e:
        out["error"] = f"检查更新失败：{e}"
    return out


def run() -> str:
    info = check()
    if info["error"]:
        raise TranslationError(info["error"])
    if not info["newer"]:
        return f"已经是最新版本（{__version__}）。"
    src = f"git+https://github.com/{RELEASE_REPO}@v{info['latest']}"
    r = subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", src], capture_output=True, text=True)
    if r.returncode:
        raise TranslationError("更新失败：" + (r.stderr.strip().splitlines() or ["未知错误"])[-1])
    return f"已更新到 {info['latest']}，重新启动 fanyi 后生效。"
