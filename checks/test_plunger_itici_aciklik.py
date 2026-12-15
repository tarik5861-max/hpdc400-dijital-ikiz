"""Plunger geri + acik kalip / itici 300 mm kabul kapisi.

Bu dosya mevcut hareket API'sinin kanit kapsamini olcer. Parametre, kinematik,
cevrim ve geometri kodunu degistirmez. Eksikler kapatildi (pose_full plunger_px,
itici_tarama 300 mm acikligi); kapi artik yesildir.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for path in (ROOT / "lib", ROOT / "assembly"):
    sys.path.insert(0, str(path))

import cevrim  # noqa: E402
import itici_tarama  # noqa: E402
import kinematics  # noqa: E402

PARAMS = ROOT / "params" / "params.json"
ELEKTRIK = ROOT / "params" / "elektrik.json"
HIDROLIK = ROOT / "params" / "hidrolik.json"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def test_plunger_geri_parametresi_tutarlı() -> None:
    params = load_json(PARAMS)
    a52 = params["parts"]["A52"]
    assert a52["dims"]["stroke"] == 500
    assert a52["instances"][0]["pos"][0] == -360.0
    assert "retracted" in a52["dims"].get("local_origin", "").lower() or \
        "retracted" in a52.get("local_origin", "").lower()


def test_plc_300_mm_esigi_mekanik_65_mm_limitiyle_karistirilmiyor() -> None:
    params = load_json(PARAMS)
    elektrik = load_json(ELEKTRIK)
    plc_gap = elektrik["mantik"]["ifade_dili"]["parametreler"]["P.ITICI_ACIKLIK_MIN_mm"]
    mechanical_limit = itici_tarama._limit(params)
    assert plc_gap == 300
    assert mechanical_limit == 65
    assert plc_gap != mechanical_limit


def test_plunger_geri_acik_kalip_geometrik_donusumu_var() -> None:
    """Time-table state alone is not a solid-geometry acceptance proof."""
    params = load_json(PARAMS)
    _ = params  # keep the input contract explicit for the future geometry API
    signature = __import__("inspect").signature(kinematics.pose_full)
    assert "plunger_px" in signature.parameters, (
        "pose_full plunger_px almıyor; A52/A186 geri konumu gerçek katı "
        "geometrisine uygulanamıyor"
    )


def test_itici_kabul_taramasi_300_mm_acikligi_kapsiyor() -> None:
    """Eski hali itici_tarama._limit == PLC esigi istiyordu; bu, ayni dosyadaki
    test_plc_300_mm_esigi_mekanik_65_mm_limitiyle_karistirilmiyor (65 != 300) ile mantiksal olarak
    celisiyordu, ikisi ayni anda gecemezdi. KARARLAR 2026-11-20 (65 = itici stroku, A161 manson) ve
    2026-11-22 (300 = kalip acikligi, s≈0,841 geometrik dogrulandi) ikisini de dogru sayar.
    Kabulun asil niyeti — itici taramasinin 300 mm acik konumunu kapsamasi — korunur ve sikilastirilir."""
    params = load_json(PARAMS)
    plc_gap = load_json(ELEKTRIK)["mantik"]["ifade_dili"]["parametreler"]["P.ITICI_ACIKLIK_MIN_mm"]
    assert itici_tarama._aciklik_mm() == plc_gap
    gaps = [kinematics.pose(s, params)[1]["dx_platen"] for s in itici_tarama.tarama_s_degerleri(params)]
    assert any(abs(g - plc_gap) <= 1.0 for g in gaps), (
        f"itici taramasi {plc_gap} mm aciklik konumunu kapsamiyor: dx_platen={gaps}"
    )


def test_plunger_geri_acik_kalip_durumu_cevrimde_temsil_ediliyor() -> None:
    params = load_json(PARAMS)
    hyd = load_json(HIDROLIK)
    cfg = cevrim.ayarlar(params, hyd)
    durumlar = [cevrim.durum(i * 0.02, cfg) for i in range(int(cevrim.toplam(cfg) / 0.02) + 1)]
    assert any(d["s"] == 1.0 and d["px"] == 0.0 for d in durumlar), (
        "cevrim API'sinde acik kalip + plunger geri durumu yok"
    )


if __name__ == "__main__":
    tests = (
        test_plunger_geri_parametresi_tutarlı,
        test_plc_300_mm_esigi_mekanik_65_mm_limitiyle_karistirilmiyor,
        test_plunger_geri_acik_kalip_geometrik_donusumu_var,
        test_itici_kabul_taramasi_300_mm_acikligi_kapsiyor,
        test_plunger_geri_acik_kalip_durumu_cevrimde_temsil_ediliyor,
    )
    for test in tests:
        test()
        print(f"[OK] {test.__name__}")
    print("Plunger/itici açıklık kabul kapısı YEŞİL.")
