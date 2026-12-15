# A65 iç kanalları – hidrolik karar analizi (OLCU_TALEBI-3)

Tarih: 2026-12-15 · Hazırlayan: hidrolik-muhendisi (Kademe 3) · Durum: ANALİZ (params/parts/hidrolik.json DEĞİŞMEDİ)
Etiket: tüm değerler **DESIGN ASSUMPTION** (katalog + hesap; saha verisi yok, KARARLAR 2026-12-15).
Hesap: `uv run python a65_kanal.py <kök>` (betik bu raporun Ek A bölümünde; fluids 1.3.1: `friction_factor`, `bend_miter` (Rennels), lib `hat_kaybi_A64`). Debiler `params/hidrolik.json a65_ic_devre_sonuc`'tan okunur (türetilmiş, yeniden üretilmedi).

**Güvenlik ön adımı (CLAUDE.md kural 10):** A65 üzerinde yapılacak her işten (ölçüm portu delme, kartuş/kapak sökme, kanal tapası) önce: LOTO 1-7 → S121 (DO7.15) + elle DV1, PT2 < 2 bar 10 s + manometre → S118 (DO7.16) ile PA boşalt, DB68.PCARP < 2 bar → Y1.4 arkasında hapsolmuş kapak basıncı (faz 3 sonu 285,7 bar) DB68.PENJ_G + A54 PG_ARKA < 2 bar → DB68.PENJ_C (B) < 2 bar. Sensör yeri değişirse PENJ_G Y1.4'ün **A54 tarafında** (AA neti) kalmalı (KURAL_HIDR_HAPSOLMA).

---

## 0. Yeni bulgular (olcu-mimari listesine ek)

1. **(a) seçeneği "A64 iniş y≈-45" geometrik olarak olanaksız.** A64'ün son dikey bacağı z1250'den blok üstüne iner (`parts/A64_toplayici_boru.py`). A13_3 üst kolonu Ø120, y=0, z=370, X -2610..-260 aralığında A65'in tüm boyunu kaplıyor. y=-45'te boru (OD90) y -90..0 aralığını tarar ve **her vuruş konumunda kolonu keser**. Dikey düşüş için koşul |y| ≥ 60+45+açıklık: 5 mm açıklıkta 110, 10 mm'de 115. d65 blok kanalı için ise |y| ≤ 112,5. Üst yüzden giriş penceresi bu yüzden çok dar: y ∈ [-112,5; -110] (OD76 son parçayla [-112,5; -108]) ve x ∈ [-75; -42] (aşağıda, §3). Bu pencerede flanş sığmaz.
2. **Üst yüz kapak bandı (bilinen ama çözülmemiş):** |y| < 60 bandında "üst" vuruşta yalnızca 10 mm yükseklik var. NG32 kapakları (100 mm) |y| ≥ 65 şeridine (85 mm) sığmaz. Y1.7, Y1.8 ve Y1.9 üst yüzde kalamaz. Y1.1, Y1.2 ve Y1.6 (NG25, 85 mm) ancak tam sınırda sığar. Mevcut kartuş yerleşimi bu yüzden zaten revizyon istiyor. Bu, A seçeneğinin kapsamını büyütüyor.
3. **NG50 eksenel koridorları çakışıyor:** Y1.3'ün tabanı y=+28'de, Y1.5'in tabanı y=-28'de; x aralıkları da örtüşüyor (-45..45 ve -5..85). Y1.3'ün eksenel portu (ACC) ve Y1.5'in eksenel portu (B) aynı 56 mm'lik koridoru paylaşmak zorunda kalıyor. Bu, olcu-mimari raporundaki 2 numaralı sorunun asıl nedeni.
4. **Arıza basınçları (devre konusu, bu OLCU'nun dışında):** Faz 3'te Y1.5 kapanırsa B tarafı 285,71 / 0,5867 = **487 bar** olur. Y1.10 faz 3'te T'ye açmazsa PB **275 bar** olur. Et kuralı ve emniyet için KARAR_ONERI-4.

---

## 1. Net tablosu – zorunlu ve taşınabilir bağlantılar

| Net | Zorunlu iç bağlantı (A65 içinde) | Dışa / ayrı bloğa taşınabilir |
|---|---|---|
| **ACC** | A64 girişi → Y1.3 eksenel; ACC → Y1.8 eksenel | Hayır. Giriş noktası yüzü serbest (üst pencere veya -Y yan giriş) |
| **AD** (A_düğüm) | Y1.3 radyal (D1) → Y1.4 eksenel (2909 L/dk); Y1.1 radyal, Y1.2 radyal → AD | Hayır (en yüksek debi, en kısa olmalı) |
| **AA** (A54.A) | Y1.4 radyal → alt oval A; Y1.7 eksenel; Y1.11 eksenel | **Sensör PENJ_G:** AA üzerinde kalmak şartıyla taşınabilir (düz d6, §2). Y1.11 ve Y1.7 iç kalmalı (hapsolmuş basınç koruması kısa yolda olmalı) |
| **B** | +X B port (A183_1) → Y1.5; B → Y1.6 radyal | Y1.6 kolu (191 L/dk) gerekirse dış boruya taşınabilir; Y1.5 kolu iç kalır |
| **PA** | alt PA → Y1.8 radyal; PA → Y1.9 eksenel | Hayır (A183_2 ara flanşı sabit) |
| **PB** | alt PB (A55 doğrudan) → Y1.10 A | **Y1.10 montaj yeri serbest** (A65_icinde=false). PB'ye yakın konum seçilirse kanal kısalır |
| **P** | P port → Y1.1/Y1.2/Y1.6 girişleri; P → Y1.10 P | **Opsiyonel:** batı kolonu için 2. P portu + dış hortum (H02H'den tee). Bu, P'nin NG50 bandını geçme sorununu kaldırır |
| **T** | Y1.5 radyal → T+T2; Y1.7, Y1.9, Y1.11 → T; Y1.10 T | Y1.10 T kolu dışa alınabilir (Y1.10 harici valf) |
| **Pi / X** | Pi port → NG6 pilotları | **Opsiyonel:** kapak üstü pilot dağıtımı / dış boru (NG50 kapaklarına ≥ iç Ø9) |
| **Y** (pilot drenaj) | — | **Önerilen: ayrı dış drenaj** (şu an Y portu yok; S424 pilot drenajı ve NG6 T'leri ana T'nin basınç tepelerinden ayrılmalı) |
| **Sensör** | AA'ya d6 | Taşınabilir (bkz. AA satırı) |

Kartuş bağlantı kuralı (ISO 7368, yaklaşık): radyal port D1 penceresinin çevresinde herhangi bir yerden bağlanabilir; kapak conta bandına girilmez. Eksenel port yalnızca boşluk tabanından, eş eksenli D3 uzatmasıyla bağlanır. Pencere/conta derinlikleri SAHA_DOGRULAMA'dadır (katalog).

---

## 2. Tasarım debisi, izin verilen hız, kanal çapı

İzin verilen hızlar (DESIGN ASSUMPTION):
- **G (geçici, ≤100 ms):** 15 m/s. Proje sınırı: hidrolik.json `kanal_hiz_sinir_m_s`, KARARLAR 2026-11-25.
- **Basınç, sürekli:** 6 m/s. Kısa blok kanalında (< ~300 mm) 8 m/s kabul edilir.
- **Dönüş, sürekli:** 4 m/s. Kısa kanalda 6 m/s.
- **Pilot X, sürekli:** 6 m/s.
- **Drenaj Y:** 2 m/s.
- **Emme:** 0,6–1,5 m/s. A65'te emme neti yok.

Sürekli değerler katalog tipik aralığıdır (Rexroth / Parker / Vickers eğitim kitapları: basınç 3–6, dönüş 2–4, emme 0,6–1,5 m/s). Sayfa referansı doğrulanmadı → SAHA_DOGRULAMA (katalog).

Matkap çapı tercih listesi: 4, 5, 6, 8, 10, 12, 14, 16, 18, 20, 22, 25, 28, 30, 32, 35, 38, 40, 42, 45, 48, 50, 52, 55, 60, 63, 65, 70.

| Net / segment | Q (L/dk), faz | Sınıf | d_min → standart (v m/s) | Paralel seçenek | Öneri |
|---|---|---|---|---|---|
| ACC gövde + Y1.3 kolu | 2718,2, f2 60 ms | G | 62,0 → **d63** (14,5) | 2×d45, 3×d38 | **d65** (13,7). Paralel yalnızca tek d65 sığmazsa |
| ACC → Y1.8 | 578, f3 ~33 ms | G | 28,6 → d30 (13,6) | 2×d22 | **d35** (faz 3 yükselmesi, §3) |
| AD: Y1.3 → Y1.4 | 2909,4, f2 | G | 64,2 → **d65** (14,6) | 2×d48, 3×d38 | d65, tek ve düz |
| AD ← Y1.1 / Y1.2 | 191,2, f1/f2 | S_P | 26,0 → d28 (5,2); kısa d25 | — | d25–28 |
| AA: Y1.4 → oval | 2909,4, f2 | G | 64,2 → **d65** (14,6) | 2×d48 | Y1.4 D1 penceresinden doğrudan aşağı (≈40 mm) |
| AA → Y1.7 | 325,9, f5 1,42 s | S_T | 41,6 → d42 (3,9); kısa d35 | — | **d35** (NG32 oturma Ø32 ile uyumlu) |
| AA → Y1.11 | 283 (arıza: f3 A55 kapak debisi) | G | 20,0 → **d22** | — | d22 |
| AA → PENJ_G | 0 | — | **d6** (G1/4 ISO 1179-1; min d4) | — | düz delik; L 30 mm → çeyrek dalga ~10,8 kHz |
| B: B port → Y1.5 | 1625,8, f2 | G | 48,0 → **d48** (15,0) | 2×d35 | **d50** (13,8) |
| B → Y1.6 | 191,2, f5 | S_P | d28; kısa d25 | — | d25 |
| PA → Y1.8 | 578, f3 | G | 28,6 → d30 | 2×d22 | d32–35 |
| PA → Y1.9 | 261,6, f4 100 ms | G | 19,2 → d20 | — | d25 |
| PB → Y1.10 A | 294,8, f3 | G | 20,4 → **d22** (12,9) | 2×d16 (12,2) | d22; 30 mm katmanda 2×d16 |
| P gövdesi | 191,2 sürekli | S_P | 26,0 → d28; kısa d25 | **2×d20** (5,1) | d25–28; NG50 üstü 30 mm katmanda 2×d20 |
| P → Y1.10 P | 19,2, f5 | S_P | d10 | — | d10 |
| T: Y1.5 → T+T2 | 1625,8, f2 | G | 48,0 → **d48** | 2×d35 | d50; T ve T2 port tabanlarını aynı kanal keser |
| T ← Y1.7 | 325,9, f5 | S_T | d42; kısa d35 | — | d35 |
| T ← Y1.9 / Y1.10 / Y1.11 | 261,6 / 294,8 / 283 | G | d20 / d22 / d22 | — | d25 / d22 / d22 |
| Pi / X | 6 sürekli; 60 geçici (VARSAYIM NG6) | X / G | d5 / **d10** | — | d10 |
| Y drenaj | 6 sürekli; 60 geçici | Y | d8 / d16 | — | d12 iç, dış boru 16×2 |

Paralel kanal yalnızca şu durumda kullanılmalı: tek kanal için gereken katman kalınlığı (d + 2×et) yoksa. Örnek: NG50 boşluğunun üstünde ve altında yalnızca 30 mm var; buradan en fazla d20 geçer. Büyük netlerde tek d65 tercih edilmeli; ara kesişim ve tapa sayısı daha az olur.

**Katman kuralı (150 mm blok):** d ≥ 48 olan tüm netler (ACC, AD, AA, B, T-ana) pratikte tek katmanda kalır: merkez z ≈ 187–263, yani NG50 eksen seviyesi. Bu netler plan görünüşünde birbirini **kesmemeli**. Kesişme yalnızca NG50 boşluğu, üst kartuş ve alt port bulunmayan bölgede mümkündür. O durumda d65 altta, d48 üstte olur ve merkezler arası en az 62 mm gerekir. d ≤ 20 netler NG50 üstündeki/altındaki 30 mm katmanlardan geçebilir. d ≤ 32 netler, üst kartuş altındaki ≈ 45–65 mm katmandan geçebilir.

**Tapa kuralı:** ISO 1179 tapa serisi G2'de biter (diş dibi ~56,6). d ≥ 60 kanal ağzı tapalanamaz. Bu kanallar bir boşluk veya port içinden açılmalı ya da ISO 6162/6164 kör flanşla kapatılmalı.

---

## 3. Seçenek karşılaştırması

Temsili güzergâh uzunlukları ve köşe sayıları Ek A betiğinde. Delik köşesi için K = `bend_miter(90)` ≈ 1,2 kullanıldı. Kesin değerleri olcu-mimari güzergâhı belirler.

Referans (mevcut model, iç kanal kaybı hariç):
- kısma payı 107,1 bar
- p_B 3,74 bar
- ivme rampası 12,4 bar
- faz 3 kapak 285,71 bar

| | **A** tek kat 150, A64 iniş taşı + Y1.7/PB yer değişimi | **B** iki katlı sandviç (110 ana + 40 ara plaka) | **C** AD / pilot / sensör dışa | **A′+C** (önerilen hibrit) |
|---|---|---|---|---|
| Uygulanabilirlik | **Yazıldığı haliyle hayır.** y-45, A13_3 ile çakışıyor (§0-1). Y1.7/PB değişimi tek başına yetmez: koridor çakışması (§0-3) ve kapak bandı (§0-2) duruyor | NG50 (D1 90 + 2×10 et = 110) ve NG32 (85 + 20 = 105) boşlukları bölme düzlemini geçemez. Bütün kartuşlar 110 mm ana blokta kalırsa olur | **AD dışa alınamaz** (2909 L/dk, ivme). Pilot, Y ve sensör dışa alınabilir. Tek başına ACC ve koridor sorununu çözmez | ACC -Y batı yan giriş (veya dar üst pencere) + Y1.5 kaydırma + NG32'ler yan yüze + P/Pi/Y/sensör sadeleştirme |
| Faz 2 A yolu ek Δp | 6,3 bar (ACC 2,6 + AD 2,1 + AA 1,6) | 6,5 bar | 6,3 bar | 6,3 bar (+0,1 dirsek) |
| B+T ek Δp → p_B | 4,4 → **8,2 bar** | 4,4 → 8,2 bar | 4,4 → 8,2 bar | 4,4 (B 3 köşeyle ~+1,0) → ~9 bar |
| Kısma payı (> 12,4 olmalı) | **98,2** | 98,0 | 98,2 | **~97,5** |
| Faz 3 yükselme sırasında kapak Δp (son değer statik, değişmez) | -10,3 bar (Y1.8 d32) | -17,0 bar (+4 köşe) | -9,5 bar | d35 ile ≈ -6 bar |
| A64 hattı (lib `hat_kaybi_A64`) | y-45 x980: sabit 1,18, ivme 12,25 (çakışma!) | A ile aynı | değişmez | yan giriş x_end 670: sabit 1,15 + dirsek 0,10, **ivme 12,43 → 10,99** |
| Etkilenebilecek testler | hidrolik_testleri T5: NG32 -X yüze geçerse yüz kontrolü (yan_-X) OK beklenir; blok 150 korunur. a65_donus: etkilenmez (T/T2 sabit). check.py: A64 ↔ A13_3 KIRMIZI | **T5 kırılır**: `blok_mm == [600,300,150]` ve üst NG32 gerekli 145 > 110. lib + test yeniden yazılır, yeni BOM ID gerekir | a65_donus etkilenmez (H02H/H11H/Y bu testte yok). check.py: yeni hortum çakışma taraması | T5 yeşil kalır. a65_donus etkilenmez. hidrolik_ag ve hidrolik_testleri debi/hız sabitleri değişmez. check.py: A64 yeni rota taranır |
| A64 / A183 / H20x etkisi | A64 main_run.y, x_end | A64 aynı (A gibi). A183_2 PA ve A54 A oval, plaka içinden ek O-halka arayüzü | H02H tee / 2. P hortumu, yeni Y hattı (hatlar.json). A183 ve H20x değişmez | A64 main_run.y ≈ -215, x_end ≈ 670, son bacağa +1 dirsek (0,5r kuralı, mevcut dirseklere dokunulmaz). A183_1/_2, H20H/H20H2/H20R değişmez |
| Risk | Yüksek: çözümsüz | **Yüksek:** oluk ayırma kuvveti 340–400 kN/oluk → oluk başına 6–7 adet M16 10.9 (toplam ~20 ek civata, yoğun blokta). Ek sızıntı yolu, esneme | Orta: pilot dış borusu iç Ø7 ise 60 L/dk'da 27,6 bar → lojik açılma yavaşlar; en az iç Ø9 (9 bar). Hortum rafı kalabalığı | Orta: et 5–11 mm sınırda; OCP doğrulayıcısıyla kanıtlanmalı. Yeni dirsek orkestratör onayı ister |
| olcu-mimari'ye istek | Uygulanmaz | Uygulanmaz | §5'teki dış port listesi | §5 kısıt listesi |

Seçenek B'de kartuşların tümü 110 mm ana blokta olsa bile, büyük netler yine NG50 seviyesinde tek katmanda kalır. Ara plaka yalnızca küçük netlerin kesişmesini kolaylaştırır; bu fayda A′+C'de 2×d20 ve dış P/pilot ile daha ucuza alınır.

---

## 4. Öneri

**A′+C hibrit:** 150 mm tek blok korunur, sandviç yapılmaz.
- ACC, -Y yüzün batı bölgesinden yandan girer: x ≤ -45, A64 son bacağı y≈-215'te bloğun dışında iner. Üst pencere (x -75..-42, y -112,5..-108) yalnızca yedek seçenek.
- Y1.5 +x yönünde kaydırılarak Y1.3 eksenel koridoru açılır.
- NG32'ler (Y1.7/Y1.8/Y1.9) A13_3 bandı dışına, yan yüzlere (öncelikle boş olan -X yüzüne) alınır. Y1.7 AD bandının dışına çıkar.
- Y1.10, PB'ye yakın konuma alınır.
- Pilot X/Y kapak üstünden, Y ayrı drenajla; PENJ_G Y1.4 D1 penceresine düz d6.

Gerekçe: AD ve ACC'nin kısa ve düz kalması kısma payını ~98 bar'da tutar (> 12,4). A64 ivme Δp'si 1,4 bar düşer. a65_donus, A183 ve H20x'e dokunulmaz. B'nin civata, sızıntı ve test/BOM maliyeti yok.

---

## 5. olcu-mimari'ye kısıt listesi

**Sabit (değişmez):**
- Blok zarfı 600×300×150; +X yüzü X-1930.
- -Y yüz portları P (240, z260) d32, T (170, z190) d51, T2 (170, z260) d51, Pi (285, z210) d10. H02H/H20H/H20H2/H11H uçları bunlara bağlı.
- +X B port (y-90, z245) d76 (A183_1).
- Alt yüz: PA (-100,0) d50 (A183_2), PB (70,0) d32 (A55), A oval x165..215.
- Y1.3 +Y yüzde S424 kapağıyla (x0); Y1.4 +X yüzde, A ovalinin üstünde (y55).
- Mevcut A64 dirsekleri.

**Serbest:**
- A64 `main_run.y` ve `x_end_local`, A13_3 koşuluyla: dikey düşüş |y| ≥ 115 (10 mm açıklık).
- ACC giriş yüzü ve konumu.
- Y1.5'in -Y yüzdeki x konumu.
- Y1.7/Y1.8/Y1.9/Y1.11/Y1.1/Y1.2/Y1.6'nın yüzü ve konumu.
- Y1.10 montaj yeri, A67_1 konumu, kanal güzergâhları, tapa/kör flanş yerleri.

**Hidrolik kısıtlar:**
1. Çaplar (asgari): ACC d65 (2×d45 kabul), ACC→Y1.8 d35, AD d65, AA d65, B d50, T-ana d50, Y1.7 kolları d35, PA→Y1.8 d32, PA→Y1.9 d25, PB d22 (2×d16), P d25 (2×d20), Y1.11 d22, Y1.10 T d22 / P d10, Pi d10, Y d12, sensör d6.
2. Koridor: Y1.3 eksenel portuna ACC eş eksenli D3 uzatmasıyla gelir. ACC kanal ekseni ile Y1.5 boşluğu arasında ≥ 32,5 + 5 gerekir; Y1.3 x0'da kalırsa bu |x(Y1.5)| ≥ ~83 demektir (şu an 40). Y1.5 B eksenel bağlantısı yalnızca D3 bölgesinden yapılır; D2 conta bandına ≥ 5 mm et.
3. AD bandı: x 45..178 aralığında, y 55 ± 37,5 ve z 187..263 içinde başka net olmamalı (Y1.7 buradan çıkar).
4. Üst yüz: |y| < 65 bandında 10 mm'den yüksek hiçbir eleman olmamalı (kapak, pilot, sensör, flanş). A67_1 için |y| ≥ 85.
5. PENJ_G: AA netinde kalır. Öneri: Y1.4 D1 penceresine üstten düz d6, yaklaşık (240, ≥85). Y1.4 kapak civatalarına ≥ 5 mm et.
6. Kanallar 30 mm katmanlarda (NG50 üstü/altı) kapak civata dişli deliklerine ≥ 5 mm et bırakmalı. M16/M20 diş boyu ~1,5d.
7. d ≥ 60 kanal ağzı dış yüze açılmaz (tapa yok); boşluk veya port içinden açılır ya da kör flanşla kapatılır.
8. Aynı net kanalları ya en az d/3 kesişir ya da ≥ 5 mm ayrık kalır (bıçak sırtı kenar yok).

**Et (farklı netler, dış yüz ve civata delikleri dahil):** §6 tablosuna göre.

---

## 6. Kanallar arası et ≥ 5 mm – basınç kanıtı

Model: Lamé kalın cidar denklemi, yarıçap R, et t, r_o = R + t. Gerilme σ = p(r_o² + r_i²)/(r_o² − r_i²); gerekli et t = R(√((σ+p)/(σ−p)) − 1). İnce halka varsayımı **konservatiftir**: gerçek ligament yalnızca bir noktada incedir.

σ_izin VARSAYIM'ları:
- 150 MPa: C45E+N / S355J2, 0→p nabız (60 s çevrim, ~10⁷ çevrim/19 yıl), emniyet ~2.
- 100 MPa: GJS / belirsiz yüzey.

Blok malzemesi params'ta yok → SAHA_DOGRULAMA. Tasarım basınçları VARSAYIM: 170 bar (A56 EN13445 tasarım P ile aynı), B 210, AA 315 (Y1.11).

| Durum (basınçlı taraf) | t_min @150 MPa | t_min @100 MPa | 5 mm'de σ | Sonuç |
|---|---|---|---|---|
| ACC/P/AD/PA/Pi 170 bar, d65 | 3,9 | 6,1 | 120 MPa | **5 mm yeterli** (çelik) |
| ACC/AD 170 bar, NG50 D1 boşluğu R45 | 5,4 | 8,4 | 162 MPa | **≥ 6 mm** |
| B 210 bar, d50 | 3,8 | 5,9 | 116 MPa | 5 mm yeterli |
| PB 210 bar, d25 | 1,9 | 3,0 | 65 MPa | 5 mm yeterli |
| **AA 315 bar, d65** | **7,7** | 12,5 | 222 MPa | **≥ 8 mm** |
| **AA 315 bar, Y1.4 D1 R45** | **10,7** | 17,3 | 300 MPa | **≥ 11 mm** (Y1.4 boşluğu çevresi, dış yüz ve civata deliği dahil) |
| AA 315 bar, Y1.7/Y1.11 d32 | 3,8 | 6,2 | 119 MPa | 5 mm yeterli |
| B arıza 487 bar, d50 | 10,0 | 17,6 | 270 MPa | Ya B emniyeti eklenir ya da B kanalı çevresine ≥ 10 mm |
| PB arıza 275 bar, d25 | 2,5 | 4,1 | 85 MPa | 5 mm yeterli |

Sonuç:
- **5 mm**, ≤ 210 bar netlerde ve d ≤ 65 kanallarda yeterli (çelik).
- NG50 boşluğu ACC/AD netindeyse çevresinde **6 mm**.
- **AA neti (Y1.4 sonrası, 315 bar):** d65 kanal çevresinde **8 mm**, Y1.4 D1 boşluğu çevresinde **11 mm** gerekir.
- Malzeme dökme demir veya alüminyum olursa bu değerler 1,5–2 katına çıkar.
- Kesişen deliklerde gerilme yığılması 2–3 kat olabilir; kritik ligamentler FEA ile doğrulanmalı → SAHA_DOGRULAMA.

---

## 7. KARAR_ONERI

1. (a) "A64 y≈-45" reddedilsin (A13_3 Ø120 çakışması). ACC girişi -Y batı yan giriş olsun: +1 dirsek, 0,5r kuralı. Yedek: dar üst pencere.
2. Sandviç (B) reddedilsin. Gerekçe: oluk ayırma kuvveti 340–400 kN/oluk, ek civata ve sızıntı, T5/BOM değişimi, hidrolik kazanç yok.
3. Et kuralı net basıncına bağlansın: 170 bar → 5 mm (NG50 D1 çevresi 6). AA 315 bar → 8 mm (Y1.4 D1 çevresi 11). Bunun için KURAL_HIDR_* veya A65 doğrulayıcısına "net basınç sınıfı" alanı eklensin.
4. Devre riski (ayrı iş): B arıza 487 bar ve PB 275 bar. B ve PB için emniyet kartuşu, ya da Y1.5/Y1.10 arıza davranışının mantıkla kilitlenmesi değerlendirilsin.
5. Ayrı Y (pilot drenaj) portu ve hattı açılsın: d12 iç, dış 16×2, tanka basınçsız. S424 pilot drenajı ana T tepelerinden ayrılır.
6. Güzergâh kesinleşince `a65_ic_devre_hesabi()` iç kanal Δp'sini içersin (beklenen kısma payı ~97–98 bar; T5 eşiği 12,4).
7. ACC → Y1.8 d35 olsun (d32 yerine). Faz 3 yükselmesindeki Δp ~10 → ~6 bar olur.

## 8. SAHA_DOGRULAMA (katalog / FEA)

- ISO 7368 boşluk ayrıntıları (D1 pencere derinliği, D2 conta bandı, t2/t3).
- NG32/NG50 kapak ve NG6 pilot yüksekliği (A13_3 bandı).
- Cd 0,7.
- Delik köşesi K (Rennels 1,2).
- Blok malzemesi (σ_izin).
- RV1/RV2 ayarı (170 bar varsayıldı).
- NG6 pilot geçici debisi (60 L/dk varsayıldı).
- S424 Y-drenaj şartı.
- ISO 6164 DN80 flanş ayak izi.
- Kritik ligamentlerde FEA.
- Sürekli hız sınırlarının katalog sayfa referansı.

---

## Ek A – Hesap betiği

`a65_kanal.py` (geçici dizinde çalıştırıldı; proje dosyası yazmaz). Tam döküm: `out/a65_kanal_hidrolik_2026-12-15_hesap.txt`. check.py bu turdan sonra: HATA 0, UYARI 0. Özet çıktı:

```
ACC 2718.2 L/dk G v<=15 -> d63 (14.53) | 2x d45 | 3x d38
AD/AA 2909.4 G -> d65 (14.61) | 2x d48
B / T-ana 1625.8 G -> d48 (14.97) | 2x d35
Y1.7 325.9 S_T -> d42 (3.92) | kisa d35 ; Y1.8 578 G -> d30 ; PB 294.8 G -> d22 ; P 191.2 S_P -> d28 | kisa d25
Secenek A: ACC_Y13 2.60, AD 2.10, AA 1.59, B 2.53, T 1.88, ACC_Y18 2.31, PA_Y18 1.13, PB(2xd16) 3.14, P(2xd20) 0.62 bar
   kisma payi 107.1 -> 98.2 ; p_B 3.74 -> 8.15 ; faz3 kapak dP -10.3
Secenek B: kisma 98.0 ; faz3 -17.0 ; Secenek C: kisma 98.2 ; faz3 -9.5
Pi dis ic7 60 L/dk 27.6 bar ; ic9 9.0 bar ; Y 16x2 60 L/dk 3.2 bar ; P 2. port hortum ic25.4 1.06 bar
A64: mevcut sabit 1.18 / ivme 12.43 ; y-45 1.18/12.25 (KOLON CAKISMASI) ; ust pencere x_end 730 1.15/11.08 ; yan giris x_end 670 1.15/10.99 + dirsek 0.10
Sandvic oluk ayirma: AD 376 kN (7xM16), P 400 kN (7), PB/T 336 kN (6)
```

Yöntem: fluids `friction_factor` (Darcy, Re ile), `bend_miter(90, Rennels)` köşe. Ek K: kartuş giriş/çıkış 0,5, daralma 80→65 0,4, tee 0,3–1,0. A64 için lib `hat_kaybi_A64`, params yalnızca bellekte değiştirildi. Faz 3 kapak etkisi: −(ΔP_ACC→Y1.8 + ΔP_PA)·A55_büyük/A55_küçük − ΔP_PB·A55_halka/A55_küçük. Faz 3 son basıncı statik olduğu için (debi → 0) bu Δp yalnızca yükselme süresini etkiler.

---

## Ek-2 – "K" kavramının hidrolik değerlendirmesi (2026-12-15, tur 2'den sonra)

Girdi: out/olcu_2026-12-15_a65_kanal.txt (tur 1 ve tur 2). Hesap betiği geçici dizinde (`k2.py`), lib `hat_kaybi_A64` ve fluids ile. Tüm değerler DESIGN ASSUMPTION. params, parts, hidrolik.json ve hatlar.json DEĞİŞMEDİ.
Güvenlik ön adımı ana raporla aynı (LOTO → S121/DV1 ile PT2 < 2 → S118 ile PCARP < 2 → PENJ_G/PG_ARKA < 2 → PENJ_C < 2). PENJ_G, K kavramında da AA netinde kalmalı.

### Ek-2.1 Y1.4 rol değişimi (eksenel = AA, radyal = AD; akış B→A)

ISO 7368 lojik eleman alanları: A_A (eksenel oturma), A_B (halka), A_X = A_A + A_B.

- **Ters yön kapalılığı (faz 3):** A = AA = 285,7 bar, B = AD ≈ 135 bar. X, A'dan beslenirse kapatma kuvveti p_A·A_X, açma kuvveti p_A·A_A + p_B·A_B olur. Net kapatma (p_A − p_B)·A_B + yay > 0 → **kapalı kalır** (1:2 oranında payı 150 bar·A_A). Bu, ders kitabındaki "A pilotlu, B→A çek" bağlantısıdır.
- **İleri yön (faz 1/2, AD→AA):** Net açma kuvveti (p_B − p_A)·A_B − yay. 1:1,1 oranında A_B ≈ 0,1·A_A olduğundan, 2909 L/dk'da tam açılma için ~10 kat daha büyük Δp gerekir. Bu yüzden **alan oranı 1:2 (A_B = A_A) zorunlu**. 1:2 ile açma kuvveti eski düzenle (A→B, X = B) birebir aynıdır.
- **Pilot şartı (kritik):** X, **mekik valfiyle max(A, S116 pilotu)** üzerinden beslenmeli; S116'dan (Pi ~140 bar) asla tek başına beslenmemeli. X = 140 iken faz 3'te kuvvetler: kapatma 2·140 = 280, açma 285,7 + 135 = 420,7 (A_A birimi) → **eleman açılır, AA ACC'ye boşalır**. Not: Eski düzen de mekiksiz aynı riski taşıyor (1:1,1'de 163,6 > 154). Kapak tipi: mekik valfli ISO 7368 kapak + NG6 yüzeyi (S116).
- **Yay:** Hafif yay, açma ≤ 2 bar (VARSAYIM). Yaysız olmamalı; durağan konumda kapalılığı yay sağlar.
- **Kaçak:** Oturma sızdırmaz. Eski düzende X = B olduğu için kılavuz aralığında Δp sıfırdı. Yeni düzende X = A, B = AD → faz 3'te 150 bar Δp. Hesap: Ø56, 10 µm, 20 mm, 32 cSt → 0,024 L/dk; 5 s tutmada 2 cm³ ≈ 2,6 bar kapak düşümü (A55 telafi eder) → kabul.
- **Δp:** B→A akışında katalog eğrisi tipik olarak daha yüksek. VARSAYIM +%30: 5,41 → 7,0 bar → SAHA_DOGRULAMA (katalog B→A Δp-Q eğrisi).
- **Yan kazanç (et):** Y1.4 D1 penceresi artık AD (170 bar). R45 için gereken et 11 → **6 mm** (t_min 5,4) olur. 315 bar yalnız eksenel saplama ve oval cebinde kalır: R25 → t_min 5,9 → **≥ 6 mm**; d65 olursa ≥ 8 mm.
- hidrolik.json Y1.4 tanımı güncellenmeli (hidrolik-muhendisi, karar sonrası): tip "2/2 lojik, 1:2, B→A çek, X ← mekik(A, S116)", yol "AD (radyal) → AA (eksenel)".

### Ek-2.2 T/T2'nin x≈-255'e taşınması (H20H/H20H2 uçları ~425 mm batıya)

**Hidrolik etki küçük:**
- Debi ve iç çap değişmediği için hızlar aynı kalır: H20H/H20H2 6,69 m/s, H20R 5,39, H20R2 6,1. Yeni ihlal yok. 6,69 m/s, KARARLAR 2026-11-20'de 60 ms geçici olarak kabul edildi.
- Braketler portlarla birlikte aynı ΔX kadar kayarsa: H20R son bacağı 3060 → 3485 mm uzar, Δp 0,454 → 0,474 bar (+0,02). Hortum geometrisi göreli olarak aynı kalır.
- Braketler sabit kalırsa: hortumlara +425 mm x bacağı eklenir. Δp ≈ +0,11 bar, ama ek bacak 425 < 2·Rb (900) olduğu için hortum_pose büküm ihlali vermesi büyük olasılık → test kırmızıya döner.

**test_a65_donus_kabul ne kontrol ediyor** (şu an 4/4 OK):
1. Debi sürekliliği (H20H + H20H2 = H20R; H20R2 = H20H2)
2. `hiz_m_s` > 0
3. H20H/H20H2 için hortum_pose `bukum_ihlal` = 0
4. H20R/H20R2 iç bacakları ≥ `min_bukum_yaricap_mm`

**Braketler birlikte kayarsa güncellenecek değerler:**
- hatlar.json `kaynak.nokta`, `hedef.nokta` ve `guzergah`'taki x koordinatları: H20H, H20H2, H20R ilk 3 nokta, H20R2 tüm noktalar (-2060 → ≈-2485).
- BRK_A65_T, BRK_A65_T2, TEE_T2R ve A176 braket/T plakası.
- H20R `dp_bar_tahmin` ≈ +0,02.
- Değişmeyenler: debi, hız, `hortum_uzunluk_mm`, H20R iç bacakları (145 / 3485 ≥ 133,5). Dört testin de yeşil kalması beklenir.
- Ek risk: A14_1, A13_2 ve A64 yeni iniş bacağı (x≈-2365, y-215) ile hortumlar (x≈-2485) arasındaki boşluk → check.py.
- **Süreç:** Braket koordinatları KARARLAR 2026-12-15'te karara bağlandı (dönüş hattı). Bu değişiklik o kararı yeniden açar; orkestratör/kullanıcı onayı gerekir (kural 7).

### Ek-2.3 A64'te 3. dirsek (lib `hat_kaybi_A64` + ek dirsek ve saplama)

- K kavramının girdileri: `x_end_local` 655 (ACC girişi x-135), y -215, iniş blok üstü yerine z187,5'e (`block_top_rel` 187,5). 3. dirsek K = 0,287 (`bend_rounded`, rc 1,5D), 65 mm yatay saplama.

| Vuruş | Mevcut sabit / ivme (bar) | K sabit / ivme (bar) |
|---|---|---|
| alt | 1,18 / 12,43 | **1,27 / 11,84** |
| orta | 1,17 / 12,04 | 1,26 / 11,44 |
| üst | 1,16 / 11,65 | 1,25 / 11,05 |

- Sabit kayıp +0,09 bar (3. dirsek tek başına 0,10), ivme −0,6 bar (ana hat kısalıyor). Net etki kısma payında +0,5 bar.
- Saklı bütçedeki 12,38, aynı fonksiyonla bugün 12,43 çıkıyor (debi yuvarlaması).
- Hidrolik olarak kabul. Yeni dirsek 0,5r kuralıyla yapılmalı; mevcut dirseklere dokunulmaz.

### Ek-2.4 K iç kanal Δp (temsili) ve bütçe

- **İç kanal Δp:** ACC 2,33 · AD (y93 tek d65, 330 mm, 2 dönüş) 2,63 · AA 1,60 · Y1.4 B→A farkı +1,62 · B (düz y-80, 440 mm) 1,02 · T (Y1.5 D1 → port doğrudan) 0,19 bar.
- **Faz 2:** A yolu +8,2 bar, B+T +1,2 bar → p_B 3,74 → 5,0 bar; **kısma payı 107,1 → ~98 bar** (> 12,4). A′+C ile aynı düzeyde; B/T tarafı daha iyi.
- **ACC alçak giriş şartı:** z187,5'te giriş en fazla **d65** olabilir (alt yüze et 5; d75 alt yüzü keser, et 0). Y1.3 saplamasıyla (z225) paralel örtüşme: kiriş 53 mm → aktarma alanı ≥ 3318 mm² için **y boyunca örtüşme ≥ 63 mm**. Örtüşme 27,5 ≥ d/3 21,7 sağlanıyor.
- **B portu – P eti:** Şu an 4,0 mm. B 210 bar, R38 → **≥ 6 mm** gerekir (port derinliğini 20'ye indirme önerisi bunu sağlamalı).

### Ek-2.5 Sonuç: **ŞARTLI EVET**

1. Y1.4: ISO 7368 NG50, alan oranı **1:2**, hafif yay (≤ 2 bar), **mekik valfli kapak X ← max(AA, S116)** + NG6 S116. Katalog B→A Δp eğrisiyle doğrulanır (VARSAYIM 7,0 bar).
2. T/T2 taşıması yalnız **BRK_A65_T, BRK_A65_T2 ve TEE_T2R aynı ΔX ile** kayarsa olur. Orkestratör/kullanıcı onayı ile KARARLAR 2026-12-15 güncellenir. Ardından hatlar.json + hat_senkron, test_a65_donus (yeşil beklenir) ve check.py çalıştırılır.
3. ACC girişi z187,5'te ≤ d65 olmalı, Y1.3 saplamasıyla ≥ 63 mm örtüşmeli.
4. Et:
   - AA (eksenel saplama ve oval cebi) ≥ 6 mm (d65 ise 8)
   - AD/ACC NG50 D1 çevresi ≥ 6 mm
   - diğer netler ≥ 5 mm
   - B portu ≥ 6 mm
   - +X kör flanş (AD) ISO 6162/6164, civataları AD'ye ≥ 5 mm
5. A64 3. dirsek hidrolik olarak kabul (+0,09 bar sabit, −0,6 bar ivme).

Şartlar sağlanamazsa en az riskli yedek: Y1.4'ü eski rolünde (eksenel AD) tutup AA'yı oval cebini D1'e uzatan 2×d48 dikey kanalla vermek. Ancak tur 2 ölçümüne göre bu yol D2 conta bandını kesiyor → önerilmez. K tercih edilir.
