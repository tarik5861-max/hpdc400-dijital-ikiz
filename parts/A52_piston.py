def build(d, G, g):
    t, r, c = d["tip"], d["rod"], d["coupling"]
    def seg(dia, x0, x1):
        return g.move(g.cyl(dia / 2, x1 - x0, "x"), (x0 + x1) / 2, 0, 0)
    x = -t["length"]
    parts = [seg(t["d"], x, 0)]
    parts.append(seg(r["d"], x - r["length"], x))
    x -= r["length"]
    parts.append(seg(c["d"], x - c["length"], x))
    s = g.fuse(*parts)
    w = d.get("water")
    if not w:
        return s
    # su yolu: kor delik + ic besleme borusu (tup-ici-tup) + coupling'de radyal giris/cikis (temsili)
    bx0, bx1 = w["bore_x"]
    tx0, tx1 = w["tube_x"]
    fx0 = w["feed_x"][0]
    s = g.cut(s, seg(w["bore_d"], bx0, bx1))
    s = g.fuse(s, seg(w["tube_od"], tx0, tx1))
    s = g.cut(s, seg(w["tube_id"], fx0, tx1 + 1))                        # besleme kanali: giristen tup ucuna
    rc = c["d"] / 2
    pr = w["port_d"] / 2
    ri = g.move(g.cyl(pr, rc + 2, "y"), w["in_x"], (rc + 2) / 2, 0)                  # +Y giris (besleme kanalina)
    ro0 = w["tube_od"] / 2 + 1
    lo = rc - ro0 + 2
    ro = g.move(g.cyl(pr, lo, "y"), w["out_x"], -(ro0 + lo / 2), 0)                  # -Y cikis (halka kanaldan)
    s = g.cut(s, ri, ro)
    dt = d.get("detay")
    if not dt:
        return s
    # port duz yuzleri (d26, |y|>=r_duz) + G1/4 vida (duz yuzden iceri)
    pf, pv = dt["port_yuzleri"], dt["port_vida"]
    ry = pf["r_duz"]
    ext = rc - ry + 2.0
    for nm, sg in (("in_x", 1), ("out_x", -1)):
        px = w[nm]
        s = g.cut(s, g.move(g.box(pf["d"], ext, pf["d"]), px, sg * (ry + ext / 2), 0))
        s = g.cut(s, g.move(g.cyl(pv["d"] / 2, pv["derinlik"] + 1, "y", center=False), px, ry - pv["derinlik"] if sg > 0 else -ry - 1, 0))
    # uc-kol O-halka kanali (ISO 3601): su deligi cidarinda halka kanal, ic boru bozulmaz
    sz = dt["uc_kol_sizdirmazlik"]
    sx0, sx1 = sz["x"]
    s = g.cut(s, g.move(g.tube(sz["kanal_d"] / 2, w["bore_d"] / 2 - 0.5, sx1 - sx0, "x", center=False), sx0, 0, 0))
    # ayrim izi: kol d50 uzerinde uc arka yuzunde halka kesim
    ai = dt["ayrim_izi"]
    ax1 = ai["x"]
    ax0 = ax1 - ai["genislik"]
    s = g.cut(s, g.move(g.tube(r["d"] / 2 + 1.0, r["d"] / 2 - ai["derinlik"], ax1 - ax0, "x", center=False), ax0, 0, 0))
    return s
