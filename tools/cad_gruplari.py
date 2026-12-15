"""cad_gruplari.py - CAD dagitim hatti: grup eslemesi, instance manifesti, kaynak sha. Saf Python (FreeCAD/OCP gerekmez)."""
import hashlib, os, re, sys

CAD_GRUPLARI = {
    "FRAME": ["A10"],
    "CLAMPING": ["A20", "A30", "A40", "A80", "A90"],
    "INJECTION": ["A50"],
    "HYDRAULIC": ["A60"],
    "ELECTRICAL": ["A70"],
}
CAD_SIRA = ["FRAME", "CLAMPING", "INJECTION", "HYDRAULIC", "ELECTRICAL"]
ONEK = "HPDC_M4"
KOK_AD = "HPDC_M4_COMPLETE"
MASTER = "HPDC_M4_MASTER.FCStd"
MANIFEST = "HPDC_M4_manifest.json"
META_KEYS = {"name", "pos", "rot", "bbox", "joint", "role", "note"}


def grup_ad(cad):
    return f"{ONEK}_{cad}"


def step_dosya(x):
    return f"{ONEK}_{x}.STEP"


_TR = str.maketrans({"ç": "c", "ğ": "g", "ı": "i", "İ": "I", "ö": "o", "ş": "s", "ü": "u",
                     "Ç": "C", "Ğ": "G", "Ö": "O", "Ş": "S", "Ü": "U"})


def ascii_ad(s):
    s = str(s).translate(_TR)
    s = re.sub(r"[^A-Za-z0-9]", "_", s)
    s = re.sub(r"_+", "_", s)
    return s.strip("_")


def ust_grup_adi(grp):
    return f"{grp['id']}_{ascii_ad(grp['name'])}"


def grup_eslemesi(B):
    """{ust_grup_id: cad}; eksik/cift/bilinmeyen ID -> ValueError."""
    ters = {}
    for cad, ids in CAD_GRUPLARI.items():
        for i in ids:
            if i in ters:
                raise ValueError(f"ust grup iki kez eslenmis: {i} ({ters[i]}, {cad})")
            ters[i] = cad
    bom_ids = [g["id"] for g in B["tree"]]
    eksik = [i for i in bom_ids if i not in ters]
    if eksik:
        raise ValueError(f"CAD grubuna eslenmemis ust grup: {eksik}")
    fazla = [i for i in ters if i not in bom_ids]
    if fazla:
        raise ValueError(f"bom'da olmayan ID eslemede: {fazla}")
    return {i: ters[i] for i in bom_ids}


def _leaves(B):
    def rec(grp, nodes):
        for c in nodes:
            if "script" in c:
                yield grp, c
            yield from rec(grp, c.get("children", []))
    for grp in B["tree"]:
        yield from rec(grp, grp["children"])


def instance_manifest(P, B):
    esle = grup_eslemesi(B)
    out = []
    for grp, c in _leaves(B):
        pid = c["id"]
        for inst in P["parts"][pid]["instances"]:
            out.append({
                "name": inst["name"], "pid": pid,
                "ust_grup": grp["id"], "ust_grup_adi": ust_grup_adi(grp),
                "cad": esle[grp["id"]],
                "pos": [float(v) for v in inst["pos"]],
                "rot": [float(v) for v in inst.get("rot", [0, 0, 0])],
                "overrides": {k: v for k, v in inst.items() if k not in META_KEYS},
                "script": c["script"], "ad_tr": c.get("ad_tr", ""), "ad_en": c.get("ad_en", ""),
                "islev": c.get("islev", ""),
            })
    return out


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def kaynak_sha(root):
    """Depo-gorece yol -> sha256 (sirali): params/params.json, params/bom.json, assembly/assemble.py, lib/geo.py, parts/*.py."""
    yollar = ["params/params.json", "params/bom.json", "assembly/assemble.py", "lib/geo.py"]
    pd = os.path.join(root, "parts")
    yollar += ["parts/" + f for f in sorted(os.listdir(pd)) if f.endswith(".py")]
    return {y: _sha(os.path.join(root, *y.split("/"))) for y in sorted(yollar)}


def load_params_bom(root, shot=None):
    os.environ["HPDC_ASSEMBLE_LIB"] = "1"
    os.environ["HPDC_ROOT"] = root
    for p in (os.path.join(root, "lib"), os.path.join(root, "assembly")):
        if p not in sys.path:
            sys.path.insert(0, p)
    for m in ("geo", "assemble"):
        sys.modules.pop(m, None)
    import assemble
    return assemble.load_params(shot)
