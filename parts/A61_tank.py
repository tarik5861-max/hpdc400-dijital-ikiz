"""
A61_tank.py - Hidrolik tank (sase A11 icinde, 2026-11-19). Govde kutu + erisim yuzunde (side_face_y, su an +Y) erisim elemanlari:
(yon side_face_y isaretinden) gozlem cami, civatali yan kapak, dolum/hava filtresi, donus filtresi kapagi. Tum olculer params A61.dims.
Lokal orijin: alt yuz merkezi; z 0..height; erisim yuzu y = side_face_y (+Y ya da -Y).
"""


import math


def _hex(g, e, lo, hi, axis, c):
    """Altigen prizma (kose capi e), eksen axis, lo..hi araligi, diger iki eksende merkez c=(x,y,z)."""
    r = e / 2.0
    pts = [(r * math.cos(math.radians(60 * k)), r * math.sin(math.radians(60 * k))) for k in range(6)]
    s = g.polyprism(pts, 0, hi - lo)
    if axis == "y":
        s = g.rot(s, "z", 90)
    elif axis == "z":
        s = g.rot(s, "y", -90)
    c = list(c)
    c["xyz".index(axis)] = lo
    return g.move(s, *c)


def _civata_detay(d, G, g):
    """detay: ust kapak siniri oluklari (kesilecek) + 32 ust + 16 yan civata/pul (tek tek ayrik gövdeler, toplu fuse icin liste)."""
    dt = d["detay"]
    H = d["height"]
    yf = d["side_face_y"]
    sgn = 1 if yf > 0 else -1
    bolts = []
    uk = dt["ust_kapak"]
    cz = uk["civata"]
    pz0, pz1 = cz["pul_z"]
    bz0, bz1 = cz["bas_z"]
    pul = g.cyl(cz["pul"]["d2"] / 2, pz1 - pz0, "z", center=False)
    bas = _hex(g, cz["e"], bz0, bz1, "z", (0, 0, 0))
    tpl = g.fuse(g.move(pul, 0, 0, pz0), bas)
    for x, y in cz["konumlar_xy"]:
        bolts.append(g.move(tpl, x, y, 0))
    yk = dt["yan_kapak"]["civata"]
    thk = d["side_cover"]["thk"]
    gom = pz0 - H                      # ust civatadan gomme payi (negatif: -0.1)
    ydis = yf + sgn * thk              # kapak dis yuzu
    hp = yk["pul"]["h"]
    yp0, yp1 = sorted((ydis + gom * sgn, ydis + sgn * hp))
    yb0, yb1 = sorted((ydis + sgn * (hp + gom), ydis + sgn * (hp + gom + yk["k"])))
    pul2 = g.cyl(yk["pul"]["d2"] / 2, yp1 - yp0, "y", center=False)
    tpl2 = g.fuse(g.move(pul2, 0, yp0, 0), _hex(g, yk["e"], yb0, yb1, "y", (0, 0, 0)))
    for x, z in yk["konumlar_xz"]:
        bolts.append(g.move(tpl2, x, 0, z))
    return bolts


def _oluk(d, g):
    """Ust kapak siniri: dikdortgen 1x1 mm oluk (4 serit)."""
    c = d["detay"]["ust_kapak"]["cizgi"]
    H = d["height"]
    x, y, w, dp = c["x"], c["y"], c["genislik"], c["derinlik"]
    zc = H - dp / 2
    a = g.move(g.box(w, 2 * y + w, dp), x, 0, zc)
    b = g.move(g.box(w, 2 * y + w, dp), -x, 0, zc)
    c1 = g.move(g.box(2 * x - w, w, dp), 0, y, zc)
    c2 = g.move(g.box(2 * x - w, w, dp), 0, -y, zc)
    return [a, b, c1, c2]


def build(d, G, g):
    L, W, H = d["len_x"], d["width_y"], d["height"]
    yf = d["side_face_y"]
    sgn = 1 if yf > 0 else -1
    body = g.move(g.box(L, W, H), 0, 0, H / 2)

    def pad(x_rng, z_rng, t):   # erisim yuzune yapisik dikdortgen eleman (disa dogru t)
        x0, x1 = x_rng
        z0, z1 = z_rng
        return g.move(g.box(x1 - x0, t, z1 - z0), (x0 + x1) / 2, yf + sgn * t / 2, (z0 + z1) / 2)

    sg, sc = d["sight_glass"], d["side_cover"]
    parts = [pad(sg["local_x_range"], sg["local_z_range"], sg["protrude"]),
             pad(sc["local_x_range"], sc["local_z_range"], sc["thk"])]
    for k in ("filler_breather", "return_filter_cap"):
        c = d[k]
        x, z = c["local_xz"]
        parts.append(g.move(g.cyl(c["d"] / 2, c["length"], "y", center=False), x, yf if sgn > 0 else yf - c["length"], z))
    rp = d["return_port"]
    px, py, pz = rp["konum_lokal"]
    ps = 1 if py > 0 else -1
    dep = rp["derinlik"]
    y0 = py - 1 if ps < 0 else py - dep
    hole = g.move(g.cyl(rp["d"] / 2, dep + 1, "y", center=False), px, y0, pz)
    det = d.get("detay")
    if det:
        body = g.cut(body, *_oluk(d, g))
        parts += _civata_detay(d, G, g)
    return g.cut(g.fuse(body, *parts), hole)
