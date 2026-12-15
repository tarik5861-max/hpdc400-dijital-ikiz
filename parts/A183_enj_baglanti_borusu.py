# A183 Enjeksiyon unitesi sert baglanti borulari (A54 B -> A65 B, A55 PA -> A65 PA); ikiz_tasarim varsayimi.
# Lokal orijin: x/y global, z vurus ekseni (pos = [0, 0, z_sel]); A54/A55/A65 ile vurus konumunda birlikte kayar.
# Instance anahtari "hat" -> d["hatlar"][hat]: od, id, pts (ortogonal polyline, lokal), flanslar [bas, son]:
#   {"t": kalinlik (hat icine dogru), "boy": [a, b] = eksene dik iki eksen (xyz sirasiyla, eksen haric)}.
# Dirsek = iki dik silindirin kosede od/2 uzatilmasi (A160 ile ayni temsil); ic kanal id/2.
import math

AXES = "xyz"
TEGET_PAY = 0.05   # ccivata basi dis capi flans yan yuzune teget olmasin (kozmetik)
GOMME = 0.1        # bas oturma yuzeyine gomulu (civata_modeli kurali)


def _hex(g, e, lo, hi, k, c):
    """Altigen prizma (kose capi e), eksen k, lo..hi, diger eksenlerde merkez c."""
    r = e / 2.0
    pts = [(r * math.cos(math.radians(60 * i)), r * math.sin(math.radians(60 * i))) for i in range(6)]
    s = g.polyprism(pts, 0, hi - lo)
    if k == 1:
        s = g.rot(s, "z", 90)
    elif k == 2:
        s = g.rot(s, "y", -90)
    c = list(c)
    c[k] = lo
    return g.move(s, *c)


def _flans_ofsetleri(p, k, ofs):
    oth = [j for j in range(3) if j != k]
    out = []
    for a, b in ofs:
        c = list(p)
        c[oth[0]] += a
        c[oth[1]] += b
        out.append(c)
    return out

# Dirsek uc uzatma orani: tam r uzatma komsu silindire teget olup BRep reload sonrasi gecersiz sonuc veriyordu;
# K<1 -> uc yuzu komsu silindiri enine keser (teget yok), birlestirme sirasindan bagimsiz.
KORNER_K = 0.5


def _axis(a, b):
    diff = [b[i] - a[i] for i in range(3)]
    k = max(range(3), key=lambda i: abs(diff[i]))
    return k, (1 if diff[k] > 0 else -1)


def build(d, G, g):
    h = d["hatlar"][d["hat"]]
    pts = h["pts"]
    ro, ri, ap = h["od"] / 2.0, h["id"] / 2.0, d["acik_pay"]
    n = len(pts) - 1
    out, bore = [], []
    for i in range(n):
        a, b = pts[i], pts[i + 1]
        k, s = _axis(a, b)
        lo, hi = sorted((a[k], b[k]))
        blo, bhi = lo, hi
        if i > 0:
            if s > 0: lo -= ro * KORNER_K; blo -= ri * KORNER_K
            else: hi += ro * KORNER_K; bhi += ri * KORNER_K
        if i < n - 1:
            if s > 0: hi += ro * KORNER_K; bhi += ri * KORNER_K
            else: lo -= ro * KORNER_K; blo -= ri * KORNER_K
        if i == 0:
            if s > 0: blo -= ap
            else: bhi += ap
        if i == n - 1:
            if s > 0: bhi += ap
            else: blo -= ap
        c = list(a); c[k] = lo
        out.append(g.move(g.cyl(ro, hi - lo, AXES[k], center=False), *c))
        c = list(a); c[k] = blo
        bore.append(g.move(g.cyl(ri, bhi - blo, AXES[k], center=False), *c))
    for (p, q), f in zip(((pts[0], pts[1]), (pts[-1], pts[-2])), h["flanslar"]):
        k, s = _axis(p, q)
        t = f["t"]
        size = [0.0, 0.0, 0.0]
        size[k] = t
        oth = [j for j in range(3) if j != k]
        size[oth[0]], size[oth[1]] = f["boy"]
        c = list(p); c[k] = p[k] + s * t / 2.0
        out.append(g.move(g.box(*size), *c))
        cb = list(p); cb[k] = p[k] - s * ap
        bore.append(g.move(g.cyl(ri, t + 2 * ap, AXES[k], center=False), *[cb[j] if j != k else min(p[k] - s * ap, p[k] + s * (t + ap)) for j in range(3)]))
    det = d.get("detay", {}).get(d["hat"], {})
    if "delikler" in det:   # PA: ara flansta 4 gecis deligi (tum flans yigini boyunca)
        dl = det["delikler"]
        k, s = _axis(pts[0], pts[-1])
        lo, hi = sorted((pts[0][k], pts[-1][k]))
        for c in _flans_ofsetleri(pts[0], k, dl["ofset_kesit"]):
            c[k] = lo - ap
            bore.append(g.move(g.cyl(dl["d"] / 2.0, hi - lo + 2 * ap, AXES[k], center=False), *c))
    body = g.cut(g.fuse(*out), g.fuse(*bore))
    if "civata" in det:     # B: her uc flansina 4 adet ISO 4762 bas (flansin boru tarafi yuzunde)
        cv = det["civata"]
        ec = cv["s"] / math.cos(math.radians(30))
        heads = []
        for (p, q), f in zip(((pts[0], pts[1]), (pts[-1], pts[-2])), h["flanslar"]):
            k, s = _axis(p, q)
            a = p[k] + s * (f["t"] - GOMME)
            b = p[k] + s * (f["t"] + cv["k"])
            lo, hi = sorted((a, b))
            for c in _flans_ofsetleri(p, k, cv["ofset_kesit"]):
                c[k] = lo
                hd = g.move(g.cyl(cv["dk"] / 2.0 - TEGET_PAY, hi - lo, AXES[k], center=False), *c)
                cc = [c[j] if j != k else 0.0 for j in range(3)]
                hd = g.cut(hd, _hex(g, ec, hi - cv["t"], hi + 1, k, cc))
                heads.append(hd)
        body = g.fuse(body, *heads)
    return body
