"""Block diagrams of the product maps, drawn by the app: the parts of a product as boxes, and what flows between them
(electric power, signals, data, force, heat, light, fluid) as coloured arrows.

A product gives `links`: [(from, to, kind)], where from and to are names of its parts or of things outside it (a name
that is not one of its parts, such as 电网 or 使用者, drawn with a dashed box), and kind is one of KINDS.

The layout is layered, top to bottom in the direction of the flow: cycles are broken, every box gets a row one below
the lowest box that feeds it, an arrow that spans several rows passes through gaps kept free for it in the rows between,
and the boxes of a row are ordered by where their neighbours sit, which keeps crossings few. Two arrows of the same kind
between the same boxes in opposite directions become one arrow with two heads.
"""

from __future__ import annotations

from html import escape

KINDS = {"电能": "#d08a1d", "信号": "#3a7bd5", "数据": "#7b4fc9", "力": "#2f8f5b", "热": "#d0453a", "光": "#b39a12", "流体": "#1f9bb0"}
BOX_W, BOX_H, LANE, GAP_X, GAP_Y, PAD = 150, 54, 26, 26, 62, 16


def _lines(text: str, width: int = 8) -> list[str]:
    """A Chinese label broken into lines of about `width` characters (a Latin letter counts half), at most three, the
    lines as even as possible: 电子电气与智能驾驶 becomes 电子电气与 / 智能驾驶, not eight characters and one."""
    w = [0.55 if ord(ch) < 0x2E80 else 1.0 for ch in text]
    total = sum(w)
    n = min(3, max(1, -int(-total // width)))
    out, cur, acc, k = [], "", 0.0, 1
    for ch, cw in zip(text, w):
        if acc + cw / 2 > total * k / n and cur and k < n:
            out.append(cur)
            cur, k = "", k + 1
        cur += ch
        acc += cw
    out.append(cur)
    if n == 3 and total > 3 * width:
        out[-1] = out[-1][:max(1, int(width) - 1)] + "…"
    return out


def _edges(links):
    """The arrows to draw: two of the same kind in opposite directions become one with two heads."""
    out, seen = [], {}
    for a, b, kind in links:
        if (b, a, kind) in seen:
            out[seen[(b, a, kind)]]["both"] = True
            continue
        if (a, b, kind) in seen:
            continue
        seen[(a, b, kind)] = len(out)
        out.append({"a": a, "b": b, "kind": kind, "both": False})
    return out


def _order_nodes(nodes, edges):
    """An order with few arrows pointing backwards (Eades, Lin and Smyth): sinks to the end, sources to the front."""
    out_e = {n: set() for n in nodes}
    in_e = {n: set() for n in nodes}
    for e in edges:
        if e["a"] != e["b"]:
            out_e[e["a"]].add(e["b"])
            in_e[e["b"]].add(e["a"])
    left, front, back = list(nodes), [], []
    while left:
        moved = True
        while moved:
            moved = False
            for n in list(left):
                if not (out_e[n] & set(left)):
                    back.insert(0, n)
                    left.remove(n)
                    moved = True
            for n in list(left):
                if not (in_e[n] & set(left)):
                    front.append(n)
                    left.remove(n)
                    moved = True
        if left:
            best = max(left, key=lambda n: (len(out_e[n] & set(left)) - len(in_e[n] & set(left)), -nodes.index(n)))
            front.append(best)
            left.remove(best)
    return front + back


def layout(parts: list[str], links: list[tuple[str, str, str]]) -> dict:
    edges = _edges(links)
    names = list(dict.fromkeys([e["a"] for e in edges] + [e["b"] for e in edges]))
    nodes = [p for p in parts if p in names] + [n for n in names if n not in parts]
    order = _order_nodes(nodes, edges)
    idx = {n: i for i, n in enumerate(order)}
    for e in edges:                                   # an arrow against the order is laid out reversed, drawn as it is
        e["up"] = idx[e["a"]] > idx[e["b"]]
        e["s"], e["t"] = (e["b"], e["a"]) if e["up"] else (e["a"], e["b"])
    rank = {n: 0 for n in order}
    for n in order:
        for e in edges:
            if e["t"] == n:
                rank[n] = max(rank[n], rank[e["s"]] + 1)
    # an arrow over several rows passes through a free slot in each row between
    rows: list[list] = [[] for _ in range(max(rank.values()) + 1)]
    for n in order:
        rows[rank[n]].append(("box", n))
    for i, e in enumerate(edges):
        e["via"] = []
        for r in range(rank[e["s"]] + 1, rank[e["t"]]):
            slot = ("lane", i, r)
            rows[r].append(slot)
            e["via"].append(slot)
    # order each row by the mean place of what it connects to in the row above, then below; a few rounds
    nbr: dict = {}

    def link(u, v):
        nbr.setdefault(u, []).append(v)
        nbr.setdefault(v, []).append(u)
    for e in edges:
        chain = [("box", e["s"])] + e["via"] + [("box", e["t"])]
        for u, v in zip(chain, chain[1:]):
            link(u, v)
    where = {}

    def place():
        for row in rows:
            for i, s in enumerate(row):
                where[s] = i / max(1, len(row) - 1) if len(row) > 1 else 0.5
    place()
    for sweep in range(6):
        seq = range(1, len(rows)) if sweep % 2 == 0 else range(len(rows) - 2, -1, -1)
        for r in seq:
            ref = r - 1 if sweep % 2 == 0 else r + 1
            def key(s, ref=ref):
                ns = [where[v] for v in nbr.get(s, []) if v in rows[ref]]
                return sum(ns) / len(ns) if ns else where[s]
            rows[r].sort(key=key)
            place()
    width_of = lambda s: BOX_W if s[0] == "box" else LANE   # noqa: E731
    row_w = [sum(width_of(s) for s in row) + GAP_X * max(0, len(row) - 1) for row in rows]
    W = max(row_w) + 2 * PAD
    at, y = {}, PAD
    for row, rw in zip(rows, row_w):
        x = (W - rw) / 2
        for s in row:
            at[s] = (x, y)
            x += width_of(s) + GAP_X
        y += BOX_H + GAP_Y
    H = y - GAP_Y + PAD + 34
    return {"edges": edges, "at": at, "width": W, "height": H, "parts": set(parts)}


def svg(parts: list[str], links: list[tuple[str, str, str]], lit: str = "") -> str:
    """The diagram as a self-contained SVG, readable on light and dark pages alike (it carries its own colours).

    With `lit` (a part's name) that box is drawn in orange and its arrows stand out while the others fade: the
    talk-through shows the part it is speaking about."""
    L = layout(parts, links)
    at, W, H = L["at"], L["width"], L["height"]
    kinds = list(KINDS)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" '
           f'font-family="PingFang SC,Microsoft YaHei,Noto Sans CJK SC,sans-serif" role="img">',
           f'<rect width="{W:.0f}" height="{H:.0f}" rx="12" fill="#fbfaf7"/>',
           "<defs>" + "".join(f'<marker id="k{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                              f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for i, c in enumerate(KINDS.values())) + "</defs>"]
    # where along a box's bottom or top edge each arrow leaves or arrives, spread so they do not sit on one another
    ports: dict = {}
    for e in L["edges"]:
        ports.setdefault((e["s"], "out"), []).append(e)
        ports.setdefault((e["t"], "in"), []).append(e)

    def port_x(node, side, e):
        lst = sorted(ports[(node, side)], key=lambda x: at[x["via"][0] if x["via"] else ("box", x["t"] if side == "out" else x["s"])][0])
        i = lst.index(e)
        x0, _ = at[("box", node)]
        return x0 + BOX_W * (i + 1) / (len(lst) + 1)
    for e in L["edges"]:
        pts = [(port_x(e["s"], "out", e), at[("box", e["s"])][1] + BOX_H)]
        for v in e["via"]:
            x, y = at[v]
            pts += [(x + LANE / 2, y), (x + LANE / 2, y + BOX_H)]
        pts.append((port_x(e["t"], "in", e), at[("box", e["t"])][1]))
        d = f"M{pts[0][0]:.0f},{pts[0][1]:.0f}"
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            if abs(x1 - x2) < 0.5:
                d += f" L{x2:.0f},{y2:.0f}"
            else:
                m = (y1 + y2) / 2
                d += f" C{x1:.0f},{m:.0f} {x2:.0f},{m:.0f} {x2:.0f},{y2:.0f}"
        k = kinds.index(e["kind"])
        head = f'marker-end="url(#k{k})"' if not e["up"] or e["both"] else ""
        tail = f'marker-start="url(#k{k})"' if e["up"] or e["both"] else ""
        a, b = (e["a"], e["b"])
        near = lit in (e["s"], e["t"])
        look = ' stroke-width="3.6"' if near else (' stroke-width="2.2" opacity="0.3"' if lit else ' stroke-width="2.2"')
        out.append(f'<path d="{d}" fill="none" stroke="{KINDS[e["kind"]]}"{look} {head} {tail}>'
                   f"<title>{escape(a)} {'↔' if e['both'] else '→'} {escape(b)}：{e['kind']}</title></path>")
    for s, (x, y) in at.items():
        if s[0] != "box":
            continue
        n = s[1]
        inside = n in L["parts"]
        if n == lit:
            out.append(f'<rect x="{x - 5:.0f}" y="{y - 5:.0f}" width="{BOX_W + 10}" height="{BOX_H + 10}" rx="14" fill="none" '
                       'stroke="#e08a1e" stroke-width="3" opacity="0.45"/>')
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{BOX_W}" height="{BOX_H}" rx="10" '
                   + ('fill="#ffe7c2" stroke="#c76a00" stroke-width="3.2"/>' if n == lit else
                      'fill="#eaf3ee" stroke="#2f5d50" stroke-width="1.6"/>' if inside else
                      'fill="#f4f1ea" stroke="#9a9384" stroke-width="1.2" stroke-dasharray="5 4"/>'))
        ls = _lines(n)
        y0 = y + BOX_H / 2 - (len(ls) - 1) * 8 + 5
        for i, t in enumerate(ls):
            out.append(f'<text x="{x + BOX_W / 2:.0f}" y="{y0 + i * 16:.0f}" text-anchor="middle" font-size="14" '
                       f'fill="{"#1d2a25" if inside else "#5d574c"}">{escape(t)}</text>')
    x = PAD
    for k in [k for k in KINDS if any(e["kind"] == k for e in L["edges"])]:     # the legend: the kinds used here
        out.append(f'<line x1="{x}" y1="{H - 17}" x2="{x + 22}" y2="{H - 17}" stroke="{KINDS[k]}" stroke-width="3"/>'
                   f'<text x="{x + 27}" y="{H - 12}" font-size="13" fill="#5d574c">{k}</text>')
        x += 27 + 14 * len(k) + 16
    out.append(f'<text x="{W - PAD:.0f}" y="{H - 12}" font-size="12" fill="#8a8478" text-anchor="end">虚线框：产品以外</text></svg>')
    return "".join(out)


def problems(name: str, parts: list[str], links: list) -> list[str]:
    bad = []
    for item in links:
        if not (isinstance(item, tuple) and len(item) == 3):
            bad.append(f"{name}: {item!r} is not (from, to, kind)")
            continue
        a, b, kind = item
        if kind not in KINDS:
            bad.append(f"{name}: kind {kind}")
        if a == b:
            bad.append(f"{name}: {a} to itself")
        for n in (a, b):
            if not n or len(n) > 24:
                bad.append(f"{name}: box name {n!r}")
    named = {a for a, _, _ in links if isinstance(a, str)} | {b for _, b, _ in links if isinstance(b, str)}
    missing = [p for p in parts if p not in named]
    if links and missing:
        bad.append(f"{name}: parts with no arrow: {missing}")
    return bad
