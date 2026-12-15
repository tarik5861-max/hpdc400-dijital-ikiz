# Dirsek uc uzatma orani (A121/A160 deseni): teget dirsek FreeCAD'de gecersiz -> 0,5*r.
KORNER_K = 0.5
AXES = "xyz"


def _boru(g, pts, od):
    r = od / 2
    n = len(pts) - 1
    segs = []
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        diff = [b[j] - a[j] for j in range(3)]
        k = max(range(3), key=lambda j: abs(diff[j]))
        lo, hi = sorted((a[k], b[k]))
        if i > 0 and diff[k] > 0 or i < n - 1 and diff[k] < 0:
            lo -= r * KORNER_K
        if i < n - 1 and diff[k] > 0 or i > 0 and diff[k] < 0:
            hi += r * KORNER_K
        c = list(a)
        c[k] = lo
        segs.append(g.move(g.cyl(r, hi - lo, AXES[k], center=False), *c))
    return segs


def build(d, G, g):
    # lokal: A141 hunisi ile ayni orijin (dolum agzi merkezi x,y; vurus ekseni z=0). Lubrikator -Y yani.
    pl, sh, rs, cp = d["plate"], d["shelf"], d["reservoir"], d["cap"]
    def bx(xh, y0, y1, z0, z1):
        return g.move(g.box(2 * xh, y1 - y0, z1 - z0), 0, (y0 + y1) / 2, (z0 + z1) / 2)
    parts = [bx(pl["x_half"], *pl["y"], *pl["z"]), bx(sh["x_half"], *sh["y"], *sh["z"])]
    z0, z1 = rs["z"]
    parts.append(g.move(g.cyl(rs["d"] / 2, z1 - z0, "z"), 0, rs["y_c"], (z0 + z1) / 2))
    parts.append(g.move(g.cyl(cp["d"] / 2, cp["h"], "z"), 0, rs["y_c"], z1 + cp["h"] / 2))
    # dozaj nipeli: rezervuar altindan bracket'a bakan kisa boru (yaglama hatti)
    ln = d["line"]
    parts.append(g.move(g.cyl(ln["d"] / 2, ln["len"], "y"), 0, ln["y_c"], ln["z"]))
    det = d.get("detay")
    if det:
        bl = det["dozaj_blogu"]
        bx0, bx1 = bl["x"]
        by0, by1 = bl["y"]
        bz0, bz1 = bl["z"]
        parts.append(g.move(g.box(bx1 - bx0, by1 - by0, bz1 - bz0), (bx0 + bx1) / 2, (by0 + by1) / 2, (bz0 + bz1) / 2))
        parts += _boru(g, det["hat"]["noktalar"], det["hat"]["od"])
    return g.fuse(*parts)
