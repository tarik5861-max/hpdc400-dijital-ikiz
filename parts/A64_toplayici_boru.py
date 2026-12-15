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


def _riser_flans(d, g, y):
    """ISO 6162-2 Kod 62 flansi (riser alti) + 4 adet ISO 4762 M16 bas (ic altigen lokmali); saft cizilmez."""
    f = d["detay"]["riser_alt_flansi"]
    fx, fy = f["flans"]
    z0, z1 = f["z"]
    c = f["civata"]
    parts = [g.move(g.box(fx, fy, z1 - z0), 0, y, (z0 + z1) / 2)]
    b0, b1 = c["bas_z"]
    ec = c["s"] / math.cos(math.radians(30))
    for ox, oy in c["ofset_xy"]:
        head = g.move(g.cyl(c["dk"] / 2, b1 - b0, "z", center=False), ox, y + oy, b0)
        head = g.cut(head, _hex(g, ec, b1 - c["t"], b1 + 1, "z", (ox, y + oy, 0)))
        parts.append(head)
    return g.fuse(*parts)


def build(d, G, g):
    # lokal: global eksenlere paralel, orijin = tup sirasi ekseni (X=-3020,Y=0,Z=0).
    # Sert boru (eksenel parcalar): tup uclarindan yukari -> toplayici (Y boyunca) -> A54 arka kafasina (+X, sonra asagi)
    ys, zs, zh = d["risers_y"], d["z_riser_start"], d["z_header"]
    rr, rh, rm = d["riser_d"] / 2, d["header_d"] / 2, d["main_d"] / 2
    parts = [g.move(g.cyl(rr, zh - zs + rh, "z", center=False), 0, y, zs) for y in ys]
    y0, y1 = min(ys), max(ys)
    parts.append(g.move(g.cyl(rh, y1 - y0 + 2 * rh, "y", center=False), 0, y0 - rh, zh))
    m = d["main_run"]
    ze = m["block_top_rel"] + G["shot_offset_z"]   # A65 blok ustu (vurus konumuna bagli)
    parts.append(g.move(g.cyl(rm, m["x_end_local"] + rm, "x", center=False), 0, m["y"], zh))
    parts.append(g.move(g.cyl(rm, zh - ze + rm, "z", center=False), m["x_end_local"], m["y"], ze))
    if d.get("detay", {}).get("riser_alt_flansi"):
        parts += [_riser_flans(d, g, y) for y in ys]
    if d.get("detay", {}).get("riser_alt_flansi"):
        parts += [_riser_flans(d, g, y) for y in ys]
    return g.fuse(*parts)
