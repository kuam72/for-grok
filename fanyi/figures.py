"""A drawing for every exercise: where it starts, halfway, and where it ends.

The figures are drawn by this module from joint angles, so they need no picture files and no network, and the
halfway position is worked out from the other two. A side view shows most exercises; movements that happen
sideways (a lateral raise, a jumping jack) get a front view. The muscles that do the work are coloured.
Angles are measured from "straight down", turning toward the way the figure faces: 0 hangs down, 90 points
forward, 180 points up, -90 points back. The trunk's angle is its lean from upright: 0 upright, 90 lying
forward, -90 lying on the back with the head behind.
"""

from __future__ import annotations

import math

TORSO, UPPER, FORE, THIGH, SHIN, NECK, HEAD, FOOT = 30, 16, 15, 24, 24, 8, 6, 7
FW, H, GROUND = 124, 140, 122          # the width of one position, the height of the picture, where the floor is


def _d(angle: float, length: float) -> tuple[float, float]:
    r = math.radians(angle)
    return length * math.sin(r), length * math.cos(r)


def side(t=0, arm=(0, 0), leg=(0, 0), arm2=None, leg2=None, **flags) -> dict:
    """A figure seen from the side, hip at the origin."""
    def add(p, v):
        return p[0] + v[0], p[1] + v[1]

    hip = (0.0, 0.0)
    sh = add(hip, _d(180 - t, TORSO))
    head = add(sh, _d(180 - t, NECK + HEAD))

    def limb(root, a, b, la, lb, foot=False):
        mid = add(root, _d(a, la))
        end = add(mid, _d(b, lb))
        pts = [root, mid, end]
        if foot:                                        # kneeling: the foot lies back along the floor
            kneel = -110 <= b <= -70 and abs(a - b) > 30
            flat = abs(b) <= 45                         # under a shin that is more or less upright the foot lies flat
            pts.append(add(end, _d(b - 8 if kneel else 90 if flat else b + 90, FOOT)))
        return pts

    out = {"view": "side", "hip": hip, "sh": sh, "head": head, "arm": limb(sh, arm[0], arm[1], UPPER, FORE),
           "leg": limb(hip, leg[0], leg[1], THIGH, SHIN, True), "flags": flags,
           "src": {"t": t, "arm": arm, "leg": leg, "arm2": arm2, "leg2": leg2}}
    if arm2:
        out["arm2"] = limb(sh, arm2[0], arm2[1], UPPER, FORE)
    if leg2:
        out["leg2"] = limb(hip, leg2[0], leg2[1], THIGH, SHIN, True)
    return out


def front(arms=(8, 8), legs=(4, 4), torso=TORSO, **flags) -> dict:
    """A figure seen from the front: both sides do the same thing. arms and legs are (upper, lower) angles outward."""
    pts = {"view": "front", "flags": flags, "head": (0.0, -torso - NECK - HEAD), "spine": [(0.0, -float(torso)), (0.0, 0.0)], "limbs": [],
           "src": {"arms": arms, "legs": legs, "torso": torso}}
    for s in (-1, 1):
        sh = (s * 9.0, -float(torso))
        e = (sh[0] + s * _d(arms[0], UPPER)[0], sh[1] + _d(arms[0], UPPER)[1])
        hnd = (e[0] + s * _d(arms[1], FORE)[0], e[1] + _d(arms[1], FORE)[1])
        hip = (s * 5.0, 0.0)
        k = (hip[0] + s * _d(legs[0], THIGH)[0], hip[1] + _d(legs[0], THIGH)[1])
        a = (k[0] + s * _d(legs[1], SHIN)[0], k[1] + _d(legs[1], SHIN)[1])
        pts["limbs"].append({"arm": [sh, e, hnd], "leg": [hip, k, a, (a[0] + s * 5, a[1] + 0.5)]})
    pts["sh"] = (-9.0, -float(torso))
    pts["hip"] = (0.0, 0.0)
    return pts


def reach(dx: float, dy: float, la: float, lb: float, bend: int = 1) -> tuple[float, float]:
    """The two angles of a limb whose end is dx forward and dy below its root. bend 1: the joint in the middle
    points forward (a knee); -1: backward (an elbow)."""
    d = min(max(math.hypot(dx, dy), abs(la - lb) + 0.01), la + lb - 0.01)
    to = math.atan2(dx, dy)
    a = to + bend * math.acos((la * la + d * d - lb * lb) / (2 * la * d))
    mx, my = la * math.sin(a), la * math.cos(a)
    ex, ey = d * math.sin(to), d * math.cos(to)
    return math.degrees(a), math.degrees(math.atan2(ex - mx, ey - my))


def _turn(a: float, b: float, f: float) -> float:
    """From angle a toward angle b the short way round."""
    return a + (((b - a + 180) % 360) - 180) * f


def between(a: dict, b: dict, f: float = 0.5) -> dict:
    """The position part of the way from one position to another: every joint has turned that part of its way."""
    if a["view"] != b["view"]:
        return a
    x, y, fa, fb = a["src"], b["src"], a["flags"], b["flags"]
    flags = {**fa, **fb}
    for k in ("bend", "air"):
        if k in flags:
            flags[k] = float(fa.get(k, 0)) + (float(fb.get(k, 0)) - float(fa.get(k, 0))) * f

    def pair(p, q):
        return (_turn(p[0], q[0], f), _turn(p[1], q[1], f))

    if a["view"] == "front":
        return front(pair(x["arms"], y["arms"]), pair(x["legs"], y["legs"]), x["torso"] + (y["torso"] - x["torso"]) * f, **flags)
    more = {}
    for k, base in (("arm2", "arm"), ("leg2", "leg")):          # a limb that only one position shows starts where its partner is
        if x[k] or y[k]:
            more[k] = pair(x[k] or x[base], y[k] or y[base])
    return side(_turn(x["t"], y["t"], f), pair(x["arm"], y["arm"]), pair(x["leg"], y["leg"]), **more, **flags)


# --------------------------------------------------------------------------------------------- room and placing
def _marks(fig: dict, sc: float = 1.0) -> list:
    """Every joint with half the width of what is drawn round it."""
    if fig["view"] == "front":
        m = [(fig["head"], (HEAD + 0.8) * sc), (fig["spine"][0], 4.4 * sc)]
        for s in fig["limbs"]:
            a, g = s["arm"], s["leg"]
            m += [(a[0], 4.4 * sc), (a[1], 3.0 * sc), (a[2], 4.4 * sc), (g[0], 5.6 * sc), (g[1], 4.1 * sc), (g[2], 3.1 * sc), (g[3], 2.5 * sc)]
        return m
    m = [(fig["hip"], 6.3 * sc), (fig["sh"], 6.6 * sc), (fig["head"], (HEAD + 0.8) * sc)]
    for k in ("arm", "arm2"):
        if k in fig:
            m += [(fig[k][1], 3.0 * sc), (fig[k][2], 4.4 * sc)]
    for k in ("leg", "leg2"):
        if k in fig:
            m += [(fig[k][1], 4.1 * sc), (fig[k][2], 3.1 * sc), (fig[k][3], 2.5 * sc)]
    for x, y, r in fig["flags"].get("pad", ()):         # room for equipment beside the figure, measured from the hip
        m.append(((fig["hip"][0] + x * sc, fig["hip"][1] + y * sc), r * sc))
    return m


def _box(fig: dict, sc: float = 1.0) -> tuple[float, float, float, float]:
    m = _marks(fig, sc)
    return min(p[0] - r for p, r in m), max(p[0] + r for p, r in m), min(p[1] - r for p, r in m), max(p[1] + r for p, r in m)


def _hand(fig: dict) -> tuple[float, float]:
    return fig["limbs"][1]["arm"][2] if fig["view"] == "front" else fig["arm"][2]


def _lift(fig: dict) -> float:
    return 6 * float(fig["flags"].get("air", 0))


def _scale(fig: dict) -> float:
    """How much smaller a figure has to be drawn to fit its part of the picture (1: as it is)."""
    x1, x2, top, low = _box(fig)
    hang = fig["flags"].get("hang")
    sit = fig["flags"].get("sit")
    if hang:                                           # held by the hands at a fixed height
        hy = _hand(fig)[1]
        room = [(GROUND - 2 - hang) / max(low - hy, 1), (hang - 4) / max(hy - top, 1)]
    elif sit:                                          # the hips held at a fixed height by a saddle or a seat
        room = [(GROUND - 5) / max(sit - top, 1)]
    else:
        room = [(GROUND - 5 - _lift(fig)) / max(low - top, 1)]
    return min(1.0, (FW - 12) / max(x2 - x1, 1), *room)


def _place(fig: dict, cx: float, sc: float = 1.0) -> dict:
    """Move a figure so that it stands on the floor (or hangs from its hands) in the middle of its part of the picture."""
    x1, x2, top, low = _box(fig)
    hang = fig["flags"].get("hang")
    sit = fig["flags"].get("sit")
    dy = hang - _hand(fig)[1] * sc if hang else GROUND - sit * sc if sit else GROUND - low * sc - _lift(fig)
    dx = cx - (x1 + x2) / 2 * sc

    def mv(p):
        return (p[0] * sc + dx, p[1] * sc + dy)

    out = {"view": fig["view"], "flags": fig["flags"], "scale": sc}
    for k, v in fig.items():
        if k in ("view", "flags", "src"):
            continue
        if k == "limbs":
            out[k] = [{a: [mv(p) for p in b] for a, b in s.items()} for s in v]
        elif isinstance(v, list):
            out[k] = [mv(p) for p in v]
        else:
            out[k] = mv(v)
    return out


# ------------------------------------------------------------------------------------------------------ drawing
def _f(v: float) -> str:
    return f"{round(v, 1):g}"


def _pt(p) -> str:
    return f"{_f(p[0])},{_f(p[1])}"


def _unit(p, q) -> tuple[float, float]:
    n = math.hypot(q[0] - p[0], q[1] - p[1]) or 1e-6
    return (q[0] - p[0]) / n, (q[1] - p[1]) / n


def _along(p, q, f: float):
    return p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f


def _cap(p, q, r1: float, r2: float) -> str:
    """A part of a limb: a rounded shape from p to q, r1 thick at p and r2 at q."""
    ux, uy = _unit(p, q)
    nx, ny = -uy, ux
    a, b = (p[0] + nx * r1, p[1] + ny * r1), (q[0] + nx * r2, q[1] + ny * r2)
    c, d = (q[0] - nx * r2, q[1] - ny * r2), (p[0] - nx * r1, p[1] - ny * r1)
    return f"M{_pt(a)}L{_pt(b)}A{_f(r2)} {_f(r2)} 0 0 0 {_pt(c)}L{_pt(d)}A{_f(r1)} {_f(r1)} 0 0 0 {_pt(a)}Z"


def _dot(c, r: float) -> str:
    left, right = (c[0] - r, c[1]), (c[0] + r, c[1])
    return f"M{_pt(left)}A{_f(r)} {_f(r)} 0 1 0 {_pt(right)}A{_f(r)} {_f(r)} 0 1 0 {_pt(left)}Z"


def _half(c, r: float, d, back: float = 0.0) -> str:
    """The part of a disc on the side d points to; `back` moves the cut that far past the middle."""
    w = math.sqrt(max(r * r - back * back, 0.01))
    m = (c[0] - d[0] * back, c[1] - d[1] * back)
    p1, p2 = (m[0] - d[1] * w, m[1] + d[0] * w), (m[0] + d[1] * w, m[1] - d[0] * w)
    return f"M{_pt(p1)}A{_f(r)} {_f(r)} 0 {1 if back > 0 else 0} 0 {_pt(p2)}Z"


def _group(shapes: list) -> str:
    """Shapes that make one piece of the body: one outline round all of them, then each in its colour."""
    out = [f'<path class="o" d="{"".join(d for d, _ in shapes)}"/>']
    run, cls = "", None
    for d, c in [*shapes, ("", None)]:
        if c != cls and run:
            out.append(f'<path class="{cls}" d="{run}"/>')
            run = ""
        run, cls = run + d, c
    return "".join(out)


def _oval(c, rx: float, ry: float, deg: float, cls: str) -> str:
    return (f'<ellipse class="{cls}" cx="{_f(c[0])}" cy="{_f(c[1])}" rx="{_f(rx)}" ry="{_f(ry)}"'
            f' transform="rotate({_f(deg)} {_f(c[0])} {_f(c[1])})"/>')


def _arm(pts, want: set, sc: float, far: bool = False) -> str:
    s, e, h = pts[:3]
    body, hot = ("f", "mf") if far else ("s", "m")
    ux, uy = _unit(e, h)
    hand = (h[0] + ux * 1.8 * sc, h[1] + uy * 1.8 * sc)
    shapes = [(_cap(s, e, 3.5 * sc, 3.0 * sc), hot if want & {"arm", "upperarm"} else body),
              (_cap(e, h, 2.9 * sc, 2.3 * sc), hot if "arm" in want else body), (_dot(hand, 2.7 * sc), body)]
    if "shoulder" in want:
        shapes.append((_cap(s, _along(s, e, 0.5), 4.3 * sc, 3.6 * sc), hot))
    return _group(shapes)


def _leg(pts, want: set, sc: float, far: bool = False) -> str:
    hp, k, a, toe = pts
    body, hot = ("f", "mf") if far else ("s", "m")
    ux, uy = _unit(a, toe)
    heel = (a[0] - ux * 1.6 * sc, a[1] - uy * 1.6 * sc)
    return _group([(_cap(hp, k, 5.3 * sc, 4.1 * sc), hot if want & {"legs", "thigh"} else body),
                   (_cap(k, a, 3.9 * sc, 2.7 * sc), hot if want & {"legs", "calf"} else body),
                   (_cap(heel, toe, 2.9 * sc, 2.3 * sc), "k"), (_cap(hp, _along(hp, k, 0.44), 5.6 * sc, 5.0 * sc), "cf" if far else "c")])


def _side_body(f: dict, want: set) -> str:
    sc, hip, sh, head = f["scale"], f["hip"], f["sh"], f["head"]
    u = _unit(hip, sh)                                  # up along the trunk
    fw = (-u[1], u[0])                                  # the way the chest faces
    deg = math.degrees(math.atan2(u[1], u[0]))

    def at(base, up, fwd):
        return base[0] + (u[0] * up + fw[0] * fwd) * sc, base[1] + (u[1] * up + fw[1] * fwd) * sc

    out = []
    if "arm2" in f:
        out.append(_arm(f["arm2"], want, sc, True))
    if "leg2" in f:
        out.append(_leg(f["leg2"], want, sc, True))
    out.append(_leg(f["leg"], want, sc))
    bend = f["flags"].get("bend")
    if bend:                                            # a rounded (+) or hollowed (-) back: the trunk in two parts
        mid = at(_along(hip, sh, 0.5), 0, -bend * 1.2)
        trunk = [(_cap(hip, mid, 6.0 * sc, 6.4 * sc), "s"), (_cap(mid, sh, 6.4 * sc, 6.6 * sc), "s")]
    else:
        trunk = [(_cap(hip, sh, 6.0 * sc, 6.6 * sc), "s")]
    out.append(_group([*trunk, (_cap(sh, head, 2.7 * sc, 2.7 * sc), "s"), (_cap(hip, at(hip, 3.5, 0), 6.3 * sc, 6.2 * sc), "c")]))
    if "chest" in want:
        out.append(_oval(at(sh, -8, 3.0), 7.4 * sc, 3.3 * sc, deg, "m"))
    if "back" in want:
        out.append(_oval(at(sh, -10, -3.1), 9.4 * sc, 3.1 * sc, deg, "m"))
    if "abs" in want:
        out.append(_oval(at(hip, 11.5, 3.0), 7.2 * sc, 3.0 * sc, deg, "m"))
    if "glute" in want:
        out.append(f'<path class="m" d="{_dot(at(hip, -0.6, -1.8), 4.9 * sc)}"/>')
    hair = _unit((0, 0), (u[0] * 0.55 - fw[0] * 0.85, u[1] * 0.55 - fw[1] * 0.85))
    out.append(_group([(_dot(head, HEAD * sc), "s"), (_dot(at(head, -0.4, HEAD + 0.1), 1.1 * sc), "s"), (_half(head, HEAD * sc, hair), "k")]))
    eye = at(head, 0.9, 3.0)
    out.append(f'<circle class="k" cx="{_f(eye[0])}" cy="{_f(eye[1])}" r="{_f(0.85 * sc)}"/>')
    out.append(_arm(f["arm"], want, sc))
    return "".join(out)


def _front_body(f: dict, want: set) -> str:
    sc, head, top = f["scale"], f["head"], f["spine"][0]
    left, right = f["limbs"]
    sl, sr, hl, hr = left["arm"][0], right["arm"][0], left["leg"][0], right["leg"][0]
    out = [_leg(s["leg"], want, sc) for s in f["limbs"]]
    my = (sl[1] + hl[1]) / 2
    trunk = (f"M{_pt(sl)}L{_pt((hl[0] - 1.6 * sc, my))}L{_pt((hl[0] - 3 * sc, hl[1]))}L{_pt((hr[0] + 3 * sc, hr[1]))}"
             f"L{_pt((hr[0] + 1.6 * sc, my))}L{_pt(sr)}Z")
    out.append(_group([(trunk, "s"), (_cap(sr, sl, 4.2 * sc, 4.2 * sc), "s"), (_cap(top, head, 2.7 * sc, 2.7 * sc), "s"),
                       (_cap(hr, hl, 5.7 * sc, 5.7 * sc), "c")]))
    if "chest" in want:
        out += [_oval((top[0] + s * 4.5 * sc, top[1] + 6.2 * sc), 4.1 * sc, 3.2 * sc, 0, "m") for s in (-1, 1)]
    if "back" in want:
        out.append(f'<path class="m" d="{_cap(sr, sl, 3.6 * sc, 3.6 * sc)}"/>')
    if "abs" in want:
        out.append(_oval((top[0], (top[1] + hl[1]) / 2 + 3 * sc), 3.9 * sc, 7.5 * sc, 0, "m"))
    if "glute" in want:                                 # from the front: the outside of the hips
        out += [f'<path class="m" d="{_dot((p[0] + s * 2.2 * sc, p[1] - 0.5 * sc), 4.3 * sc)}"/>' for s, p in ((-1, hl), (1, hr))]
    w = math.sqrt(HEAD * HEAD - 4) * sc
    cut = head[1] - 2 * sc
    out.append(_group([(_dot(head, HEAD * sc), "s"), (f"M{_pt((head[0] + w, cut))}A{_f(HEAD * sc)} {_f(HEAD * sc)} 0 0 0 {_pt((head[0] - w, cut))}Z", "k")]))
    out += [f'<circle class="k" cx="{_f(head[0] + s * 2.2 * sc)}" cy="{_f(head[1] + 0.9 * sc)}" r="{_f(0.8 * sc)}"/>' for s in (-1, 1)]
    out += [_arm(s["arm"], want, sc) for s in f["limbs"]]
    return "".join(out)


BEHIND = {"box_hand", "box_foot", "box_foot2", "box_hip", "box_sh", "seat", "bench", "wall", "post_hand", "plate_foot", "bar",
          "bike", "elliptical", "rower", "crank"}       # what stands still: in a moving drawing it is drawn once


def _props(f: dict, props: list, behind: bool) -> str:
    """The equipment of one position: what stands behind the figure, or what it holds."""
    sc, out = f["scale"], []
    if f["view"] == "front":
        hands = [s["arm"] for s in f["limbs"]]
        foot, hip, sh = f["limbs"][1]["leg"][2], f["hip"], f["limbs"][1]["arm"][0]
    else:
        hands = [f["arm"]] + ([f["arm2"]] if "arm2" in f else [])
        foot, hip, sh = f["leg"][2], f["hip"], f["sh"]
    grips = []
    for a in hands:                                     # where a hand closes round something
        ux, uy = _unit(a[1], a[2])
        grips.append((a[2][0] + ux * 1.8 * sc, a[2][1] + uy * 1.8 * sc))
    hand = grips[-1] if f["view"] == "front" else grips[0]
    feet = [f[k][2] for k in ("leg", "leg2") if k in f] if f["view"] == "side" else [s["leg"][2] for s in f["limbs"]]
    floor = GROUND - 1.5

    def line(a, b, cls="p2"):
        return f'<line class="{cls}" x1="{_f(a[0])}" y1="{_f(a[1])}" x2="{_f(b[0])}" y2="{_f(b[1])}"/>'

    def ring(c, r):
        return f'<circle class="p2" cx="{_f(c[0])}" cy="{_f(c[1])}" r="{_f(r)}"/><circle class="pl" cx="{_f(c[0])}" cy="{_f(c[1])}" r="{_f(max(r * 0.2, 1.2))}"/>'

    def pedals():
        return "".join(line((x - 3.5 * sc, y + 3.6 * sc), (x + 6.5 * sc, y + 3.6 * sc), "w2") for x, y in feet)

    def box(x, top, w=24):
        top = min(top, GROUND - 5)
        x0 = _f(x - w / 2)
        return (f'<rect class="p" x="{x0}" y="{_f(top)}" width="{w}" height="{_f(GROUND - top)}" rx="2"/>'
                f'<rect class="pd" x="{x0}" y="{_f(top)}" width="{w}" height="3.2" rx="1.6"/>')

    def plate(c, r):
        return (f'<circle class="pl" cx="{_f(c[0])}" cy="{_f(c[1])}" r="{_f(r)}"/><circle class="pl2" cx="{_f(c[0])}" cy="{_f(c[1])}" r="{_f(r * 0.56)}"/>'
                f'<circle class="pl" cx="{_f(c[0])}" cy="{_f(c[1])}" r="1.3"/>')

    for prop in props:
        name, *arg = prop if isinstance(prop, tuple) else (prop,)
        if (name in BEHIND) != behind:
            continue
        if name == "box_hand":
            out.append(box(hand[0], hand[1] + 2.9 * sc))
        elif name == "box_foot":
            out.append(box(foot[0] + 3, foot[1] + 3.3 * sc, 20))
        elif name == "box_foot2" and "leg2" in f:        # a bench of one height under the back foot
            out.append(box(f["leg2"][2][0] - 2, GROUND - 22 * sc, 22))
        elif name == "box_hip":
            out.append(box(hip[0], hip[1] + 6.4 * sc, 22))
        elif name == "box_sh":
            out.append(box(sh[0], sh[1] + 6.8 * sc, 22))
        elif name == "seat":                            # a chair that stays where it is while the person gets up
            out.append(box(foot[0] - THIGH * sc, GROUND - (SHIN + 3.1 - 6.4) * sc, 22))
        elif name == "bench":                           # under the trunk and the head
            xs = [hip[0], sh[0], f["head"][0]]
            x1, x2 = min(xs) - 7, max(xs) + 7
            top = max(hip[1] + 6.3 * sc, sh[1] + 6.7 * sc)
            out.append(f'<line class="p2" x1="{_f(x1 + 7)}" y1="{_f(top + 2)}" x2="{_f(x1 + 7)}" y2="{GROUND}"/>'
                       f'<line class="p2" x1="{_f(x2 - 7)}" y1="{_f(top + 2)}" x2="{_f(x2 - 7)}" y2="{GROUND}"/>'
                       f'<rect class="pd" x="{_f(x1)}" y="{_f(top)}" width="{_f(x2 - x1)}" height="4.4" rx="2.2"/>')
        elif name == "wall":
            x = _f(min(hip[0] - 6.3 * sc, sh[0] - 6.6 * sc) - 1.6)
            out.append(f'<line class="p2" x1="{x}" y1="12" x2="{x}" y2="{GROUND}"/>')
        elif name == "post_hand":                       # a wall the hand rests on, or a door frame the forearm rests on
            x = _f(hands[0][2][0] if arg else hand[0] + 2.7 * sc + 1.6)
            out.append(f'<line class="p2" x1="{x}" y1="12" x2="{x}" y2="{GROUND}"/>')
        elif name == "plate_foot":
            x = _f(foot[0] + 4.6 * sc)
            out.append(f'<line class="p2" x1="{x}" y1="{_f(foot[1] - 15)}" x2="{x}" y2="{_f(foot[1] + 9)}"/>')
        elif name == "bar":                             # a fixed bar in the hand
            out.append(f'<line class="p2" x1="{_f(hand[0] - 18)}" y1="{_f(hand[1])}" x2="{_f(hand[0] + 18)}" y2="{_f(hand[1])}"/>')
        elif name == "db":                              # dumbbells
            for hx, hy in grips:
                out.append(f'<line class="w2" x1="{_f(hx - 5)}" y1="{_f(hy)}" x2="{_f(hx + 5)}" y2="{_f(hy)}"/>'
                           + "".join(f'<rect class="pl" x="{_f(hx + s)}" y="{_f(hy - 4.2)}" width="3.2" height="8.4" rx="1.2"/>' for s in (-7.4, 4.2)))
        elif name == "bb":                              # a barbell seen end-on
            out.append(plate(hand, 6.2))
        elif name == "w_hip":                           # a weight resting on the front of the hips
            u = _unit(hip, sh)
            out.append(plate((hip[0] - u[1] * 10.6 * sc, hip[1] + u[0] * 10.6 * sc), 4.8))
        elif name == "band":                            # an elastic band or cable from the hand to a fixed point
            fix = f.get("fix", f)
            sh0 = fix["limbs"][1]["arm"][0] if fix["view"] == "front" else fix["sh"]
            ex, ey = sh0[0] + arg[0][0], sh0[1] + arg[0][1]
            if ey < 6:                                  # shortened along its own line
                ex, ey = hand[0] + (ex - hand[0]) * (hand[1] - 6) / max(hand[1] - ey, 1), 6
            out.append(f'<line class="e" x1="{_f(hand[0])}" y1="{_f(hand[1])}" x2="{_f(ex)}" y2="{_f(ey)}"/>')
        elif name == "band_foot":
            out.append(f'<line class="e" x1="{_f(hand[0])}" y1="{_f(hand[1])}" x2="{_f(foot[0])}" y2="{_f(foot[1])}"/>')
        elif name == "band_legs" and f["view"] == "front":
            k1, k2 = f["limbs"][0]["leg"][1], f["limbs"][1]["leg"][1]
            out.append(f'<line class="e" x1="{_f(k1[0] - 4)}" y1="{_f(k1[1])}" x2="{_f(k2[0] + 4)}" y2="{_f(k2[1])}"/>')
        elif name == "rope":
            out.append(f'<path class="e" d="M{_pt(hand)}Q{_pt((hand[0] + 5, GROUND + 5))} {_pt((hand[0] - 15, GROUND - 1))}"/>')
        elif name == "bike":                            # a stationary bike: saddle, crank, flywheel, handlebar
            crank, wheel = (hip[0] + 11 * sc, hip[1] + 34 * sc), (hip[0] + 34 * sc, GROUND - 10.5 * sc)
            out += [line((hip[0] - 8 * sc, floor), (wheel[0] + 9 * sc, floor)), line((hip[0], hip[1] + 7.4 * sc), crank), line(crank, wheel),
                    line(crank, (hip[0] - 4 * sc, floor)), line(wheel, hand), ring(wheel, 10 * sc), ring(crank, 3 * sc),
                    line((hip[0] - 7 * sc, hip[1] + 7.4 * sc), (hip[0] + 6 * sc, hip[1] + 7.4 * sc), "w2")]
        elif name == "pedals":
            out.append(pedals())
        elif name == "elliptical":                      # pedals that glide, a flywheel behind, handles that swing
            wheel, base = (hip[0] - 24 * sc, GROUND - 9.5 * sc), (hip[0] + 18 * sc, floor)
            out += [line((hip[0] - 32 * sc, floor), (hip[0] + 24 * sc, floor)), ring(wheel, 8.5 * sc)]
        elif name == "elliptical_arms":                 # what moves on it: the pedals, their link to the wheel, the handles
            wheel, base = (hip[0] - 24 * sc, GROUND - 9.5 * sc), (hip[0] + 18 * sc, floor)
            out += [pedals(), line(wheel, (feet[-1][0] - 3 * sc, feet[-1][1] + 3.6 * sc))] + [line(g, base) for g in grips]
        elif name == "rower":                           # a seat on a rail, the feet on a plate, the flywheel in front
            wheel = (foot[0] + 18 * sc, foot[1] - 7 * sc)
            out += [line((foot[0] - 57 * sc, GROUND - 3), (foot[0] + 12 * sc, GROUND - 3)),
                    line((foot[0] + 4.5 * sc, foot[1] - 9 * sc), (foot[0] + 7.5 * sc, foot[1] + 5 * sc)), line(wheel, (wheel[0], GROUND - 3)), ring(wheel, 9 * sc)]
        elif name == "rower_seat":                      # the seat slides along the rail under the hips
            out += [line((hip[0], hip[1] + 8 * sc), (hip[0], GROUND - 3)), line((hip[0] - 7 * sc, hip[1] + 7.6 * sc), (hip[0] + 7 * sc, hip[1] + 7.6 * sc), "w2")]
        elif name == "rower_chain":
            out.append(line(hand, (foot[0] + 18 * sc, foot[1] - 7 * sc), "e"))
        elif name == "crank" and len(grips) > 1:        # an arm crank at chest height
            c = ((grips[0][0] + grips[1][0]) / 2, (grips[0][1] + grips[1][1]) / 2)
            out += [line(c, (c[0] + 5 * sc, GROUND)), line((c[0] - 4 * sc, floor), (c[0] + 14 * sc, floor)), ring(c, 6.5 * sc)]
        elif name == "crank_bar" and len(grips) > 1:
            out.append(line(grips[0], grips[1], "w2"))
        elif name == "water":                           # a pool: up to the chest of someone standing, or the surface a swimmer lies in
            fw = f.get("fw", FW)
            x1, x2 = f.get("cx", fw / 2) - fw / 2 + 4, f.get("cx", fw / 2) + fw / 2 - 4
            y = sh[1] + 7 * sc if arg and arg[0] == "chest" else min(hip[1], sh[1]) - 2 * sc
            wave, x, up = f"M{_pt((x1, y))}", x1, True
            while x < x2 - 0.5:
                nx = min(x + 9, x2)
                wave += f"Q{_pt(((x + nx) / 2, y + (-2.2 if up else 2.2)))} {_pt((nx, y))}"
                x, up = nx, not up
            out.append(f'<rect class="wt" x="{_f(x1)}" y="{_f(y)}" width="{_f(x2 - x1)}" height="{_f(GROUND - y)}"/><path class="wl" d="{wave}"/>')
        elif name == "ring_hip":                        # the hips draw a circle
            out.append(f'<ellipse class="e" cx="{_f(hip[0])}" cy="{_f(hip[1] + 1)}" rx="{_f(17 * sc)}" ry="{_f(5.5 * sc)}"/>')
    return "".join(out)


def _floor(f: dict, cx: float, props: list, fw: float) -> str:
    """The floor under one position, a soft shadow, and a mat under someone who lies or kneels on it."""
    x1, x2, top, low = _box(f, f["scale"])
    out = [f'<line class="g" x1="{_f(cx - fw / 2 + 4)}" y1="{GROUND}" x2="{_f(cx + fw / 2 - 4)}" y2="{GROUND}"/>']
    names = {p[0] if isinstance(p, tuple) else p for p in props}
    if names & {"water", "bike", "elliptical", "rower"}:      # the floor of a pool, or a machine that stands on it
        return out[0]
    if x2 - x1 > 1.25 * (low - top) and low > GROUND - 3 and not names & {"bench", "box_sh"}:
        out.append(f'<rect class="mt" x="{_f(max(x1 - 3, cx - fw / 2 + 3))}" y="{GROUND - 1.6}" width="{_f(min(x2 - x1 + 6, fw - 6))}" height="3.2" rx="1.6"/>')
    else:
        out.append(f'<ellipse class="sd" cx="{_f((x1 + x2) / 2)}" cy="{GROUND + 0.4}" rx="{_f(min((x2 - x1) / 2, 30))}" ry="2"/>')
    return "".join(out)


STYLE = ("<style>.o{fill:none;stroke:#26332e;stroke-width:2.2;stroke-linejoin:round}.s{fill:#e9eeeb}.f{fill:#bfc9c4}.c{fill:#6c7c75}.cf{fill:#8f9c96}"
         ".k{fill:#26332e}.m{fill:#19a37f}.mf{fill:#86cfbb}.p{fill:#e6eae7;stroke:#b5beb9;stroke-width:1}.pd{fill:#9aa7a0}"
         ".p2,.w2,.e,.g,.ar{fill:none;stroke-linecap:round;stroke-linejoin:round}.p2{stroke:#9aa7a0;stroke-width:3}.w2{stroke:#4a5953;stroke-width:2.2}"
         ".pl{fill:#4a5953}.pl2{fill:#93a09a}.e{stroke:#c8973a;stroke-width:2;stroke-dasharray:4 3}.g{stroke:#c3cbc6;stroke-width:1.5}"
         ".ar{stroke:#8a968f;stroke-width:2.5}.sd{fill:#000;opacity:.07}.mt{fill:#b5d8cd}.wt{fill:#58a8d8;opacity:.3}.wl{fill:none;stroke:#3a8cc0;stroke-width:1.6;stroke-linecap:round}.t{font:11px system-ui,sans-serif;fill:#5f6b65}.n{font:600 11px system-ui,sans-serif;fill:#19a37f}"
         "@media (prefers-color-scheme:dark){.o{stroke:#0e1412}.s{fill:#d5ddd9}.f{fill:#93a09a}.c{fill:#5b6b65}.cf{fill:#48564f}.k{fill:#3f4c46}.m{fill:#35c39d}.mf{fill:#2a8b73}"
         ".p{fill:#2a332f;stroke:#3a4640}.pd{fill:#5d6b65}.p2{stroke:#6f7d76}.w2{stroke:#aab7b1}.pl{fill:#aab7b1}.pl2{fill:#6f7d76}.g{stroke:#3a4640}.ar{stroke:#93a09a}"
         ".sd{opacity:.3}.mt{fill:#2f5449}.wt{fill:#3f86b3;opacity:.36}.wl{stroke:#6bb4e0}.t{fill:#a3afa9}.n{fill:#62d8b6}}</style>")

# ---------------------------------------------------------------------------------------------------------- poses
S, F = side, front
STAND = S()
PUSH_TOP, PUSH_BOT = S(66.6, (0, 0), (-66.6, -66.6)), S(78.5, (-60, 60), (-78.5, -78.5))
PLANK = S(81, (0, 90), (-75, -75))
SUPINE = S(-90, (90, 90), (135, 30))
HINGE = S(70, (0, 0), (10, -6))
SQUAT = S(35, (80, 80), (80, -22))
QUAD = S(77, (0, 0), (0, -90))
HANG = S(0, (180, 180), (0, 4), hang=9)
SEAT = dict(leg=(90, 0))

# exercise: (start, end, what moves, equipment drawn in both, [equipment only at the start, only at the end])
FIGURES = {
    # 胸
    "上斜俯卧撑": (S(40, (50, 50), (-40, -40)), S(50, (-40, 95), (-50, -50)), "arm", ["box_hand"]),
    "跪姿俯卧撑": (S(55, (0, 0), (-55, -100)), S(73, (-60, 60), (-73, -100)), "arm", []),
    "俯卧撑": (PUSH_TOP, PUSH_BOT, "arm", []),
    "下斜俯卧撑": (S(90, (0, 0), (-90, -90)), S(100.7, (-60, 60), (-100.7, -100.7)), "arm", ["box_foot"]),
    "哑铃卧推": (S(-90, (65, 180), (100, 10)), S(-90, (180, 180), (100, 10)), "arm", ["bench", "db"]),
    "哑铃飞鸟": (F((88, 88)), F((25, 160)), "arm", ["db"]),
    "器械推胸": (S(0, (-20, 95), **SEAT), S(0, (85, 90), **SEAT), "arm", ["box_hip"]),
    "杠铃卧推": (S(-90, (65, 180), (100, 10)), S(-90, (180, 180), (100, 10)), "arm", ["bench", "bb"]),
    "上斜哑铃卧推": (S(-55, (40, 200), (110, 10)), S(-55, (200, 200), (110, 10)), "arm", ["box_hip", "db"]),
    "蝴蝶机夹胸": (F((88, 178)), F((30, 165)), "arm", []),
    "双杠臂屈伸": (S(8, (0, 0), (0, -70), hang=70), S(18, (-65, 5), (0, -70), hang=70), "arm", ["bar"]),
    # 背
    "俯卧 Y-T-W 抬臂": (S(90, (95, 95), (-90, -90)), S(86, (112, 112), (-90, -90)), "arm", []),
    "超人式": (S(90, (92, 92), (-90, -90)), S(82, (106, 106), (-99, -99)), "core", []),
    "弹力带坐姿划船": (S(-4, (80, 86), (90, 90)), S(-6, (-45, 96), (90, 90)), "arm", ["band_foot"]),
    "哑铃单臂划船": (S(72, (0, 0), (8, -4), arm2=(15, 15)), S(72, (-55, 20), (8, -4), arm2=(15, 15)), "arm", ["db"]),
    "弹力带下拉": (S(0, (172, 176), (0, -92)), S(-4, (35, 176), (0, -92)), "arm", [("band", (16, -58))]),
    "高位下拉": (S(0, (172, 176), **SEAT), S(-6, (35, 176), **SEAT), "arm", ["box_hip", "bar"]),
    "坐姿器械划船": (S(6, (84, 88), **SEAT), S(-3, (-42, 96), **SEAT), "arm", ["box_hip", ("band", (46, 12))]),
    "引体向上": (S(0, (180, 180), (0, -75), hang=24), S(0, (28, 178), (0, -75), hang=24), "arm", ["bar"]),
    "俯身杠铃划船": (S(58, (0, 0), (10, -6)), S(58, (-52, 28), (10, -6)), "arm", ["bb"]),
    # 肩
    "靠墙天使": (F((90, 180)), F((158, 176)), "arm", []),
    "派克俯卧撑": (S(128, (28, 28), (-30, -30)), S(146, (95, 0), (-36, -36)), "arm", []),
    "哑铃推举": (S(0, (15, 172)), S(0, (176, 180)), "arm", ["db"]),
    "哑铃侧平举": (F((8, 8)), F((88, 88)), "arm", ["db"]),
    "弹力带面拉": (S(0, (88, 88)), S(0, (100, -125)), "arm", [("band", (58, -2))]),
    "俯身哑铃飞鸟": (F((14, 14), torso=17), F((84, 84), torso=17), "arm", ["db"]),
    "器械推肩": (S(0, (15, 172), **SEAT), S(0, (176, 180), **SEAT), "arm", ["box_hip"]),
    # 手臂
    "哑铃弯举": (STAND, S(0, (0, 160)), "arm", ["db"]),
    "锤式弯举": (STAND, S(0, (0, 158)), "arm", ["db"]),
    "椅子臂屈伸": (S(0, (-12, -12), (80, 12)), S(4, (-72, 0), (104, 28)), "arm", ["box_hand"]),
    "窄距俯卧撑": (PUSH_TOP, S(78.5, (-75, 70), (-78.5, -78.5)), "arm", []),
    "哑铃颈后臂屈伸": (S(0, (172, -18), **SEAT), S(0, (172, 180), **SEAT), "arm", ["box_hip", "db"]),
    "绳索下压": (S(3, (5, 108)), S(3, (5, 5)), "arm", [("band", (12, -62))]),
    # 腹肌
    "死虫式": (S(-90, (180, 180), (178, 85)), S(-90, (180, 180), (178, 85), arm2=(-96, -96), leg2=(98, 98)), "core", []),
    "鸟狗式": (QUAD, S(77, (0, 0), (0, -90), arm2=(98, 98), leg2=(-88, -88)), "core", []),
    "平板支撑": (S(74, (0, 90), (-38, -100)), PLANK, "core", []),
    "卷腹": (SUPINE, S(-66, (82, 82), (135, 30)), "core", []),
    "反向卷腹": (S(-90, (90, 90), (172, 82)), S(-98, (90, 90), (214, 104)), "core", []),
    "空中蹬车": (S(-70, (150, -160), (160, 70), leg2=(104, 104)), S(-70, (150, -160), (104, 104), leg2=(160, 70)), "core", []),
    "侧平板支撑": (S(84, (0, 90), (-78, -78)), S(81, (0, 90), (-75, -75), arm2=(176, 180)), "core", []),
    "仰卧举腿": (S(-90, (90, 90), (102, 102)), S(-90, (90, 90), (178, 178)), "leg", []),
    "俄罗斯转体": (S(-30, (66, 72), (125, 40)), S(-30, (112, 104), (125, 40)), "core", []),
    "登山跑": (PUSH_TOP, S(66.6, (0, 0), (-66.6, -66.6), leg2=(34, -72)), "leg", []),
    "绳索卷腹": (S(12, (150, -160), (0, -92)), S(64, (150, -160), (0, -92)), "core", [("band", (10, -50))]),
    "悬垂举腿": (HANG, S(0, (180, 180), (90, 90), hang=9), "leg", ["bar"]),
    # 臀
    "臀桥": (SUPINE, S(-115, (100, 90), (95, 0)), "core", []),
    "蚌式开合": (S(-90, (90, 60), (112, 36)), S(-90, (90, 60), (112, 36), leg2=(142, 40)), "leg", []),
    "侧卧抬腿": (S(-90, (90, 60), (92, 92)), S(-90, (90, 60), (92, 92), leg2=(128, 128)), "leg", []),
    "驴踢腿": (QUAD, S(77, (0, 0), (0, -90), leg2=(-84, 178)), "leg", []),
    "单腿臀桥": (S(-90, (90, 90), (135, 30), leg2=(112, 112)), S(-115, (100, 90), (95, 0), leg2=(128, 128)), "core", []),
    "弹力带侧向行走": (F((20, 150), (8, 2)), F((20, 150), (26, 6)), "leg", ["band_legs"]),
    "哑铃臀推": (S(-52, (100, 60), (118, 12)), S(-90, (100, 60), (93, 0)), "core", ["box_sh", "w_hip"]),
    "杠铃臀推": (S(-52, (100, 60), (118, 12)), S(-90, (100, 60), (93, 0)), "core", ["box_sh", "w_hip"]),
    # 腿
    "直腿抬高": (S(-90, (90, 90), (135, 30), leg2=(96, 96)), S(-90, (90, 90), (135, 30), leg2=(138, 138)), "leg", []),
    "坐站起立": (S(8, (60, 80), **SEAT), S(0, (20, 30)), "leg", ["seat"]),
    "深蹲": (S(0, (60, 80)), SQUAT, "leg", []),
    "靠墙静蹲": (S(0, (0, 0), (0, 0)), S(0, (30, 60), (90, 0)), "leg", ["wall"]),
    "箭步蹲": (S(0, (0, 0), (25, -10), leg2=(-25, -40)), S(0, (0, 0), (85, 0), leg2=(-5, -92)), "leg", []),
    "徒手早安式": (S(0, (30, -150)), S(68, (30, -150), (10, -6)), "core", []),
    "提踵": (S(0, (60, 60)), S(0, (60, 60), air=1), "leg", []),
    "保加利亚分腿蹲": (S(5, (0, 0), (20, -8), leg2=(-35, -88)), S(15, (0, 0), (85, 0), leg2=(-50, -125)), "leg", ["box_foot2"]),
    "高脚杯深蹲": (S(0, (30, 150)), S(30, (30, 150), (80, -22)), "leg", ["db"]),
    "哑铃罗马尼亚硬拉": (STAND, HINGE, "core", ["db"]),
    "腿举": (S(-45, (30, 30), (165, 78)), S(-45, (30, 30), (122, 122)), "leg", ["plate_foot"]),
    "坐姿腿弯举": (S(0, (10, 60), (90, 48)), S(0, (10, 60), (90, -48)), "leg", ["box_hip"]),
    "杠铃深蹲": (S(0, (-30, 168)), S(38, (-30, 168), (80, -22)), "leg", ["bb"]),
    # 有氧
    "原地快走": (S(0, (25, 110), (0, 0), arm2=(-30, 50), leg2=(62, -8)), S(0, (-30, 50), (62, -8), arm2=(25, 110), leg2=(0, 0)), "leg", []),
    "开合跳": (F((10, 10)), F((160, 165), (24, 24)), "leg", []),
    "高抬腿": (S(0, (25, 120), (0, 0), arm2=(-35, 60), leg2=(92, 0)), S(0, (-35, 60), (92, 0), arm2=(25, 120), leg2=(0, 0)), "leg", []),
    "波比跳": (STAND, PUSH_TOP, "core", []),
    "跳绳": (S(0, (-8, 62)), S(0, (-8, 62), air=1), "leg", ["rope"]),
    # 热身
    "原地踏步加摆臂": (S(0, (25, 110), (0, 0), arm2=(-30, 50), leg2=(62, -8)), S(0, (-30, 50), (62, -8), arm2=(25, 110), leg2=(0, 0)), "leg", []),
    "手臂画圈": (F((70, 70)), F((135, 135)), "arm", []),
    "猫牛式": (S(77, (0, 0), (0, -90), bend=7), S(77, (0, 0), (0, -90), bend=-6), "core", []),
    "髋部环绕": (F((22, 148)), F((22, 148)), "core", ["ring_hip"]),
    "浅蹲": (S(0, (60, 80)), S(18, (75, 80), (48, -14)), "leg", []),
    # 拉伸
    "胸部拉伸": (S(0, (-80, 180)), S(4, (-104, 180), (22, -4), leg2=(-18, -30)), "arm", [("post_hand", -3)]),
    "婴儿式": (S(0, (20, 40), (55, -90)), S(115, (85, 85), (55, -90)), "core", []),
    "大腿前侧拉伸": (STAND, S(0, (0, 0), (0, 0), arm2=(-25, -55), leg2=(-8, -162)), "leg", []),
    "大腿后侧拉伸": (S(-4, (40, 70), (90, 90)), S(40, (72, 78), (90, 90)), "leg", []),
    "臀部拉伸": (SUPINE, S(-90, (134, 134), (195, 95), leg2=(170, 55)), "leg", []),
    "小腿拉伸": (S(0, (85, 85)), S(16, (80, 80), (-28, -28), leg2=(30, -12)), "leg", ["post_hand"]),
    "腹部拉伸": (S(90, (-45, 135), (-90, -90)), S(35, (40, 20), (-90, -90)), "core", []),
    # 有氧活动
    "慢跑": (S(10, (35, 125), (55, -15), arm2=(-40, 50), leg2=(-25, -80)), S(10, (-40, 50), (-25, -80), arm2=(35, 125), leg2=(55, -15)), "leg", []),
    "游泳": (S(86, (95, 92), (-88, -96), arm2=(-60, -80), leg2=(-96, -84), air=2.5), S(86, (-60, -80), (-96, -84), arm2=(95, 92), leg2=(-88, -96), air=2.5),
           "arm", [("water", "surface")]),
    "水中行走": (S(4, (25, 80), (30, -5), arm2=(-25, 40), leg2=(-20, -25)), S(4, (-25, 40), (-20, -25), arm2=(25, 80), leg2=(30, -5)), "leg", [("water", "chest")]),
    "骑固定自行车": (S(25, reach(17.3, 5.2, UPPER, FORE, -1), reach(11, 41, THIGH, SHIN), leg2=reach(11, 27, THIGH, SHIN), sit=47, pad=((34, 36.5, 11),)),
               S(25, reach(17.3, 5.2, UPPER, FORE, -1), reach(11, 27, THIGH, SHIN), leg2=reach(11, 41, THIGH, SHIN), sit=47, pad=((34, 36.5, 11),)), "leg", ["bike", "pedals"]),
    "椭圆机": (S(6, (55, 100), (22, -8), arm2=(15, 85), leg2=(-16, -28), sit=57, pad=((-24, 47.5, 9.5), (22, 54, 2))),
            S(6, (15, 85), (-16, -28), arm2=(55, 100), leg2=(22, -8), sit=57, pad=((-24, 47.5, 9.5), (22, 54, 2))), "leg", ["elliptical", "elliptical_arms"]),
    "划船机": (S(22, (78, 82), reach(24, 3, THIGH, SHIN), sit=14, anchor=("leg", 2), pad=((42, -4, 10), (-34, 10, 2))),
            S(-16, (-35, 95), reach(45, 4, THIGH, SHIN), sit=14, anchor=("leg", 2), pad=((63, -3, 10), (-21, 10, 2))), "leg", ["rower", "rower_seat", "rower_chain"]),
    "手摇车（上肢功率车）": (S(0, reach(24, -2, UPPER, FORE, -1), arm2=reach(24, 10, UPPER, FORE, -1), **SEAT),
                    S(0, reach(24, 10, UPPER, FORE, -1), arm2=reach(24, -2, UPPER, FORE, -1), **SEAT), "arm", ["box_hip", "crank", "crank_bar"]),
    "坐姿健身操": (S(0, (15, 30), **SEAT), S(0, (165, 175), leg2=(125, 5), **SEAT), "arm", ["box_hip"]),
    "太极拳或瑜伽": (S(0, (15, 40)), S(4, (72, 96), (28, -4), arm2=(40, 108), leg2=(-30, -12)), "leg", []),
}
# other names the plan uses for a movement that is already drawn
SAME = {"快走": "原地快走", "慢走": "原地快走"}
# a halfway position that is not simply between the other two
MIDDLE = {"波比跳": S(80, (8, 0), (115, -25)),
          "游泳": S(86, (20, 40), (-92, -90), arm2=(-150, 100), leg2=(-92, -90), air=2.5),
          "手摇车（上肢功率车）": S(0, reach(30, 4, UPPER, FORE, -1), arm2=reach(18, 4, UPPER, FORE, -1), **SEAT)}
# the aerobic activities of a plan (they are not in the exercise library)
ACTIVITY = ["慢跑", "游泳", "水中行走", "骑固定自行车", "椭圆机", "划船机", "手摇车（上肢功率车）", "坐姿健身操", "太极拳或瑜伽"]
# what is written under the positions: (start, end) or (start, halfway, end)
CAPTIONS = {"平板支撑": ("前臂撑地，膝盖着地", "两腿向后伸直", "保持不动"), "靠墙静蹲": ("背贴墙", "沿墙下滑", "保持不动"),
            "哑铃飞鸟": ("仰卧，两臂打开", "向上合拢"), "蝴蝶机夹胸": ("打开", "向前合拢"), "俯身哑铃飞鸟": ("俯身（正面看）", "向两侧抬起"),
            "靠墙天使": ("背贴墙", "沿墙上举"), "哑铃侧平举": ("正面看", "抬到与肩同高"), "开合跳": ("正面看", "跳开"),
            "弹力带侧向行走": ("微蹲（正面看）", "向一侧迈步"), "侧平板支撑": ("侧身撑起", "抬起上面的手", "保持不动"), "提踵": ("站直", "踮起脚跟"),
            "跳绳": ("摇绳", "小跳过绳"), "手臂画圈": ("手臂伸直（正面看）", "画大圈"), "猫牛式": ("拱背", "回到平背", "下沉"),
            "髋部环绕": ("双手叉腰，髋部画大圈",), "浅蹲": ("站直", "只蹲到一半"), "胸部拉伸": ("前臂贴住门框", "向前迈半步"),
            "婴儿式": ("跪坐", "上身前趴，手臂前伸"), "大腿前侧拉伸": ("站直", "把脚跟拉向臀部"), "大腿后侧拉伸": ("坐姿，腿伸直", "背挺直向前倾"),
            "臀部拉伸": ("仰卧", "抱腿拉向胸口"), "小腿拉伸": ("双手扶墙", "后腿伸直，脚跟踩地"), "腹部拉伸": ("俯卧", "用手把上身撑起"),
            "原地踏步加摆臂": ("抬腿、摆臂", "换腿", "换另一侧"), "原地快走": ("抬腿、摆臂", "换腿", "换另一侧"), "高抬腿": ("抬到大腿水平", "换腿", "换另一侧"),
            "波比跳": ("站直", "下蹲，手撑地", "两脚向后跳成俯撑"),
            "慢跑": ("一侧腿在前", "换腿", "另一侧腿在前"), "游泳": ("一侧手入水前伸", "水下划，另一侧出水", "换另一侧"), "水中行走": ("水深到胸", "迈步", "换另一侧"),
            "骑固定自行车": ("一脚踩到底", "匀速画圆", "换另一脚"), "椭圆机": ("一侧在前", "换腿", "另一侧在前"), "划船机": ("屈腿前伸", "先蹬腿", "再后仰拉手"),
            "手摇车（上肢功率车）": ("一手在上", "匀速摇", "另一手在上"), "坐姿健身操": ("坐直", "抬臂、抬腿", "举过头顶"), "太极拳或瑜伽": ("站稳", "慢慢移重心", "弓步推掌")}

# the muscles coloured in each drawing: by the part of the body the exercise is filed under, unless it is named here
PART = {"胸": "chest", "背": "back", "肩": "shoulder", "手臂": "upperarm", "腹肌": "abs", "臀": "glute", "腿": "thigh", "有氧": "legs"}
MUSCLE = {"提踵": "calf", "跳绳": "calf", "徒手早安式": "thigh+glute", "哑铃罗马尼亚硬拉": "thigh+glute", "深蹲": "thigh+glute", "高脚杯深蹲": "thigh+glute",
          "杠铃深蹲": "thigh+glute", "箭步蹲": "thigh+glute", "保加利亚分腿蹲": "thigh+glute", "坐站起立": "thigh+glute", "腿举": "thigh+glute",
          "俯卧撑": "chest+upperarm", "上斜俯卧撑": "chest+upperarm", "跪姿俯卧撑": "chest+upperarm", "下斜俯卧撑": "chest+upperarm", "双杠臂屈伸": "chest+upperarm",
          "窄距俯卧撑": "upperarm+chest", "引体向上": "back+upperarm", "超人式": "back+glute", "鸟狗式": "abs+back+glute", "派克俯卧撑": "shoulder+upperarm",
          "哑铃推举": "shoulder+upperarm", "器械推肩": "shoulder+upperarm", "波比跳": "legs+chest",
          "原地踏步加摆臂": "legs", "手臂画圈": "shoulder", "猫牛式": "back+abs", "髋部环绕": "glute", "浅蹲": "thigh", "胸部拉伸": "chest", "婴儿式": "back",
          "大腿前侧拉伸": "thigh", "大腿后侧拉伸": "thigh", "臀部拉伸": "glute", "小腿拉伸": "calf", "腹部拉伸": "abs",
          "慢跑": "legs", "游泳": "back+shoulder+legs", "水中行走": "legs", "骑固定自行车": "legs+glute", "椭圆机": "legs+glute", "划船机": "back+legs",
          "手摇车（上肢功率车）": "shoulder+arm", "坐姿健身操": "shoulder+legs", "太极拳或瑜伽": "legs+abs"}


def names() -> list[str]:
    """Every movement that has a drawing."""
    return [*FIGURES, *SAME]


def muscles(name: str) -> set:
    """Which parts are coloured in the drawing of an exercise."""
    key = SAME.get(name, name)
    if key in MUSCLE:
        return set(MUSCLE[key].split("+"))
    from . import training

    part = next((m["part"] for m in training.MOVES if m["name"] == key), "")
    return {PART.get(part) or {"arm": "arm", "leg": "legs", "core": "abs"}[FIGURES[key][2]]}


def frames(name: str) -> list:
    """The positions drawn for an exercise: start, halfway, end; a single one when nothing moves."""
    figs = movement(name)[0]
    return figs if len(figs) == 1 else [figs[0], figs[STEPS // 2], figs[-1]]


# equipment that stays close to the body: such a drawing can give each position less room, which makes the figure bigger
CLOSE = {"db", "bb", "w_hip", "box_hip", "box_sh", "box_foot2", "bench", "rope", "ring_hip", "band_legs", "band_foot", "water", "bike", "elliptical",
         "rower", "rower_chain", "rower_seat", "crank", "crank_bar", "pedals", "elliptical_arms"}


# ------------------------------------------------------------------------------------------------ moving drawings
STEPS = 8                  # positions on the way from the start to the end, besides the start
RADIUS = {("leg", 3): 2.5, ("leg", 2): 3.1, ("leg2", 3): 2.5, ("leg2", 2): 3.1, ("leg", 1): 4.1, ("leg2", 1): 4.1, ("hip", None): 6.3, ("sh", None): 6.6,
          ("arm", 2): 4.4, ("arm2", 2): 4.4}


def _point(fig: dict, k: str, i):
    v = fig.get(k)
    return None if v is None else v if i is None else v[i]


def _on_floor(fig: dict, k: str, i, slack: float = 2.5) -> bool:
    p = _point(fig, k, i)
    return p is not None and p[1] + RADIUS[(k, i)] >= _box(fig)[3] - slack


def _anchor(a: dict, b: dict):
    """The point of the body that stays where it is from the first position to the last: (limb, joint)."""
    if a["view"] == "front":
        return ("feet", None)
    if a["flags"].get("hang"):
        return ("arm", 2)
    if a["flags"].get("anchor"):
        return a["flags"]["anchor"]
    if a["flags"].get("sit"):
        return ("hip", None)
    order = [("leg", 3), ("leg", 2), ("leg2", 3), ("leg2", 2), ("leg", 1), ("leg2", 1), ("hip", None), ("sh", None), ("arm", 2)]
    for k, i in order:
        if _on_floor(a, k, i) and _on_floor(b, k, i):
            return (k, i)
    return next(((k, i) for k, i in order if _on_floor(a, k, i)), ("hip", None))


def _where(fig: dict, anchor) -> tuple[float, float]:
    if anchor[0] == "feet":
        l, r = fig["limbs"]
        return ((l["leg"][2][0] + r["leg"][2][0]) / 2, 0.0)
    return _point(fig, *anchor)


def movement(name: str) -> list:
    """The positions of a moving drawing from start to end, and the point of the body that stays where it is.
    A hand or foot that rests on something at both ends is kept there."""
    key = SAME.get(name, name)
    start, end, _, props = FIGURES[key][:4]
    if start == end:
        return [start], None
    mid, figs = MIDDLE.get(key), []
    for n in range(STEPS + 1):
        f = (1 - math.cos(math.pi * n / STEPS)) / 2       # slow at both ends, like a real repetition
        figs.append((between(start, mid, f * 2) if f < 0.5 else between(mid, end, f * 2 - 1)) if mid else between(start, end, f))
    a, b = figs[0], figs[-1]
    anchor = _anchor(a, b)
    if a["view"] == "side":
        kinds = {p[0] if isinstance(p, tuple) else p for p in props}
        pa, pb = _where(a, anchor), _where(b, anchor)
        held = {}                                        # limb -> (where its end stays, which way its middle joint points)
        for k, root, la, lb, slack, rest in (("arm", "sh", UPPER, FORE, 6, {"box_hand", "post_hand"}), ("arm2", "sh", UPPER, FORE, 6, set()),
                                             ("leg", "hip", THIGH, SHIN, 6, set()), ("leg2", "hip", THIGH, SHIN, 6, {"box_foot2"})):
            if k not in a or k not in b or anchor[0] == k or mid:
                continue
            ea, eb = a[k][2], b[k][2]
            near = math.hypot((ea[0] - pa[0]) - (eb[0] - pb[0]), (ea[1] - pa[1]) - (eb[1] - pb[1])) < 21
            if near and ((_on_floor(a, k, 2, slack) and _on_floor(b, k, 2, slack)) or kinds & rest):
                bend = 0
                for g in (b, a):                         # which side the elbow or knee is on, from a position where it is bent
                    r, m, e = g[root], g[k][1], g[k][2]
                    cross = (m[0] - r[0]) * (e[1] - r[1]) - (m[1] - r[1]) * (e[0] - r[0])
                    if abs(cross) > 12 and not bend:
                        bend = 1 if cross > 0 else -1
                held[k] = ((ea[0] - pa[0], ea[1] - pa[1]), bend or (1 if k.startswith("leg") else -1), root, la, lb)
        if held:
            fixed = []
            for g in figs:
                src, here = dict(g["src"]), _where(g, anchor)
                for k, (to, bend, root, la, lb) in held.items():
                    r = g[root]
                    src[k] = reach(to[0] - (r[0] - here[0]), to[1] - (r[1] - here[1]), la, lb, bend)
                fixed.append(side(src["t"], src["arm"], src["leg"], src["arm2"], src["leg2"], **g["flags"]))
            figs = fixed
    return figs, anchor


def _slide(f: dict, d: float) -> dict:
    """A placed figure moved sideways."""
    out = {}
    for k, v in f.items():
        if k in ("view", "flags", "scale", "fw", "cx", "fix"):
            out[k] = v
        elif k == "limbs":
            out[k] = [{a: [(p[0] + d, p[1]) for p in b] for a, b in s.items()} for s in v]
        elif isinstance(v, list):
            out[k] = [(p[0] + d, p[1]) for p in v]
        else:
            out[k] = (v[0] + d, v[1])
    return out


def moving(name: str) -> str:
    """The drawing of one exercise as a short film that repeats: start, the way to the end, the end, and back."""
    key = SAME.get(name, name)
    spec = FIGURES.get(key)
    if not spec:
        return ""
    props, want = spec[3], muscles(name)
    figs, anchor = movement(name)
    if len(figs) == 1:
        return svg(name, narrow=True)
    kinds = {p[0] if isinstance(p, tuple) else p for p in props}
    room = 150                                           # how wide the film may be
    spans = [(_box(g)[0] - _where(g, anchor)[0], _box(g)[1] - _where(g, anchor)[0]) for g in figs]
    left, right = min(s[0] for s in spans), max(s[1] for s in spans)
    sc = min(min(_scale(g) for g in figs), (room - 12) / max(right - left, 1))
    fw = int(min(room, max((right - left) * sc + 24, 84)))
    middle = fw / 2 - (left + right) / 2 * sc           # where the anchored point is drawn
    placed = []
    for g in figs:
        f = _place(g, 0, sc)
        here = _where(g, anchor)
        f = _slide(f, middle - (here[0] * sc + (0 - (_box(g)[0] + _box(g)[1]) / 2 * sc)))
        placed.append(f)
    for f in placed:
        f["fw"], f["cx"], f["fix"] = fw, fw / 2, placed[0]
    top = 0
    if not kinds & {"band", "wall", "post_hand"}:
        top = int(max(0, min(min(_box(f, sc)[2] for f in placed) - 12, GROUND - 58)))
    n = len(placed)
    hold = 5                                             # how long the start and the end are shown, in steps
    total = 2 * hold + 2 * (n - 2)
    css = [".fr{visibility:hidden;animation:%.2fs step-end infinite}" % (total * 0.11)]
    for i in range(n):
        if i == 0:
            spans_ = [(0, hold)]
        elif i == n - 1:
            spans_ = [(hold + n - 2, 2 * hold + n - 2)]
        else:
            back = 2 * hold + n - 2 + (n - 2 - i)
            spans_ = [(hold + i - 1, hold + i), (back, back + 1)]
        marks = {0.0: "hidden", 100.0: "hidden"}
        for s, e in spans_:
            marks[round(s * 100 / total, 2)] = "visible"
            marks[round(e * 100 / total, 2)] = "hidden" if e < total else marks.get(100.0, "hidden")
        frames_ = "".join(f"{_f(p) if p % 1 else int(p)}%{{visibility:{v}}}" for p, v in sorted(marks.items()))
        css.append(f"@keyframes k{i}{{{frames_}}}.f{i}{{animation-name:k{i}}}")
    css.append(f"@media (prefers-reduced-motion:reduce){{.fr{{animation:none}}.f{n - 1}{{visibility:visible}}}}")
    x1 = min(_box(f, sc)[0] for f in placed)
    x2 = max(_box(f, sc)[1] for f in placed)
    low = max(_box(f, sc)[3] for f in placed)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top} {fw} {GROUND + 8 - top}" role="img" aria-label="{name}：动作演示，循环播放">',
             STYLE.replace("</style>", "".join(css) + "</style>"),
             f'<line class="g" x1="4" y1="{GROUND}" x2="{fw - 4}" y2="{GROUND}"/>']
    if not kinds & {"water", "bike", "elliptical", "rower", "bench", "box_sh"}:
        if x2 - x1 > 1.25 * (low - min(_box(f, sc)[2] for f in placed)) and low > GROUND - 3:
            parts.append(f'<rect class="mt" x="{_f(max(x1 - 3, 3))}" y="{GROUND - 1.6}" width="{_f(min(x2 - x1 + 6, fw - 6))}" height="3.2" rx="1.6"/>')
        else:
            parts.append(f'<ellipse class="sd" cx="{_f((x1 + x2) / 2)}" cy="{GROUND + 0.4}" rx="{_f(min((x2 - x1) / 2, 30))}" ry="2"/>')
    parts.append(_props(placed[0], props, True))        # what stands still
    for i, f in enumerate(placed):
        parts += [f'<g class="fr f{i}">', _side_body(f, want) if f["view"] == "side" else _front_body(f, want), _props(f, props, False), "</g>"]
    parts.append("</svg>")
    return "".join(parts)


def svg(name: str, narrow: bool = False, move: bool = False) -> str:
    """The drawing of one exercise, or an empty string if there is none. On a narrow screen the positions of
    someone who lies or kneels are put under each other, each as wide as the picture. `move`: the moving drawing."""
    if move:
        return moving(name)
    key = SAME.get(name, name)
    spec = FIGURES.get(key)
    if not spec:
        return ""
    props, want, figs = spec[3], muscles(name), frames(name)
    caps = CAPTIONS.get(key, ("起始", "到位"))
    if len(caps) == 2:
        caps = (caps[0], "做到一半", caps[1])
    kinds = {p[0] if isinstance(p, tuple) else p for p in props}
    sc = min(_scale(f) for f in figs)                  # every position at one size
    boxes = [_box(_place(f, 0, sc), sc) for f in figs]
    wide, tall = max(b[1] - b[0] for b in boxes), max(b[3] - b[2] for b in boxes)
    fw = FW                                            # the room one position gets
    if kinds <= CLOSE:
        fw = int(min(FW, max(wide + 24, max(len(c) + 2 for c in caps) * 11 + 4, 84)))
    top = 0                                            # the empty space above people who lie on the floor is left out
    if not kinds & {"band", "wall", "post_hand"}:
        top = int(max(0, min(min(b[2] for b in boxes) - 12, GROUND - 58)))
    row = H - top
    under = narrow and len(figs) == 3 and wide > 1.15 * tall
    if under:
        width, height, at = fw, row * 3, [(0, row * n) for n in range(3)]
    elif narrow and len(figs) == 1:
        width, height, at = fw, row, [(0, 0)]
    else:
        width, height, at = fw * 3, row, [(fw, 0)] if len(figs) == 1 else [(fw * n, 0) for n in range(3)]
    mid = round((top + GROUND) / 2 - 4)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {top} {width} {height}" role="img" aria-label="{name}：起始、做到一半、到位三个位置">', STYLE]
    for n, fig in enumerate(figs):
        f = _place(fig, fw / 2, sc)
        f["fw"], f["cx"] = fw, fw / 2
        mark = "" if len(figs) == 1 else f'<tspan class="n">{n + 1}</tspan> '
        parts += [f'<g transform="translate({at[n][0]} {at[n][1]})">', _floor(f, fw / 2, props, fw), _props(f, props, True),
                  _side_body(f, want) if f["view"] == "side" else _front_body(f, want), _props(f, props, False),
                  f'<text class="t" x="{_f(fw / 2)}" y="{H - 5}" text-anchor="middle">{mark}{caps[n]}</text></g>']
        if n and under:                                # an arrow down to the next row
            y = top + row * n
            parts.append(f'<path class="ar" d="M10,{y - 6}L10,{y + 5}M5.5,{y + 0.5}L10,{y + 5}L14.5,{y + 0.5}"/>')
        elif n:
            x = fw * n
            parts.append(f'<path class="ar" d="M{_f(x - 6)},{mid}L{_f(x + 5)},{mid}M{_f(x + 0.5)},{mid - 4.5}L{_f(x + 5)},{mid}L{_f(x + 0.5)},{mid + 4.5}"/>')
    parts.append("</svg>")
    return "".join(parts)
