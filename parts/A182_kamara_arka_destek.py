# A182 Kamara (A51) arka destegi: eyer + dikme + taban plakasi; A11 ust yuzune dayanir (ikiz_tasarim varsayimi)
# Lokal orijin: vurus ekseni (y=0, z=z_sel), x global. bottom_local_z TURETILMIS (assemble.resolve_shot): frame_top_z - z_sel.
def _hex(g, e, h, axis, c):
    """Altigen prizma (kose capi e, boy h), ekseni axis, merkezi c=(x,y,z)."""
    import math
    pts = [((e / 2) * math.cos(math.radians(60 * i)), (e / 2) * math.sin(math.radians(60 * i))) for i in range(6)]
    s = g.polyprism(pts, -h / 2, h / 2)          # eksen x
    if axis == "y":
        s = g.rot(s, "z", 90)
    elif axis == "z":
        s = g.rot(s, "y", -90)
    return g.move(s, *c)


def build(d, G, g):
    x0, x1 = d["cradle_x"]
    px0, px1 = d["pillar_x"]
    fx0, fx1 = d["foot_x"]
    zb = d["bottom_local_z"]
    cz0, cz1 = d["cradle_z"]
    cy, py, fy, ft = d["cradle_half_y"], d["pillar_half_y"], d["foot_half_y"], d["foot_t"]
    rs = d["sleeve_r"] + d["seat_gap"]
    cradle = g.move(g.box(x1 - x0, 2 * cy, cz1 - cz0), (x0 + x1) / 2, 0, (cz0 + cz1) / 2)
    cradle = g.cut(cradle, g.move(g.cyl(rs, (x1 - x0) + 2, "x"), (x0 + x1) / 2, 0, 0))
    pillar = g.move(g.box(px1 - px0, 2 * py, cz0 - (zb + ft) + 2), (px0 + px1) / 2, 0, ((zb + ft) + cz0) / 2 - 1)
    foot = g.move(g.box(fx1 - fx0, 2 * fy, ft), (fx0 + fx1) / 2, 0, zb + ft / 2)
    parts = [cradle, pillar, foot]
    ak = d.get("detay", {}).get("ankraj")
    if ak:   # 2x ISO 4017 M12 + ISO 7089 pul (taban ustunde, saft cizilmez)
        zt = zb + ft
        p0, p1 = ak["pul_z_rel_taban_ustu"]
        h0, h1 = ak["bas_z_rel_taban_ustu"]
        for y in ak["y"]:
            pul = g.tube(ak["pul"]["d2"] / 2, ak["pul"]["d1"] / 2, p1 - p0, "z")
            parts.append(g.move(pul, ak["x"], y, zt + (p0 + p1) / 2))
            parts.append(_hex(g, ak["e"], h1 - h0, "z", (ak["x"], y, zt + (h0 + h1) / 2)))
    return g.fuse(*parts)
