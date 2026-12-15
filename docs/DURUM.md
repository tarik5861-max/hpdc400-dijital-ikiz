# Durum — kaldığımız yer

_Son güncelleme: 2026-12-15 (akşam, bulut oturumu). Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Model 301 instance, 46 hat (A160). Kontroller YEŞİL (2026-12-15, out/test_kosucu_2026-12-15_cad.txt): check.py HATA 0 / UYARI 0; step_kabul 32 passed; pytest 11 passed (a65_donus, plunger_itici, runtime_contract); hidrolik + ağ testleri OK; elektrik 32 senaryo 0 HATA; motion_check vuruş alt/orta/üst 0/0/0 ve `--kalip-yuksekligi` 0 (out/motion_*_2026-12-15_cad.txt).
- **CAD dağıtım hattı kuruldu** (commit b871f20, plan docs/superpowers/plans/2026-12-15-cad-dagitim-hatti.md):
  - Üret: `FreeCADCmd -c "exec(open('tools/cad_export.py').read())"` (~50 s) → `out/cad/` (git dışı): HPDC_M4_MASTER.FCStd (3,3 MB), COMPLETE (15,3 MB), FRAME 7 / CLAMPING 115 / INJECTION 23 / HYDRAULIC 139 / ELECTRICAL 17 instance STEP'leri (AP214), manifest (kaynak sha256: params, bom, parts/*.py, geo.py, assemble.py), export_ozet.txt.
  - Kabul: `FREECADCMD=<yol> uv run --with pytest pytest -q checks/step_kabul.py` (~90 s): 0 izlenebilirlik, 1 sayı, 2 konum, 3 ad, 4 geometri, 5 STEP→FreeCAD round-trip, 6 master FCStd. FreeCADCmd yoksa test KIRMIZI (skip değil).
  - Grup eşlemesi `tools/cad_gruplari.py` (bom üst grupları): FRAME A10; CLAMPING A20 A30 A40 A80 A90; INJECTION A50; HYDRAULIC A60; ELECTRICAL A70.
  - **ELECTRICAL geometrisi az:** 17 instance, büyük kısmı koruma kapısı/panel; hacmin ~%89'u dolu pano kutusu A72. Kablo/kanal/klemens yok; sensör/solenoid/motorlar (A162, A97, A133, A66, A120, A95…) kendi mekanik gruplarında.
  - Placement = Vector(pos) + Rotation(rz, ry, rx) ⇔ geo.place. FreeCAD arka ucundaki yerel ofset geometriye gömülüyor (yerel bbox 301/301 eşit).
- Bu oturumda düzeltilen geometri (FreeCAD arka ucunda geçersizdi, OCP/check.py yakalamıyordu): A121/A160/A183 dirsek uzatması 0,5·r (DESIGN ASSUMPTION: dış köşe dolgusuz, hacim −%4…−%10); A126 portu gömüldü. `assemble.py`'ye `HPDC_ASSEMBLE_LIB=1` koruması; `test_runtime_contract` cp1254 decode düzeltildi (Linux'ta kırmızıydı).
- Ortam: Python `uv run python ...`; pytest `uv run --with pytest pytest -q <dosya>`. Bulutta FreeCAD 1.0 conda-forge ile `/opt/fc/bin/freecadcmd` (geçici; her bulut oturumunda yeniden kurulur). `freecadcmd dosya.py` çıktı vermiyor → `-c "exec(open(...).read())"`. Fable kredisi yok → olcu-mimari Opus ile.
- Canlı FreeCAD görsel kontrolü (freecad-operator) YAPILMADI: bulut oturumunda hpdc400/freecad MCP yok. PC'de MASTER.FCStd açılıp bakılmalı.

## Açık noktalar
- **Kullanıcı PC'si:** `.claude/skills/`, `docs/A65_DONUS_KARAR_RAPORU.md`, `docs/superpowers/specs/` kullanıcı kendi PC'sinde commit edecek. 2026-11-23 SolidWorks STEP plan taslağı yerine 2026-12-15 planı yazıldı (yerel taslakta ek şart varsa plana eklenmeli). Eski `pre-pull-local-work` stash'i duruyor.
- **Push:** b871f20 ve kapanış commit'i kullanıcı onayı bekliyor.
- GEO_TALEBI: `geo.sphere` (dirsek köşe dolgusu); check.py FreeCAD arka ucu + BREP yaz-oku geçerliliğini kontrol etmiyor (step_kabul ediyor).
- **ELEKTRIK_TALEBI:** DO7.02 (S120) PLC ifadesi yok, öneri `S.ENJ_IZIN and S.FAZ2`; DO7.16 (S118) piston geri (DO7.26) süresince açık olmalı; `plunger.geri_mm_s` 400 vs P1 353 mm/s.
- Adım zaman aşımı alarmı YOK (KAPAMA/ACMA/ITICI_*; karar bekliyor). Maça limit sensörü kanalı yok.
- Hat ihlalleri: H02H 5 büküm; A41 A portu d16 7,8 m/s; A65 dönüşü DN51 6,7 m/s (60 ms); H08 A31'e 13 mm; H20R2 gusset yok; bükülme H22 8, H03 9, H12 7 dirsek.
- A65 dönüş DESIGN ASSUMPTION: DN51 Rb 450, braket kotları; hatlar.json `dp_bar_tahmin` H20H/H20H2 için yeniden hesaplanmadı (hidrolik-muhendisi). `hat_senkron --u-ara` H20H2'yi dışarıda tutmalı.
- Maça P (H38): 140 bar basınç düşürücüsüz = KARAR ÖNERİSİ, onaysız; H38 son bacak 25 mm.
- A65 diğer varsayımlar: kartuş yüz ataması, kapak konumları, PB boss h20, O-halkalı doğrudan temas, 10 mm ara flans, Y1.10 harici NG16; A54.A oval kesim derinliği params'ta yok.
- M1 mil gücü 57,2 kW (%104, SINIRDA).
- `s_of` iki kopya (acik_kalip_tarama.py, itici_tarama.py) → ortak yere.
- SAHA KONTROLÜ YOK (KARARLAR 2026-12-15): faz-geçiş konumları, enkoder gecikmesi, ST2, maça hızı, yağlama↔pim, M1 katalog, DI5.30/31, A127/KA9, KT1, TC1, DB68.A09, S424/U16, kartuş dP-Q, RF1 dP → hesap/katalog/DESIGN ASSUMPTION.
- 26 parçada ad/işlev "(varsayım)": A14 A42 A57 A59 A63 A64 A66 A92 A96 A97 A122 A123 A127 A128 A142..A145 A161 A164 A165 A170 A171 A175..A177.
- Temizlik: `parts/A21_sabit_plaka.py` ~satır 29 sabit sayı; `docs/olcu_notlari.md` eski A14 tablosu; `lib/hidrolik_mantik.py` eski sabitler.

## Sıradaki adım
- PC'de: `git pull`, yerel 3 dosyayı commit, FreeCAD'de `out/cad/HPDC_M4_MASTER.FCStd` görsel kontrol (freecad-operator), COMPLETE.STEP'i SolidWorks'te aç (ağaç/adlar).
- Yeni sohbet, tek iş: temsili 15 parçanın detaylandırılması (katalog + DESIGN ASSUMPTION; parca-cizer, ölçü gerekirse olcu-mimari): A65, A130 iç kanallar, A132/A133, A131, A52 soğutma, A101 spline+kaplin, A61 flanş cıvataları, A63, A64/A183, A123/A182, A143, A67. Her turdan sonra step_kabul de koşulur.
- Sonra: ELEKTRIK_TALEBI, H20H/H20H2 dp + kalan hat ihlalleri, zaman aşımı alarmı kararı, Kademe 7. Alt plan A en sonda.
