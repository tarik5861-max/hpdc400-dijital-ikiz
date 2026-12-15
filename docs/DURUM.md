# Durum — kaldığımız yer

_Son güncelleme: 2026-12-15 (öğleden sonra). Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Model 301 instance, 46 hat (A160). Kontroller YEŞİL (2026-12-15, out/test_kosucu_2026-12-15.txt): check.py HATA 0 / UYARI 0; pytest 11 passed (test_a65_donus_kabul, test_plunger_itici_aciklik, test_runtime_contract); hidrolik + ağ testleri OK; elektrik 32 senaryo 0 HATA; açık kalıp 4/4 TEMİZ; itici tarama 0; motion_check vuruş alt/orta/üst 0/0/0 ve `--kalip-yuksekligi` 0.
- 2026-12-15 (commit 2366963): takip edilmeyen iki kabul testi yeşile çekildi ve depoya alındı (+ test_runtime_contract, pyproject.toml, uv.lock).
  - A65 dönüşü: A65 portları sabit; braket uçları BRK_A65_T/T2 ve TEE_T2R aşağı (Z-420/-560) ve -Y 80 mm. H20H 1250, H20H2 1460 mm; H20H2 U-halkası kaldırıldı. A176 braketi güncellendi (H02R için r30 geçiş deliği). Döküm: out/olcu_2026-12-15_A65_donus_rota.txt, notlar docs/olcu_notlari.md.
  - `lib/kinematics.pose_full(s, P, die_height=None, plunger_px=0.0)`; `PLUNGER_GROUP=("A52","A186")`.
  - `checks/itici_tarama.py`: 65 mm strok limiti + 300 mm açıklık (s≈0,841) taraması; `_aciklik_mm()`, `s_of()`, `tarama_s_degerleri()`.
- Önceki gün/oturum: A65 bloğu 600×300×150, A55 PB d32 portu (commit 60a2877); Kademe 4 adım 3 arıza enjeksiyonu; Kademe 1b çevrim makrosu (FreeCAD'de canlı denenmedi).
- Ana ölçüler: tank A61 784 L; hızlı vuruş 3,0 m/s (2771 L/dk, ACC1 ×4); P1 191 L/dk, mil 57,2 kW (%104, SINIRDA); A14 min SF 1,11.
- Ortam: Python `uv run python ...`; pytest `uv run --with pytest pytest -q <dosya>`. `motion_check.py --vurus-tarama` / `--kalip-yuksekligi` (>8 dk). Fable kredisi yok → olcu-mimari Opus ile.
- hpdc400 ve freecad MCP sunucuları bu oturumda bağlanmadı; kontroller doğrudan script ile çalıştı.

## Açık noktalar
- **ELEKTRIK_TALEBI:** DO7.02 (S120) PLC ifadesi yok, öneri `S.ENJ_IZIN and S.FAZ2`; DO7.16 (S118) piston geri (DO7.26) süresince de açık olmalı; `plunger.geri_mm_s` 400 vs P1 353 mm/s tutarsız.
- Adım zaman aşımı alarmı YOK: KAPAMA/ACMA/ITICI_* adımlarında arıza sessiz takılır (karar bekliyor). Maça limit sensörü kanalı yok.
- Hat ihlalleri: H02H 5 büküm ihlali; A41 A portu d16 7,8 m/s; A65 dönüşü DN51 6,7 m/s (60 ms); H08 A31'e 13 mm; H20R2 gusset yok; bükülme H22 8, H03 9, H12 7 dirsek.
- A65 dönüş DESIGN ASSUMPTION: DN51 Rb 450 (katalog teyidi yok), braket kotları; hatlar.json `dp_bar_tahmin` uzayan H20H/H20H2 için yeniden hesaplanmadı (hidrolik-muhendisi). `hat_senkron --u-ara` H20H2'yi dışarıda tutmalı.
- Maça P (H38): 140 bar basınç düşürücüsüz = KARAR ÖNERİSİ, onaysız; H38 son bacak 25 mm.
- A65 diğer varsayımlar: kartuş yüz ataması, kapak konumları, PB boss h20 (≤10 kuralına istisna), O-halkalı doğrudan temas, 10 mm ara flans, Y1.10 harici NG16; A54.A oval kesim derinliği params'ta yok.
- `s_of` iki kopya (checks/acik_kalip_tarama.py ve checks/itici_tarama.py) → ortak yere taşınabilir.
- SAHA KONTROLÜ YOK (KARARLAR 2026-12-15): aşağıdakiler dijitalde hesap/katalog/mühendislik varsayımıyla kapatılır, DESIGN ASSUMPTION olarak işaretlenir: faz-geçiş konumları, enkoder gecikmesi, ST2, maça hızı, yağlama çıkışı↔pim, M1 katalog, DI5.30/31, A127/KA9, KT1, TC1, DB68.A09, S424/U16, kartuş dP-Q eğrileri, RF1 dP.
- 26 parçada ad/işlev "(varsayım)": A14 A42 A57 A59 A63 A64 A66 A92 A96 A97 A122 A123 A127 A128 A142..A145 A161 A164 A165 A170 A171 A175..A177.
- CAD dağıtımı: Python+JSON → FCStd master → grup STEP'leri (fikirler 2026-12-15) + STEP otomatik kabul kontrolü şartı (KARARLAR 2026-12-15). SolidWorks STEP planı (docs/superpowers/plans/2026-11-23-...) henüz commit edilmedi.
- Commit edilmemiş yerel dosyalar: `.claude/skills/`, `docs/A65_DONUS_KARAR_RAPORU.md`, `docs/superpowers/plans/2026-11-23-hpdc400-solidworks-step.md`, `docs/superpowers/specs/` (kullanıcıya soruldu). Eski `pre-pull-local-work` stash'i duruyor.
- Temizlik: `parts/A21_sabit_plaka.py` ~satır 29 sabit sayı; `docs/olcu_notlari.md` eski A14 tablosu; `lib/hidrolik_mantik.py` eski sabitler.
- Push: yerel main origin'in önünde, push kullanıcı onayı bekliyor.

## Sıradaki adım
- Yeni sohbet, tek iş: CAD dağıtım hattı (FCStd master + 6 grup STEP) ve `checks/step_kabul.py` (sayı, konum, ad, geometri, round-trip).
- Sonra: temsili 15 parçanın detaylandırılması (katalog + DESIGN ASSUMPTION; parca-cizer, ölçü gerekirse olcu-mimari): A65 ve A130 iç kanallar, A132/A133 kartuş+bobin, A131 kelepçe, A52 soğutma yolu, A101 spline+kaplin, A61 flanş cıvataları, A63 cıvata/gerdirme, A64/A183 boru+flanş, A123/A182 kelepçe/cıvata, A143 dozaj hattı, A67 verici.
- Sonra: ELEKTRIK_TALEBI (elektrik-mantik), H20H/H20H2 dp yeniden hesabı + kalan hat ihlalleri, zaman aşımı alarmı kararı, Kademe 7.
- Alt plan A (tonaj → ölçülendirme motoru) en sonda.
