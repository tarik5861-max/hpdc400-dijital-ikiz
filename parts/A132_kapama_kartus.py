def build(d, G, g):
    # lokal orijin = blok yuzu merkezi, govde +Y yonunde (flans y 0..t, gövde t..t+len)
    # Detay (DESIGN ASSUMPTION): blok icine giren kartus govdesi (eklenti) + O-halka kanali + 4xM6 ISO 4762 kapak civatasi.
    f, b = d["flange"], d["body"]
    s = [g.move(g.box(f["size_xz"], f["t"], f["size_xz"]), 0, f["t"] / 2, 0),
         g.move(g.cyl(b["d"] / 2, b["len"], "y", center=False), 0, f["t"], 0)]
    det = d.get("detay")
    if not det:
        return g.fuse(*s)
    e = det["eklenti"]
    kd = e["kademeler"]
    for i, k in enumerate(kd):
        y0, y1 = k["y"]
        # ilk kademe flansa 1 mm, sonrakiler onceki kademeye 0.5 mm girer (teget/ortak yuz yok)
        y1e = y1 + (1.0 if i == 0 else 0.5)
        s.append(g.move(g.cyl(k["d"] / 2, y1e - y0, "y", center=False), 0, y0, 0))
    r = g.fuse(*s)
    og = e["oring_kanali"]
    ro = kd[0]["d"] / 2 + 1.0
    r = g.cut(r, g.move(g.tube(ro, og["d_dip"] / 2, og["y"][1] - og["y"][0], "y", center=False), 0, og["y"][0], 0))
    cv = det["civatalar"]
    y0, y1 = cv["bas_y"]
    heads = []
    sock = []
    for ox, oz in cv["ofset_xz"]:
        heads.append(g.move(g.cyl(cv["dk"] / 2, cv["k"], "y", center=False), ox, y0, oz))
        sock.append(g.move(g.cyl(cv["s"] / 2, cv["t"] + 1.0, "y", center=False), ox, y1 - cv["t"], oz))
    r = g.fuse(r, *heads)
    r = g.cut(r, *sock)
    return r
