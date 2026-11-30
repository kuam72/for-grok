"""WebSocket bridge for voice calls that a browser cannot open by itself.

A browser cannot attach an API key to a WebSocket, so the page talks to this
bridge on the local machine and the bridge talks to the service with the key.
For Qwen-Omni-Realtime messages pass through unchanged in both directions; for
Doubao the bridge also translates between the page's events and the service's
binary frames (see doubao.py).
"""

from __future__ import annotations

import asyncio
import json
import secrets
import threading
from urllib.parse import parse_qs, quote, urlparse

from . import config


def start(host: str, port: int, token: str, instructions_for, ssl_ctx=None) -> int:
    """Run the bridge in a background thread; returns the port it listens on."""
    from websockets.asyncio.client import connect
    from websockets.asyncio.server import serve

    async def handler(ws):
        q = {k: v[0] for k, v in parse_qs(urlparse(ws.request.path).query).items()}
        if not secrets.compare_digest(q.get("k", ""), token):
            return await ws.close(4403, "forbidden")

        async def fail(msg: str):
            await ws.send(json.dumps({"type": "error", "error": {"message": msg}}, ensure_ascii=False))
            await ws.close()

        s = config.resolve()
        if s["realtime_provider"] == "doubao_voice":
            from . import doubao

            if not s["realtime_api_key"]:
                return await fail("通话需要豆包实时语音的 App ID 和 Access Token。请在“设置”里填写。")
            return await doubao.relay(ws, s["realtime_api_key"], instructions_for(q), s["realtime_model"], s.get("doubao_ws_url", ""))
        if not s["realtime_api_key"]:
            return await fail("通话需要阿里云百炼的密钥。请在“设置 → 实时通话”里填写。")
        url = f"{s['realtime_ws_url']}?model={quote(s['realtime_model'])}"
        try:
            up = await connect(url, additional_headers={"Authorization": "Bearer " + s["realtime_api_key"]},
                               max_size=None, open_timeout=15)
        except Exception as e:
            return await fail(f"连不上通义实时语音服务：{e}")
        try:
            await up.send(json.dumps({"type": "session.update", "session": {
                "modalities": ["text", "audio"], "instructions": instructions_for(q)}}, ensure_ascii=False))

            async def pump(src, dst):
                async for m in src:
                    await dst.send(m)

            tasks = [asyncio.create_task(pump(ws, up)), asyncio.create_task(pump(up, ws))]
            _, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
            for t in pending:
                t.cancel()
        except Exception:
            pass
        finally:
            await up.close()

    ready = threading.Event()
    bound = {}

    def run():
        async def main():
            for p in [port] + list(range(port + 1, port + 20)) + [0]:
                try:
                    server = await serve(handler, host, p, ssl=ssl_ctx, max_size=None)
                    break
                except OSError:
                    continue
            bound["port"] = server.sockets[0].getsockname()[1]
            ready.set()
            await server.serve_forever()

        asyncio.run(main())

    threading.Thread(target=run, daemon=True).start()
    ready.wait(10)
    return bound.get("port", 0)
