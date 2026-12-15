def build(d, G, g):
    # lokal orijin = kartus govde ucu yuzu merkezi, bobin +Y yonunde; DIN konnektor +Z
    # Detay (DESIGN ASSUMPTION): bobin + somun, DIN EN 175301-803 Form A konnektor (vida yuvasi) + M16x1.5 kablo rakoru.
    c, k = d["coil"], d["connector"]
    det = d.get("detay")
    if not det:
        return g.fuse(g.cyl(c["d"] / 2, c["len"], "y", center=False),
                      g.move(g.box(k["size_x"], k["size_y"], k["size_z"]), 0, k["y_center"], c["d"] / 2 + k["size_z"] / 2 - 2))
    bo, so = det["bobin"], det["somun"]
    zc = c["d"] / 2 + k["size_z"] / 2 - 2
    s = [g.move(g.cyl(bo["d"] / 2, bo["y"][1] - bo["y"][0], "y", center=False), 0, bo["y"][0], 0),
         g.move(g.cyl(so["d"] / 2, so["y"][1] - so["y"][0] + 0.1, "y", center=False), 0, so["y"][0] - 0.1, 0),
         g.move(g.box(k["size_x"], k["size_y"], k["size_z"]), 0, k["y_center"], zc)]
    kr = det["konnektor"]["kablo_rakoru"]
    # rakor kutu +Y yuzunden 0.1 gomulu; bobin ustune 0.1 gomulu (teget yuzey olmasin)
    s.append(g.move(g.cyl(kr["d"] / 2, kr["y"][1] - kr["y"][0], "y", center=False), 0, kr["y"][0], zc - 0.1))
    r = g.fuse(*s)
    cuts = []
    ic = so["ic_tup"]
    ey = so["y"][1]
    cuts.append(g.move(g.cyl(ic["d"] / 2, ic["iz_derinlik"] + 1.0, "y", center=False), 0, ey - ic["iz_derinlik"], 0))
    v = det["konnektor"]["vida"]
    ztop = zc + k["size_z"] / 2
    cuts.append(g.move(g.cyl(v["d"] / 2, v["derinlik"] + 1.0, "z", center=False), 0, k["y_center"], ztop - v["derinlik"]))
    return g.cut(r, *cuts)
