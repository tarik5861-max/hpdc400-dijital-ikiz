import math


def build(d, G, g):
    # lokal orijin: vurus ekseni yuksekligi, x/y = vericinin ekseni; taban z = z_off (instance bazli)
    z = d["z_off"]
    pr = d.get("detay", {}).get("profil_z_rel_z_off")
    if not pr:
        hx = g.move(g.cyl(d["hex_d"] / 2, d["hex_h"], "z"), 0, 0, z + d["hex_h"] / 2)
        bd = g.move(g.cyl(d["d"] / 2, d["h"] - d["hex_h"], "z"), 0, 0, z + d["hex_h"] + (d["h"] - d["hex_h"]) / 2)
        return g.fuse(hx, bd)

    def zc(dia, z0, z1):
        return g.move(g.cyl(dia / 2, z1 - z0, "z", center=False), 0, 0, z + z0)

    parts = [zc(pr["conta"]["d"], *pr["conta"]["z"])]
    ah = pr["altigen"]
    R = ah["e"] / 2
    # DIN 3869/SW altigen: YZ duzleminde (u,v) altigen, X boyunca prizma; Y ekseni -90 ile Z'ye yatirilir
    # -> v -> -x : koseler x ekseninde (kose_ekseni = x)
    pts = [(R * math.cos(math.radians(90 + 60 * k)), R * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
    hz0, hz1 = ah["z"]
    hexs = g.rot(g.polyprism(pts, 0, hz1 - hz0), "y", -90)
    parts.append(g.move(hexs, 0, 0, z + hz0))
    parts.append(zc(pr["govde"]["d"], *pr["govde"]["z"]))
    mk = pr["m12_konnektor"]
    parts.append(zc(mk["d"], *mk["z"]))
    parts.append(zc(mk["tirtil"]["d"], *mk["tirtil"]["z"]))
    pd = d["detay"].get("proses_dis")
    if pd and d.get("proses_dis_ciz"):
        parts.append(zc(pd["d"], *pd["z"]))
    return g.fuse(*parts)
