"""A65 dönüş devresi kabul kapısı.

Bu test yalnızca mevcut params/hatlar.json ve hortum_pose taramasını okur;
A65 solver modeli veya hat parametrelerini değiştirmez.

Beklenen ilk çalışma kırmızıdır: mevcut tasarımda hortum bükülme ve H20R
kısa-bacak ihlalleri kayıtlıdır. Bu ihlaller çözülmeden A65 kabul edilmez.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lib"))

import hortum_pose  # noqa: E402

PARAMS = ROOT / "params" / "params.json"
HATLAR = ROOT / "params" / "hatlar.json"
A65_HATLARI = ("H20H", "H20H2", "H20R", "H20R2")


def load_data() -> tuple[dict, dict]:
    with PARAMS.open(encoding="utf-8") as f:
        params = json.load(f)
    with HATLAR.open(encoding="utf-8") as f:
        hatlar = json.load(f)
    return params, hatlar


def _hatlar_by_id(hatlar: dict) -> dict:
    return {row["id"]: row for row in hatlar["hatlar"]}


def test_a65_debi_surekliligi() -> None:
    _, hatlar = load_data()
    rows = _hatlar_by_id(hatlar)
    h20h = rows["H20H"]["debi_lpm"]
    h20h2 = rows["H20H2"]["debi_lpm"]
    h20r = rows["H20R"]["debi_lpm"]
    h20r2 = rows["H20R2"]["debi_lpm"]
    assert abs((h20h + h20h2) - h20r) < 1e-6, (
        "A65 dönüş debisi süreksiz: H20H + H20H2 != H20R",
        h20h,
        h20h2,
        h20r,
    )
    assert abs(h20r2 - h20h2) < 1e-6, (
        "A65 ikinci kol süreksiz: H20R2 != H20H2",
        h20r2,
        h20h2,
    )


def test_a65_hizler_raporlanmis_ve_pozitif() -> None:
    _, hatlar = load_data()
    rows = _hatlar_by_id(hatlar)
    for hid in A65_HATLARI:
        assert rows[hid]["hiz_m_s"] > 0, f"{hid}: debi hızı yok veya sıfır"


def test_a65_hortum_bukulme_ihlali_yok() -> None:
    params, _ = load_data()
    tarama = hortum_pose.tarama(params)
    ihlaller = {
        hid: tarama[hid]["bukum_ihlal"]
        for hid in ("H20H", "H20H2")
        if hid in tarama
    }
    assert ihlaller, "A65 hortumları hortum_pose taramasına girmedi"
    assert all(count == 0 for count in ihlaller.values()), (
        "A65 hortum bükülme ihlali",
        ihlaller,
    )


def test_a65_sert_boru_kisa_bacak_yok() -> None:
    _, hatlar = load_data()
    rows = _hatlar_by_id(hatlar)
    ihlaller = {}
    for hid in ("H20R", "H20R2"):
        row = rows[hid]
        pts = row["guzergah"]["ara_noktalar"]
        route = [row["guzergah"]["baslangic"], *pts, row["guzergah"]["bitis"]]
        internal_legs = [
            sum(abs(a[i] - b[i]) for i in range(3))
            for a, b in zip(route[1:-1], route[2:])
        ]
        required = row.get("min_bukum_yaricap_mm", 0)
        too_short = [length for length in internal_legs if length < required]
        if too_short:
            ihlaller[hid] = {"bacaklar_mm": too_short, "gerekli_mm": required}
    assert not ihlaller, "A65 sert boru kısa-bacak ihlali: " + repr(ihlaller)


if __name__ == "__main__":
    tests = (
        test_a65_debi_surekliligi,
        test_a65_hizler_raporlanmis_ve_pozitif,
        test_a65_hortum_bukulme_ihlali_yok,
        test_a65_sert_boru_kisa_bacak_yok,
    )
    for test in tests:
        test()
        print(f"[OK] {test.__name__}")
