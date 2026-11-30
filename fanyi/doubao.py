"""Doubao real-time voice (Volcengine "端到端实时语音大模型", /api/v3/realtime/dialogue).

The service speaks its own binary framing over a WebSocket and is opened with an
App ID and an Access Token from the Volcengine speech console (not the Ark key
used for Doubao chat models). The page keeps talking the JSON events it already
uses for Qwen; this module translates between the two.

Written from the published interface description and the official Python demo;
it has not been run against the live service.
"""

from __future__ import annotations

import asyncio
import base64
import gzip
import json
import re
import uuid

URL = "wss://openspeech.bytedance.com/api/v3/realtime/dialogue"
RESOURCE_ID = "volc.speech.dialog"       # fixed values given by the interface description
APP_KEY = "PlgvMymc7f3tQnJ6"
SPEAKER = "zh_female_vv_jupiter_bigtts"

# client -> server
START_CONNECTION, FINISH_CONNECTION, START_SESSION, FINISH_SESSION, AUDIO = 1, 2, 100, 102, 200
# server -> client
CONNECTION_STARTED, CONNECTION_FAILED, SESSION_STARTED, SESSION_FINISHED, SESSION_FAILED = 50, 51, 150, 152, 153
TTS_AUDIO, TTS_ENDED, ASR_INFO, ASR_RESPONSE, ASR_ENDED, CHAT_RESPONSE, CHAT_ENDED, DIALOG_ERROR = 352, 359, 450, 451, 459, 550, 559, 599

FULL_CLIENT, AUDIO_CLIENT, FULL_SERVER, AUDIO_SERVER, ERROR = 0b0001, 0b0010, 0b1001, 0b1011, 0b1111
WITH_EVENT, RAW, JSON_, NONE, GZIP = 0b0100, 0, 1, 0, 1


def split_key(key: str) -> tuple[str, str]:
    """The two credentials as the user pasted them into one box: "App ID" then "Access Token"."""
    parts = [p for p in re.split(r"[\s,;:|，；：]+", (key or "").strip()) if p]
    if len(parts) != 2:
        raise ValueError("豆包实时语音需要两样东西：App ID 和 Access Token。请把它们填在同一个框里，中间用空格隔开。")
    return parts[0], parts[1]


def frame(event: int, payload: bytes | dict, session: str = "", audio: bool = False) -> bytes:
    """One client frame: 4-byte header, event number, session id (session events only), payload."""
    body = payload if isinstance(payload, (bytes, bytearray)) else json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode()
    out = bytearray([0x11, ((AUDIO_CLIENT if audio else FULL_CLIENT) << 4) | WITH_EVENT, ((RAW if audio else JSON_) << 4) | NONE, 0])
    out += event.to_bytes(4, "big")
    if event >= 100:
        sid = session.encode()
        out += len(sid).to_bytes(4, "big") + sid
    out += len(body).to_bytes(4, "big") + body
    return bytes(out)


def parse(data: bytes) -> dict:
    """A server frame as {"event", "payload"} or, for an error frame, {"error", "code"}."""
    if isinstance(data, str) or len(data) < 8:
        return {}
    kind, flags, serial, packed = data[1] >> 4, data[1] & 0x0F, data[2] >> 4, data[2] & 0x0F
    p = data[(data[0] & 0x0F) * 4:]

    def body(raw: bytes):
        if packed == GZIP:
            raw = gzip.decompress(raw)
        if serial == JSON_:
            try:
                return json.loads(raw.decode("utf-8", "replace") or "{}")
            except ValueError:
                return {}
        return bytes(raw)

    if kind == ERROR:
        code, size = int.from_bytes(p[:4], "big"), int.from_bytes(p[4:8], "big")
        got = body(p[8:8 + size])
        text = got.get("error") if isinstance(got, dict) else ""
        return {"error": str(text or got or "unknown error"), "code": code}
    if kind not in (FULL_SERVER, AUDIO_SERVER):
        return {}
    if flags & 0b0011:                   # a sequence number precedes the event
        p = p[4:]
    event = 0
    if flags & WITH_EVENT:
        event, p = int.from_bytes(p[:4], "big"), p[4:]
    n = int.from_bytes(p[:4], "big")     # session id, or the connection id on connection-level replies
    p = p[4 + n:]
    size = int.from_bytes(p[:4], "big")
    return {"event": event, "payload": body(p[4:4 + size])}


def session_request(instructions: str, model: str, speaker: str = SPEAKER) -> dict:
    dialog = {"bot_name": "豆包", "system_role": instructions[:1500], "extra": {"input_mod": "audio"}}
    if model:
        dialog["extra"]["model"] = model
    return {
        "asr": {"extra": {"end_smooth_window_ms": 800}},
        # 16-bit PCM at 24 kHz is what the page already plays for the other services.
        "tts": {"speaker": speaker, "audio_config": {"channel": 1, "format": "pcm_s16le", "sample_rate": 24000}},
        "dialog": dialog,
    }


def reason(e: Exception) -> str:
    """Why the service could not be reached, in words the user can act on."""
    status = getattr(getattr(e, "response", None), "status_code", 0)
    if status in (401, 403):
        return "豆包实时语音不接受这组 App ID 和 Access Token（" + str(status) + "）。请到火山引擎的语音控制台核对，并确认已经开通“端到端实时语音大模型”。"
    if status:
        return f"豆包实时语音拒绝了连接（{status}）。"
    return f"连不上豆包实时语音服务：{e}"


async def _open(key: str, url: str = ""):
    from websockets.asyncio.client import connect

    app_id, token = split_key(key)
    up = await connect(url or URL, max_size=None, open_timeout=15, ping_interval=None, additional_headers={
        "X-Api-App-ID": app_id, "X-Api-Access-Key": token, "X-Api-Resource-Id": RESOURCE_ID,
        "X-Api-App-Key": APP_KEY, "X-Api-Connect-Id": str(uuid.uuid4())})
    await up.send(frame(START_CONNECTION, {}))
    got = parse(await asyncio.wait_for(up.recv(), 15))
    if got.get("event") != CONNECTION_STARTED:
        await up.close()
        raise RuntimeError(got.get("error") or (got.get("payload") or {}).get("error") or "服务没有接受连接")
    return up


def check(key: str, url: str = "") -> str:
    """Open and close a connection, to tell the user whether the credentials work."""
    async def go():
        up = await _open(key, url)
        try:
            await up.send(frame(FINISH_CONNECTION, {}))
        finally:
            await up.close()
        return "OK"

    try:
        return asyncio.run(go())
    except ValueError:
        raise
    except Exception as e:
        raise RuntimeError(reason(e)) from e


async def relay(page, key: str, instructions: str, model: str = "", url: str = "") -> None:
    """Carry one call between the page (JSON events) and the service (binary frames)."""
    async def tell(obj: dict) -> None:
        await page.send(json.dumps(obj, ensure_ascii=False))

    try:
        up = await _open(key, url)
    except ValueError as e:
        await tell({"type": "error", "error": {"message": str(e)}})
        return
    except Exception as e:
        await tell({"type": "error", "error": {"message": reason(e)}})
        return
    session = str(uuid.uuid4())
    try:
        await up.send(frame(START_SESSION, session_request(instructions, model), session))
        got = parse(await asyncio.wait_for(up.recv(), 15))
        if got.get("event") != SESSION_STARTED:
            detail = got.get("error") or (got.get("payload") or {}).get("error") or "会话没有建立"
            await tell({"type": "error", "error": {"message": f"豆包实时语音没有接通：{detail}"}})
            return

        async def from_page():
            warned = False
            async for raw in page:
                try:
                    m = json.loads(raw)
                except (ValueError, TypeError):
                    continue
                if m.get("type") == "input_audio_buffer.append" and m.get("audio"):
                    await up.send(frame(AUDIO, base64.b64decode(m["audio"]), session, audio=True))
                elif m.get("type") == "input_image_buffer.append" and not warned:
                    warned = True      # this service listens and speaks; it has no eyes
                    await tell({"type": "notice", "message": "豆包实时语音只能听和说，看不了摄像头画面。要让 AI 看画面，请把实时通话换成通义千问或 OpenAI。"})

        async def from_service():
            async for raw in up:
                got = parse(raw)
                if "error" in got:
                    await tell({"type": "error", "error": {"message": f"豆包实时语音出错（{got.get('code')}）：{got['error']}"}})
                    return
                event, body = got.get("event"), got.get("payload")
                if event == TTS_AUDIO and isinstance(body, (bytes, bytearray)) and body:
                    await tell({"type": "response.audio.delta", "delta": base64.b64encode(body).decode()})
                elif event == CHAT_RESPONSE and isinstance(body, dict) and body.get("content"):
                    await tell({"type": "response.audio_transcript.delta", "delta": body["content"]})
                elif event == ASR_INFO:
                    await tell({"type": "input_audio_buffer.speech_started"})       # the caller spoke: stop what is playing
                elif event == ASR_RESPONSE and isinstance(body, dict):
                    final = [r.get("text", "") for r in body.get("results") or [] if not r.get("is_interim")]
                    if any(final):
                        await tell({"type": "conversation.item.input_audio_transcription.completed", "transcript": "".join(final)})
                elif event in (TTS_ENDED, CHAT_ENDED):
                    await tell({"type": "response.done"})
                elif event in (SESSION_FAILED, DIALOG_ERROR, CONNECTION_FAILED):
                    text = (body or {}).get("error") or (body or {}).get("message") or "会话中断" if isinstance(body, dict) else "会话中断"
                    await tell({"type": "error", "error": {"message": f"豆包实时语音出错：{text}"}})
                    return
                elif event == SESSION_FINISHED:
                    return

        tasks = [asyncio.create_task(from_page()), asyncio.create_task(from_service())]
        _, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
        for t in pending:
            t.cancel()
    except Exception:
        pass
    finally:
        try:      # end the session properly so the service does not log it as dropped
            await up.send(frame(FINISH_SESSION, {}, session))
            await up.send(frame(FINISH_CONNECTION, {}))
        except Exception:
            pass
        await up.close()
