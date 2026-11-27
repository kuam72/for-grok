"""Minimal client for OpenAI-compatible APIs, standard library only.

Keeping this free of third-party packages lets the same code run inside the
Android app.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
import uuid
from typing import Iterator, Optional


class APIError(Exception):
    """The service answered with an error status."""

    def __init__(self, status: int, message: str):
        super().__init__(f"{status}: {message}")
        self.status, self.message = status, message


def reason_zh(e) -> str:
    """A network failure in words a newcomer can act on."""
    text = str(getattr(e, "reason", e))
    low = text.lower()
    for needles, zh in (
        (("name or service not known", "getaddrinfo", "nodename nor servname", "name resolution", "no address associated"), "找不到这个地址，可能是没有联网，或接口地址写错了"),
        (("timed out", "timeout"), "连接超时，网络太慢或被拦截了"),
        (("connection refused",), "对方拒绝连接，地址或端口可能不对"),
        (("certificate", "ssl"), "安全证书校验失败，可能是网络被代理或系统时间不对"),
        (("network is unreachable", "no route to host"), "网络不通"),
        (("connection reset", "broken pipe", "remote end closed"), "连接被中途断开"),
    ):
        if any(n in low for n in needles):
            return zh
    return text


class ConnectionFailed(Exception):
    """The service could not be reached."""


RETRY_STATUS = {408, 409, 429, 500, 502, 503, 504}


def _open(req: urllib.request.Request, timeout: float, retries: int):
    """Send the request, retrying transient failures with backoff."""
    for attempt in range(retries + 1):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")
            try:
                err = json.loads(body).get("error")
                msg = err.get("message") if isinstance(err, dict) else (err or body)
            except (ValueError, AttributeError):
                msg = body
            if e.code in RETRY_STATUS and attempt < retries:
                wait = e.headers.get("Retry-After", "")
                time.sleep(min(float(wait), 20) if wait.replace(".", "", 1).isdigit() else 1.5 * 2 ** attempt)
                continue
            raise APIError(e.code, str(msg)[:500].strip() or e.reason) from e
        except (urllib.error.URLError, OSError) as e:
            if attempt < retries:
                time.sleep(1.5 * 2 ** attempt)
                continue
            raise ConnectionFailed(reason_zh(e)) from e


def chat_stream(base_url: str, api_key: str, payload: dict, timeout: float = 600, retries: int = 3
                ) -> Iterator[tuple[str, Optional[str]]]:
    """POST /chat/completions with stream=True; yields (text piece, finish_reason)."""
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps({**payload, "stream": True}).encode(),
        headers={"Authorization": f"Bearer {api_key or 'none'}", "Content-Type": "application/json",
                 "Accept": "text/event-stream"},
        method="POST",
    )
    with _open(req, timeout, retries) as resp:
        try:
            for raw in resp:
                line = raw.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                data = line[5:].strip()
                if data == "[DONE]":
                    return
                try:
                    chunk = json.loads(data)
                except ValueError:
                    continue
                if isinstance(chunk.get("error"), dict):  # some services report errors inside the stream
                    raise APIError(int(chunk["error"].get("code") or 500) if str(chunk["error"].get("code", "")).isdigit() else 500,
                                   str(chunk["error"].get("message", "stream error")))
                choices = chunk.get("choices") or []
                if not choices:
                    continue
                delta = choices[0].get("delta") or {}
                yield delta.get("content") or "", choices[0].get("finish_reason")
        except OSError as e:
            raise ConnectionFailed("连接中断：" + reason_zh(e)) from e


def transcribe(base_url: str, api_key: str, model: str, filename: str, data: bytes,
               language: Optional[str] = None, timeout: float = 600) -> dict:
    """POST /audio/transcriptions as multipart form data; returns the JSON reply."""
    boundary = uuid.uuid4().hex
    fields = {"model": model, "response_format": "verbose_json"}
    if language:
        fields["language"] = language
    parts = []
    for k, v in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    safe = filename.replace('"', "").replace("\r", "").replace("\n", "") or "audio"
    parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{safe}"\r\n'
                 f"Content-Type: application/octet-stream\r\n\r\n".encode() + data + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    req = urllib.request.Request(
        base_url.rstrip("/") + "/audio/transcriptions", data=b"".join(parts), method="POST",
        headers={"Authorization": f"Bearer {api_key or 'none'}", "Content-Type": f"multipart/form-data; boundary={boundary}"},
    )
    with _open(req, timeout, 2) as resp:
        text = resp.read().decode("utf-8", "replace")
    try:
        out = json.loads(text)
    except ValueError:
        out = {"text": text}
    return out if isinstance(out, dict) else {"text": str(out)}
