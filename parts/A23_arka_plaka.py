def build(d, G, g):
    W, Hz, t = d["width_y"], d["height_z"], d["thickness"]
    s = g.move(g.box(t, W, Hz), t / 2, 0, 0)
    lg = d["toggle_lugs"]
    r = lg["end_radius"]
    lugs, pins = [], []
    for px, pz in lg["pin_center_local_xz"]:
        bx = -px  # px negatif: lug x px..0
        for y0, y1 in lg["y_ranges"]:
            ly, yc = y1 - y0, (y0 + y1) / 2
            lugs.append(g.move(g.box(bx, ly, 2 * r), px + bx / 2, yc, pz))
            lugs.append(g.move(g.cyl(r, ly, "y"), px, yc, pz))
            pins.append(g.move(g.cyl(lg["pin_hole_d"] / 2, ly + 2, "y"), px, yc, pz))
    s = g.fuse(s, *lugs)
    cuts = list(pins)
    tb = d["tie_bar_holes"]
    cuts += [g.move(g.cyl(tb["d"] / 2, t + 2, "x"), t / 2, y, z) for y, z in tb["centers_yz"]]
    ch = d["central_hole"]
    cuts.append(g.move(g.cyl(ch["d"] / 2, t + 2, "x"), t / 2, ch["center_yz"][0], ch["center_yz"][1]))
    s = g.cut(s, *cuts)
    # yan duvarlar (A23 ile tek parca dokum): profil XZ, Y boyunca ekstrude + kizak bossu - kizak yuvasi
    yd = d["yan_duvar"]
    kr, ky = yd["kizak_rayi"], yd["kizak_yuvasi"]
    ov = 1.0
    pts = [(-px, pz) for px, pz in yd["profil_xz_lokal"]]  # (y', z); rot z +90: X = px, Y = x'
    for sg in yd["taraflar_y_isaret"]:
        ya, yb = sorted((sg * yd["y_ic"], sg * yd["y_dis"]))
        wall = g.rot(g.polyprism(pts, ya, yb), "z", 90)
        bya, byb = sorted((sg * kr["y_range"][0], sg * kr["y_range"][1]))
        bx0, bx1 = kr["x_range_lokal"]
        bz0, bz1 = kr["z_range"]
        boss = g.move(g.box(bx1 - bx0, byb - bya, bz1 - bz0),
                      (bx0 + bx1) / 2, (bya + byb) / 2, (bz0 + bz1) / 2)
        s = g.fuse(s, wall, boss)
        # kizak yuvasi: on uc (x min) ve ic yan (|Y| min) acik
        sya, syb = sorted((sg * ky["y_range"][0], sg * ky["y_range"][1]))
        if sg > 0:
            sya -= ov
        else:
            syb += ov
        sx0, sx1 = ky["x_range_lokal"]
        sz0, sz1 = ky["z_range"]
        slot = g.move(g.box(sx1 - sx0 + ov, syb - sya, sz1 - sz0),
                      (sx0 - ov + sx1) / 2, (sya + syb) / 2, (sz0 + sz1) / 2)
        s = g.cut(s, slot)
    # cetvel (A187) montaj dis delikleri: duvar ic yuzunden +Y (duvarin icine), tap matkabi ~ 0.85 x M
    cm = yd["cetvel_montaji"]
    dm = float(cm["dis"].lstrip("M"))
    dp = cm["dis_derinlik"]
    for x, y, z in cm["dis_delikler_lokal"]:
        s = g.cut(s, g.move(g.cyl(0.85 * dm / 2, dp + ov, "y"), x, y + cm["taraf_y_isaret"] * (dp - ov) / 2, z))
    # yaglama nipelleri: once havsa cut, sonra itmeli rakor (tup delikli) fuse; uc yuzde
    for n in d["yaglama_nipelleri"]["liste"]:
        ax, sg, c = n["eksen"], n["yon"], list(n["konum_lokal"])
        i = "xyz".index(ax)
        cc = list(c)
        cc[i] = c[i] - sg * (n["havsa_derinlik"] - 1.0) / 2
        s = g.cut(s, g.move(g.cyl(n["havsa_d"] / 2, n["havsa_derinlik"] + 1.0, ax), *cc))
        cn = list(c)
        cn[i] = c[i] - sg * n["boy"] / 2
        s = g.fuse(s, g.move(g.tube(n["nipel_od"] / 2, n["d"] / 2, n["boy"], ax), *cn))
    return s
