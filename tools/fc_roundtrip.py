"""fc_roundtrip.py - STEP'i FreeCAD'e geri aktarir, agaci JSON'a dokar.

  HPDC_RT_STEP=<step> HPDC_RT_OUT=<json> freecadcmd -c "exec(open('tools/fc_roundtrip.py').read())"
Her App::Part ve Part::Feature icin: label, type, parent_label, global placement (pos + 3x3 matris),
Part::Feature icin ayrica volume, isValid, solid sayisi, global bbox (global yerlesimli sekil uzerinde).
"""
import json
import os

import FreeCAD as App
import Import

_out = os.environ["HPDC_RT_OUT"]
_fcstd = os.environ.get("HPDC_RT_FCSTD")   # ikinci mod: FCStd'yi App.openDocument ile ac

if _fcstd:
    _doc = App.openDocument(_fcstd)
else:
    _doc = App.newDocument("RT")
    # useLinkGroup=False: FreeCAD 1.1 (Windows) varsayilan link-grup yolunda FreeCADCmd'de
    # "Access violation" veriyor; anahtar kelime kullanici tercihlerini (user.cfg) degistirmez.
    Import.insert(os.environ["HPDC_RT_STEP"], _doc.Name, useLinkGroup=False)
    _doc.recompute()


def _parent_label(o):
    for p in o.InList:
        if p.TypeId == "App::Part":
            return p.Label
    return None


def _bbox(shape):
    try:
        b = shape.optimalBoundingBox(False, False)
    except Exception:
        b = shape.BoundBox
    return [b.XMin, b.YMin, b.ZMin, b.XMax, b.YMax, b.ZMax]


_rows = []
for _o in _doc.Objects:
    if _o.TypeId not in ("App::Part", "Part::Feature"):
        continue
    _gp = _o.getGlobalPlacement()
    _m = _gp.Rotation.toMatrix()
    _r = {
        "label": _o.Label,
        "type": _o.TypeId,
        "parent_label": _parent_label(_o),
        "pos": [_gp.Base.x, _gp.Base.y, _gp.Base.z],
        "rotation": [[_m.A11, _m.A12, _m.A13], [_m.A21, _m.A22, _m.A23], [_m.A31, _m.A32, _m.A33]],
    }
    if _o.TypeId == "Part::Feature":
        _s = _o.Shape.copy()
        _s.Placement = _gp          # Shape.Placement == yerel Placement; globale cevir
        _r["volume"] = _s.Volume
        _r["isValid"] = bool(_s.isValid())
        _r["solids"] = len(_s.Solids)
        _r["bbox"] = _bbox(_s)
        _r["props"] = {k: getattr(_o, k) for k in ("PartID", "CadGrup", "UstGrup") if hasattr(_o, k)}
    _rows.append(_r)

with open(_out, "w", encoding="utf-8") as _f:
    json.dump({"freecad_version": ".".join(str(x) for x in App.Version()[:4]), "objects": _rows}, _f, ensure_ascii=False)
print("RT_OK", len(_rows))
