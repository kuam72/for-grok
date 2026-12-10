"""A tiny OpenAI-compatible server for tests: streams chat replies over SSE."""
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


# a small real picture: 16 by 16, green
PNG_B64 = 'iVBORw0KGgoAAAANSUhEUgAAABAAAAAQCAIAAACQkWg2AAAAFklEQVR4nGOwml1PEmIY1TCqYfhqAAB8iFQQGx8z2AAAAABJRU5ErkJggg=='


# a dish written on request: once as it should be, once with an amount left open and the salt never used
RECIPE_GOOD = '''{"name": "%s", "origin": "意大利", "kind": "主食", "serves": 2, "minutes": 25,
 "items": [{"name": "意大利面", "grams": 200, "role": "主料", "scaling": "", "per100": [350, 12, 1.5, 72]},
           {"name": "培根", "grams": 80, "role": "主料", "scaling": "", "per100": [400, 14, 38, 1]},
           {"name": "鸡蛋", "grams": 110, "role": "配料", "scaling": "", "per100": [144, 13, 9, 1.5]},
           {"name": "试验奶酪粉", "grams": 40, "role": "配料", "scaling": "", "per100": [420, 36, 28, 3]},
           {"name": "黑胡椒", "grams": 2, "role": "调料", "scaling": "", "per100": [250, 10, 3, 60]},
           {"name": "盐", "grams": 12, "role": "调料", "scaling": "定", "per100": [0, 0, 0, 0]},
           {"name": "清水", "grams": 2000, "role": "调料", "scaling": "定", "per100": [0, 0, 0, 0]}],
 "steps": ["先把{鸡蛋}打进碗里，加{试验奶酪粉}和{黑胡椒:1}，用筷子搅成均匀的糊，放在一边。",
           "再把{培根}切成 1 厘米宽的条。",
           "然后在汤锅里倒{清水}，大火烧 8 分钟到水面翻大泡，加{盐}搅化。",
           "接着把{意大利面}放进水里，中火煮 9 分钟，咬开一根中间只剩一个小白点就是好了；舀出半碗面汤备用，把面捞出。",
           "再取平底锅，不放油，放培根，中小火煎 4 分钟，煎到出油、边缘发焦，关火。",
           "然后让锅离开灶台晾 1 分钟，倒入面和蛋糊，快速拌 30 秒，太干就加一点面汤，拌到酱汁挂在面上发亮。",
           "最后盛盘，撒上{黑胡椒:1}。"],
 "about": "罗马的家常面，酱汁全靠鸡蛋和奶酪，不放奶油。", "more": "面多了要换大锅，水要没过面三指。", "tips": "蛋糊一定要关火以后再下，锅太热会变成炒蛋。",
 "taste": {"is": "咸香浓郁，酱汁顺滑，带一点胡椒的辛香。", "fix": ["太咸：多拌一勺面汤。", "太干：加面汤拌开。", "结块：锅太热了，下次多晾一会儿。"]}}'''
RECIPE_BAD = '''{"name": "%s", "origin": "意大利", "kind": "主食", "serves": 2, "minutes": 25,
 "items": [{"name": "意大利面", "grams": 200, "role": "主料", "scaling": "", "per100": [350, 12, 1.5, 72]},
           {"name": "培根", "grams": 80, "role": "主料", "scaling": "", "per100": [400, 14, 38, 1]},
           {"name": "鸡蛋", "grams": "适量", "role": "配料", "scaling": "", "per100": [144, 13, 9, 1.5]},
           {"name": "试验奶酪粉", "grams": 40, "role": "配料", "scaling": "", "per100": [420, 36, 28, 3]},
           {"name": "黑胡椒", "grams": 2, "role": "调料", "scaling": "", "per100": [250, 10, 3, 60]},
           {"name": "盐", "grams": 12, "role": "调料", "scaling": "定", "per100": [0, 0, 0, 0]},
           {"name": "清水", "grams": 2000, "role": "调料", "scaling": "定", "per100": [0, 0, 0, 0]}],
 "steps": ["把{鸡蛋}打进碗里，加{试验奶酪粉}和{黑胡椒:1}，用筷子搅成均匀的糊，放在一边。",
           "把{培根}切成 1 厘米宽的条。",
           "汤锅里倒{清水}，大火烧 8 分钟到水面翻大泡，加盐搅化。",
           "把{意大利面}放进水里，中火煮 9 分钟，咬开一根中间只剩一个小白点就是好了；舀出半碗面汤备用，把面捞出。",
           "平底锅不放油，放培根，中小火煎 4 分钟，煎到出油、边缘发焦，关火。",
           "锅离开灶台晾 1 分钟，倒入面和蛋糊，快速拌 30 秒，太干就加两勺面汤，拌到酱汁挂在面上发亮。",
           "盛盘，撒上{黑胡椒:1}。"],
 "about": "罗马的家常面，酱汁全靠鸡蛋和奶酪，不放奶油。", "more": "面多了要换大锅，水要没过面三指。", "tips": "蛋糊一定要关火以后再下，锅太热会变成炒蛋。",
 "taste": {"is": "咸香浓郁，酱汁顺滑，带一点胡椒的辛香。", "fix": ["太咸：多拌一勺面汤。", "太干：加面汤拌开。", "结块：锅太热了，下次多晾一会儿。"]}}'''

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
        elif "You write recipes" in str(req["messages"][0]["content"]):
            dish = re.search(r"Dish: (.*)", user).group(1)
            H.recipes = getattr(H, "recipes", 0) + 1
            user = "<recipe none>" if "石头" in dish else "<recipe bad>" if "改" in dish and "did not pass" not in user else "<recipe>" + ("减脂" if "losing weight" in user else "") + dish
        elif "private tutor" in str(req["messages"][0]["content"]):
            user = "<source_text>\n课%d:%s%s\n</source_text>" % (len(req["messages"]), user, "【本节完成】" if "我答对了" in user else ('<svg viewBox="0 0 480 120"><circle cx="60" cy="60" r="40" fill="#3a9b7f"/><text x="120" y="66" fill="#808a85">圆</text></svg>图后文字' if "画出来" in user else ""))
        coach = None  # planning from a photo of the user's surroundings, or checking a step from one
        if isinstance(user, list):  # vision request
            img = next(c for c in user if c["type"] == "image_url")["image_url"]["url"]
            ask = next(c for c in user if c["type"] == "text")["text"]
            if '"objects"' in ask:
                user = "<scan>"
            elif '"steps": [{"name"' in ask or '{"done": true or false' in ask:
                coach, looked, user = ask, "img:" + img[:22] + "|" + req["model"], "<coach>"
            else:
                user = "<source_text>\nimg:" + img[:22] + "|" + req["model"] + "\n</source_text>"
        elif '"steps": [{"name"' in user or '{"done": true or false' in user:
            seen = re.search(r"<picture_contents>\n.*?\n(.*?)\n</picture_contents>", user, re.S)
            coach, looked, user = user, "脑(" + req["model"] + "):" + (seen.group(1) if seen else ""), "<coach>"
        pic = re.search(r"<picture_contents>\n.*?\n(.*?)\n</picture_contents>", user, re.S)
        m = None if pic else re.search(r"<segments>\n(.*?)\n</segments>", user, re.S)
        if coach is not None and '{"done": true or false' in coach:
            reply = json.dumps({"done": "false", "say": "铁架台还歪着，  往右推一点。"} if "不对" in coach else
                               {"done": True, "say": "铁架台已经在桌子中间，放稳了。（" + looked + "）"}, ensure_ascii=False)
        elif coach is not None:
            steps = [] if "什么也不做" in coach else [
                {"name": "把铁架台放到桌子中间去", "say": "用两只手把左边的铁架台   搬到桌子正中间，底座朝前。", "check": "铁架台在桌子中间，底座放平。"},
                {"name": "", "say": "没有名字的步骤不要。"},
                {"name": "夹上滴定管", "say": "把滴定管夹在铁架台的夹子上，拧紧到晃不动。"},
                "不是步骤",
                {"name": "倒入溶液", "say": "把右边烧杯里的溶液慢慢倒进滴定管，到 0 刻度。", "check": "液面在 0 刻度线上。"}]
            reply = "好的，计划如下：\n```json\n" + json.dumps({"seen": "桌上左边有一个铁架台，右边有烧杯。（" + looked + "）",
                "missing": ["滴定管", ""], "safety": "酸碱要戴护目镜", "steps": steps}, ensure_ascii=False) + "\n```"
        elif m:
            segs = json.loads(m.group(1))
            reply = "```json\n" + json.dumps({"segments": [{"id": s["id"], "text": "译:" + s["text"]} for s in segs]}, ensure_ascii=False) + "\n```"
        elif user == "<plan>":
            reply = json.dumps({"stages": [{"title": "目标与可行性", "goal": "适合入门，约两个周末，约 200 元。", "topics": ["车身长约 15 厘米"]},
                                           {"title": "需要先学会的知识", "goal": "", "topics": ["电子：欧姆定律", "编程：循环与判断"]},
                                           {"title": "制作步骤", "goal": "能跑。", "topics": ["让一个电机转起来", "装上两个轮子"]}]}, ensure_ascii=False)
        elif user == "<recipe none>":
            reply = '{"name": ""}'
        elif user == "<recipe bad>":
            reply = RECIPE_BAD % "要改的面"
        elif user.startswith("<recipe>"):
            reply = RECIPE_GOOD % user[8:]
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
