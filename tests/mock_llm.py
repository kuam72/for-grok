"""A tiny OpenAI-compatible server for tests: streams chat replies over SSE."""
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


# a small real picture: 16 by 16, green
PNG_B64 = 'iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAAAFklEQVR4nGOwml1PEmIY1TCqYfhqAAB8iFQQGx8z2AAAAABJRU5ErkJggg=='


class H(BaseHTTPRequestHandler):
    reject_json_mode = False
    seen = []

    def log_message(self, *a):
        pass

    def do_POST(self):
        raw = self.rfile.read(int(self.headers["Content-Length"]))
        if self.path.endswith("/audio/transcriptions"):
            assert b'name="file"' in raw and b"verbose_json" in raw
            body = json.dumps({"language": "english", "duration": 3.0, "text": "hello bye", "segments": [
                {"start": 0.0, "end": 1.5, "text": " hello"}, {"start": 1.5, "end": 3.0, "text": " bye"}]}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        if self.path.endswith("/images/generations"):               # OpenAI-style picture request
            req = json.loads(raw)
            H.seen.append((self.headers.get("Authorization"), req))
            if self.headers.get("Authorization") == "Bearer bad":
                return self._err(401, "bad key")
            if getattr(H, "refuse_size", "") and H.refuse_size in (req.get("size"), req.get("image_size")):
                return self._err(400, "size is not supported by this model")
            item = {"url": f"http://{self.headers.get('Host')}/picture.png"} if "image_size" in req or req["model"].startswith("cog") else {"b64_json": PNG_B64}
            return self._json({"images" if "image_size" in req else "data": [item]})
        if self.path.endswith("/services/aigc/text2image/image-synthesis"):      # Alibaba: a task is started
            req = json.loads(raw)
            H.seen.append((self.headers.get("X-DashScope-Async"), req))
            H.polls = 0
            return self._json({"output": {"task_id": "t1", "task_status": "PENDING"}})
        if self.path.endswith("/realtime/client_secrets"):
            H.seen.append((self.headers.get("Authorization"), json.loads(raw)))
            if self.headers.get("Authorization") != "Bearer rk":
                return self._err(401, "Incorrect API key provided")
            body = json.dumps({"value": "ek_test", "expires_at": 0}).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        req = json.loads(raw)
        H.seen.append((self.headers.get("Authorization"), req))
        if self.headers.get("Authorization") == "Bearer bad":
            return self._err(401, "bad key")
        if H.reject_json_mode and "response_format" in req:
            return self._err(400, "response_format unsupported")
        user = req["messages"][-1]["content"]
        if "plans projects" in str(req["messages"][0]["content"]):
            user = "<plan>"
        elif "design curricula" in str(req["messages"][0]["content"]):
            user = "<roadmap>"
        elif "private tutor" in str(req["messages"][0]["content"]):
            user = "<source_text>\n课%d:%s%s\n</source_text>" % (len(req["messages"]), user, "【本节完成】" if "我答对了" in user else ('<svg viewBox="0 0 480 120"><circle cx="60" cy="60" r="40" fill="#3a9b7f"/><text x="120" y="66" fill="#808a85">圆</text></svg>图后文字' if "画出来" in user else ""))
        if isinstance(user, list):  # vision request
            img = next(c for c in user if c["type"] == "image_url")["image_url"]["url"]
            if '"objects"' in next(c for c in user if c["type"] == "text")["text"]:
                user = "<scan>"
            else:
                user = "<source_text>\nimg:" + img[:22] + "|" + req["model"] + "\n</source_text>"
        pic = re.search(r"<picture_contents>\n.*?\n(.*?)\n</picture_contents>", user, re.S)
        m = None if pic else re.search(r"<segments>\n(.*?)\n</segments>", user, re.S)
        if m:
            segs = json.loads(m.group(1))
            reply = "```json\n" + json.dumps({"segments": [{"id": s["id"], "text": "译:" + s["text"]} for s in segs]}, ensure_ascii=False) + "\n```"
        elif user == "<plan>":
            reply = json.dumps({"stages": [{"title": "目标与可行性", "goal": "适合入门，约两个周末，约 200 元。", "topics": ["车身长约 15 厘米"]},
                                           {"title": "需要先学会的知识", "goal": "", "topics": ["电子：欧姆定律", "编程：循环与判断"]},
                                           {"title": "制作步骤", "goal": "能跑。", "topics": ["让一个电机转起来", "装上两个轮子"]}]}, ensure_ascii=False)
        elif user == "<roadmap>":
            reply = json.dumps({"stages": [{"title": "算术与代数", "goal": "会解方程。", "topics": ["数与运算", "一元一次方程"]},
                                           {"title": "微积分", "goal": "会求导和积分。", "topics": ["极限", "导数", "积分"]},
                                           {"title": "空", "topics": []}]}, ensure_ascii=False)
        elif user == "<scan>":
            reply = json.dumps({"objects": [
                {"label": "一百元人民币", "info": "中国纸币，面值 100 元。", "box": [100, 200, 600, 700]},
                {"label": "咖啡杯", "info": "陶瓷杯。", "box": [0.65, 0.1, 0.95, 0.5]},
                {"label": "bad", "box": [1, 2]}]}, ensure_ascii=False)
        elif pic:
            reply = "脑(" + req["model"] + "):" + pic.group(1)
        else:
            m = re.search(r"<source_text>\n(.*?)\n</source_text>", user, re.S)
            reply = "<think>想一想</think>\n译:" + m.group(1) if m else "OK"
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        pieces = [reply[i:i + 3] for i in range(0, len(reply), 3)]
        for i, piece in enumerate(pieces):
            chunk = {"id": "x", "object": "chat.completion.chunk", "created": 0, "model": req["model"],
                     "choices": [{"index": 0, "delta": {"content": piece}, "finish_reason": None}]}
            self.wfile.write(b"data: " + json.dumps(chunk).encode() + b"\n\n")
        end = {"id": "x", "object": "chat.completion.chunk", "created": 0, "model": req["model"],
               "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]}
        self.wfile.write(b"data: " + json.dumps(end).encode() + b"\n\ndata: [DONE]\n\n")

    def _json(self, obj):
        body = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.endswith("/picture.png"):
            import base64

            body = base64.b64decode(PNG_B64)
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            return self.wfile.write(body)
        if "/tasks/" in self.path:                                   # Alibaba: the task is ready on the second ask
            H.polls = getattr(H, "polls", 0) + 1
            if H.polls < 2:
                return self._json({"output": {"task_id": "t1", "task_status": "RUNNING"}})
            return self._json({"output": {"task_id": "t1", "task_status": "SUCCEEDED", "results": [{"url": f"http://{self.headers.get('Host')}/picture.png"}]}})
        self._err(404, "not found")

    def _err(self, code, msg):
        body = json.dumps({"error": {"message": msg, "type": "invalid_request_error"}}).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def start(port=0):
    srv = ThreadingHTTPServer(("127.0.0.1", port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/v1"


if __name__ == "__main__":
    import sys, time
    srv, url = start(int(sys.argv[1]))
    print(url, flush=True)
    time.sleep(10**6)
