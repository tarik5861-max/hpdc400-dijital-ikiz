import math


def build(d, G, g):
    # lokal orijin = blok merkezi; x/y/z ekseni global ile paralel. Portlar +X (arka) yuzunde, valfler +-Y yuzlerinde.
    # Detay (DESIGN ASSUMPTION): ISO 7368 NG16 kartus bosluklari + ic kanallar + DIN 908 tapalar (dims.detay).
    b, p = d["block"], d["ports"]
    L, W, H = b["len_x"], b["width_y"], b["height_z"]
    s = [g.box(L, W, H)]
    for y, z in p["yz"]:  # P/T/A/B kisa tapali stub (+X yuzu)
        s.append(g.move(g.cyl(p["stub_d"] / 2, p["stub_len"], "x", center=False), L / 2, y, z))
    m = p["gauge_port"]   # PT1/manometre portu: ust yuz
    s.append(g.move(g.cyl(m["d"] / 2, m["len"], "z", center=False), m["x"], m["y"], H / 2))
    r = g.fuse(*s)
    for e in p["ek_portlar"]["liste"]:  # A2/B2: -Y yuzunde flush delik; Pi: +X yuzunde stub
        x, y, z = e["konum_lokal"]
        if e["tip"] == "stub":
            r = g.fuse(r, g.move(g.cyl(e["d"] / 2, e["stub_len"], "x", center=False), x, y, z))
        else:
            r = g.cut(r, g.move(g.cyl(e["d"] / 2, e["derinlik"], "y", center=False), x, y, z))

    det = d.get("detay")
    if not det:
        return r
    AX = {"X": 0, "Y": 1, "Z": 2}
    AXN = "xyz"

    def axcyl(rad, surf, ax, sign, d0, d1, ext=0.0):
        # yuzey noktasi 'surf'ten, yuz normali = sign*ax, ice dogru d0..d1 derinlik arasi silindir (d0<0 -> disa tasar)
        lo = surf[ax] - d1 if sign > 0 else surf[ax] + d0
        c = g.cyl(rad, d1 - d0, AXN[ax], center=False)
        pos = list(surf)
        pos[ax] = lo
        return g.move(c, *pos)

    # 1) Kartus bosluklari
    cuts = []
    for k in det["kartus_bosluklari"]["liste"]:
        ag = k["agiz"]
        sy = -k["eksen_ice"][1]  # yuz normali (disa)
        cuts.append(axcyl(k["D1"] / 2, ag, 1, sy, -1.0, k["t1"]))
        cuts.append(axcyl(k["D2"] / 2, ag, 1, sy, k["t1"] - 0.5, k["t"]))
        cv = k["civata_delikleri"]
        for ox, oz in cv["ofset_xz"]:
            cuts.append(axcyl(cv["d"] / 2, (ag[0] + ox, ag[1], ag[2] + oz), 1, sy, -1.0, cv["derinlik"]))
    r = g.cut(r, *cuts)

    # 2) Kanallar (egik_delik formulu); tapali kanallar yuzeyden L ice basliyor
    tap = {t["kanal"]: t for t in det["tapalar"]["liste"]}
    ch = []
    for k in det["kanallar"]["liste"]:
        p0, p1 = list(map(float, k["p0"])), list(map(float, k["p1"]))
        dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
        Ln = math.sqrt(dx * dx + dy * dy + dz * dz)
        if k["ad"] in tap:
            sk = tap[k["ad"]]["L"]
            p0 = [p0[0] + dx / Ln * sk, p0[1] + dy / Ln * sk, p0[2] + dz / Ln * sk]
            dx, dy, dz = p1[0] - p0[0], p1[1] - p0[1], p1[2] - p0[2]
            Ln = math.sqrt(dx * dx + dy * dy + dz * dz)
        c = g.cyl(k["d"] / 2, Ln, "x", center=False)
        c = g.rot(c, "y", -math.degrees(math.asin(dz / Ln)))
        c = g.rot(c, "z", math.degrees(math.atan2(dy, dx)))
        ch.append(g.move(c, *p0))
    r = g.cut(r, *ch)

    # 3) DIN 908 tapalar: havsa (d=dk+1, 0.6 derin) kesilir, icine yaka (d=dk, 0.5 yuksek, ust 0.1 asagida) doldurulur
    plugs = []
    cbs = []
    for t in det["tapalar"]["liste"]:
        sign = 1 if t["yuz"][0] == "+" else -1
        ax = AX[t["yuz"][1]]
        cbs.append(axcyl((t["dk"] + 1) / 2, t["konum"], ax, sign, -1.0, 0.6))
        plugs.append(axcyl(t["dk"] / 2, t["konum"], ax, sign, 0.1, 0.6 + 0.1))  # 0.1 gomulu oturma (kati icine)
    r = g.cut(r, *cbs)
    r = g.fuse(r, *plugs)
    return r
