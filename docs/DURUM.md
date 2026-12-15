# Durum — kaldığımız yer

_Son güncelleme: 2026-12-16 (gece, PC oturumu; kullanıcı PC başında değildi, kararları orkestratör verdi). Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Model 301 instance, 46 hat (A160). Kontroller YEŞİL (2026-12-16): check.py HATA 0 / UYARI 0; hidrolik 5/5 + ağ 4/4 OK; test_a65_donus_kabul 4 passed; motion_check 8 ve `--kalip-yuksekligi` 0 çarpışma. Geometri ve params bu oturumda DEĞİŞMEDİ (son geometri commit'i 2ac04d8).
- **OLCU_TALEBI-3 (A65 iç kanalları) çözülemedi, karar paketi hazır:** `docs/a65_kanal/`
  - `hidrolik_analiz_2026-12-15.md` (+ `hidrolik_hesap_…txt`): net listesi, kanal çapları (ACC/AD/AA d65, B/T d50, PB d22, P d25…), et kuralı basınca bağlı (≤210 bar 5 mm; NG50 çevresi 6; AA 8; B arıza 10), seçenek tablosu, Ek-2 (K kavramı, Y1.4 rol değişimi şartları).
  - `olcu_turlar_2026-12-15.txt`: olcu-mimari OCP ölçümleri, tur 1–3 ve tıkanma nedenleri.
  - `K_hidrolik_taslak.patch`: K için hidrolik.json/hidrolik_ag_modeli.py/kurallar.py/hidrolik_testleri.py taslağı (Y1.4 B→A 1:2 + mekik, A64 3 dirsek, iç kanal bütçesi, KURAL_HIDR_HAPSOLMA mekik şartı). Uygulanmadı; `git apply --check` temiz. Geometri K'ya geçmeden uygulanmamalı.
- Denenen ve tıkanan yerleşimler (ayrıntı KARARLAR 2026-12-16):
  - (a) A64 iniş y≈-45: A64 son bacağı A13_3 üst kolonunu (Ø120, y0, z370) her vuruşta keser.
  - A′+C (tek blok, ACC -Y batıdan yandan): Y1.5 (NG50, B+T) için uygun yüz yok.
  - S4 (Y1.3 batıya): AA (Y1.4→alt oval) açılamıyor; oval x165..215 sabit (A54 arka kafası).
  - K (Y1.3 x-135, Y1.4 +Y rol değişimli, T/T2 x-255'e): ACC + Y1.3 bloğu -Y'den +Y'ye bölüyor; Y1.7/Y1.10/Y1.11'in T'ye kolu ve doğuda Y1.1/Y1.2/Y1.6/Y1.10 için yüz kalmıyor.
- Ortam: Python `uv run python ...`; pytest `uv run --with pytest pytest -q <dosya>` (a65 testi `checks/test_a65_donus_kabul.py`). Fable kredisi yok → olcu-mimari Opus ile.

## Açık noktalar
- **OLCU_TALEBI-3 → KULLANICI KARARI:** iki yol kaldı:
  1. (olcu-mimari önerisi) P beslemeli küçük valfler Y1.1/Y1.2/Y1.6/Y1.10 (≤191 L/dk) ayrı yardımcı bloğa; A65'te Y1.3/Y1.4/Y1.5/Y1.7/Y1.8/Y1.9/Y1.11 kalır; AD kör flanşı yerine AD portu, Y1.6'ya B'den küçük port, T3 (DN25) ayrı dönüş hortumu. Yeni BOM ID + instance + hortumlar; hidrolik onayı gerekir; K'nın T/T2 kayması (braketler aynı ΔX, -2060→≈-2485) ve A64 (x_end_local 655, y-215, iniş z187,5, 3 dirsek) bununla birlikte geçerli.
  2. Blok zarfı büyütmek / iki katlı blok: önceki kararlarla çatışır; A14 önü -X'e yalnız 120 mm bırakıyor; sandviç hidrolik_testleri Test 5'i kırar, 340–400 kN ayırma kuvveti.
- **Mevcut port ihlali (hangi yol seçilirse seçilsin):** B portu–P et 4,0 mm, B–Pi 4,43 mm (kural ≥5, B için 10/6). İç düzeltme: B portu derinliği 40→20, Pi 30→20.
- **Arıza basınçları (ayrı iş):** faz 3'te Y1.5 kapanırsa B 487 bar; Y1.10 T'ye açmazsa PB 275 bar → emniyet/kilitleme. Y1.4 X hattı mekiksiz (mevcut düzende de) faz 3'te açılma riski. Ayrı Y drenaj hattı önerisi.
- **MCP'ler açılmıyor (PC):** `hpdc400`, `freecad` (uv pywin32 "os error 32" dosya kilidi). Çözüm: uv önbelleği/antivirüs ya da kalıcı venv.
- **`.claude/skills/gs-skills`:** üçüncü taraf depo, commit edilmedi; kullanıcı kararı bekliyor.
- A132 NG16 oturmada 280 L/dk'da ~23 m/s; NG25 zarfı değiştirir. A131 havşa uzunluğu 135.0 params'ta değil (SABIT_SAYI).
- GEO_TALEBI: `geo.torus`; check.py FreeCAD arka ucu + BREP yaz-oku geçerliliğini görmüyor (step_kabul görüyor).
- **ELEKTRIK_TALEBI:** DO7.02 (S120) PLC ifadesi yok (öneri `S.ENJ_IZIN and S.FAZ2`); DO7.16 (S118) piston geri süresince açık olmalı; `plunger.geri_mm_s` 400 vs P1 353 mm/s.
- Adım zaman aşımı alarmı YOK (karar bekliyor). Maça limit sensörü kanalı yok.
- Hat ihlalleri: H02H 5 büküm; A41 A portu d16 7,8 m/s; A65 dönüşü DN51 6,7 m/s; H08 A31'e 13 mm; H20R2 gusset yok; bükülme H22 8, H03 9, H12 7 dirsek. H20H/H20H2 dp hesaplandı (0,439/0,464 bar, docs/a65_kanal Ek-2) ama hatlar.json'a yazılmadı.
- Maça P (H38) 140 bar basınç düşürücüsüz = KARAR ÖNERİSİ. M1 mil gücü 57,2 kW (%104, SINIRDA).
- `s_of` iki kopya; 26 parçada ad/işlev "(varsayım)"; temizlik: A21 sabit sayı, olcu_notlari eski A14 tablosu, hidrolik_mantik eski sabitler. Eski `pre-pull-local-work` stash'i duruyor.
- SAHA KONTROLÜ YOK (KARARLAR 2026-12-15): eksikler hesap/katalog/DESIGN ASSUMPTION ile.

## Sıradaki adım
- Kullanıcı: OLCU_TALEBI-3 için yol 1 (yardımcı blok) mu yol 2 (zarf) mu? (`docs/a65_kanal/olcu_turlar_2026-12-15.txt` TUR 3 + `hidrolik_analiz` Ek-2.)
- Yol 1 seçilirse yeni sohbet: hidrolik-muhendisi (yardımcı blok devresi onayı + K patch'ini güncelleyip uygulamak) → olcu-mimari (A65 + yardımcı blok + A64 + hatlar.json kayması, OCP doğrulayıcı) → parca-cizer → test-kosucu.
- Sonra: ELEKTRIK_TALEBI, kalan hat ihlalleri, `geo.torus`, zaman aşımı alarmı kararı, Kademe 7. Alt plan A en sonda.
