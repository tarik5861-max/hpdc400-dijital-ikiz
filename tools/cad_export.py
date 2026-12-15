"""cad_export.py - FreeCADCmd icinde: freecadcmd -c "exec(open('tools/cad_export.py').read())"
Uretir: out/cad/ MASTER.FCStd, COMPLETE.STEP, 5 grup STEP, manifest.json (AP214IS)."""
import os, sys, json, time, datetime, hashlib

_t0 = time.time()
ROOT = os.environ.get("HPDC_ROOT") or os.getcwd()
if not os.path.exists(os.path.join(ROOT, "assembly", "assemble.py")):
    raise RuntimeError(f"ROOT gecersiz (assembly/assemble.py yok): {ROOT}")
os.environ["HPDC_ASSEMBLE_LIB"] = "1"
os.environ["HPDC_ROOT"] = ROOT
for _p in (os.path.join(ROOT, "assembly"), os.path.join(ROOT, "lib"), os.path.join(ROOT, "tools")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
for _m in ("geo", "assemble", "cad_gruplari"):
    sys.modules.pop(_m, None)

import FreeCAD as App
import Import
import assemble
import cad_gruplari as cg

App.ParamGet("User parameter:BaseApp/Preferences/Mod/Import").SetString("Scheme", "AP214IS")

OUT = os.path.join(ROOT, "out", "cad")
os.makedirs(OUT, exist_ok=True)

P, B = assemble.load_params()
insts = cg.instance_manifest(P, B)
esle = cg.grup_eslemesi(B)

doc = App.newDocument("HPDC_M4_MASTER")


def mk_part(name, label):
    o = doc.addObject("App::Part", name)
    o.Label = label
    return o


kok = mk_part("HPDC_M4_COMPLETE", cg.KOK_AD)
cad_obj = {}
for cad in cg.CAD_SIRA:
    o = mk_part(cg.grup_ad(cad), cg.grup_ad(cad))
    kok.addObject(o)
    cad_obj[cad] = o
ust_obj = {}
for grp in B["tree"]:
    ad = cg.ust_grup_adi(grp)
    o = mk_part(ad, ad)
    cad_obj[esle[grp["id"]]].addObject(o)
    ust_obj[grp["id"]] = o

def _gomulu(shp):
    """Sekil Placement'ini geometriye gom (transformShape copy=True); sonuc Placement'i birim."""
    s2 = shp.copy()
    pl = s2.Placement
    s2.Placement = App.Placement()
    if not pl.isIdentity():
        s2.transformShape(pl.toMatrix(), True)
    return s2


cache = {}
yerel_hata = []
yerel_ok = 0
gecersiz = []
hacim = {}  # instance adi -> yerel hacim mm3
for k, it in enumerate(insts):
    key = (it["pid"], json.dumps(it["overrides"], sort_keys=True))
    if key not in cache:
        shp = assemble.build_part(it["pid"], it["script"], P, it["overrides"])
        cache[key] = shp
    shp = cache[key]
    if not shp.isValid():
        gecersiz.append(it["name"])
    o = doc.addObject("Part::Feature", "I%03d_%s" % (k, cg.ascii_ad(it["name"])))
    o.Shape = _gomulu(shp)
    _g = shp.BoundBox
    _l = o.Shape.BoundBox
    if (not o.Shape.Placement.isIdentity()) or max(abs(a - b) for a, b in zip(
            (_g.XMin, _g.YMin, _g.ZMin, _g.XMax, _g.YMax, _g.ZMax),
            (_l.XMin, _l.YMin, _l.ZMin, _l.XMax, _l.YMax, _l.ZMax))) > 1e-6:
        yerel_hata.append(it["name"])
    else:
        yerel_ok += 1
    rx, ry, rz = it["rot"]
    o.Placement = App.Placement(App.Vector(*it["pos"]), App.Rotation(rz, ry, rx))
    o.Label = it["name"]
    for pn, v in (("PartID", it["pid"]), ("AdTR", it["ad_tr"]), ("AdEN", it["ad_en"]),
                  ("Islev", it["islev"]), ("CadGrup", it["cad"]), ("UstGrup", it["ust_grup_adi"])):
        o.addProperty("App::PropertyString", pn, "HPDC")
        setattr(o, pn, v)
    ust_obj[it["ust_grup"]].addObject(o)
    hacim[it["name"]] = shp.Volume
    if o.Label != it["name"]:
        raise RuntimeError(f"Label cakismasi: {it['name']} -> {o.Label}")

doc.recompute()
etiketler = [o.Label for o in doc.Objects if o.TypeId == "Part::Feature"]
if sorted(etiketler) != sorted(i["name"] for i in insts):
    raise RuntimeError("Part::Feature etiketleri instance adlariyla ayni degil (cakisma?)")
doc.saveAs(os.path.join(OUT, cg.MASTER))

dosyalar = {}
p = os.path.join(OUT, cg.step_dosya("COMPLETE"))
Import.export([kok], p)
dosyalar[cg.step_dosya("COMPLETE")] = p
for cad in cg.CAD_SIRA:
    p = os.path.join(OUT, cg.step_dosya(cad))
    Import.export([cad_obj[cad]], p)
    dosyalar[cg.step_dosya(cad)] = p


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


gruplar = {}
for cad in cg.CAD_SIRA:
    ii = [i for i in insts if i["cad"] == cad]
    gruplar[cad] = {
        "ust_gruplar": [cg.ust_grup_adi(g) for g in B["tree"] if esle[g["id"]] == cad],
        "instance_sayisi": len(ii),
        "hacim_m3": sum(hacim[i["name"]] for i in ii) / 1e9,
        "instances": [i["name"] for i in ii],
    }
toplam_hacim = sum(g["hacim_m3"] for g in gruplar.values())

ELK = ["sens\u00f6r", "sensor", "solenoid", "bobin", "motor", "enkoder", "encoder", "anahtar", "pano",
       "lamba", "buton", "acil", "limit", "hmi", "operat\u00f6r kutusu", "operator kutusu", "operat\u00f6r", "operator"]





disarida = []
goruldu = set()
for it in insts:
    if it["cad"] == "ELECTRICAL" or it["pid"] in goruldu:
        continue
    metin = (it["ad_tr"] + " " + it["name"]).lower()
    if any(k in metin for k in ELK):
        goruldu.add(it["pid"])
        disarida.append({"pid": it["pid"], "ad_tr": it["ad_tr"], "cad": it["cad"]})
elk_ins = [i for i in insts if i["cad"] == "ELECTRICAL"]
manifest = {
    "olusturma": datetime.datetime.now().isoformat(timespec="seconds"),
    "freecad": ".".join(str(x) for x in App.Version()[:3]) + " " + str(App.Version()[3]),
    "sema": "AP214IS",
    "kaynak_sha": cg.kaynak_sha(ROOT),
    "step_sha": {n: sha(pp) for n, pp in dosyalar.items()},
    "fcstd": cg.MASTER,
    "gruplar": gruplar,
    "toplam_instance": len(insts),
    "elektrik_raporu": {
        "electrical_instances": [{"name": i["name"], "pid": i["pid"], "ad_tr": i["ad_tr"],
                                  "hacim_m3": hacim[i["name"]] / 1e9} for i in elk_ins],
        "hacim_orani": gruplar["ELECTRICAL"]["hacim_m3"] / toplam_hacim if toplam_hacim else 0.0,
        "disarida_kalan_elektrik_ogeleri": disarida,
        "not": "Kablo, kablo kanal\u0131, klemens, kart geometrisi yok; ELECTRICAL grubu b\u00fcy\u00fck \u00f6l\u00e7\u00fcde mekanik koruma (kap\u0131/panel) i\u00e7erir.",
    },
}
with open(os.path.join(OUT, cg.MANIFEST), "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)

_oz = ["=== CAD_EXPORT OZET ==="]
for cad in cg.CAD_SIRA:
    _oz.append(f"{cad:11s} instance={gruplar[cad]['instance_sayisi']}")
for n, pp in list(dosyalar.items()) + [(cg.MASTER, os.path.join(OUT, cg.MASTER))]:
    _oz.append(f"{n}: {os.path.getsize(pp)/1e6:.2f} MB")
_oz.append(f"yerel_bbox_esit={yerel_ok}/{len(insts)} hata={yerel_hata}")
_oz.append(f"toplam_instance={len(insts)} gecersiz_sekil={len(gecersiz)} gecersiz={gecersiz} sure={time.time()-_t0:.1f}s")
with open(os.path.join(OUT, "export_ozet.txt"), "w", encoding="utf-8") as _f:
    _f.write("\n".join(_oz) + "\n")
print("\n".join(_oz))
sys.stdout.flush()
if yerel_hata:
    raise RuntimeError(f"Yerel ofset/bbox uyusmazligi: {yerel_hata}")
if gecersiz:
    raise RuntimeError(f"Gecersiz sekil: {gecersiz}")
