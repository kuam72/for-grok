"""One press: try every job with the keys the user has saved, against the real services, and say what works.

Each job gets one small request whose answer can be judged by the app itself: the brain translates a
sentence, the eyes read four digits off a picture made here, the ears transcribe a three-second recording
that ships with the app, the live call opens and closes a connection, the picture maker draws one picture.
The report names providers and models and never contains a key, so it can be copied and sent to someone.
"""

from __future__ import annotations

import asyncio
import json
import re
import struct
import sys
import time
import zlib
from pathlib import Path

from . import BUILD, CHANNEL, __version__, config
from .engine import Engine, Options, TranslationError

# 5 by 7 dot patterns of the digits shown to the eyes
DIGITS = {"2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"], "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
          "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"], "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"]}


def digits_png(text: str = "2468", dot: int = 22) -> bytes:
    """A picture of `text` in large black digits on white, made without any imaging library."""
    pad = dot * 2
    w, h = pad * 2 + len(text) * 6 * dot - dot, pad * 2 + 7 * dot
    rows = []
    for y in range(h):
        gy = (y - pad) // dot
        line = bytearray(b"\xff" * (w * 3))
        if 0 <= y - pad and gy < 7:
            for n, ch in enumerate(text):
                for gx in range(5):
                    if DIGITS[ch][gy][gx] == "1":
                        x0 = pad + (n * 6 + gx) * dot
                        line[x0 * 3:(x0 + dot) * 3] = b"\x10" * (dot * 3)
        rows.append(b"\x00" + bytes(line))

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(b"".join(rows), 9)) + chunk(b"IEND", b"")


def _who(route: dict) -> str:
    name = (config.PROVIDERS.get(route.get("provider", "")) or {}).get("name", route.get("provider", "")).split("（")[0]
    return f"{name} · {route.get('model') or '未填模型名'}" if route.get("provider") else ""


def _brain() -> tuple[bool, str]:
    out = Engine(Options(target="English")).translate("今天天气不错，我们去公园散步吧。").strip()
    return bool(re.search(r"[A-Za-z]{3}", out)) and not re.search(r"[一-鿿]", out) and "park" in out.lower(), out[:160]


def _format() -> tuple[bool, str]:
    out = Engine(Options(target="简体中文")).translate("Hello {name}, you have %d new messages. See https://example.com/a?b=1 for details.").strip()
    return all(t in out for t in ("{name}", "%d", "https://example.com/a?b=1")) and bool(re.search(r"[一-鿿]", out)), out[:160]


def _eyes() -> tuple[bool, str]:
    out = Engine(Options()).look(digits_png(), "image/png", "图里写的是哪四个数字？只回答这四个数字。").strip()
    return "2468" in re.sub(r"\D", "", out), out[:120]


def _ears() -> tuple[bool, str]:
    from .audio import transcribe_cloud

    clip = Path(__file__).with_name("check_speech.wav")
    segs, _ = transcribe_cloud(clip, config.resolve(), "en")
    out = " ".join(s.text.strip() for s in segs)
    return "morning" in out.lower(), out[:160]


def _call() -> tuple[bool, str]:
    s = config.resolve()
    if s["realtime_provider"] == "doubao_voice":
        from . import doubao

        try:
            return doubao.check(s["realtime_api_key"], s.get("doubao_ws_url", "")) == "OK", "连接和鉴权成功"
        except (ValueError, RuntimeError) as e:
            raise TranslationError(str(e)) from e

    async def go() -> str:
        from urllib.parse import quote

        from websockets.asyncio.client import connect

        if s["realtime_provider"] == "openai":
            url = s["realtime_base_url"].replace("https://", "wss://").replace("http://", "ws://").rstrip("/") + "/realtime?model=" + quote(s["realtime_model"])
        else:
            url = f"{s['realtime_ws_url']}?model={quote(s['realtime_model'])}"
        async with connect(url, additional_headers={"Authorization": "Bearer " + s["realtime_api_key"]}, max_size=None, open_timeout=15) as up:
            first = json.loads(await asyncio.wait_for(up.recv(), 15))
            if first.get("type") == "error":
                raise TranslationError("服务拒绝了通话：" + str((first.get("error") or {}).get("message") or first)[:160])
            return str(first.get("type") or "connected")

    try:
        return True, "连接成功，服务先发来：" + asyncio.run(go())
    except TranslationError:
        raise
    except Exception as e:
        status = getattr(getattr(e, "response", None), "status_code", 0)
        raise TranslationError(f"通话服务拒绝了连接（{status}）。请检查这家的密钥和模型名。" if status else f"连不上通话服务（{type(e).__name__}）：{str(e)[:120]}") from e


def _picture() -> tuple[bool, str]:
    from . import picture

    data, mime = picture.generate("一个红苹果，白色背景，教学插图")
    return len(data) > 50, f"收到一张图片（{mime.split('/')[1]}，{len(data) // 1024 or 1} KB）"


def run(send=None, only: str = "") -> dict:
    """Try every job. `send` receives each step as it finishes; the return value carries all steps and the report."""
    routes = config.routes()
    s = config.resolve()
    speech_cloud = bool(s["speech_model"] and (s["speech_base_url"] or s["base_url"]))
    realtime = {"provider": s["realtime_provider"], "model": s["realtime_model"]} if s["realtime_api_key"] else {}
    brain = routes["text"] if routes["text"]["provider"] else ({"provider": "custom", "model": s["model"]} if s["base_url"] and s["model"] else {})
    plan = [
        ("大脑：把一句中文译成英文", brain, _brain, "要用它翻译、讲课、写代码：请在“设置”里粘贴一家大模型的密钥"),
        ("大脑：占位符和链接原样保留", brain, _format, ""),
        ("眼睛：读出图片里的四个数字", routes["vision"], _eyes, "要用识图和扫描：通义千问、OpenAI、智谱、Kimi、硅基流动任一家的密钥"),
        ("耳朵：把一段三秒的英语录音转成文字", routes["speech"] if speech_cloud else {}, _ears, "语音转文字要硅基流动或 OpenAI 的密钥；安卓版没有时会在手机上离线识别（不在这里测）"),
        ("实时通话：接通再挂断", realtime, _call, "要用实时通话：通义千问、OpenAI 或豆包实时语音的密钥"),
        ("画图：画一个苹果", routes["image"], _picture, "要用画图：通义千问、智谱、硅基流动、OpenAI、豆包任一家的密钥"),
    ]
    steps = []
    for name, route, job, hint in plan:
        if only and only not in name:
            continue
        step = {"name": name, "who": _who(route), "state": "skip", "detail": hint or "没有配置，跳过", "secs": 0.0}
        if route.get("provider"):
            if send:
                send({"doing": name})
            t = time.time()
            try:
                ok, detail = job()
                step.update(state="ok" if ok else "fail", detail=detail if ok else "回答不符合预期：" + detail)
            except TranslationError as e:
                step.update(state="fail", detail=str(e)[:300])
            except Exception as e:                    # a step must never take the others down with it
                step.update(state="fail", detail=f"{type(e).__name__}: {str(e)[:200]}")
            step["secs"] = round(time.time() - t, 1)
        steps.append(step)
        if send:
            send({"step": step})
    mark = {"ok": "✓ 通过", "fail": "✗ 没通过", "skip": "○ 没有配置"}
    counts = {k: sum(1 for x in steps if x["state"] == k) for k in mark}
    lines = [f"fanyi {__version__} 第 {BUILD} 次构建（{CHANNEL or '源码'}），{sys.platform}，Python {sys.version.split()[0]}",
             time.strftime("%Y-%m-%d %H:%M"), ""]
    for x in steps:
        lines.append(f"{mark[x['state']]}　{x['name']}" + (f"　[{x['who']}]" if x["who"] else "") + (f"　{x['secs']} 秒" if x["secs"] else ""))
        lines.append("    " + x["detail"])
    lines += ["", f"通过 {counts['ok']}，没通过 {counts['fail']}，没有配置 {counts['skip']}。"]
    return {"steps": steps, "counts": counts, "report": "\n".join(lines)}
