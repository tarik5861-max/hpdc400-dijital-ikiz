import math


def _hex(g, e, lo, hi, axis, c):
    """Altigen prizma (kose capi e), eksen axis, lo..hi, diger eksenlerde merkez c=(x,y,z)."""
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


def build(d, G, g):
    # lokal: tup sirasi ekseni X=0,Y=0; band alt yuzu z=0. Halkalar her tupu sarar; arka barlar valf blogunu atlar
    h, t, ro = d["band_height"], d["band_thickness"], d["tube_od"] / 2
    det = d.get("detay")
    rings = [g.move(g.tube(ro + t, ro, h, "z", center=False), 0, y, 0) for y in d["centers_y"]]
    if det:
        ay = det["ayrim"]
        ax0, ax1 = ay["x"]
        slot = g.box(ax1 - ax0, ay["genislik_y"], h + 2, center=True)
        rings = [g.cut(r, g.move(slot, (ax0 + ax1) / 2, y, h / 2)) for r, y in zip(rings, d["centers_y"])]
    parts = list(rings)
    rb = d["rear_bars"]
    x0, x1 = rb["x_local_range"]
    for ya, yb in rb["y_ranges"]:
        parts.append(g.move(g.box(x1 - x0, yb - ya, h), (x0 + x1) / 2, (ya + yb) / 2, h / 2))
    if det:
        k = det["kulaklar"]
        kx0, kx1 = k["x"]
        kz0, kz1 = k["z"]
        o0, o1 = k["y_ofset"]
        cv = det["civata"]
        sy0, sy1 = cv["saft_y"]
        by0, by1 = cv["bas_y"]
        ny0, ny1 = cv["somun_y"]
        cx, cz = cv["x"], cv["z"]
        # civata takimi yc'ye goreli (y=0), sonra her halkaya kopyalanir
        ear = g.box(kx1 - kx0, o1 - o0, kz1 - kz0)
        unit = [g.move(ear, (kx0 + kx1) / 2, sgn * (o0 + o1) / 2, (kz0 + kz1) / 2) for sgn in (-1, 1)]
        unit.append(g.move(g.cyl(cv["d"] / 2, sy1 - sy0, "y", center=False), cx, sy0, cz))
        unit.append(_hex(g, cv["e"], by0, by1, "y", (cx, 0, cz)))
        unit.append(_hex(g, cv["somun"]["e"], ny0, ny1, "y", (cx, 0, cz)))
        unit = g.fuse(*unit)
        for y in d["centers_y"]:
            parts.append(g.move(unit, 0, y, 0))
    return g.fuse(*parts)
