"""STEP kabul testi (docs/superpowers/plans/2026-12-15-cad-dagitim-hatti.md, "Kabul testi").

Calistirma:  uv run --with pytest pytest -q checks/step_kabul.py
Bu surec OCP arka ucunda calisir; round-trip icin FreeCADCmd alt surec olarak cagrilir
(bulunamazsa test FAIL: FREECADCMD ayarla).
"""
from __future__ import annotations

import functools
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CAD = ROOT / "out" / "cad"
for _p in (ROOT / "tools", ROOT / "lib", ROOT / "assembly"):
    sys.path.insert(0, str(_p))
os.environ["HPDC_ASSEMBLE_LIB"] = "1"
os.environ.setdefault("HPDC_ROOT", str(ROOT))

import cad_gruplari as cg  # noqa: E402
import assemble  # noqa: E402
import geo  # noqa: E402

from OCP.BRepBndLib import BRepBndLib  # noqa: E402
from OCP.BRepCheck import BRepCheck_Analyzer  # noqa: E402
from OCP.BRepGProp import BRepGProp  # noqa: E402
from OCP.Bnd import Bnd_Box  # noqa: E402
from OCP.GProp import GProp_GProps  # noqa: E402
from OCP.IFSelect import IFSelect_RetDone  # noqa: E402
from OCP.STEPCAFControl import STEPCAFControl_Reader  # noqa: E402
from OCP.TCollection import TCollection_ExtendedString  # noqa: E402
from OCP.TDF import TDF_Label, TDF_LabelSequence  # noqa: E402
from OCP.TDataStd import TDataStd_Name  # noqa: E402
from OCP.TDocStd import TDocStd_Document  # noqa: E402
from OCP.TopAbs import TopAbs_SOLID  # noqa: E402
from OCP.TopExp import TopExp_Explorer  # noqa: E402
from OCP.TopLoc import TopLoc_Location  # noqa: E402
from OCP.XCAFApp import XCAFApp_Application  # noqa: E402
from OCP.XCAFDoc import XCAFDoc_DocumentTool  # noqa: E402

DOSYALAR = ["COMPLETE"] + list(cg.CAD_GRUPLARI)
TOL_POS = 0.01
TOL_MAT = 1e-6
# FreeCAD ve OCP arka uclari ayni geometride ~1e-5 hacim farki verir (ör. A128) -> goreli 1e-4
TOL_VOL_REL = 1e-4
TOL_VOL_ABS = 1.0
TOL_BBOX = 0.1


def ilk(farklar, n=int(os.environ.get("HPDC_FARK_N", "10"))):
    return f"{len(farklar)} fark:\n  " + "\n  ".join(farklar[:n])


# ------------------------------------------------------------------ geometri yardimcilari
def _solids(shape):
    ex = TopExp_Explorer(shape, TopAbs_SOLID)
    n = 0
    while ex.More():
        n += 1
        ex.Next()
    return n


def _bbox_opt(shape):
    b = Bnd_Box()
    BRepBndLib.AddOptimal_s(shape, b, False, False)
    if b.IsVoid():
        return None
    b.SetGap(0.0)
    p, q = b.CornerMin(), b.CornerMax()
    return [p.X(), p.Y(), p.Z(), q.X(), q.Y(), q.Z()]


def _vol(shape):
    p = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape, p)
    return p.Mass()


def _rmat(rot):
    """R = Rz*Ry*Rx (derece) -> 3x3 liste."""
    rx, ry, rz = (math.radians(a) for a in rot)
    cx, sx, cy, sy, cz, sz = math.cos(rx), math.sin(rx), math.cos(ry), math.sin(ry), math.cos(rz), math.sin(rz)
    Rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    Ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    Rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]

    def mm(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
    return mm(Rz, mm(Ry, Rx))


def _mat_fark(a, b):
    return max(abs(a[i][j] - b[i][j]) for i in range(3) for j in range(3))


def _pos_fark(a, b):
    return math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(3)))


# ------------------------------------------------------------------ kaynak beklentisi
@pytest.fixture(scope="module")
def kaynak():
    P, B = cg.load_params_bom(str(ROOT))
    insts = cg.instance_manifest(P, B)
    scripts, cache, beklenen = {}, {}, {}
    for inst in insts:
        pid = inst["pid"]
        key = (pid, json.dumps(inst["overrides"], sort_keys=True))
        if key not in cache:
            loc = assemble.build_part(pid, inst["script"], P, inst["overrides"])
            cache[key] = (loc, _solids(loc), geo.volume(loc))
        loc, ns, vol = cache[key]
        pos, rot = inst["pos"], inst.get("rot", [0, 0, 0])
        placed = geo.place(loc, pos, rot)
        beklenen[inst["name"]] = {
            "inst": inst, "solids": ns, "vol": vol, "bbox": _bbox_opt(placed),
            "pos": list(pos), "R": _rmat(rot),
        }
    bom_qty = sum(c["qty"] for _, c in assemble.leaves(B))
    return {"P": P, "B": B, "insts": insts, "exp": beklenen, "bom_qty": bom_qty}


def _beklenen_yapraklar(kaynak, x):
    """Dosya x icin beklenen {ad: (exp, zincir)}; zincir = en yakin ebeveynden koke."""
    out = {}
    for inst in kaynak["insts"]:
        if x != "COMPLETE" and inst["cad"] != x:
            continue
        zincir = [inst["ust_grup_adi"], cg.grup_ad(inst["cad"])]
        if x == "COMPLETE":
            zincir.append(cg.KOK_AD)
        out.setdefault(inst["name"], []).append((kaynak["exp"][inst["name"]], zincir))
    return out


# ------------------------------------------------------------------ STEP okuyucu (OCP XCAF)
def _ad(label):
    a = TDataStd_Name()
    if label.FindAttribute(TDataStd_Name.GetID_s(), a):
        return a.Get().ToExtString()
    return ""


def _loc_to(loc):
    t = loc.Transformation()
    m = [[t.Value(i, j) for j in (1, 2, 3)] for i in (1, 2, 3)]
    tr = t.TranslationPart()
    return [tr.X(), tr.Y(), tr.Z()], m, t.ScaleFactor()


@functools.lru_cache(maxsize=None)
def step_oku(x):
    path = CAD / cg.step_dosya(x)
    app = XCAFApp_Application.GetApplication_s()
    doc = TDocStd_Document(TCollection_ExtendedString("MDTV-XCAF"))
    app.InitDocument(doc)
    rd = STEPCAFControl_Reader()
    rd.SetNameMode(True)
    rd.SetColorMode(False)
    rd.SetLayerMode(False)
    assert rd.ReadFile(str(path)) == IFSelect_RetDone, f"STEP okunamadi: {path}"
    assert rd.Transfer(doc), f"STEP aktarilamadi: {path}"
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    roots = TDF_LabelSequence()
    st.GetFreeShapes(roots)
    sonuc = {"roots": [], "nodes": [], "leaves": []}

    def gez(ref, ad, zincir, loc):
        """ref: urun etiketi; zincir: ebeveyn adlari (en yakin ilk); loc: bu dugumun global TopLoc_Location."""
        comps = TDF_LabelSequence()
        if st.IsAssembly_s(ref):
            sonuc["nodes"].append((ad, zincir[0] if zincir else None))
            st.GetComponents_s(ref, comps)
            for i in range(1, comps.Length() + 1):
                c = comps.Value(i)
                rl = TDF_Label()
                st.GetReferredShape_s(c, rl)
                cl = st.GetLocation_s(c)
                urun = _ad(rl) or _ad(c)
                gez(rl, urun, [ad] + zincir, loc.Multiplied(cl))
        else:
            pos, mat, olcek = _loc_to(loc)
            sh = st.GetShape_s(ref)
            g = sh.Moved(loc)
            sonuc["leaves"].append({
                "name": ad, "nauo": "", "chain": zincir, "pos": pos, "mat": mat, "scale": olcek,
                "solids": _solids(g), "valid": bool(BRepCheck_Analyzer(g).IsValid()),
                "vol": _vol(g), "bbox": _bbox_opt(g),
            })

    for i in range(1, roots.Length() + 1):
        r = roots.Value(i)
        sonuc["roots"].append(_ad(r))
        gez(r, _ad(r), [], TopLoc_Location())
    return sonuc


# ------------------------------------------------------------------ FreeCADCmd round-trip
ADAYLAR = [
    "C:/Program Files/FreeCAD 1.0/bin/FreeCADCmd.exe",
    "C:/Program Files/FreeCAD 1.1/bin/FreeCADCmd.exe",
    "/opt/fc/bin/freecadcmd",
    "/usr/bin/freecadcmd",
    "/Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd",
]


def freecadcmd_bul():
    e = os.environ.get("FREECADCMD")
    if e and Path(e).exists():
        return e
    for n in ("FreeCADCmd", "freecadcmd"):
        w = shutil.which(n)
        if w:
            return w
    for a in ADAYLAR:
        if Path(a).exists():
            return a
    return None


@functools.lru_cache(maxsize=None)
def roundtrip(x):
    fc = freecadcmd_bul()
    assert fc, "FreeCADCmd bulunamadi: FREECADCMD ayarla"
    out = CAD / f"roundtrip_{cg.step_dosya(x)[:-5]}.json"
    if out.exists():
        out.unlink()
    env = dict(os.environ, HPDC_RT_STEP=str(CAD / cg.step_dosya(x)), HPDC_RT_OUT=str(out), HPDC_ROOT=str(ROOT))
    cp = subprocess.run(
        [fc, "-c", "exec(open('tools/fc_roundtrip.py').read())"],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=1800,
    )
    assert out.exists(), f"round-trip JSON uretilmedi (rc={cp.returncode})\n{cp.stdout[-800:]}\n{cp.stderr[-800:]}"
    return json.loads(out.read_text(encoding="utf-8"))


def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blok in iter(lambda: f.read(1 << 20), b""):
            h.update(blok)
    return h.hexdigest()


def _manifest():
    return json.loads((CAD / cg.MANIFEST).read_text(encoding="utf-8"))


# ------------------------------------------------------------------ testler
def test_0_izlenebilirlik(kaynak):
    farklar = []
    for x in DOSYALAR:
        if not (CAD / cg.step_dosya(x)).exists():
            farklar.append(f"eksik: {cg.step_dosya(x)}")
    for n in (cg.MASTER, cg.MANIFEST):
        if not (CAD / n).exists():
            farklar.append(f"eksik: {n}")
    assert not farklar, ilk(farklar)
    m = _manifest()
    guncel = cg.kaynak_sha(str(ROOT))
    man = m.get("kaynak_sha", {})
    eksik = sorted(set(guncel) - set(man))   # kaynakta var, manifestte yok (eklenen script)
    fazla = sorted(set(man) - set(guncel))   # manifestte var, kaynakta yok (silinen script)
    degisen = sorted(k for k in set(guncel) & set(man) if guncel[k] != man[k])
    if eksik:
        farklar.append(f"kaynak_sha manifestte EKSIK ({len(eksik)}): {eksik[:10]}")
    if fazla:
        farklar.append(f"kaynak_sha manifestte FAZLA ({len(fazla)}): {fazla[:10]}")
    if degisen:
        farklar.append(f"kaynak_sha DEGISEN ({len(degisen)}): {degisen[:10]}")
    for x in DOSYALAR:
        n = cg.step_dosya(x)
        if m.get("step_sha", {}).get(n) != _sha(CAD / n):
            farklar.append(f"step_sha {n}: manifestle uyusmuyor")
        bas = (CAD / n).read_bytes()[:20000].decode("latin-1")
        if "AUTOMOTIVE_DESIGN" not in bas:
            farklar.append(f"{n}: FILE_SCHEMA AUTOMOTIVE_DESIGN degil")
    try:
        cg.grup_eslemesi(kaynak["B"])
    except ValueError as e:
        farklar.append(f"grup_eslemesi: {e}")
    assert not farklar, ilk(farklar)


@pytest.mark.parametrize("x", DOSYALAR)
def test_1_sayi(x, kaynak):
    s = step_oku(x)
    n_inst = len(kaynak["insts"])
    farklar = []
    if x == "COMPLETE":
        assert len(s["leaves"]) == n_inst == kaynak["bom_qty"], (
            f"yaprak={len(s['leaves'])} params={n_inst} bom_qty={kaynak['bom_qty']}")
        # gruplar: birlesim = COMPLETE, kesisim bos
        kume = {g: [l["name"] for l in step_oku(g)["leaves"]] for g in cg.CAD_GRUPLARI}
        tum = [a for v in kume.values() for a in v]
        if len(tum) != len(set(tum)):
            farklar.append("gruplar arasi kesisim/cift ad var")
        if sorted(tum) != sorted(l["name"] for l in s["leaves"]):
            fa = set(tum) ^ {l["name"] for l in s["leaves"]}
            farklar.append(f"gruplarin birlesimi COMPLETE'e esit degil: {sorted(fa)[:10]}")
    else:
        man = _manifest()["gruplar"][x]["instances"]
        mad = sorted(i["name"] if isinstance(i, dict) else i for i in man)
        kad = sorted(i["name"] for i in kaynak["insts"] if i["cad"] == x)
        sad = sorted(l["name"] for l in s["leaves"])
        if sad != mad:
            farklar.append(f"STEP yapraklari != manifest ({len(sad)} vs {len(mad)}): {sorted(set(sad) ^ set(mad))[:10]}")
        if mad != kad:
            farklar.append(f"manifest != kaynak instance ({len(mad)} vs {len(kad)}): {sorted(set(mad) ^ set(kad))[:10]}")
    assert not farklar, ilk(farklar)


@pytest.mark.parametrize("x", DOSYALAR)
def test_2_konum(x, kaynak):
    s = step_oku(x)
    beklenen = _beklenen_yapraklar(kaynak, x)
    farklar = []
    for l in s["leaves"]:
        e = beklenen.get(l["name"])
        if not e:
            continue
        e = e[0][0]
        dp = _pos_fark(l["pos"], e["pos"])
        dm = _mat_fark(l["mat"], e["R"])
        if dp > TOL_POS or dm > TOL_MAT or abs(l["scale"] - 1) > 1e-9:
            farklar.append(f"{l['name']}: dpos={dp:.4g} dmat={dm:.3g} olcek={l['scale']:.6g}")
    assert not farklar, ilk(farklar)


@pytest.mark.parametrize("x", DOSYALAR)
def test_3_ad(x, kaynak):
    s = step_oku(x)
    beklenen = _beklenen_yapraklar(kaynak, x)
    farklar = []
    ad = [l["name"] for l in s["leaves"]]
    cift = sorted({a for a in ad if ad.count(a) > 1})
    if cift:
        farklar.append(f"cift ad: {cift[:10]}")
    eksik = sorted(set(beklenen) - set(ad))
    fazla = sorted(set(ad) - set(beklenen))
    if eksik:
        farklar.append(f"eksik ({len(eksik)}): {eksik[:10]}")
    if fazla:
        farklar.append(f"fazla ({len(fazla)}): {fazla[:10]}")
    kok = cg.KOK_AD if x == "COMPLETE" else cg.grup_ad(x)
    if s["roots"] != [kok]:
        farklar.append(f"kok {s['roots']} != [{kok}]")
    for l in s["leaves"]:
        e = beklenen.get(l["name"])
        if e and l["chain"] != e[0][1]:
            farklar.append(f"{l['name']}: zincir {l['chain']} != {e[0][1]}")
    assert not farklar, ilk(farklar)


@pytest.mark.parametrize("x", DOSYALAR)
def test_4_geometri(x, kaynak):
    s = step_oku(x)
    beklenen = _beklenen_yapraklar(kaynak, x)
    farklar = []
    for l in s["leaves"]:
        e = beklenen.get(l["name"])
        if not e:
            continue
        e = e[0][0]
        if not l["valid"]:
            farklar.append(f"{l['name']}: BRepCheck gecersiz")
        if l["solids"] != e["solids"]:
            farklar.append(f"{l['name']}: kati {l['solids']} != {e['solids']}")
        dv = abs(l["vol"] - e["vol"])
        if dv > max(TOL_VOL_ABS, TOL_VOL_REL * abs(e["vol"])):
            farklar.append(f"{l['name']}: hacim {l['vol']:.6g} != {e['vol']:.6g} (goreli {dv / max(abs(e['vol']), 1e-12):.2g})")
        if l["bbox"] is None or e["bbox"] is None:
            if (l["bbox"] is None) != (e["bbox"] is None):
                farklar.append(f"{l['name']}: bbox bos mu? STEP={l['bbox']} kaynak={e['bbox']}")
            continue
        db = max(abs(a - b) for a, b in zip(l["bbox"], e["bbox"]))
        if db > TOL_BBOX:
            farklar.append(f"{l['name']}: bbox max|d|={db:.4g}")
    assert not farklar, ilk(farklar)


@pytest.mark.parametrize("x", DOSYALAR)
def test_5_roundtrip(x, kaynak):
    rt = roundtrip(x)
    obj = rt["objects"]
    by_label = {}
    farklar = []
    for o in obj:
        if o["label"] in by_label:
            farklar.append(f"cift label: {o['label']}")
        by_label[o["label"]] = o
    beklenen = _beklenen_yapraklar(kaynak, x)
    feats = [o for o in obj if o["type"] == "Part::Feature"]
    cocuk = {}
    for o in feats:
        cocuk.setdefault(o["parent_label"], []).append(o)

    def zincir_of(p):
        z = []
        while p is not None and len(z) < 10:
            z.append(p)
            p = by_label.get(p, {}).get("parent_label")
        return z

    # FreeCAD, cok katili urunu (birden fazla solid) bir App::Part (etiket adi degisir) altinda
    # solid basina Part::Feature'a boler: ilk solid instance adini korur. Bu ice aktarma sapmasi
    # kabul edilir; instance = (tek Part::Feature) ya da (o App::Part'in tum Part::Feature'lari).
    inst, sayilan = {}, set()
    for o in feats:
        e = beklenen.get(o["label"])
        if not e:
            continue
        z = zincir_of(o["parent_label"])
        if z == e[0][1]:
            inst[o["label"]] = {"uyeler": [o], "yer": o, "zincir": z}
            sayilan.add(id(o))
        elif len(z) > 1 and z[1:] == e[0][1]:
            uy = cocuk[o["parent_label"]]
            inst[o["label"]] = {"uyeler": uy, "yer": by_label[o["parent_label"]], "zincir": z[1:]}
            sayilan.update(id(u) for u in uy)
        else:
            inst[o["label"]] = {"uyeler": [o], "yer": o, "zincir": z}
            sayilan.add(id(o))
    eksik = sorted(set(beklenen) - set(inst))
    fazla = sorted(o["label"] for o in feats if id(o) not in sayilan)
    if eksik:
        farklar.append(f"eksik ({len(eksik)}): {eksik[:10]}")
    if fazla:
        farklar.append(f"fazla ({len(fazla)}): {fazla[:10]}")
    for ad, r in inst.items():
        e, zincir = beklenen[ad][0]
        if r["zincir"] != zincir:
            farklar.append(f"{ad}: zincir {r['zincir']} != {zincir}")
        if len(r["uyeler"]) == 1:
            dp = _pos_fark(r["yer"]["pos"], e["pos"])
            dm = _mat_fark(r["yer"]["rotation"], e["R"])
            if dp > TOL_POS or dm > TOL_MAT:
                farklar.append(f"{ad}: dpos={dp:.4g} dmat={dm:.3g}")
        elif e["bbox"] is not None:   # cok katili: ice aktarici yerlesimi solidlere dagitir -> birlesik global bbox
            bb = [o["bbox"] for o in r["uyeler"]]
            u = [min(b[i] for b in bb) for i in range(3)] + [max(b[i] for b in bb) for i in range(3, 6)]
            db = max(abs(a - b) for a, b in zip(u, e["bbox"]))
            if db > TOL_BBOX:
                farklar.append(f"{ad}: cok katili birlesik bbox max|d|={db:.4g}")
        if not all(u["isValid"] for u in r["uyeler"]):
            farklar.append(f"{ad}: FreeCAD isValid=False")
        ks = sum(u["solids"] for u in r["uyeler"])
        if ks != e["solids"]:
            farklar.append(f"{ad}: kati {ks} != {e['solids']}")
        hv = sum(u["volume"] for u in r["uyeler"])
        if abs(hv - e["vol"]) > max(TOL_VOL_ABS, TOL_VOL_REL * abs(e["vol"])):
            farklar.append(f"{ad}: hacim {hv:.6g} != {e['vol']:.6g}")
    assert not farklar, ilk(farklar)


def _fc_calistir(cikti, **ek):
    fc = freecadcmd_bul()
    assert fc, "FreeCADCmd bulunamadi: FREECADCMD ayarla"
    if cikti.exists():
        cikti.unlink()
    env = dict(os.environ, HPDC_RT_OUT=str(cikti), HPDC_ROOT=str(ROOT), **ek)
    cp = subprocess.run([fc, "-c", "exec(open('tools/fc_roundtrip.py').read())"],
                        cwd=ROOT, env=env, capture_output=True, text=True, timeout=1800)
    assert cikti.exists(), f"JSON uretilmedi (rc={cp.returncode})\n{cp.stdout[-800:]}\n{cp.stderr[-800:]}"
    return json.loads(cikti.read_text(encoding="utf-8"))


def test_6_master_fcstd(kaynak):
    """MASTER.FCStd yeniden acilinca: 301 Part::Feature, ad, zincir, konum, isValid, hacim, ozellikler."""
    rt = _fc_calistir(CAD / "roundtrip_HPDC_M4_MASTER.json", HPDC_RT_FCSTD=str(CAD / cg.MASTER))
    obj = rt["objects"]
    by_label = {o["label"]: o for o in obj}
    feats = [o for o in obj if o["type"] == "Part::Feature"]
    farklar = []
    if len(feats) != len(kaynak["insts"]):
        farklar.append(f"Part::Feature sayisi {len(feats)} != {len(kaynak['insts'])}")
    ad = [o["label"] for o in feats]
    cift = sorted({a for a in ad if ad.count(a) > 1})
    if cift:
        farklar.append(f"cift ad: {cift[:10]}")
    beklenen = {i["name"]: i for i in kaynak["insts"]}
    if set(ad) != set(beklenen):
        farklar.append(f"eksik: {sorted(set(beklenen) - set(ad))[:10]} fazla: {sorted(set(ad) - set(beklenen))[:10]}")
    for o in feats:
        inst = beklenen.get(o["label"])
        if not inst:
            continue
        e = kaynak["exp"][o["label"]]
        z, p = [], o["parent_label"]
        while p is not None and len(z) < 10:
            z.append(p)
            p = by_label.get(p, {}).get("parent_label")
        zb = [inst["ust_grup_adi"], cg.grup_ad(inst["cad"]), cg.KOK_AD]
        if z != zb:
            farklar.append(f"{o['label']}: zincir {z} != {zb}")
        dp, dm = _pos_fark(o["pos"], e["pos"]), _mat_fark(o["rotation"], e["R"])
        if dp > TOL_POS or dm > TOL_MAT:
            farklar.append(f"{o['label']}: dpos={dp:.4g} dmat={dm:.3g}")
        if not o["isValid"]:
            farklar.append(f"{o['label']}: isValid=False")
        if abs(o["volume"] - e["vol"]) > max(TOL_VOL_ABS, TOL_VOL_REL * abs(e["vol"])):
            farklar.append(f"{o['label']}: hacim {o['volume']:.6g} != {e['vol']:.6g}")
        pr = o.get("props", {})
        for k, v in (("PartID", inst["pid"]), ("CadGrup", inst["cad"]), ("UstGrup", inst["ust_grup_adi"])):
            if pr.get(k) != v:
                farklar.append(f"{o['label']}: {k} {pr.get(k)!r} != {v!r}")
    assert not farklar, ilk(farklar)
