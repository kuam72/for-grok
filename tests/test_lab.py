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
    assert o["labs"] >= 55 and o["draws"] > 30000 and len(set(o["ids"])) == o["labs"]
    assert not o["noTasks"] and o["tasks"] >= 150 and o["scenes"] >= 250
    names = {r[1] for r in laws.LAWS}
    assert set(o["laws"]) <= names, set(o["laws"]) - names
    # besides the normal state, an experiment must be able to show what goes wrong
    flat = [k for k, v in o["levels"].items() if len(v) < 2]
    assert flat in ([], ["gravity"]), flat          # the gravity sandbox reports crashes and escapes as they happen
    assert sum("bad" in v for v in o["levels"].values()) >= 30
    # every field of the reference has at least one experiment, plus the open sandboxes
    assert set(o["fields"]) >= {f for f in {r[0] for r in laws.LAWS} if f != "常用常数"} | {"自由创造"}


@needs_node
def test_every_task_can_be_done():
    o = run("tasks")
    assert not o["unsolved"], o["unsolved"]
    assert o["tasks"] >= 150 and sum(o["how"].values()) == o["tasks"]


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
