def build(d, G, g):
    h = d["hub"]; t = d["tongue"]; ph = d["pin_D_holes"]
    s = g.fuse(g.box(h["len_x"], h["width_y"], h["height_z"]),
               g.box(t["len_x"], t["width_y"], t["height_z"]))
    for c in ph["centers_local_xz"]:
        s = g.cut(s, g.move(g.cyl(ph["d"] / 2, t["width_y"] + 2, "y"), c[0], 0, c[1]))

    k = d["kanat"]

    def bx(r, sg):
        """[min,max] kutusi (x,y,z) -> box; y, sg ile aynalanir."""
        (x0, x1), (y0, y1), (z0, z1) = r["x"], r["y"], r["z"]
        ya, yb = sorted((sg * y0, sg * y1))
        return g.move(g.box(x1 - x0, yb - ya, z1 - z0), (x0 + x1) / 2, (ya + yb) / 2, (z0 + z1) / 2)

    br = k["bronz_plakalar"]
    wings = []
    for sg in k["taraflar_y_isaret"]:
        wings += [bx(k["kok_blogu"], sg), bx(k["kol"], sg), bx(k["pabuc_govdesi"], sg),
                  bx(br["alt"], sg), bx(br["ust"], sg), bx(br["yan"], sg), bx(k["ayar_simi"], sg)]
    ct = k["cetvel_tasiyici"]
    sg = ct["taraf_y_isaret"]
    for n in ("dikey_kol", "kopru", "miknatis_tutucu", "miknatis"):
        wings.append(bx(ct[n], sg))
    return g.fuse(s, *wings)
