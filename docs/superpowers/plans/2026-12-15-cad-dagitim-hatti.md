# CAD dağıtım hattı — Python+JSON → FreeCAD FCStd master → STEP AP214

**Tarih:** 2026-12-15 · **Kademe:** K1/K0 · **Kaynak kararlar:** KARARLAR 2026-11-23 (STEP AP214 montajı, parametrik feature geçmişi beklenmez), 2026-12-15 (STEP otomatik kabul kontrolü olmadan teslim edilmez; saha yok → DESIGN ASSUMPTION), fikirler 2026-12-15 (CAD dağıtım hattı).

> Not: 2026-11-23 tarihli SolidWorks STEP plan taslağı bu planla karşılaştırıldı (2026-12-15, PC) ve silindi; tasarım notu `docs/superpowers/specs/2026-11-23-hpdc400-solidworks-step-design.md`'de durur. Taslaktan yalnız burada olmayan şartlar aşağıya ("2026-11-23 taslağından aktarılan şartlar") eklendi.

## Hedef
Tek doğruluk kaynağı `params/params.json` + `params/bom.json` (+ `parts/*.py`) **değişmeden** kalır. Hat bu kaynaktan tek komutla şunları üretir (`out/cad/`, git dışı):

| Dosya | İçerik |
|---|---|
| `HPDC_M4_MASTER.FCStd` | Ana FreeCAD modeli: App::Part ağacı, her instance ayrı Part::Feature (yerel şekil + Placement), bom bilgileri özellik olarak |
| `HPDC_M4_COMPLETE.STEP` | Makinenin tamamı (AP214 montaj) |
| `HPDC_M4_FRAME/INJECTION/CLAMPING/HYDRAULIC/ELECTRICAL.STEP` | Grup montajları (global koordinatlar korunur, birleştirilince COMPLETE'i verir) |
| `HPDC_M4_manifest.json` | Kaynak izlenebilirliği: params/bom sha256, STEP sha256, grup → instance listesi, grup hacim özeti, ELECTRICAL raporu |

"Düzenlenebilir master" = FreeCAD'de açılıp düzenlenebilen model; **kalıcı değişiklik JSON'a yapılır**, master yeniden üretilir (master → JSON geri yazımı yok).

## Grup eşlemesi (bom.json üst grupları → CAD grubu)
Eşleme yalnız bom.json `tree` üst gruplarının ID'leri üzerinden yapılır; alt ağaç olduğu gibi üst grubunu izler. Her üst grup tam bir CAD grubuna düşmeli (test eder).

| CAD grubu | bom üst grupları | Gerekçe |
|---|---|---|
| FRAME | A10 Şase grubu | |
| CLAMPING | A20 Kapama, A30 Mafsal, A40 İtici, A80 Kalıp (temsili), A90 Kalıp yüksekliği tahriki | DESIGN ASSUMPTION: itici, kalıp ve kalıp yüksekliği tahriki kapama tarafındaki ünitelerdir; A80 altındaki maça silindiri/valfleri (A167/A168/A169) kalıba bağlı olduğu için hidrolikte değil burada kalır |
| INJECTION | A50 Enjeksiyon | |
| HYDRAULIC | A60 Hidrolik ünite (A160 hatları dahil) | |
| ELECTRICAL | A70 Güvenlik / elektrik | Grup büyük ölçüde mekanik koruma (kapılar); gerçek elektrik geometrisi az (pano A72, acil stop A163, lamba A178, HMI A179, anahtarlar A127/A166). Kablo, kanal, klemens yok; sensör/solenoidler (A162, A97, A133, A169…) kendi mekanik gruplarında. Manifest bunu raporlar. |

## STEP yapısı
```
HPDC_M4_COMPLETE                (App::Part / STEP kök ürün)
└─ HPDC_M4_<CAD>                (5 adet)
   └─ <üst grup ID>_<ASCII ad>  (ör. A20_Kapama_unitesi)
      └─ <instance adı>         (ör. A24_1; Part::Feature, yerel şekil + Placement)
```
- Ürün/instance adı = params `instances[].name` (ASCII). Türkçe ad/işlev FCStd özelliklerinde (AdTR, AdEN, Islev, PartID, CadGrup); STEP'e ad olarak girmez (SolidWorks'te Unicode riski).
- Placement = `Vector(pos)` + `Rotation(rz, ry, rx)` ⇔ `geo.place()` (önce X, sonra Y, sonra Z, global eksen, sonra öteleme).
- Şema AP214 (`AUTOMOTIVE_DESIGN`), birim mm.
- Her instance ayrı ürün (paylaşımlı ürün/App::Link yok — ad korunumu ve basitlik için; ileride SolidWorks'te parça sayısı sorun olursa ayrı karar).

## Dosyalar
1. `assembly/assemble.py` — tek değişiklik: `HPDC_ASSEMBLE_LIB=1` ortam değişkeni varken alt `__main__` bloğu çalışmaz (FreeCAD içinde import edilebilsin). Davranış başka türlü aynı.
2. `tools/cad_gruplari.py` — FreeCAD'siz, saf Python: `CAD_GRUPLARI`, `grup_eslemesi(B)`, `instance_manifest(P, B)`, `ascii_ad()`, `kaynak_sha()`. Hem dışa aktarıcı hem test kullanır.
3. `tools/cad_export.py` — FreeCADCmd ile çalışır: master + 6 STEP + manifest.
4. `tools/fc_roundtrip.py` — FreeCADCmd ile çalışır: STEP'i yeni dokümana geri aktarır, ağacı JSON'a döker.
5. `checks/step_kabul.py` — pytest; kaynak beklentisi OCP arka ucuyla `assemble()`'dan bağımsız hesaplanır.

## Kabul testi (checks/step_kabul.py)
0. İzlenebilirlik: manifest'teki params/bom sha256 güncel dosyalarla aynı; STEP sha256 manifestle aynı (eski STEP teslim edilemez).
1. Sayı: COMPLETE'teki yaprak instance sayısı = params instance sayısı = bom qty toplamı; her grup STEP'i yalnız kendi instance'larını içerir, grupların birleşimi = COMPLETE.
2. Konum: her instance'ın global konumu (öteleme ≤ 0,01 mm) ve dönüş matrisi (≤ 1e-6) kaynakla aynı.
3. Ad: instance adları kümesi birebir; üst grup / CAD grubu ara düğümleri doğru ebeveynde.
4. Geometri: her katı `BRepCheck_Analyzer` geçerli; katı sayısı, hacim (göreli ≤ 1e-5) ve global bbox (≤ 0,1 mm) kaynakla uyumlu.
5. Round-trip: STEP FreeCADCmd ile yeniden içe aktarılınca ağaç (COMPLETE → CAD grubu → üst grup → instance), adlar, global Placement'lar, hacim ve geçerlilik korunuyor.
6. Master: `HPDC_M4_MASTER.FCStd` FreeCADCmd ile yeniden açılınca 301 Part::Feature, adlar, zincir, global Placement, PartID/CadGrup, isValid ve hacim kaynakla aynı.
İzlenebilirlik sha'sı params/bom + parts/*.py + lib/geo.py + assembly/assemble.py'yi kapsar (iki yönlü karşılaştırma). Hacim toleransı göreli 1e-4 (FreeCAD↔OCP arka uç farkı ~1e-5).
FreeCADCmd bulunamazsa test **başarısız** olur (skip değil): `FREECADCMD` ortam değişkeni → PATH (`FreeCADCmd`, `freecadcmd`) → bilinen kurulum yolları.

## Komutlar
```
FreeCADCmd -c "exec(open('tools/cad_export.py').read())"      # veya freecadcmd
uv run --with pytest pytest -q checks/step_kabul.py
```

## 2026-11-23 taslağından aktarılan şartlar
- **Masaüstü teslim kopyası:** step_kabul YEŞİL olduktan sonra `out/cad/HPDC_M4_COMPLETE.STEP` kullanıcı masaüstüne `C:\Users\pc\Desktop\HPDC400_SolidWorks.step` olarak kopyalanır (repo dışı, git'e girmez). Kabulden geçmemiş STEP kopyalanmaz.
- **Hareket regresyonu:** export sonrası statik kontrolle birlikte `uv run python checks/motion_check.py 8` ve `uv run python checks/motion_check.py 8 --kalip-yuksekligi` çalışır; ikisi de `CARPISMA cifti: 0` ve çıkış kodu 0 vermeli.
- **Kullanıcı notu (teslimde söylenir):** STEP içe aktarılmış geometridir; SolidWorks'te yerel `SLDASM` FeatureManager geçmişi ve mate ilişkileri oluşmaz. Kalıcı değişiklik JSON'a yapılır.

## Uygulama sırasında çıkanlar (2026-12-15)
- FreeCAD arka ucunda `geo.cyl/box` yerel ofseti `Shape.Placement`'ta tutar; dışa aktarıcı bunu geometriye gömer (`transformShape(m, True)`) ve her instance için yerel bbox = build_part bbox'ı kontrol eder (301/301).
- A121/A160/A183 boru dirseklerinde uç uzatması r idi → uç yüzü komşu silindire teğet; FreeCAD'de sıraya bağlı geçersizlik ve BREP yaz-oku (FCStd) sonrası geçersizlik. Uzatma 0,5·r (KORNER_K) yapıldı, A160 ağız yüzü/bilezik 0,1 mm içeri. DESIGN ASSUMPTION: dirsek dış köşesi dolgusuz (hacim −%4…−%10). Düzgün köşe için GEO_TALEBI: `geo.sphere`.
- A126 portu gövdeye nokta temaslıydı → port_d/2 gömüldü.
- `checks/test_runtime_contract.py` cp1254 testi yerel kodlamaya bağlıydı (Linux'ta kırmızı) → `encoding="cp1254"`.
- Grup sayıları: FRAME 7, CLAMPING 115, INJECTION 23, HYDRAULIC 139, ELECTRICAL 17. ELECTRICAL hacminin ~%89'u dolu pano kutusu A72; kablo/kanal/klemens yok.
- CAD çıktıları git dışında (out/ ignore) — kullanıcı kararı; yeniden üretim deterministik, manifest sha'ları tutar.

## Kapsam dışı
SolidWorks FeatureManager geçmişi; App::Link paylaşımlı ürünler; renk/malzeme aktarımı (ileride); MASTER → JSON geri yazımı.
