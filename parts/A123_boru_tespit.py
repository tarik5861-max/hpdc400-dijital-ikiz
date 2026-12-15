# A123 Boru tespit konsolu: zemine oturan taban sacı + dikme (lama) + boru kelepcesi (halka).
# dims: pipe_od, clamp {t, h, axis x|z}, clamp_z (boru ekseni yuksekligi, lokal), post {size_xy}, foot {size_xy, thk},
#       post_offset (lokal xy; z ekseninde kelepce yaninda, x ekseninde altinda).
# Lokal orijin: zemin, boru ekseninin dusey izdusumu. Instance anahtarlari olcuyu ezebilir.

def _hex(g, e, h, axis, c):
    """Altigen prizma (kose capi e, boy h), ekseni axis, merkezi c=(x,y,z)."""
    import math
    pts = [((e / 2) * math.cos(math.radians(60 * i)), (e / 2) * math.sin(math.radians(60 * i))) for i in range(6)]
    s = g.polyprism(pts, -h / 2, h / 2)          # eksen x
    if axis == "y":
        s = g.rot(s, "z", 90)
    elif axis == "z":
        s = g.rot(s, "y", -90)
    return g.move(s, *c)


def _clamp_detay(d, g, det, rp, zc, axis):
    """Katalog kelepce govdesi (DIN 3015) + ayrim + 2 civata (ISO 4017)."""
    gv, cv = det["govde"], det["civata"]
    xa, xb = gv["x"]
    if axis == "z":      # A123_1: dusey boru, ayrim y duzleminde, civata y ekseni
        ya, yb = gv["y"]
        body = g.move(g.box(xb - xa, yb - ya, gv["h"]), (xa + xb) / 2, (ya + yb) / 2, zc)
        body = g.cut(body, g.move(g.cyl(rp, gv["h"] + 2, "z"), 0, 0, zc))
        a0, a1 = det["ayrim_y"]
        body = g.cut(body, g.move(g.box(xb - xa + 2, a1 - a0, gv["h"] + 2), 0, (a0 + a1) / 2, zc))
        y0, y1 = cv["saft_y"]
        h0, h1 = cv["bas_y"]
        parts = [body]
        for x in cv["x"]:
            parts.append(g.move(g.cyl(cv["d"] / 2, y1 - y0, "y"), x, (y0 + y1) / 2, zc))
            parts.append(_hex(g, cv["e"], h1 - h0, "y", (x, (h0 + h1) / 2, zc)))
        return g.fuse(*parts)
    za, zb = gv["z_rel"]  # A123_2: yatay boru (y), ayrim z duzleminde, civata z ekseni
    ya, yb = gv["y"]
    body = g.move(g.box(xb - xa, yb - ya, zb - za), (xa + xb) / 2, (ya + yb) / 2, zc + (za + zb) / 2)
    body = g.cut(body, g.move(g.cyl(rp, yb - ya + 2, "y"), 0, 0, zc))
    a0, a1 = det["ayrim_z_rel"]
    body = g.cut(body, g.move(g.box(xb - xa + 2, yb - ya + 2, a1 - a0), 0, 0, zc + (a0 + a1) / 2))
    z0, z1 = cv["saft_z_rel"]
    h0, h1 = cv["bas_z_rel"]
    parts = [body]
    for x in cv["x"]:
        parts.append(g.move(g.cyl(cv["d"] / 2, z1 - z0, "z"), x, 0, zc + (z0 + z1) / 2))
        parts.append(_hex(g, cv["e"], h1 - h0, "z", (x, 0, zc + (h0 + h1) / 2)))
    return g.fuse(*parts)


def build(d, G, g):
    rp = d["pipe_od"] / 2
    cl, po, ft = d["clamp"], d["post"], d["foot"]
    ro = rp + cl["t"]
    zc = d["clamp_z"]
    det = d.get("detay", {}).get("A123_1" if cl["axis"] == "z" else "A123_2")
    if det:
        ring = _clamp_detay(d, g, det, rp, zc, cl["axis"])
    else:
        ring = g.tube(ro, rp, cl["h"], cl["axis"], center=True)
        ring = g.move(ring, 0, 0, zc)
    ox, oy = d["post_offset"]
    px, py = po["size_xy"]
    if cl["axis"] == "z":
        ztop = zc + cl["h"] / 2
    else:
        ztop = zc - ro + cl["t"] / 2   # dikme halkanin alt etine girer
    post = g.move(g.box(px, py, ztop), ox, oy, ztop / 2)
    fx, fy = ft["size_xy"]
    foot = g.move(g.box(fx, fy, ft["thk"]), ox, oy, ft["thk"] / 2)
    return g.fuse(ring, post, foot)
