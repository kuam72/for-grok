"""The virtual lab: its calculations against textbook values, every experiment drawn under thousands of
settings (scenes, slider ends, typed extremes, nonsense text, taps, drags), and every task shown to be achievable.
The lab is JavaScript, so these tests run it under Node."""
import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent
LAB = ROOT.parent / "fanyi"
needs_node = pytest.mark.skipif(not shutil.which("node"), reason="needs Node to run the lab's JavaScript")
ap = pytest.approx


def run(mode):
    out = subprocess.run(["node", str(ROOT / "lab_harness.js"), str(LAB), mode], capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stderr[-3000:]
    return json.loads(out.stdout)


@needs_node
def test_every_experiment_survives_any_setting():
    from fanyi import laws

    o = run("sweep")
    assert not o["problems"], o["problems"][:10]
    assert o["labs"] >= 69 and o["draws"] > 40000 and len(set(o["ids"])) == o["labs"]
    assert not o["noTasks"] and o["tasks"] >= 190 and o["scenes"] >= 350
    names = {r[1] for r in laws.LAWS}
    assert set(o["laws"]) <= names, set(o["laws"]) - names
    # besides the normal state, an experiment must be able to show what goes wrong
    flat = [k for k, v in o["levels"].items() if len(v) < 2]
    assert flat in ([], ["gravity"]), flat          # the gravity sandbox reports crashes and escapes as they happen
    assert sum("bad" in v for v in o["levels"].values()) >= 30
    # every field of the reference has at least one experiment, plus the open sandboxes
    assert set(o["fields"]) >= {f for f in {r[0] for r in laws.LAWS} if f != "常用常数"} | {"自由创造", "整机设计"}
    # every experiment has its deeper notes: where the formula comes from, where the model stops, how professionals do it, something to make
    assert sorted(o["deep"]["keys"]) == sorted(o["ids"]) and not o["deep"]["bad"], o["deep"]["bad"]
    # every entry of the product maps has experiments, and they exist
    from fanyi import products

    names = {p["name"] for p in products.as_dicts()}
    assert set(o["products"]) == names and all(ids and set(ids) <= set(o["ids"]) for ids in o["products"].values())


@needs_node
def test_every_task_can_be_done():
    o = run("tasks")
    assert not o["unsolved"], o["unsolved"]
    assert o["tasks"] >= 190 and sum(o["how"].values()) == o["tasks"]


@needs_node
def test_every_3d_model_builds():
    o = run("3d")
    assert not o["problems"], o["problems"]
    assert sorted(o["models"]) == sorted(o["labs"]), set(o["labs"]) ^ set(o["models"])     # every experiment has a 3D model
    assert o["built"] > 5000
    assert max(o["most"].values()) <= 400, o["most"]                                         # light enough for a phone
    few = {k: n for k, n in o["steps"].items() if not 3 <= n <= 10}                           # each can be put together step by step
    assert sorted(o["steps"]) == sorted(o["models"]) and not few, few


@needs_node
def test_lab_math():
    o = run("math")
    # mechanics
    assert o["proj"]["R"] == ap(35.35, abs=0.01) and o["proj"]["H"] == ap(5.102, abs=0.001) and o["proj"]["T"] == ap(2.041, abs=0.001)
    assert o["flight"]["R"] == ap(o["proj"]["R"], rel=1e-9) and o["flight"]["H"] == ap(o["proj"]["H"], rel=1e-9)     # the stepped flight agrees with the formula
    assert o["proj45"] > o["proj40"] and o["proj40"] == ap(o["proj50"])                       # 45 degrees is furthest; 40 and 50 tie
    assert o["dragR"] < 0.6 * o["vacR"] and o["terminal"] == ap((9.8 / 0.21) ** 0.5, rel=1e-3)   # falling settles at sqrt(g/k)
    assert o["pend"]["small"] == ap(2.007, abs=0.001) and o["pend80"]["exact"] / o["pend80"]["small"] == ap(1.1375, abs=0.001)
    assert o["circ"]["rmax"] == ap(1, abs=1e-3) and o["circ"]["drift"] < 1e-6
    assert o["ell"]["bound"] and o["ell"]["rmax"] == ap(2 / (2 - 1.44) - 1, rel=2e-3) and not o["esc"]["bound"]     # far point from the vis-viva equation
    assert (o["col"]["u1"], o["col"]["u2"]) == (0, 4) and o["stick"]["k1"] == 0 and o["stick"]["p1"] == 0
    assert o["heavy"]["u1"] == ap(9.5 * 3 / 10.5) and o["heavy"]["p1"] == ap(30) and o["heavy"]["k1"] == ap(45)
    assert o["res"] == ap([10, 1, 0.1246], abs=1e-3)
    assert o["stage1"] == ap(o["direct"]) and o["stage1"] < 9400 < o["stage2"]                 # one stage falls short, two reach orbit
    assert o["lift"] == ap(0.5 * 1.225 * 62 ** 2 * 16 * 0.44) and o["cl"][0] == 0 and o["cl"][2] < o["cl"][1]       # lift drops past the stall
    assert o["beam"]["defl"] == ap(0.0421875) and o["beam"]["stress"] == ap(11.25e6) and o["beamUp"]["defl"] == ap(o["beam"]["defl"] / 25)
    assert o["gas"] == ap(101325, rel=1e-4)                                                     # one mole at 0 degrees C in 22.414 L
    assert o["earth"]["g"] == ap(9.82, abs=0.01) and o["earth"]["v1"] == ap(7910, abs=10) and o["earth"]["v2"] == ap(11186, abs=10) and o["moon"]["g"] == ap(1.62, abs=0.01)
    # electricity and electronics
    assert o["rcTau"] == ap(5 * 0.63212, abs=1e-4)
    assert o["series"]["I"] == ap(0.25) and o["parallel"]["I"] == ap(1) and o["parallel"]["P1"] == ap(3) and o["shorted"] > 5
    assert o["led"] == ap(3 / 220) and o["mos"] == ap([0, 2, 1.5]) and o["alias"] == ap([1, 1, 3])
    assert o["gyro"]["r"] == ap(0.05686, rel=1e-3)
    # light and modern physics
    assert o["lens"]["v"] == ap(15) and o["lens"]["m"] == ap(-0.5) and o["mag"]["v"] == ap(-10) and o["mag"]["m"] == ap(2)
    assert o["fringe"] == ap(2.75) and o["snell"] == ap(32.12, abs=0.01) and o["tir"] is None and o["crit"] == ap(48.75, abs=0.01)
    assert o["half"] == ap(100) and o["photon"] == ap(3.0996, abs=1e-3) and o["gamma"] == ap([1.25, 5 / 3])
    # chemistry
    assert o["ph"] == ap([1, 7, 12.5229, 1.4771], abs=1e-3) and o["arr"] == ap(2.0, abs=0.01)
    assert o["eq"] == ["2 1 2", "1 2 1 2", "1 3 2", "4 3 2", "1 5 3 4", "6 6 1 6", "1 2 1 2", "2 3 1 3", "2 16 2 2 8 5"]
    assert o["formula"] == {"Ca": 3, "P": 2, "O": 8} and set(o["orphan"]) == {"Au", "H", "O"}
    # what the user types
    assert o["expr"] == ap([3, 3, 1, 16, -9, 512, 10, 6.283185, 2, 15]) and o["exprVars"] == ["a", "b", "c", "x"]
    assert "accepted" not in o["exprErr"] and "accepted" not in o["logicErr"] and "accepted" not in o["cpuErr"]
    assert o["logic"] == ["0001", "0111", "10", "1110", "1000", "0110", "0110", "0010", "01011101", "00010111", "10"]
    # computing
    assert all(o["add"]) and len(o["add"]) == 256
    assert [c["result"] for c in o["cpu"][:3]] == [7, 15, 0] and all(c["halted"] for c in o["cpu"][:3]) and o["cpu"][3]["crashed"]
    assert o["custom"] == {"halted": True, "v": 5} and not o["loop"]["halted"] and o["loop"]["n"] > 500
    assert all(done for row in o["sort"] for _, done in row)
    assert o["sort"][0][0][0] == 780 and o["sort"][1][1][0] == 39 and o["sort"][2][1][0] == 780 and o["sort"][2][0][0] < 300   # quicksort: fast when shuffled, worst case when sorted
    assert o["amdahl"] == ap([6.4, 20, 64, 1], rel=1e-6)
    # mathematics and learning
    assert o["dice"]["mean"] == ap(7, abs=0.05) and o["dice"]["peak"] == 7 and o["loaded"] == ap(4.5, abs=0.05)
    assert o["fit"] == {"k": 2, "b": 1, "r2": 1} and o["fitNoise"]["k"] == ap(1.1) and o["fitNone"] == [None, None]
    assert o["quad"][0]["roots"] == [-1, 3] and o["quad"][1]["roots"] == [2] and o["quad"][2]["roots"] == []
    assert not o["gdOk"]["diverged"] and abs(o["df"]) < 1e-3 and o["gdOk"]["last"] > 0 > o["gdLeft"]["last"] and o["gdBig"]["diverged"]
    assert o["neuron"] == 1 and o["xor"] <= 0.75                                               # one neuron separates two clusters but never XOR
    assert sum(o["soft"]) == ap(1) and o["soft"][0] == ap(0.6865, abs=1e-3) and o["softCold"] > 0.999 and max(o["softHot"]) < 0.26
    # control, machines, products, body, money
    assert o["pidP"]["error"] == ap(0.125, abs=0.02) and o["pidGood"]["error"] < 0.01 and o["pidBad"]["unstable"] and o["pidWeak"]["sat"]
    assert o["ik"]["t1"] == ap(30, abs=1e-6) and o["ik"]["t2"] == ap(60, abs=1e-6) and o["far"] is None
    assert o["drive"]["roll"] == ap(176.58) and o["drive"]["air"] == ap(274.11, abs=0.01) and o["drive"]["P"] == ap(12519, abs=1)
    assert o["pack"]["U"] == ap(345.6) and o["pack"]["kWh"] == ap(79.488) and o["sun"] == ap([4200, 0, 2100])
    assert o["drug"] == ap([500, 250, 500 / (1 - 2 ** (-8 / 6))], rel=1e-6) and o["logi"] == ap([50, 1000])
    assert o["fv"] == ap([10000 * 1.005 ** 144, 120000, 1219970.996], rel=1e-9)
    assert o["elbow"]["muscle"] == ap(864.5, abs=0.1) and o["elbowDown"] < 1e-6 and o["heart"] == ap(146.25)


@needs_node
def test_whole_product_models():
    """The whole-product experiments: each strings part-level formulas together, so check the chain by hand."""
    import math

    o = run("math")
    # electric car
    m = 1400 + 75000 / 170 + 80
    res = m * 9.81 * 0.01 + 1.225 * 0.58 * (120 / 3.6) ** 2 / 2
    assert o["ev"]["m"] == ap(m) and o["ev"]["r120"] == ap(75 * 0.9 / ((res * 120 / 3.6 / 0.9 + 800) / 1000 / 120 * 100) * 100)
    assert o["ev"]["tCharge"] == ap(0.7 * 75 / (150 * 0.8) * 60) and 5 < o["ev"]["t100"] < 7
    assert o["ev4"] < o["ev2"] and o["ev4"] >= 27.78 / (0.95 * 9.81) and o["evWeak"] < 140          # grip limits a powerful two-wheel drive
    # quadcopter
    wh = 4 * 3.7 * 5
    mass = 600 + wh / 180 * 1000
    hover = 4 * (mass / 1000 * 9.81 / 4) ** 1.5 / math.sqrt(2 * 1.225 * math.pi * 0.127 ** 2) / 0.38 + 5
    assert o["drone"]["m"] == ap(mass) and o["drone"]["twr"] == ap(4800 / mass) and o["drone"]["hoverW"] == ap(hover) and o["drone"]["minutes"] == ap(wh * 0.8 / hover * 60)
    assert o["droneBig"] < o["drone"]["hoverW"] / 1.8 and o["droneHeavy"] < 1                            # big propellers hover on far less power
    # phone, computer
    assert o["phone"]["ppi"] == ap(math.hypot(2400, 1080) / 6.7) and o["phone"]["wh"] == ap(19.35) and o["phone"]["hVideo"] > o["phone"]["hGame"] and o["phoneThin"] > 0.5
    assert o["pc"]["peak"] == 385 and o["pc"]["power"] == ap(125 * 0.6 + 200 + 60) and o["pc"]["temp"] == ap(30 + 75 * 0.22) and o["pc"]["fps"] == 100
    assert o["pcHot"]["raw"] > 95 and o["pcHot"]["hold"] == ap(65 / 0.45 / 253) and o["pcBottle"]["cpuFps"] < o["pcBottle"]["gpuFps"]
    # launch: the default reaches orbit, and the ideal velocity gain is the rocket equation for the two stages
    g0 = 9.80665
    assert o["launch"]["orbit"] and o["launch"]["rp"] >= 120 and 20000 < o["launch"]["maxq"] < 45000
    assert o["launch"]["dvIdeal"] == ap(300 * g0 * math.log(1 / (1 - 0.78 * 0.93)) + 348 * g0 * math.log(0.22 / (0.2 * 0.07 + 0.02)))
    assert 7600 < o["launch"]["v"] < 8200 and o["launch"]["dvIdeal"] - o["launch"]["v"] > 1500         # gravity and drag losses
    assert o["launchNo"] == "twr" and not o["launchGreedy"] and o["launchEarly"] > 60000
    # satellite
    assert o["sat400"]["T"] == ap(2 * math.pi * math.sqrt(6771 ** 3 / 398600.4)) and o["sat400"]["v"] == ap(7.67, abs=0.01) and o["sat400"]["ecl"] == ap(math.asin(6371 / 6771) / math.pi)
    assert o["geo"]["geo"] and o["geo"]["T"] == ap(86164, abs=30) and o["geo"]["delay"] == ap(119.4, abs=0.1) and o["satLow"] < 30
    # aircraft
    ld = 1 / (2 * math.sqrt(0.022 / (math.pi * 0.8 * 9.5)))
    assert o["air"]["ld"] == ap(ld) and o["air"]["vs"] == ap(math.sqrt(2 * 70000 * 9.81 / (1.225 * 122.5 * 2.2))) and 0.7 < o["air"]["mach"] < 0.8
    assert o["air"]["range"] == ap(o["air"]["vc"] / (9.81 * 1.6e-5) * ld * math.log(1 / 0.75) / 1000) and 5500 < o["air"]["range"] < 7500
    assert o["airWeak"]["tAlt"] < o["airWeak"]["drag"] and o["glider"] > 25
    # exoskeleton, pushed robot
    assert o["exo"]["need"] == ap(0.6 * 112) and 0 < o["exo"]["saving"] < 0.4 and o["exoHeavy"] < 0 and o["exoSlow"]["wCan"] < o["exoSlow"]["wNeed"]
    limit = 0.12 * math.sqrt(9.81 / 0.9) * 60
    assert o["push"] == [[False, ap(limit)], [True, ap(limit)]] and o["pushStep"][0][0] is False and o["pushStep"][0][1] >= 1 and o["pushStep"][1][0] is True
    # printer, solar week, chip, charging, language model
    assert o["print"]["flow"] == ap(1.2 * 0.4 * 0.2 * 80) and o["print"]["hours"] == ap(30000 / 7.68 / 3600 * 1.25)
    assert o["week"]["dark"] == 0 and o["week"]["sumUse"] == ap(84) and o["week"]["made"] == ap(6 * 4.5 * 0.8 * (6 + 0.2)) and o["weekNoBat"]["dark"] > 60 and o["weekSmall"] > 0
    assert o["chip"]["tr"] == ap(1.4e10) and o["chip"]["Y"] == ap(math.exp(-0.1)) and o["chip"]["P"] < 5 and o["chipSlow"] < 4.5 and o["chipBig"] < 0.02
    assert o["charge"]["t80"] == ap((0.65 - 0.25 * math.log(1 - 0.05 / 0.25)) * 60) and o["charge"]["end"] > 99 and o["chargeFast"]["t80"] < 20 and o["chargeFast"]["cycles"] < o["charge"]["cycles"] < o["chargeCare"]
    assert o["llm"]["w"] == ap(3.5) and o["llm"]["tok"] == ap(0.8 * 1000 / 3.5) and o["llm"]["fits"] and not o["llmBig"] and o["llm70"]["fits"] and o["llm70"]["tok"] > 10


@needs_node
def test_gestures_read_from_the_hand():
    """Gestures without a camera: made-up hands are moved and what the app makes of them is checked. A fist (thumb on
    the finger) is no pinch; pinch and drag turns; pinch, bring down and let go puts the next part on, let go too high
    puts it back; both hands pinching zoom; an open hand held still a second pauses once; a quick wave turns the step."""
    out = subprocess.run(["node", str(ROOT / "hand_harness.js"), str(LAB)], capture_output=True, text=True, timeout=120)
    assert out.returncode == 0 and out.stdout.strip() == "hand ok", out.stdout[-2000:] + out.stderr[-2000:]


def test_hand_tracker_is_kept_with_the_app_and_sends_nothing_away(monkeypatch):
    """The hand tracker and its model are part of the app (no download, works offline), served compressed from
    vendor/, with only its own files reachable there; its usage report to Google is switched off in our copy."""
    import gzip, threading, urllib.error, urllib.request
    from http.server import ThreadingHTTPServer
    from fanyi import server

    vendor = LAB / "vendor" / "mediapipe"
    names = ["vision_bundle.mjs", "vision_wasm_internal.js", "vision_wasm_internal.wasm", "hand_landmarker.task"]
    assert all((vendor / (n + ".gz")).is_file() for n in names) and (vendor / "LICENSE").is_file()
    bundle = gzip.decompress((vendor / "vision_bundle.mjs.gz").read_bytes()).decode("utf-8")
    assert "flush(t,e){if(this.i=[],1)return void t?.();" in bundle and "odml.pa.googleapis.com" in bundle
    assert '"vendor/mediapipe/*"' in (ROOT.parent / "pyproject.toml").read_text(encoding="utf-8")
    for v in ("HTTP_PROXY", "HTTPS_PROXY", "http_proxy", "https_proxy", "ALL_PROXY", "all_proxy"):
        monkeypatch.delenv(v, raising=False)
    monkeypatch.setattr(server, "GATED", True)                    # as on a phone: still needs no token, nothing secret
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{httpd.server_address[1]}/vendor/mediapipe/"
    try:
        r = urllib.request.urlopen(urllib.request.Request(base + "vision_wasm_internal.wasm?v=1", headers={"Accept-Encoding": "gzip"}))
        body = r.read()
        assert r.headers["Content-Type"] == "application/wasm" and r.headers["Content-Encoding"] == "gzip" and gzip.decompress(body)[:4] == b"\0asm"
        r = urllib.request.urlopen(base + "vision_bundle.mjs")                      # a client that cannot unpack: unpacked here
        assert r.headers["Content-Type"].startswith("text/javascript") and r.headers.get("Content-Encoding") is None and b"HandLandmarker" in r.read()
        for bad in ("LICENSE", "README.md", "nothing.js", "../../server.py", "%2e%2e/%2e%2e/server.py", "..%2f..%2fserver.py"):
            with pytest.raises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(base + bad)
            assert e.value.code in (403, 404)
    finally:
        httpd.shutdown()
