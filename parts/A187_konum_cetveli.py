def build(d, G, g):
    def bx(x, y, z):
        return g.move(g.box(x[1] - x[0], y[1] - y[0], z[1] - z[0]),
                      (x[0] + x[1]) / 2, (y[0] + y[1]) / 2, (z[0] + z[1]) / 2)

    p, kf, kn, kl = d["profil"], d["kafa"], d["konnektor"], d["kelepceler"]
    parts = [bx(p["x"], p["y"], p["z"]), bx(kf["x"], kf["y"], kf["z"])]
    # M12 konnektor: eksenel (-X), kafa on yuzunde
    kx0, kx1 = kn["x"]
    parts.append(g.move(g.cyl(kn["d"] / 2, kx1 - kx0, "x"), (kx0 + kx1) / 2, kn["eksen_yz"][0], kn["eksen_yz"][1]))
    # 3 kelepce (iki z bandi) + kelepce basina 2 x M8 DIN 912 (govde kelepce icinde, kafa dis yuzde, 0.1 mm gomme)
    dm = float(kl["civata"].split("x")[0].replace("M", ""))
    hk = dm  # DIN 912 kafa yuksekligi; kafa capi 1.625 M, kelepce bandi genisligiyle sinirli (bbox)
    hd = min(1.625 * dm, min(b[1] - b[0] for b in kl["z_bantlari"]))
    y0, y1 = kl["y"]
    sink = 0.1
    for xc in kl["x_merkez"]:
        xr = (xc - kl["genislik_x"] / 2, xc + kl["genislik_x"] / 2)
        for z0, z1 in kl["z_bantlari"]:
            parts.append(bx(xr, kl["y"], (z0, z1)))
            zc = (z0 + z1) / 2
            parts.append(g.move(g.cyl(hd / 2, hk + sink, "y"), xc, y0 - (hk - sink) / 2, zc))
    return g.fuse(*parts)
