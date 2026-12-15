# Durum — kaldığımız yer

_Son güncelleme: 2026-12-15 (akşam, PC oturumu). Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Model 301 instance, 46 hat (A160). Kontroller YEŞİL (2026-12-15, out/test_kosucu_2026-12-15_detay15.txt): check.py HATA 0 / UYARI 0; cad_export 301 geçerli şekil, yerel bbox 301/301; step_kabul 32 passed (PC, FreeCAD 1.1.4); pytest 11 passed; hidrolik 5/5 + ağ 4/4 OK; elektrik 32 senaryo 0 HATA; motion_check 8 ve `--kalip-yuksekligi` 0 çarpışma.
- **Temsili 15 parça detaylandırıldı** (commit 2ac04d8): params `parts.<ID>.dims.detay` (katalog/standart + DESIGN ASSUMPTION; kayıt docs/olcu_notlari.md, hesap out/olcu_2026-12-15_detay15.txt).
  - A130: 4× ISO 7368 NG16 kartuş boşluğu, 24 iç kanal (net arası et ≥ 5 mm), 10 DIN 908 tapa. A132: blok içi gövde + O-halka kanalı + 4×M6. A133: bobin + somun + DIN EN 175301-803 konnektör.
  - A131 bölünmüş kelepçe + 2×M12/bilezik; A52 G1/4 portlar + ISO 3601 kanal; A101 DIN 5480 spline (W38×2×18, W30×2×14) + bombeli dişli kaplin (script içinde, ayrı instance yok).
  - A61 üst kapak 32×M10 + yan kapak 16×M8; A63 kulak + M10; A64 riser alt flanşı ISO 6162-2 Kod 62; A183 flanşlara 4×M12 + PA delikleri.
  - A123 DIN 3015-2/-1 kelepçe; A182 2×M12 ankraj; A143 dozaj bloğu + 6×1 hat; A67 G1/4 + SW27 + M12 konnektör; A65 yalnız G1/4 sensör portu.
  - Yeni bbox'lar (A61, A63×2, A67×2, A101, A123×2, A132×4, A143) instance'lara taşındı.
- **CAD hattı PC'de doğrulandı.** `tools/fc_roundtrip.py` → `useLinkGroup=False` (FreeCAD 1.1 Windows "Access violation" düzeltmesi, 07af468). FreeCADCmd: `C:/Program Files/FreeCAD 1.1/bin/FreeCADCmd.exe`.
- **Görsel kontrol:** MASTER.FCStd FreeCAD'de grup renkleriyle açıldı (makro `out/cad/HPDC_M4_gorsel.FCMacro`, görüntü `out/cad/goruntu/M4_canli_izometrik_gruplar.jpg`). `saveImage` bu PC'de beyaz görüntü veriyor → ekran görüntüsü canlı pencereden alındı.
- **Dirsek kararı:** 0,5·r kesik dış köşe KABUL; GEO_TALEBI `geo.sphere` → `geo.torus` (KARARLAR 2026-12-15).
- Eski 2026-11-23 STEP plan taslağı yeni plana birleştirildi ve silindi (masaüstü kopyası, hareket regresyonu, kullanıcı notu şartları eklendi). A65 dönüş raporu (tarihsel) + SolidWorks tasarım notu commit edildi.
- Ortam: Python `uv run python ...`; pytest `uv run --with pytest pytest -q <dosya>`. Fable kredisi yok → olcu-mimari Opus ile.

## Açık noktalar
- **Push:** b871f20…2ac04d8 (bu oturumdaki tüm commit'ler) kullanıcı onayı bekliyor.
- **MCP'ler açılmıyor (PC):** `hpdc400` ve `freecad` → uv geçici ortamında pywin32 kurulumu "os error 32" (dosya kilidi). FreeCAD MCPBridge token'lı; token kullanılmadı. Çözüm: uv önbelleğini/antivirüs kilidini kontrol etmek ya da kalıcı venv.
- **`.claude/skills/gs-skills`:** üçüncü taraf depo (kendi .git'i var), commit EDİLMEDİ; kullanıcı kararı bekliyor (.gitignore mu, bırak mı).
- **OLCU_TALEBI-3 (A65 iç kanalları):** A64 iniş noktası (lokal 190,-130) blok kenarından 25 mm taşıyor ve T2 portu üstünde → ACC kanalı açılamıyor; yatay NG50 boşlukları galeri yeri bırakmıyor; Y1.7 AD yolunu kesiyor; A67_1 B portu üstünde. Öneri: A64 `main_run.y` -130 → ~-45 + Y1.7/PB yerleşimi ya da iki katlı blok — hidrolik-muhendisi + olcu-mimari.
- A132 NG16 oturmada 280 L/dk'da ~23 m/s; NG25 zarfı değiştirir. A130 4 kartuşla tam 4/3 kapama+itici devresi temsili (A yolu yalnız RV3 üzerinden T'ye).
- A131 scriptinde havşa uzunluğu 135.0 params'ta sayı alanı değil (SABIT_SAYI).
- GEO_TALEBI: `geo.torus` (büküm yarıçaplı dirsek); check.py FreeCAD arka ucu + BREP yaz-oku geçerliliğini görmüyor (step_kabul görüyor).
- **ELEKTRIK_TALEBI:** DO7.02 (S120) PLC ifadesi yok, öneri `S.ENJ_IZIN and S.FAZ2`; DO7.16 (S118) piston geri (DO7.26) süresince açık olmalı; `plunger.geri_mm_s` 400 vs P1 353 mm/s.
- Adım zaman aşımı alarmı YOK (karar bekliyor). Maça limit sensörü kanalı yok.
- Hat ihlalleri: H02H 5 büküm; A41 A portu d16 7,8 m/s; A65 dönüşü DN51 6,7 m/s; H08 A31'e 13 mm; H20R2 gusset yok; bükülme H22 8, H03 9, H12 7 dirsek. H20H/H20H2 `dp_bar_tahmin` yeniden hesaplanmadı.
- Maça P (H38) 140 bar basınç düşürücüsüz = KARAR ÖNERİSİ. M1 mil gücü 57,2 kW (%104, SINIRDA).
- `s_of` iki kopya; 26 parçada ad/işlev "(varsayım)"; temizlik: A21 sabit sayı, olcu_notlari eski A14 tablosu, hidrolik_mantik eski sabitler. Eski `pre-pull-local-work` stash'i duruyor.
- SAHA KONTROLÜ YOK (KARARLAR 2026-12-15): eksikler hesap/katalog/DESIGN ASSUMPTION ile.

## Sıradaki adım
- Kullanıcı: push onayı; gs-skills kararı; isterse COMPLETE.STEP'i SolidWorks'te açıp ağaç/ad kontrolü (masaüstü kopyası `HPDC400_SolidWorks.step` plan şartı).
- Yeni sohbet, tek iş önerisi: OLCU_TALEBI-3 — A65 iç kanalları (A64 iniş noktası + Y1.7/PB yerleşimi; hidrolik-muhendisi + olcu-mimari, sonra parca-cizer).
- Sonra: ELEKTRIK_TALEBI, H20H/H20H2 dp + kalan hat ihlalleri, `geo.torus`, zaman aşımı alarmı kararı, Kademe 7. Alt plan A en sonda.
