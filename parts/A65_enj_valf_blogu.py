def build(d, G, g):
    # lokal orijin = vurus ekseni yuksekligi (pos Z = shot z_sel); blok A54 arka kafasi ustunde, x/y merkezli
    b, v = d["block"], d["servo_valve"]
    z0, z1 = b["z_range"]
    s = [g.move(g.box(b["len_x"], b["width_y"], z1 - z0), 0, 0, (z0 + z1) / 2)]
    fx, fz = v["flange_xz"]
    y0 = b["width_y"] / 2
    s.append(g.move(g.box(fx, v["flange_t"], fz), 0, y0 + v["flange_t"] / 2, v["z_center"]))
    s.append(g.move(g.cyl(v["body_d"] / 2, v["body_len"], "y", center=False), 0, y0 + v["flange_t"], v["z_center"]))
    r = g.fuse(*s)
    for e in d["ports"]["liste"]:  # -Y yuzunde flush delikler
        x, y, z = e["konum_lokal"]
        r = g.cut(r, g.move(g.cyl(e["d"] / 2, e["derinlik"], "y", center=False), x, y, z))
        if e["tip"].endswith("tapali"):  # tapa: delik dibinden, yuzden 1/4 derinlik icerde (bbox degismez)
            tl = e["derinlik"] * 3 / 4
            r = g.fuse(r, g.move(g.cyl(e["d"] / 2 * 0.8, tl + 1, "y", center=False), x, y + e["derinlik"] - tl, z))
    hx = b["len_x"] / 2
    for e in d["ports"].get("liste_x", []):  # +-X yuz flush delikler
        x, y, z = e["konum_lokal"]
        sg = 1 if e["yuz"] == "+X" else -1
        r = g.cut(r, g.move(g.cyl(e["d"] / 2, e["derinlik"], "x"), sg * (hx - e["derinlik"] / 2), y, z))
    lz = d["ports"].get("liste_z", [])  # -Z (alt) yuz: z_range[0]'dan yukari kesim
    dz = max([e["derinlik"] for e in lz if "derinlik" in e] or [0])  # oval arayuzun kendi derinligi yok -> en derin port
    for e in lz:
        x, y, z = e["konum_lokal"]
        if e["tip"] == "oval_arayuz":
            cutter = g.move(g.box(e["b_x"], e["l_y"], e.get("derinlik", dz)), x, y, z + e.get("derinlik", dz) / 2)
        else:
            cutter = g.move(g.cyl(e["d"] / 2, e["derinlik"], "z", center=False), x, y, z)
        r = g.cut(r, cutter)
    sp = d.get("detay", {}).get("sensor_portu")  # ISO 1179-1 G1/4 sensor portu (ust yuz, -Z eksen = yuzden iceri)
    if sp and sp.get("ciz"):
        x, y, z = sp["konum_lokal"]
        sf = sp["spot_face"]
        r = g.cut(r, g.move(g.cyl(sp["d"] / 2, sp["derinlik"] + 1, "z", center=False), x, y, z - sp["derinlik"]))
        r = g.cut(r, g.move(g.cyl(sf["d"] / 2, sf["derinlik"] + 1, "z", center=False), x, y, z - sf["derinlik"]))
    return r
