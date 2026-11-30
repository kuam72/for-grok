"""Check whether a newer download has been published, and update a pip installation in place."""

from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.request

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


def _ver(v: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", v)[:3])


def label(version: str = __version__, build: int = BUILD) -> str:
    return f"{version}（第 {build} 次构建）" if build else version


def page() -> str:
    return f"https://github.com/{RELEASE_REPO}/releases" if RELEASE_REPO else ""


def check() -> dict:
    """What is installed, what is published, and where to get it."""
    tag, asset, how = CHANNELS.get(CHANNEL, CHANNELS[""])
    out = {"current": label(), "latest": "", "newer": False, "error": "", "url": "", "page": page(), "how": how, "pip": not CHANNEL}
    if not RELEASE_REPO:
        out["error"] = "还没有设置发布地址，暂时无法在线检查更新。"
        return out
    try:
        req = urllib.request.Request(
            f"https://api.github.com/repos/{RELEASE_REPO}/releases/tags/{tag}",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "fanyi-updater"},
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            release = json.load(r)
    except Exception as e:
        out["error"] = f"连不上发布页面，没能检查更新（{type(e).__name__}）。可以过一会儿再试，或者直接打开下载页面看看。"
        return out
    body = release.get("body") or ""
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
    if asset:
        out["url"] = next((a.get("browser_download_url", "") for a in release.get("assets") or [] if a.get("name") == asset), "") or page()
    return out


def run() -> str:
    """Update a pip installation. A downloaded package is updated by downloading the new one."""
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
