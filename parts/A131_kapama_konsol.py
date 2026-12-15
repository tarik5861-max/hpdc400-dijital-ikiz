def build(d, G, g):
    # lokal orijin = A35 ekseni uzerinde, A35 flans montaj yuzu (x=0), +X arkaya. 2 mesnet bileziği + dikme + yatak plakasi (blok altinda degil, ustunde: blok bileziklere asili)
    # Detay (DESIGN ASSUMPTION): z=0 ayrim boslugu (yatay bolunmus bilezik) + 2xM12 ISO 4762 civata + ISO 4032 somun / bilezik.
    c = d["collar"]
    ro, ri, ln = c["od"] / 2, c["id"] / 2, c["len"]
    det = d.get("detay")
    s = []
    for x0 in c["x_starts"]:
        s.append(g.move(g.tube(ro, ri, ln, "x", center=False), x0, 0, 0))
        s.append(g.move(g.box(ln, c["web_y"], c["web_z1"] - c["web_z0"]), x0 + ln / 2, 0, (c["web_z0"] + c["web_z1"]) / 2))
    r = g.fuse(*s)
    if not det:
        return r
    ay, cv = det["ayrim"], det["civatalar"]
    cuts, adds = [], []
    for x0 in c["x_starts"]:
        cuts.append(g.move(g.box(ln, 2 * (ro + 1.0), ay["bosluk"]), x0 + ln / 2, 0, 0))
        xc = x0 + ln / 2
        for y in cv["y"]:
            zlo, zhi = cv["delik_z"]
            # gecis deligi (havsa tabanlarina 1 mm tasar), ust/alt havsa
            cuts.append(g.move(g.cyl(cv["delik_d"] / 2, zhi - zlo + 2.0, "z", center=False), xc, y, zlo - 1.0))
            cuts.append(g.move(g.cyl(cv["havsa_d"] / 2, 135.0 - cv["ust_oturma_z"], "z", center=False), xc, y, cv["ust_oturma_z"]))
            cuts.append(g.move(g.cyl(cv["havsa_d"] / 2, -cv["alt_oturma_z"] + 135.0, "z", center=False), xc, y, -135.0))
    r = g.cut(r, *cuts)
    b, sm, sf = cv["bas"], cv["somun"], cv["saft"]
    for x0 in c["x_starts"]:
        xc = x0 + ln / 2
        for y in cv["y"]:
            adds.append(g.move(g.cyl(sf["d"] / 2, sf["z"][1] - sf["z"][0], "z", center=False), xc, y, sf["z"][0]))
            hd = g.move(g.cyl(b["dk"] / 2, b["z"][1] - b["z"][0], "z", center=False), xc, y, b["z"][0])
            hd = g.cut(hd, g.move(g.cyl(b["s"] / 2, b["t"] + 1.0, "z", center=False), xc, y, b["z"][1] - b["t"]))
            adds.append(hd)
            adds.append(g.move(g.cyl(sm["e"] / 2, sm["z"][1] - sm["z"][0], "z", center=False), xc, y, sm["z"][0]))
    return g.fuse(r, *adds)
