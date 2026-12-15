# Durum — kaldığımız yer

_Son güncelleme: 2026-12-15. Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Model 301 instance, 46 hat (A160). Kontroller YEŞİL (2026-12-15): check.py HATA 0 / UYARI 0; motion_check vuruş taraması (alt/orta/üst) ve `--kalip-yuksekligi` 0 çarpışma; hidrolik testleri + ağ testleri geçti; elektrik testleri geçti; açık kalıp taraması TEMİZ.
- 2026-12-15: OLCU_TALEBI-1+2 KAPANDI (commit 60a2877). A65 bloğu 160×300×160 → **600×300×150** (yalnız -X'e uzar, +X yüzü X-1930, -X yüzü X-2530; instance pos [-2230,0,-150]). Yükseklik 150: A13_3 üst kolonu (d120) alt yüzü Z310; eski blok kolona 0 mm teğetti, şimdi 10 mm boşluk.
  - Kartuşlar: 3×NG50 yan yüzden yatay (Y1.3 +Y, Y1.4 +X, Y1.5 -Y), diğer 7 üstten; `A65.dims.kartus_yerlesimi`. Hidrolik `yuz_kontrolu` (lib/hidrolik_ag_modeli.py) yüz bazlı kontrol ediyor: OK.
  - A65 alt yüz portları (`A65.dims.ports.liste_z`): PA d50 (global -2330,0,0), PB d32 (-2160,0,0), A54.A oval arayüzü (konum değişmedi). A65 scripti bu kesimleri çiziyor.
  - A55: +Z PB d32 portu (boss d60 h20), A65 alt yüzüne O-halkalı doğrudan temas (H62, hat yok). Faz 3: 294,8 L/dk, 6,11 m/s (~33 ms).
  - A183_2 (PA): L boru → 10 mm ara flans (H61 330→10 mm; d50 4,91 m/s). A183_1 üst koşu z 254→245; A64 block_top_rel 310→300; H02H/H20H2 uçları Z110.
  - Döküm: out/olcu_2026-12-15_A65_zarf_A55_PB.txt; notlar docs/olcu_notlari.md (son bölüm).
- Bu oturumda Fable kredisi bittiği için olcu-mimari Opus ile çalıştırıldı.
- Kademe 4 adım 3 (arıza enjeksiyonu, 12 arıza ARZ01..12, S20..S32) ve A54 iç kanal + A65 iç devre (11 valf) 2026-11-25'te bitti.
- Kademe 1b çevrim makrosu (16 faz) yazıldı; `HPDC400_cevrim.FCMacro` güvenli sürüm (`isValid()` + `try/except`), FreeCAD'de canlı denenmedi. `HPDC400_export_web.FCMacro` yalnız web OBJ.
- Ana ölçüler: tank A61 784 L; hızlı vuruş 3,0 m/s (2771 L/dk, ACC1 ×4); P1 191 L/dk, mil 57,2 kW (%104); A14 min SF 1,11.
- Ortam: Python `uv run python ...` ile (düz `python` reddediliyor). pytest proje ortamında yok: `uv run --with pytest pytest -q <dosya>`. `--kalip-yuksekligi` taraması >8 dk.

## Açık noktalar
- **Takip edilmeyen testler kırmızı** (`checks/test_a65_donus_kabul.py`, `checks/test_plunger_itici_aciklik.py`; commit edilmedi):
  - H20H/H20H2 bükülme ihlali {H20H:1, H20H2:6} — bugünden önce de vardı → olcu-mimari.
  - H20R kısa bacak 65 < 133,5 mm — önceden var → olcu-mimari.
  - `lib/kinematics.pose_full` içinde `plunger_px` parametresi yok (plunger geri konumu uygulanamıyor) → parca-cizer.
  - İtici tarama limiti 65 mm, PLC `P.ITICI_ACIKLIK_MIN_mm` 300 mm uyuşmuyor → olcu-mimari / elektrik-mantik.
- **ELEKTRIK_TALEBI:** DO7.02 (S120) PLC ifadesi yok, öneri `S.ENJ_IZIN and S.FAZ2`; DO7.16 (S118) piston geri (DO7.26) süresince de açık olmalı; `plunger.geri_mm_s` 400 vs P1 353 mm/s tutarsız.
- Adım zaman aşımı alarmı YOK: KAPAMA/ACMA/ITICI_* adımlarında arıza sessiz takılır (karar bekliyor). Maça limit sensörü kanalı yok.
- Maça P (H38): 140 bar basınç düşürücüsüz = KARAR ÖNERİSİ, onaysız; H38 son bacak 25 mm, 90° dirsek rakoru.
- Hat ihlalleri: A41 A portu d16 7,8 m/s; A65 dönüşü DN51 6,7 m/s (60 ms); H08 A31'e 13 mm; H20R2 gusset yok; bükülme H22 8, H03 9, H12 7 dirsek.
- A65 DESIGN ASSUMPTION: kartuş yüz ataması ve kapak konumları, A55 piston ön yüzü dinlenmede x < -110, PB boss h20 (≤10 kuralına istisna), O-halkalı doğrudan temas, 10 mm ara flans, Y1.10 A65 +Y yüzünde harici NG16. A54.A oval kesim derinliği params'ta yok (script en derin porttan, 40 mm, alıyor).
- Saha teyidi (sonra): faz-geçiş konumları, enkoder gecikmesi, ST2, maça hızı, yağlama çıkışı↔pim, M1 katalog, DI5.30/31, A127/KA9, KT1, TC1, DB68.A09, S424/U16, kartuş dP-Q eğrileri, RF1 dP.
- 26 parçada ad/işlev "(varsayım)": A14 A42 A57 A59 A63 A64 A66 A92 A96 A97 A122 A123 A127 A128 A142..A145 A161 A164 A165 A170 A171 A175..A177.
- SolidWorks: parça/alt montaj bazlı STEP AP214 dışa aktarımı ve açılış testi yapılmadı (plan dosyası commit edilmemiş).
- Commit edilmemiş yerel dosyalar: üç test (yukarıda + `test_runtime_contract.py`), `docs/A65_DONUS_KARAR_RAPORU.md`, `pyproject.toml`, `uv.lock`, `.claude/skills/`, `docs/superpowers/specs/`. Eski `pre-pull-local-work` stash'i duruyor.
- Temizlik: `parts/A21_sabit_plaka.py` ~satır 29 sabit sayı; `lib/kinematics.py` eski yorum; `docs/olcu_notlari.md` eski A14 tablosu; `lib/hidrolik_mantik.py` eski sabitler.

## Sıradaki adım
- Yeni sohbet, tek iş: takip edilmeyen testleri yeşile çekmek (H20H/H20H2/H20R hat rotaları → olcu-mimari; `pose_full` plunger_px → parca-cizer; itici eşik uyuşmazlığı) ve testleri, `pyproject.toml`/`uv.lock` ile birlikte depoya almak.
- Sonra: ELEKTRIK_TALEBI (elektrik-mantik), hat ihlalleri, zaman aşımı alarmı kararı, Kademe 7.
- Alt plan A (tonaj → ölçülendirme motoru) en sonda.
