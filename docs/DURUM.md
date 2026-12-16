# Durum: kaldığımız yer

_Son güncelleme: 2026-12-16 (öğleden sonra kapanışı). Her `/kapanis`'te baştan yazılır (en fazla ~60 satır)._

## Şu an
- Modelde 302 instance ve 46 hat var (A160: Hidrolik hatlar).
- Kontroller YEŞİL:
  - check.py: HATA 0 / UYARI 0.
  - motion_check 8 ve `--kalip-yuksekligi`: 0 çarpışma.
  - Son tam tarama (5b01c62/b169e7f): step_kabul 32 passed, pytest 11, hidrolik/elektrik OK.
- Bugün yapılanlar:
  - **A23: Arka plaka (mafsal taşıyıcı):**
    - İki yanda tek parça döküm yan duvar: 60 mm kalın, |Y| 427..487, öne 525 mm uzanır.
    - İç yüzlerde kızak yuvası (40×100×428) ve 2 kızak yağlama nipeli (yag_KZ).
    - bbox [1100,-487,-490,1805,487,490].
  - **A31: Çapraz kafa:**
    - Kanat kolları ve CuSn12 bronz pabuçlarla yan duvar kızağında yataklanır.
    - Tüm strok ve kalıp yüksekliklerinde asgari boşluk 13 mm; pabuç basıncı 0,59 MPa.
  - **A187: Kalıp açma konum cetveli (VR1):**
    - Manyetostriktif, 300 mm strok, A23 +Y iç yüzünde.
    - Mıknatısı A31 kanadında.
  - **VR1 → AI10.1:**
    - Kanal artık çapraz kafa yolunu okuyor (0..238 mm, 4–20 mA).
    - `S.KALIP_ACIKLIK_mm` kinematikten türetiliyor (lib/elektrik_mantik.py `kalip_esleme`); kalıp yüksekliğinden bağımsız.
    - Elektrik testleri 33 senaryo, 0 hata.
  - **Parça adları:**
    - Tüm bom Türkçe; 9 ana grup adlandırıldı; 32 "(varsayım)" etiketi kaldırıldı.
    - Ürün ağacı `docs/URUN_AGACI.md`'de "A57: Enjeksiyon taşıyıcı konsol" biçiminde (tools/adlar_tablo.py üretir). FreeCAD etiketleri de aynı biçimde.
  - **OLCU_TALEBI-3 kararı:** Yol 1, yardımcı blok. Uygulanmadı; yeni oturum promptu hazırlandı.
- A65: Enjeksiyon valf bloğu karar paketi `docs/a65_kanal/`:
  - hidrolik_analiz + Ek-2.
  - olcu_turlar TUR 1–3.
  - `K_hidrolik_taslak.patch`: uygulanmadı, `git apply --check` temiz.
- Ortam:
  - `uv run python ...`; pytest `uv run --with pytest pytest -q checks/<dosya>`.
  - Fable kredisi yok, olcu-mimari Opus ile çalışıyor.

## Açık noktalar
- **OLCU_TALEBI-3 uygulaması:**
  - Y1.1/Y1.2/Y1.6/Y1.10 yardımcı bloğa; A65 zarfı 600×300×150 ve +X yüzü X -1930 korunur.
  - AD portu; Y1.6'ya küçük B portu; T3 (DN25) ayrı dönüş hortumu.
  - K kavramının T/T2 kayması (-2060→≈-2485) ve A64: Akümülatör toplayıcı borusu (3 dirsek) geçerli.
- **Mevcut port ihlali:** B portu–P eti 4,0 mm, B–Pi 4,43 mm. Öneri: B derinliği 40→20, Pi 30→20.
- **Arıza basınçları:**
  - Faz 3'te Y1.5 kapanırsa B 487 bar; Y1.10 T'ye açmazsa PB 275 bar.
  - Y1.4 X hattı mekiksiz.
  - Ayrı Y drenaj hattı önerisi var.
- **A23 kızak yağlama:** yeni yag_KZ nipellerine hat yok (H53/H54, hidrolik-muhendisi).
- VR1'in gerçek çıkış tipi VERI_BEKLIYOR.
- DI5.08 "mafsal kilitli" şalteri yeni ölçüye bağlansın mı? (karar)
- step_kabul test_6 docstring'i hâlâ "301" diyor.
- **ELEKTRIK_TALEBI:**
  - DO7.02 (S120) PLC ifadesi yok.
  - DO7.16 (S118) piston geri süresince açık olmalı.
  - A35: Kapama silindiri geri hızı 400 / 353 mm/s tutarsız.
  - Adım zaman aşımı alarmı yok (karar).
- **Hat ihlalleri:**
  - H02H 5 büküm.
  - A41: Hidrolik itici silindiri A portu 7,8 m/s.
  - A65 dönüşü DN51 6,7 m/s.
  - H08 A31'e 13 mm.
  - H20R2 gusset yok.
  - H22/H03/H12 dirsek sayısı fazla.
  - H20H/H20H2 dp hatlar.json'a yazılmadı.
- Maça P (H38) 140 bar basınç düşürücüsüz (karar önerisi). A120: Elektrik motoru M1 %104 yüklü.
- A132: Kapama kartuş valf NG16'da ~23 m/s. A131 havşa uzunluğu params'ta değil.
- GEO_TALEBI: `geo.torus`. check.py, FreeCAD BREP geçerliliğini görmüyor (step_kabul görüyor).
- **Altyapı:**
  - hpdc400/freecad MCP'leri bu PC'de açılmıyor (uv pywin32 dosya kilidi).
  - `.claude/skills/gs-skills` commit kararı bekliyor.
  - Eski `pre-pull-local-work` stash'i duruyor.
  - `s_of` iki kopya ve eski sabitler temizlenecek.
- Fikirler (fikirler.md): CI (GitHub Actions), ortak parça şablonları, canlı telemetri.

## Sıradaki adım
- **Yeni oturum:** OLCU_TALEBI-3'ü yardımcı blokla uygulamak. Hazır prompt sohbette verildi. Sırası:
  1. hidrolik-muhendisi: devre onayı ve patch.
  2. olcu-mimari: ID, instance, kanallar; OCP ile ≥5 mm et ve net bağlantısı.
  3. parca-cizer: çizim.
  4. test-kosucu: kontrol.
- Sonra:
  - Kızak yağlama hatları.
  - ELEKTRIK_TALEBI.
  - Arıza modları (Kademe 3, teşhis için şart).
  - Kalan hat ihlalleri, `geo.torus`.
  - Kademe 7. Alt plan A en sonda.
