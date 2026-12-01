"""Make a picture from words, with the image model of whichever provider the user has a key for.

Most providers take the same request as OpenAI's /images/generations and answer with an address or with
the picture itself. Alibaba's (Tongyi Wanxiang) starts a task and is asked for the result until it is ready.

Written from the providers' published interfaces and compared, on 2026-12-01, with what search results quote
from their documentation (the pages themselves could not be opened). It is tested against stand-ins only: it
has not been run against the live services. Model names go out of date, so the settings page lets the user
change them, and a shape a model refuses is tried again as a square.
"""

from __future__ import annotations

import base64
import json
import os
import time
import urllib.error
import urllib.request

from . import config
from .engine import TranslationError

NEED = "还没有能画图的密钥。通义千问、智谱、硅基流动、OpenAI、豆包里任意一家的密钥都可以，到“设置”里粘贴。"
SIZES = {"方": (1024, 1024), "横": (1280, 720), "竖": (720, 1280)}
# Sizes each provider lists for a wide and a tall picture, where they differ from the ones above.
OWN_SIZES = {"zhipu": {"横": (1344, 768), "竖": (768, 1344)}, "openai": {"横": (1536, 1024), "竖": (1024, 1536)}}


def available() -> dict:
    """Who would draw, or an empty provider."""
    r = config.assign("image", config.load())
    return {"provider": r["provider"], "model": r["model"]}


def _call(url: str, key: str, body: dict | None = None, headers: dict | None = None, timeout: float = 120) -> dict:
    req = urllib.request.Request(url, data=None if body is None else json.dumps(body, ensure_ascii=False).encode(),
                                 headers={"Authorization": "Bearer " + key, "Content-Type": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            got = json.loads(e.read().decode("utf-8", "replace"))
            detail = (got.get("error") or {}).get("message") if isinstance(got.get("error"), dict) else got.get("message") or got.get("error")
        except ValueError:
            detail = ""
        if e.code in (401, 403):
            raise TranslationError(f"画图的服务不接受这个密钥（{e.code}）。请到“设置”里检查这家的密钥，并确认账户开通了图片生成。") from e
        raise TranslationError(f"画图的服务拒绝了请求（{e.code}）：{str(detail or '')[:160] or '没有给出原因'}。如果是模型名不对，可以在“设置 → 分工 → 画图”里改。") from e
    except OSError as e:
        raise TranslationError(f"连不上画图的服务（{type(e).__name__}）。请检查网络后再试。") from e


def _fetch(url: str) -> bytes:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "fanyi"}), timeout=120) as r:
            return r.read()
    except OSError as e:
        raise TranslationError(f"图片已经画好，但没能取回来（{type(e).__name__}）。请再试一次。") from e


def _mime(data: bytes) -> str:
    return "image/png" if data[:4] == b"\x89PNG" else "image/webp" if data[8:12] == b"WEBP" else "image/jpeg"


def _wanx(base: str, key: str, model: str, prompt: str, w: int, h: int, notify) -> bytes:
    """Alibaba: start a task, then ask for it until it has finished."""
    root = base.split("/compatible-mode")[0].rstrip("/") + "/api/v1"
    got = _call(root + "/services/aigc/text2image/image-synthesis", key,
                {"model": model, "input": {"prompt": prompt}, "parameters": {"size": f"{w}*{h}", "n": 1}}, {"X-DashScope-Async": "enable"})
    task = (got.get("output") or {}).get("task_id")
    if not task:
        raise TranslationError("画图的服务没有接受任务：" + str(got.get("message") or got)[:160])
    for n in range(90):
        time.sleep(0 if os.environ.get("FANYI_NO_WAIT") else 2)
        out = _call(f"{root}/tasks/{task}", key).get("output") or {}
        state = out.get("task_status")
        if state == "SUCCEEDED":
            results = [r for r in out.get("results") or [] if r.get("url")]
            if not results:
                raise TranslationError("画图的服务说画好了，但没有给出图片：" + str((out.get("results") or [{}])[0].get("message") or "")[:160])
            return _fetch(results[0]["url"])
        if state in ("FAILED", "CANCELED", "UNKNOWN"):
            raise TranslationError("这张图没能画出来：" + str(out.get("message") or state)[:160])
        if notify and n % 3 == 2:
            notify("正在画…")
    raise TranslationError("等了三分钟图还没画好，请过一会儿再试。")


def generate(prompt: str, shape: str = "方", notify=None) -> tuple[bytes, str]:
    """A picture of `prompt`: its bytes and its type."""
    prompt = (prompt or "").strip()
    if not prompt:
        raise TranslationError("请先写下想要一张什么样的图。")
    r = config.assign("image", config.load())
    if not r["provider"]:
        raise TranslationError(NEED)
    if not r["model"]:
        raise TranslationError("这家的画图模型名还没有填：请到“设置 → 分工 → 画图”里填上（豆包要填图片模型的名字或接入点 ID）。")
    base = (os.environ.get("FANYI_IMAGE_BASE_URL") or r["base_url"]).rstrip("/")
    shape = shape if shape in SIZES else "方"
    w, h = OWN_SIZES.get(r["provider"], {}).get(shape) or SIZES[shape]
    if notify:
        notify("正在画，通常要十几秒到一分钟…")
    if r["provider"] == "qwen":
        data = _wanx(base, r["api_key"], r["model"], prompt[:780], w, h, notify)
    else:
        def ask(width: int, height: int) -> dict:
            body = {"model": r["model"], "prompt": prompt[:3000]}
            body["image_size" if r["provider"] == "siliconflow" else "size"] = f"{width}x{height}"
            if r["provider"] == "openai":
                body["n"] = 1                     # the others do not list this field
            return _call(base + "/images/generations", r["api_key"], body, timeout=180)

        try:
            got = ask(w, h)
        except TranslationError as e:
            if shape == "方" or "拒绝了请求" not in str(e):
                raise
            if notify:                            # this model does not offer that shape
                notify("这个模型不支持这种形状，改画方形…")
            got = ask(*SIZES["方"])
        first = ((got.get("data") or got.get("images") or [{}]) or [{}])[0]
        if first.get("b64_json"):
            data = base64.b64decode(first["b64_json"])
        elif first.get("url"):
            data = _fetch(first["url"])
        else:
            raise TranslationError("画图的服务没有给出图片：" + str(got.get("message") or got.get("error") or "")[:160])
    if len(data) < 50:
        raise TranslationError("取回来的图片是空的，请再试一次。")
    return data, _mime(data)
