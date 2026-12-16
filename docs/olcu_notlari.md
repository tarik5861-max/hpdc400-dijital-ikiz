# Ölçü notları (olcu-mimari / Fable)

Tasarım esası: 400 t horizontal cold-chamber HPDC machine, 5-point double toggle; Buhler H-400D as primary baseline (platens, tie bars, die height, ejector, injection force), Idra OLCS 400 / HPM II-400 for platen thicknesses, mass and motor. Simplified-but-realistic digital twin geometry.

## Referanstan sapmalar
- Açılma kursu 420 mm (H-400D: 600). İçe katlanan mafsal + plaka içi pivotlar (Z=±400) ile diz ~430 mm'de eksene ulaşıyor.
- Piston kursu 500 mm (H-400D: 400). 220 mm plaka + döküm ağzı + 170 mm sabit kalıp için 400 yetmiyor.

## Hesap ve geometri notları
- Units mm/deg. Global CS per bom.json: origin = center of fixed platen die face, +X toward moving/rear platen, +Y operator side, +Z up, floor Z=-1150.
- Instance transform: p_global = Rz(rz)*Ry(ry)*Rx(rx)*p_local + pos (right-handed; Ry(t): x'=x cos t + z sin t, z'=-x sin t + z cos t). Only A32 uses a non-zero rotation ([0,180,0]).
- Each instance carries 'bbox' = global AABB [xmin,ymin,zmin,xmax,ymax,zmax] of the part as dimensioned (mandatory features only) for self-checking.
- Baseline Buhler H-400D: 4000 kN, platens 920x980, clear space between bars 580x640 -> centers 700x760 with d120 bars, die height 200-750, ejector 145 mm / 22 t, injection 43 t.
- Tie bar check: 4000 kN/4 = 1000 kN per bar; M120x6 minor d = 120-1.22687*6 = 112.64 mm, root area 9965 mm2 -> 100.4 MPa (shank 88.4 MPa) < 150 MPa OK.
- X stack (die closed, die height 400): A21 -220..0 | A81 0..170 | A82 170..400 | A22 400..600 | toggle 600..1625 | A23 1625..1805 | A26 to 1925 | tie bar -350..2305 (rear length covers die height 750).
- Toggle (locked, links collinear and parallel to X at Z=+-400): C.x = 600+aC(140) = 740; B.x = C.x+L2(320) = 1060; A.x = B.x+L1(335) = 1395; A23 front = A.x+aA(230) = 1625. Closure: 140+320+335+230 = 1025 = 1625-600.
- Crosshead (locked): E on big link 150 from A -> E=(1245, +-400); D at Z=+-200; arm DE=205 -> dx = sqrt(205^2-200^2) = 45.0 -> D.x = 1290.0; arm at 77.3 deg to the machine axis.
- Toggle open check (stroke 420): sqrt(335^2-h^2)+sqrt(320^2-h^2) = 655-420 -> knee drop h=305.1, knee Z=+-94.9, big link 65.6 deg, front link 72.4 deg; E=(1333.0,263.4), D.x=1528.0; crosshead travel 238.0 (cylinder stroke 260); crosshead rear face 1598.0 < A23 front 1625. Crosshead travel is monotonic over the stroke.
- DEVIATION: opening stroke is 420 mm, not the H-400D 600 mm. With inward-folding knees and pivots inside the 980 mm platen outline (Z=+-400) the knee reaches the machine axis at ~430 mm; 600 mm would need pivots at about Z=+-510.
- Crosshead links are separate parts A36 x4 (see motion section). 12 pins: A,C,E,D x top/bottom + split knee pins B x4.
- Toggle Y layers (each side of center): A31 tongue 0..20; A36 links 25..55; A23 inner lugs 60..125; big links A32 130..200 (center 165); front links A33 205..275 (center 240) and A23 outer lugs 205..275; A22 lug -200..200; tie bar surface at |Y|=290. Side gaps 5 mm.
- Pin d90 shear at 2000 kN per toggle half: joint C has 2 shear planes -> 157 MPa; joints A/B effectively 4 planes -> 79 MPa. Link section 70x180: 79 MPa.
- Injection: 430 kN on plunger d70/80/90 -> 111.7/85.5/67.6 MPa casting pressure; default d80. Cylinder bore 140 at 140 bar = 216 kN; intensifier 200/140 (ratio 2.04) -> 440 kN (~43-45 t).
- DEVIATION: plunger stroke 500 mm (H-400D: 400). Retracted tip face X=-360 (10 mm behind pour hole X -350..-250), end of shot X=+140 = 30 mm biscuit before the parting line of the 170 mm fixed die half. 400 mm cannot span a 220 mm platen plus pour hole plus die half.
- Shot sleeve A51 ends flush with the fixed platen die face (X=0); the d80 bore continues through fixed die A81. Shot position 150 mm below center.
- Rails A12 run under all three platens from X=-220 to the rear platen back face at die height 750. Platen bottoms Z=-490, frame top Z=-530.
- Rear tie-bar thread covers nut travel for die height 200..750; rear platen/nuts move with die height, fixed platen end is fixed.
- Tank + motor-pump and electrical cabinet stand on the floor on the non-operator (-Y) side; guard door on +Y side rides on a track bolted to the frame side.
- Features flagged optional are cosmetic; if drawn they must not exceed the instance bbox.

## Değişiklik günlüğü
| Tarih | Parça | Eski -> Yeni | Neden |
|---|---|---|---|
| 2026-11-15 | tümü | ilk sürüm | faz 1-4 ilk ölçülendirme |
| 2026-11-15 | bom | A36 x4, A37 x1 eklendi (faz 2); A34 adet 10 -> 12 | hareket: kollar ve piston kolu ayrı parça, diz pimleri bölündü |
| 2026-11-15 | A31 | gövde 140x200x540 + kaynaşık kollar -> göbek 140x200x260 + dil 140x40x540 (D delikleri dilde); bbox x 1185..1360, z ±460 -> x 1220..1360, z ±270 | kollar A36 oldu; A36 (|Y| 25..55) dili iki yandan sarar, göbek üstü |Z|=130 kol gözünün (140) 10 mm altında |
| 2026-11-15 | A35 | gövde+piston kolu -> yalnız gövde (flanşta d100 kol deliği, d160 boş delik); bbox x 1360..2285 -> 1805..2285 | kol çapraz kafa ile hareket etmeli |
| 2026-11-15 | A36 (yeni) | E-D 205, d90 delikler, 30 kalın, 120 geniş, R60; pos E=(1245, ±40, ±400), rot Ry ±77.32° | çapraz kafa–E kolu, E etrafında döner |
| 2026-11-15 | A37 (yeni) | kol d90 x 495 + piston d160 x 60; pos (1360,0,0) | çapraz kafa ile öteleme (238 mm); piston 1855..1915 -> 2093..2153, delik 1845..2245 |
| 2026-11-15 | A34 | B pimi 560 (tek) -> 2 x 150 (Y ±127.5..277.5); D 220 -> 120; E 420 -> 400 | merkez iticiye boş kalsın; D dil+2 kol genişliği; E pimi s=1'de ön kola (|Y|>=205) 2.3 cm3 giriyordu |
| 2026-11-15 | A41 | boy 510 -> 425 (direk 0..205, flanş 205..230 / 230x230, gövde 230..405, kapak ..425); direkler ±95 -> ±85 | s=1'de çapraz kafa göbeği önü 1458, itici arkası 1445 |
| 2026-11-15 | A42 | plaka 340x340 -> 240(Y)x340(Z); kılavuz delikleri ±85; itici milleri (±140,±140) -> (±90,±140) | katlanan büyük kollar (|Y|>=130) ve diz pimleri yanından geçsin |
| 2026-11-15 | A22 | itici mil delikleri (±140,±140) d42 -> (±90,±140) d46 | A42 mil düzeni; 5 mm boşluk |
| 2026-11-15 | clearances | (A31,A35) çıkarıldı; (A34,A36), (A31,A37), (A35,A37) eklendi | yeni temaslar |
| 2026-11-18 | A21 | ejector_return_holes 16 x d32 -> kaldırıldı; support_mount (opsiyonel M36 delikler) eklendi | Karar 2026-11-17: sabit tarafta itici deliği yok; A21 A13 ile şaseye sabit |
| 2026-11-18 | A22 | delik deseni değişmedi (merkez d80 + 4 x d46 (±90,±140)); ejector_unit_mount 4 x M30 (±62.5,±70) opsiyonel eklendi | A41 gergi direkleri yeni konumda |
| 2026-11-18 | A41 | tek silindir d140/d70 merkezde -> 2 silindir d100/d56, (Y,Z)=(±62.5,0); gövde OD 170 -> 115; flanş 230x230x25 -> köprü 240x200x35 (42CrMo4+QT), x 205..240; gövde 230..405 -> 240..405; piston 20 eklendi; direkler (±85,±85) -> (±62.5,±70); bbox Y ±115 -> ±120, Z ±115 -> ±100; boy 425 aynı | Karar 2026-11-17 (çift, yatay simetrik). d = sqrt(4F/(πp)) = 99,0 -> 100; itme 2 x 110,0 = 219,9 kN (22,4 t). Köprü eğilmesi 195 MPa (direk aralığı 170 -> 140, kalınlık 25 -> 35). Diz pimi 7,5 mm, büyük kol 10 mm |
| 2026-11-18 | A42 | kılavuz delikleri (±85,±85) -> (±62.5,±70); köşe çubuk boyu 345 -> 390 (uç X=360, A83'e temas); rod_attach M42x2 (±62.5,0) ve opsiyonel merkez çubuk eklendi; bbox xmin 405 -> 360 | Çift silindir bağlantısı; kalıp itici plakasını itmesi |
| 2026-11-18 | A82 | 4 x d36 tam boy pim deliği -> bağlama plakasında 4 x d46 + d80 merkez; itici kutusu eklendi (bağlama plakası 40 + raylar 120 (|Y| 200..270) + kalıp plakası 70); 24 x d10 + 4 x d25 pim yuvası | Karar 2026-11-17: "24" kalıbın pimleri; kalıp yüksekliği 230 değişmedi |
| 2026-11-18 | A83 (yeni) | kalıp itici plakası 370x520, arka 30 + tutucu 25, X 305..360; kurs 65 | itici kutusu |
| 2026-11-18 | A84 (yeni) | 24 itici pimi d10 x 145, baş d16x5; 6x4 ızgara Y ±25/75/125, Z -17.5/47.5/112.5/177.5; uç X=185 | gözde, kalıp boşluğu tabanında |
| 2026-11-18 | A85 (yeni) | 4 geri dönüş pimi d25 x 160, baş d35x6, (±160,±230); uç X=170 (ayrım yüzü) | kalıp kapanırken A83'ü geri iter |
| 2026-11-18 | A13 (yeni) | 2 destek direği Y=±150: taban 620x160x40 (X -620..0), kolon 50x160x230 (Z -490..-260), 2 x 25 kalın üçgen takviye; A21'e 4+2 x M36, A11'e 6 x M30 (10.9) | A21 yalnız raylara oturuyordu. Kapama kuvveti iç döngü (net 0); kazara yatay yük H = 0,1·F = 400 kN (VARSAYIM) -> 196 kNm; takviye 153 MPa, cıvata 265 kN < ön gerilme 538 kN |
| 2026-11-18 | mates/clearances | A21 SABİT notu; A13, A42-A83, A83-A82, A84, A85 mate'leri; 9 izinli temas çifti eklendi | yeni parçalar |
| 2026-11-18 (rev2) | A13 | 2 kısa pedestal (Y=±150, taban 620x160x40 + kolon 50x160x230 + gusset, M36/M30 cıvata) -> 3 UZUN yuvarlak kolon: alt 2 × Ø100 (Y=±220, Z=-150), üst 1 × Ø120 (Y=0, Z=370); flanştan flanşa 2430 (X -220..-2650); ön flanş OD200/220 × 40, A21 arka yüzüne 6×M24 10.9 (PCD 160/180) + 0-3 mm şim; arka flanş aynı ölçü, A14'e KAYNAKLI (a=12 çevre); üst kolon ölçüleri instance override | Kullanıcı fotoğrafı (ZLC300 tipi): kolonlar plakanın arkasından şase arka ucuna uzanır. Pedestallerin işini kolonlar + A14 üstlendi, taban plakası/gusset/M30 gereksiz → kaldırıldı. A21 döküm olduğu için ön uç cıvatalı |
| 2026-11-18 (rev2) | A14 (yeni) | şase arka ucunda dikme: levha 50 × 800 × 1050 (X -2700..-2650, Z -530..520), 2 gusset t40 (|Y| 340..380, taban X -2000'e kadar), 2 üst nervür 30×200 (Z 220..250, 490..520), 2 alt nervür t20 (|Y| 90..110); A11'e a=20 kaynak | Kolon arka uçları şase üst kotundan 380-900 mm yukarıda; dikme olmadan şaseye kaynak edilemez. Gusset ucu A11 kaburgası X=-2000 üstünde |
| 2026-11-18 (rev2) | A58 | 2 × Ø45 (Y=±175, Z=-150, X -1670..-220) -> KALDIRILDI (BOM'dan çıktı, params'ta status + instances_removed) | Alt kolonlar aynı kotta ve A58 ile çakışıyordu (A58 |Y| 152,5..197,5). A58 görevini alt kolonlar alır; ancak enjeksiyon tepkisi artık A57-A11-A14-A13 yolundan geçer (KARAR gerekli, bkz. açık riskler) |
| 2026-11-18 (rev2) | A56 | instance Y -330 -> -390; bbox Y -440..-220 -> -500..-280 | A13_2 alt kolon (Y -270..-170) ile 10 mm boşluk; ayak halkası şase kenarına (Y=-500) dayanır |
| 2026-11-18 (rev2) | A21 | support_mount: bottom_tapped_M36 + rear_tapped_M36 (8) kaldırıldı -> rear_tapped_M24 18 adet (3 flanş × 6, PCD 160/160/180), opsiyonel | yeni kolon flanşları |
| 2026-11-18 (rev2) | mates/clearances | eski 6 A13 mate'i ve A58 mate'leri silindi; A13-A21 (cıvatalı), A13-A14 (kaynaklı), A14-A11 (kaynaklı) + 4 boşluk mate'i; izinli temas: (A11,A13) çıkarıldı, (A13,A14), (A11,A14) eklendi | yeni bağlantılar |
| 2026-11-18 (rev2) | bom | A13 qty 2 -> 3, ad "Sabit plaka destek kolonu (uzun, 2 alt + 1 üst)"; A14 eklendi (faz 1, parts/A14_kolon_arka_dikme.py); A58 çıkarıldı (faz 3) | yukarıdaki değişiklikler |
| 2026-11-18 (shot) | global | yok -> `shot_position: "alt"`, `shot_positions_z: {alt -150, orta -75, ust 0}`, `shot_follow` (türetme kuralı); `shot_offset_z` -150 aynı, artık TÜRETİLMİŞ | Kullanıcı isteği: ayarlanabilir 3 konumlu vuruş ekseni (ZHENLI/Idra tipi); mevcut -150 = alt. Üst = makine merkezi |
| 2026-11-18 (shot) | A21 | shot_hole d140 center [0,-150] değişmedi; `center_z_from`, `positions_z_ref`, `drawn`, `physical_note`, `edge_margins_mm` eklendi | Yalnız seçili delik çizilir, diğerleri tıkalı. Adım 75 < 140 → gerçekte dikey pencere 140×290 (Z -220..+70) + 2 dolgu takozu (modellenmez) |
| 2026-11-18 (shot) | A81 | sleeve_bore center [0,-150] değişmedi; `center_z_from` eklendi | seçiciyi izler |
| 2026-11-18 (shot) | A51, A52, A54, A55 | pos Z -150 değişmedi; instance `note` (türetilmiş) eklendi | pos[2] = z_sel, bbox Z += dz |
| 2026-11-18 (shot) | A57 | saddles local_z_range [30,230] değişmedi (alt), not: üst = 230+dz (230/305/380); `height_adjust` eklendi (kaide + 0/1/2×75 ara takoz, 2×Ø25 pim, 1×M24 kriko, 4×M24 10.9 saplama / semer, her ara yüzde 300×40 kama, A11'e kaynaklı 80×400×60 dayama takozu, 8×M30 taban); gusset notu | vuruş yüksekliği ayar mekanizması ve 430 kN yük yolu (sürtünme 2150 kN sıkma isterdi → kama) |
| 2026-11-18 (shot) | A13 | design_loads.injection_reaction metni konum bazlı oldu (215/184/153 kN alt kolon, 0/62/124 kN üst kolon) | vuruş ekseni kayınca tepki kolonlar arasında yeniden dağılır |
| 2026-11-18 (shot) | meta.notes | 1 not güncellendi (Shot position ... = 'alt'), 3 not eklendi (konumlar/boşluklar, sınırlar, tepki) | izlenebilirlik |
| 2026-11-18 (karar) | A13 / KARAR | kazara yatay yük H = c·F_kapama, c = 0,1 (varsayım) -> **c = 0,2 esas** (H = 800 kN); ölçü DEĞİŞMEDİ | Kullanıcı kararları devretti; konservatif taraf. A13 c=0,2'de sağlanıyor (alt kolon 531 kN / 67,6 MPa, burkulma kullanım 0,39; üst 723 kN / 63,9 MPa, 0,29; flanş cıvatası 121 kN < 232 kN ön gerilme; tüm A14 gerilmeleri ≤ 152 MPa < 345 MPa). Claude kararı, saha doğrulaması gerekir. KARARLAR.md satırı orkestratörce yazılmalı |
| 2026-11-18 (karar) | A58 | "kaldırıldı — KULLANICI ONAYI BEKLİYOR" -> **kaldırıldı, kesin** (params/bom değişmedi) | Kullanıcı gerçek makine fotoğrafından 3 kolonu onayladı; enjeksiyon tepkisi A57-A11-A14-A13 yolu açık risk olarak kalır |
| 2026-11-18 (karar) | elektrik.json DO7.15 S121 | polarite "DOĞRULANMADI, kullanıcı kararı" -> K-EL-01 enerjisiz = boşalt (P.S121_ENERJILI_DESARJ 0 -> 0, değer aynı) + KA_ES "oneri_KULLANICI_ONAYI" -> claude_karari | fail-safe: E-stop/şebeke kesintisinde akümülatör boşalır; E-stop'ta kontrolsüz silindir hareketi sahada doğrulanmalı |
| 2026-11-18 (karar) | elektrik.json TC1/U1 | oneri "A (KULLANICI_ONAYI)" -> "A" (K-EL-03); U1 açıklaması "TC1 sekonderinden" -> "ayrı L-N + 6 A MCB" | TC1 yükü 388 VA ≤ 630 VA; pensle ölçülecek |
| 2026-11-18 (karar) | elektrik.json S.AKU_BOS | `le` -> `lt` (PT2 < 2 bar, 10 s) | görev metni katı "<" |
| 2026-11-18 (karar) | elektrik.json mantik | yok -> `hw_girisler[]` (tip/saglam_deger, 12), `kanallar[].saglam_deger` (7 DI), `donanim[].izleme` (+5) ve `HW.L15.izleme_ters` (DI5.11), `reset` (3 mühür), plc `S.KILITLI_KUVVET_ALTINDA` (FKAP eşik 50 kN, P.KAPAMA_KUVVET_SENSORU_VAR 0), `siralayici` (P.PISTON_GERI_SURE_ms 2500, P.MAFSAL_YAGLAMA_SURE_ms 5000), plc `S.LOTO_A1/2/3/4/5/9_OK` + esikler (AI10.1 > 20 mm, PT1/PCARP < 2 bar), `kararlar[]`; tüm "KULLANICI_ONAYI" -> "CLAUDE_KARARI_SAHA_DOGRULAMASI" | lib/elektrik_mantik.py geçici sabitleri JSON'dan okusun. FKAP: 5 kN/somun -> 2,64 Nm; 7,24 Nm nominal -> 54,8 kN toplam; eşik 50 kN (%91). Üretim: out/elektrik_karar_2026-11-18.py, döküm out/elektrik_karar_2026-11-18.txt |
| 2026-12-16 | A23 | yan duvar yok -> `dims.yan_duvar` (2 kalın döküm duvar, t60, |Y| 427..487, lokal x -525..0, profil Z 70..490 kama 490->320 eğim 20,1°, kızak bossu |Y| 380..427 Z 70..230, kızak yuvası 40×100×428 önü açık); bbox [1305,-460,-490,1805,460,490] -> [1100,-487,-490,1805,487,490]; `yaglama_nipelleri` +2 (yag_KZ_sag/sol, hat=null) | kullanıcı kararı (fotoğraf): A31 kanat pabuçlarını taşıyan yan duvarlar; alt kenar Z 70 = H06/H07 hortum bacakları (Z ≤ 48) |
| 2026-12-16 | A31 | kanat yok -> `dims.kanat` (kök Y100..125 Z60..188, kol Y125..370 Z110..188, pabuç 160 boy, CuSn12 alt/üst 10 + yan 8, şim 1, +Y cetvel taşıyıcı + yüzer mıknatıs); bbox [1220,-100,-270,1360,100,270] -> [1190,-419,-270,1360,419,300] | kullanıcı kararı; kanatlar A31 ile öteleme (kinematics CROSSHEAD_GROUP) |
| 2026-12-16 | A187 (yeni) + bom | yok -> VR1 manyetostriktif profil cetvel, ölçü 300, pos (1260,427,268), bbox [1138,387,240,1600,427,296]; bom A30 altına + faz 2 | elektrik AI10.1 VR1'in geometrisi yoktu |
| 2026-12-16 | clearances | +[A23,A31] (pabuç–kızak kayma), +[A23,A187] (montaj yüzü) | izinli temas |

## Hareket (kapama) doğrulaması – 2026-11-15
Açılma kursu 420 mm KORUNDU. Çözüm: itici ünitesi |Y|<=120, |Z|<=170, boy 425 zarfına alındı; diz pimleri bölündü; çapraz kafa göbek+dil oldu.
Yöntem: değişen/yeni parçalar (A31, A35, A36, A37) params ölçülerinden vekil katı olarak, diğerleri mevcut scriptlerden kuruldu; kinematics.pose ile s=0..1 adım 0.05 (21 konum); izinli olmayan her çift için en küçük katı-katı mesafe (BRepExtrema), izinli temaslar için ortak hacim.
Sonuç: en küçük boşluk 5.00 mm, çakışma yok; izinli temaslarda en büyük ortak hacim 0.2 mm3.

| Çift | min boşluk (mm) | s | Not |
|---|---|---|---|
| A31–A36 | 5.0 | tümü | kol yan yüzü / dil |
| A23–A36 | 5.0 | tümü | kol / iç kulak (Y) |
| A22–A42 | 5.0 | sabit | mil d36 / delik d46 |
| A42–A82 | 5.0 | sabit | mil ucu / kalıp arkası |
| A22–A33, A23–A32, A32–A33 | 5.0 | tümü | mevcut yan boşluklar |
| A34(B)–A42 | 7.5 | 1.00 | bölünmüş diz pimi / itici plakası (Y) |
| A32–A32, A33–A33 | 9.9 | 1.00 | üst/alt diz uçları eksende |
| A23–A37 | 10.0 | tümü | kol / arka plaka deliği d110 |
| A32–A42 | 10.0 | 0.90 | büyük kol / itici plakası (Y) |
| A34(B)–A41 | 12.5 | 0.95 | diz pimi / itici flanşı (Y) |
| A31–A41 | 13.0 | 1.00 | göbek önü / itici arka kapağı (X) |
| A32–A41 | 15.0 | 0.85 | büyük kol / itici flanşı |
| A23–A31 | 27.0 | 1.00 | çapraz kafa arkası / arka plaka önü |
| A22–A32 | 34.0 | 1.00 | |
| A36–A41 | 76.9 | 1.00 | |
| A22–A36 | 70.5 | 1.00 | |
| A31–A32 | 84.4 | 1.00 | |

Açık kalanlar: A31 ve A35 scriptleri eski dims anahtarlarını okuyor (check.py: KeyError) – yeniden çizilecek; A36/A37 scriptleri yok. İtici ileri konumu (plaka -145) modellenmedi; zarf lokal x 5..200 içinde kalır, A82'de mil deliği yok (temsili kalıp).

## İtici grubu ve sabit plaka desteği – 2026-11-18
- Hesap dökümü: out/olcu_2026-11-18_itici_destek.txt (kaynak: formül; H = 0,1·F_kapama varsayımdır, standart değildir).
- Vekil katı doğrulaması (params ölçüleri, s=0..1, 21 adım): statik çakışma yok; hareket boyunca en küçük boşluklar A41–A34(B) 7,5 mm, A41–A32 10,0 mm, A41–A31 13,0 mm (değişmedi).
- Açık: lib/kinematics.py'de MOVING_PLATEN_GROUP'a A83/A84/A85, DIE_HEIGHT_GROUP_FIXED'e A13 (ve zaten eksik olan A58) eklenmeli; motion_check --kalip-yuksekligi A81/A82 ile birlikte A83/A84/A85'i de dışarıda bırakmalı.
- İtici kursu: makine 145 (H-400D); bu kalıp için ayar 65 (kutu sınırı).

## Sabit plaka destek kolonları – 2026-11-18 rev2 (3 uzun kolon + A14)
- Kaynak: kullanıcı fotoğrafı (ZHENLI ZLC300 tipi) + formül. Hesap dökümü: out/olcu_2026-11-18_A13_3kolon.txt; boşluklar: out/olcu_2026-11-18_A13_bosluk.txt (params ölçülerinden vekil katı, BRepExtrema).
- Yük yolu: kapama 4000 kN A24 çevriminde kendi kendini dengeler (kolonlara gelmez). Ağırlık (~24 kN) A21 → A12 raylarına oturur. Kolonlar X yönündeki kazara yatay yükü H taşır; iki kol kotu (alt Z=-150, üst Z=+370), H etki kotu Z -320..+320 zarfı.
- **H = c·F_kapama VARSAYIMDIR.** 2026-11-18 karar: **c = 0,2 esas** (Claude kararı, kullanıcı devretti; saha doğrulaması gerekir). Ölçüler c=0,1 ve c=0,2 için sağlanıyor:

| Kontrol | c = 0,1 (H = 400 kN) | c = 0,2 (H = 800 kN) | Sınır |
|---|---|---|---|
| Alt kolon Ø100, |N|max | 265 kN, 34 MPa | 531 kN, 68 MPa | S355 |
| Alt kolon burkulma (K=1, L=2430) | Euler SF 6,5; EC3 kullanım 0,20 | SF 3,2; kullanım 0,39 | < 1 |
| Üst kolon Ø120, |N|max | 362 kN, 32 MPa | 723 kN, 64 MPa | S355 |
| Üst kolon burkulma | SF 9,9; kullanım 0,14 | SF 4,9; kullanım 0,29 | < 1 |
| Ön flanş cıvatası 6×M24 10.9 | 60 / 44 kN | 121 / 88 kN | ön gerilme 232 kN |
| Arka flanş kaynağı a=12 | 44 / 35 MPa | 87 / 70 MPa | ~241 MPa |
| A14 gusset dikmesi (200×40) | 33 MPa | 66 MPa | 345 MPa |
| A14 taban kaynağı a=20 | 16 MPa | 32 MPa | ~241 MPa |
| A14 üst kiriş (üst kolon yükü) | 76 MPa | 152 MPa | 345 MPa |
| A14 alt levha yerel eğilme | 46 MPa | 92 MPa | 345 MPa |

- Yanal (Y) yük: uzun kolonlar taşımaz (yanal rijitlik ~216 N/mm). A21'in Y'de tutulması için A21–A12/A11 enine kama gerekir (modellenmedi, açık karar).
- Enjeksiyon tepkisi 430 kN (0,107·F) A58 kalktığı için her atışta A57-A11-A14-A13 yolundan geçer: alt kolon başına 215 kN çekme, 27 MPa (yorulma uygun). Seçenek: A54 ön kafasını alt kolonlara bağlamak (faz 3, karar gerekli).
- Isıl: kolon-şase sıcaklık farkı 20 K → 0,58 mm; uçlar rijit kalırsa büyük zorlama doğar → ön flanşta şim/oval delik önerildi (açık risk).
- Boşluklar (min 10 hedefi sağlandı): A13–A56 10,0 (A56 Y -390'a taşındı); A13–A54 başlıkları 20; A13–A51 flanşı 25; A13–A55 30; A14–A55 40; A14–A11 X=-2000 kaburgası 40 (toe kaburga üstünde, temas üst plaka üzerinden); A13–A21 shot hole kenarı 50; A13–A25 69; A13–A52 (ileri, +500) 95; A13–A57 115,5; A13–A54 kol süpürmesi 125; A13–biscuit açıklığı 369; A13–A11 üst plakası 280. Üst kolon altında döküm ağzı üstü serbest yükseklik 390 mm (Z -80..310), kepçe yandan girer.

## Ayarlanabilir 3 konumlu vuruş ekseni – 2026-11-18
- Kaynak: formül + params ölçüleriyle tam montaj taraması (mevcut parça scriptleri, BRepExtrema). Döküm: out/olcu_2026-11-18_shot_3konum.txt.
- Tek doğruluk kaynağı: `global.shot_position` (alt|orta|ust, varsayılan alt) + `global.shot_positions_z`. Diğer Z alanları türetilmiş, şu an 'alt' değerinde; resolver (assemble) yazılana kadar seçici yalnız 'alt'ta tutarlıdır.

| Konum | Z | A57 semer üstü (lokal) | Ara takoz | A21 et: kolon deliği / alt A13 flanşı / üst A13 flanşı / plaka altı | Kepçe serbest yük. (çubuk / flanş altı) |
|---|---|---|---|---|---|
| alt | -150 | 230 | 0 | 289 / 50 / 340 / 270 | 390 / 340 |
| orta | -75 | 305 | 1 × 75 | 334 / 62 / 265 / 345 | 315 / 265 |
| ust | 0 | 380 | 2 × 75 | 387 / 96 / 190 / 420 | 240 / 190 |

| Çift (min boşluk mm) | alt | orta | ust | Not |
|---|---|---|---|---|
| A55–A57 arka semer | 10 | 10 | 10 | düşey, semer kafayla birlikte yükselir |
| A54–A13 alt kolonlar | 20 | 20 | 20 | Y (kafa ±150 / çubuk 170) |
| A57 semer–A13 alt kolonlar | 115,5 | 52,6 | 20 | üstte semer çubuk kotuna çıkar; Y 20 |
| A51 flanş–A13 alt flanş | 25 | 37 | 71 | |
| A55–A14 (X) | 40 | 40 | 40 | alt nervür X; üst nervür Z220 ile üstte 80 |
| A54 / A55 / A51–A13_3 üst kolon | >200 | >200 | 160 / 153 / 165 | |
| A57–A56, A54–A56 | 80, 154 | 80, 154 | 80, 154 | değişmez |
| A52 ileri–A21 | 45 | 45 | 45 | |
Üç konumda da çakışma 0, BBOX sapması 0. A12 raylar (X≥-220, |Y|≥300), A25 somunları (|Y|≥255, X≥-330) ve A11 biscuit açıklığı (X 20..580) vuruş Z'sinden bağımsız; uzak.
- Sınırlar: üst konum Z ≤ +70 (A55–A14 üst nervür), Z ≤ +150 (A54–A13_3). Üst kolonu kaydırmak gerekmedi; 3 kolon kararı korundu. 3 ayrı Ø140 delik mümkün değil (aralık -150..+70) → pencere + dolgu takozu.
- Yük yolu (430 kN, konservatif bileşke Z_s'de): A52 → A54 gövdesi (-X) → kafa/takoz kamaları → A57 kaide → dayama takozu → A11 üst plakası (A57→A14 arası basma) → A14 → A13 (çekme) → A21 ← kolon somunları A25 ← A24 ← A23 ← mafsal ← A22 ← kalıp. Alt kolon 215/184/153 kN, üst kolon 0/62/124 kN; devrilme 163/196/228 kNm. Statik uygun; A14 kaynak yorulması (her atış) doğrulanmadı.
- Eksen hizası hedefi Y/Z ±0,10 mm (taşlanmış takoz + pim); ince X-Y-Z ayarı kapsam dışı.

## Port/delik ölçüleri + tank T dönüşü – 2026-11-20 (olcu-mimari)
- Kaynak: hatlar.json hat uçları + olcu_talepleri, hidrolik debiler; hepsi TASARIM VARSAYIMI (ikiz_tasarim), saha teyidi sonra. Port hızı v=Q/(πd²/4), sonuç meta.notes'ta.
- A130 `dims.ports.ek_portlar` (yeni): A2 -Y flush d20 lokal (115,-100,20), B2 -Y flush d16 (115,-100,70), Pi +X stub d12 L30 (130,0,0). Hat ucu eski -> yeni: H06 (2210,-100,-230) -> (2205,-100,-240), H07 (2210,-100,-175) -> (2205,-100,-190); neden: eski B2 z85 d30 blok üst yüzünü (z90), x120 +X yüzünü (130) aşıyordu; x2205 A132_4'e (x≤2178) ferrul payı 5. H06/H07 hortum boyu 2215->2220, 2320->2330 (yol farkı).
- A35 `dims.ports` {"d":30,"optional":true} -> liste: A_kapak -Z radyal d32 (460,0,-100); B_kol flanş arka yüzü d25 (40,130,-85). H05 ucu (1845,150,-80) -> (1845,130,-85), hortum 755->730; neden: y150 flanş kenarıydı (port yarısı dışarıda); y120 denendi -> A131 bileziği x H05 12,6 cm³; r155 ile 5,3 mm.
- A41 `dims.ports` (yeni): -Y kapak boss x395..425 y-120..-80 z±50 (bbox değişmez); A d16 (415,-120,-30), B d16 (415,-120,30), çapraz -Z d14 (410,±62.5,-57.5). Hat uçları değişmedi. A 7,8 m/s yüksek (saha: port boyu).
- A65 `dims.ports` (yeni): -Y yüz flush; P d32 (20,-150,275), T d51 (-50,-150,190), T2 d51 tapalı yedek (-50,-150,270), Pi d10 (65,-150,210). Neden T2: 1625,8 L/dk tek d51'de 13,4 m/s, 2×d51 6,7 m/s; devre kararı fikirler.md.
- A59 `dims.ports` (yeni): valf bloğu altı nipelli portlar (nipel z0..40 tabla deliğinden); P d38/nipel48/tabla Ø60 (-45,0), Pi d19/25/Ø36 (-100,0), T d30/40/Ø54 (-150,0). H21 başı X -3055 -> -3050; neden: d30 blok kenarına (−170) 5 lig. Tabla 3×d60 -> 60/36/54; neden: aralık 55'te d60 delikler iç içe giriyordu. H01/H10/H21 kirp 40 korunur (flanş tabla altında nipele oturur).
- A61 `dims.return_port` (yeni): -Y yüz T_donus d80, lokal (-370,-470,350) = global (1000,-470,-800), çıkıntısız (bbox değişmez), H24 flanşı d142 tank yüzüne cıvatalı.
- A11 `pipe_passages` + T_donus_-Y_yan_duvar: axis y, X1000, y -501..-474, local_z 350, d150 (talep d95 -> 150); neden: H24 uç flanşı d142×14 (Y -484..-470) d95'te duvara gömülürdü. H24 kirp [0,30] -> yok: hat artık tank yüzüne ulaşıyor.
- Kontrol: check.py 0 hata, vuruş taraması 3×0, motion_check 0 çarpışma, hortum_pose eksik 0.

## Port ölçüleri 2: A168 / A170 / A23 nipelleri / A172 / A173 – 2026-11-20 (olcu-mimari)
- Kaynak: hatlar.json hat uçları (H01a/b/c, H30..H37, H40, H41..H52) + olcu_talepleri, hidrolik.json Y4 debileri. Hepsi İKİZ TASARIM VARSAYIMI (ikiz_tasarim), saha teyidi sonra. Hız v=Q/(πd²/4), sonuç meta.notes'ta.
- A168 `dims.ports` "P,T,A1..A4,B1..B4 (modellenmez)" -> {not, liste}: A1..A4 / B1..B4 -X yüz flush d10 G3/8 derinlik 25, lokal (-180, -25/+25, -99/-37/25/87) = global X-400 Y165/215 Z36/98/160/222; 11,78 L/dk 2,5 m/s. P d16 G1/2 lokal (-130,0,130) = global (-350,190,265), T d20 G3/4 (-60,0,130) = (-280,190,265), üst yüz +Z; 4 maça eş zamanlı 47,1 L/dk -> P 3,9 / T 2,5 m/s. Neden üst yüz: -X yüzü A/B ile dolu, -Y yüzü A13_3 (Y≤110) ile dar; üstte H36/H37 yatayına (Z520/550) 255 mm, A25 somununa Y 49 mm. P/T hattı yok (hidrolik-muhendisi).
- A170 `dims.ports` (yeni): çıkış +X şalter bloğu yüzü flush d6 M10x1, lokal (80,0,320) = global (2105,455,-210); 0,15 L/dk VARSAYIM.
- A172 `dims.ports` (yeni): giriş +Y (0,60,0), çıkış -Y (0,-60,0), flanş yüzü d32 (SAE J518 kod 61 1-1/4", DN32 VARSAYIM), boru OD48 gövdeden geçer; 191,2 L/dk 3,96 m/s.
- A173 `dims.ports` (yeni): giriş +X (80,0,0), çıkış -X (-80,0,0), aynı flanş; akış +X->-X.
- A23 `dims.yaglama_nipelleri` (yeni, 12): üst yüz +Z lokal (50/70/90, ±110/±150/±190, 490) AT/BT1/CT/ET/BT2/DT; yan yüz ±Y lokal (110/130/150, ±460, -150) AB/BB1/CB/EB/BB2/DB. İtmeli rakor M8x1 gövde d12 boy 18, d6,2 tüp deliği, yüzden 18 mm havşaya (d16) gömülü. Neden gömme: kalıp değişiminde darbe koruması + bbox değişmez (BBOX_SAPMA yok) + tüp ucu yüzde kalır (A160×A23 örtüşme yok). Yan nipel aralığı 20 -> havşa arası et 4 mm. Pim iç kanalları çizilmez.
- Hat ucu - port farkı: 25 hat ucunun hepsinde 0,0 mm; hat ucu değişmedi.
- Kontrol: check.py 0 hata.

## A54 B / A55 PA -> A65 hatları (OLCU_TALEBI kapanışı) – 2026-11-21 (olcu-mimari)
- Hepsi İKİZ TASARIM VARSAYIMI (ikiz_tasarim), saha teyidi sonra. Hesap meta.notes (2026-11-21 A54 B / A55 PA).
- A54 `dims.ports` B (-Y yüz, x-40, c0, boss d70 h8, port d32) -> kaldırıldı; yeni `dims.ports_x` B: +X (ön kafa ön yüzü) y-90 z+92 (lokal), d76 derinlik 40, iç kanal kol odası halkasına (çizilmez). Neden: d32'de 1625,8 L/dk 33,7 m/s; -Y yüz A13 kolonuna 20 mm (d76 fitting/flanş sığmaz), üst yüz A67_2 + A145 dolu; ön yüz sol-üst çeyrek boş (A52 kaplin r55'e boru 10,8 mm, ligament 22/20 mm, çember 24/27 MPa). A54 scripti ±X port çizmez -> parca-cizer.
- A55 PA: boss_d 80 -> 90, port_d 38 -> 50. Neden: çarpan dolum (140->286 bar, 193 cm³, 20 ms) 578 L/dk; d38 8,5 m/s, d50 4,9 m/s. Boss üstü lokal z140 değişmedi (bbox aynı).
- A65 `dims.ports.liste_x` (yeni): B +X yüz lokal (80,-90,254) d76 der. 40 (5,97 m/s); PA -X yüz (-80,0,230) d50 der. 40. A65 scripti yalnız `liste` (-Y) keser -> parca-cizer ±X kesim ekler.
- A183 (yeni parça, vuruş takipli sert boru, global.shot_follow.instances_pos_z_eq_shot'a eklendi): lokal orijin x/y global, z vuruş ekseni (pos [0,0,z_sel]); instance `hat`.
  - A183_1 "B": 88,9×5 E355 (id 78,9), (-1260,-90,92) -> +X (-1160) -> +Z (254) -> -X (-1930); uç flanşları 100×90×25; 2 kısa yarıçaplı dövme dirsek (R76); 5,54 m/s, Δp ~0,6 bar. bbox [-1930,-140,-103,-1115.5,-40,149] (alt).
  - A183_2 "PA": 60,3×5,6 E355 (id 49,1), (-2330,0,140) -> +Z (230) -> +X (-2090); flanş 90×90×20 (A55 boss) / 90×90×25 (A65 -X); 5,09 m/s. bbox [-2375,-45,-10,-2090,45,125] (alt).
- Boru seçimi: 2×DN51 hortum 6,68 m/s (>6) red; 89×4,5 id80 5,39 m/s ama 210 bar tepe (yavaşlama darbesi varsayımı) için et yetersiz (gerek 4,51) -> 88,9×5.
- Boşluklar (BRepExtrema, alt/üst): A183_1–H11H (A160_14) ferrul 10,6, –A52 kaplin 10,8, –A13_3 (üst) 21,5, –A145 22,2, –A67_1 22,8, –H02H 35,1, –A67_2 38,8, –A13_2 42,8. A183_2–A13_3 (üst) 35, –A54 36,4, –A64 64. İlk deneme y-95: H11H 6,1 -> y-90'a alındı (min 10 hedefi).
- Doğrulama (geçici kopyada A183 scripti + bom + kinematics ile): check HATA 0 (296 instance), --vurus-tarama 3×0, motion_check --kalip-yuksekligi 0, --vurus-tarama 0.
- Uyarı: ön kafa sabit, arka kafa kayar (ısıl genleşme 30 K'de 0,24 mm) -> A65 ucunda O-halkalı flanş payı; A65 bloğu B ve PA dahili kanal/valf tanımı hidrolik-muhendisi'nde.

## A65 blok zarfı + A55 PB portu (OLCU_TALEBI-1/2 kapanışı) – 2026-12-15 (olcu-mimari)
- Kaynak: hidrolik.json `a65_ic_devre_tasarim` (11 kartuş, gerekli kapak yüzü 149 110 mm², önerilen ~570×300×180), KARARLAR 2026-11-25. Hepsi İKİZ TASARIM VARSAYIMI; hesap meta.notes (2026-12-15).
- A65 `dims.block.len_x` 160 -> 600; neden: kartuş kapak alanı. Yalnız -X'e uzar (+X yüz X-1930 sabit -> B/A183_1 başı aynı); blok -X yüzü X-2530 = A55 arka ucu, A55 üstüne 10 mm.
- A65 `dims.block.z_range` [150,310] -> [150,300]; neden: A13_3 üst kolon d120 alt yüzü Z310, vuruş 'ust' (z_sel 0) eski blok üstü 310 = TEĞET (0 mm, önceden de vardı); şimdi 10 mm. Önerilen 180 yükseklik 30 mm çakışırdı -> RED.
- Yükseklik telafisi: 3 × NG50 (Y1.3, Y1.4, Y1.5) YATAY yan yüzlerden (+Y S424 altında, +X A54.A arayüzü üstü, -Y T portları yanında); diğer 7 kartuş üstten (en derin NG32 85+20 = 105, alt kanal 45 ≥ 40). Konumlar `A65.dims.kartus_yerlesimi` (yeni) ve hidrolik.json `yerlesim.yuz_atamasi`. Üst yüz gereken 72 670 ≤ serbest 158 800 mm².
- A65 `instances[0].pos` [-2010,0,-150] -> [-2230,0,-150]; bbox [-2090,-150,0,-1930,350,160] -> [-2530,-150,0,-1930,350,150]; neden: yeni zarf.
- A65 `servo_valve.z_center` 230 -> 225; neden: blok üstü 300 (flanş 155..295).
- A65 -Y portları (lokal x +220, merkez kaydı): P (20,-150,275) -> (240,-150,260); T (-50,-150,190) -> (170,-150,190); T2 (-50,-150,270) -> (170,-150,260); Pi (65,-150,210) -> (285,-150,210). Global: T (-2060,-150,40) ve Pi (-1945,-150,60) aynı; P (-1990,-150,125) -> (-1990,-150,110), T2 (-2060,-150,120) -> (-2060,-150,110); neden: blok üstü 300 (P ligament 24, T2 üst 14,5 / T arası 18,5).
- A65 B (+X) (80,-90,254) -> (300,-90,245); global (-1930,-90,95) @alt; neden: blok üstü 300 (flanş z 200..290).
- A65 PA: -X yüz (-80,0,230) -> alt yüz `liste_z` (-100,0,150) = global (-2330,0,0) @alt; neden: blok A55 üstünü kapladı, eski A183_2 L koşusu yer bulamaz; PA doğrudan A55 PA boss'unun üstünde.
- A65 `ports.liste_z` (yeni): PA d50, PB d32 (70,0,150) = global (-2160,0,0), A54.A oval 50×90 (190,0,150) (global X-2065..-2015, değişmedi). A65 scripti alt yüz kesmez -> PARCA_TALEBI.
- A55 `dims.ports` + PB (yeni): +Z, x -80, c 0, boss d60 h20, port d32 derinlik 50; neden: OLCU_TALEBI-2 halka portu (295 L/dk, 6,1 m/s). Boss üstü r150 = A65 alt yüzü (doğrudan O-halkalı temas, hat yok) -> Y1.10 (A65 +Y yüzü, harici NG16). Piston ön yüzü dinlenmede x < -110 VARSAYIM.
- A55 `instances[0].bbox[5]` -10 -> 0; neden: PB boss h20 (≤10 kuralına istisna).
- A183 PA (A183_2) pts [(-2330,0,140),(-2330,0,230),(-2090,0,230)] -> [(-2330,0,140),(-2330,0,150)], flanş t20/t25 -> t5/t5 (10 mm ara flanş 90×90); bbox [-2375,-45,-10,-2090,45,125] -> [-2375,-45,-10,-2285,45,0]; neden: A55 PA boss – A65 alt yüz aralığı 10 mm.
- A183 B (A183_1) pts son iki nokta z 254 -> 245; bbox[5] 149 -> 140; neden: A65 B portu (dik bacak 153 ≥ 2×76).
- A64 `main_run.block_top_rel` 310 -> 300; bbox[2] 160 -> 150; neden: A65 üstü.
- A67_1 `z_off` 310 -> 300; bbox z 160..220 -> 150..210; neden: A65 üstünde.
- hatlar.json: H02H ucu Z125 -> 110, H20H2 ucu Z120 -> 110 (hortum boyları sabit, +15/+10 mm sarkma); `hatlar_a183` H61 L 330 -> 10 (ara flanş), H62 (yeni) A55 PB -> A65 alt yüz doğrudan; tools/hat_senkron.py ile A160 güncellendi (yalnız H02H, H20H2).
- hidrolik.json `a65_ic_devre_tasarim.yerlesim`: serbest_yuz_mm2 111 700 -> 375 450 (+ zarf_mm, zarf_not, yuz_atamasi); `a54_ic_kanallar.A.yer` A65 lokal x -55..-5 -> 165..215. Valf seçimleri değişmedi.
- Hız: PB d32 294,8 L/dk 6,11 m/s (faz 3, ~33 ms; d38 olsa 4,33), faz 5 19,2 L/dk 0,40; PA d50 578 L/dk 4,91, ara flanş id49,1 5,09.
- Boşluklar (BRepExtrema): A65–A13_3 (üst) 10,0; A65–A186 86,4; A55–A57 10; A183_2–A13_3 (üst) 160.

## A65 dönüş kabulü (H20H/H20H2/H20R/H20R2) – 2026-12-15 (olcu-mimari)
- Kaynak: checks/test_a65_donus_kabul.py; döküm out/olcu_2026-12-15_A65_donus_rota.txt. İKİZ TASARIM VARSAYIMI.
- Gerekçe: DN51 hortum Rb 450; A65 T/T2 portları (Z40/Z110, -Y yüz) sabitken BRK Z-300'e iki bacaklı L'nin dikey bacağı 340/410 < 450; 3+ bacaklı yolda iç bacak ≥ 900 gerekir -> çözüm yok, braket ucu inmeli.
- BRK_A65_T (-2060,-660,-300) -> (-2060,-740,-420); neden: H20H Z bacağı 460 ≥ 450; H20R Y kademesi 65 -> 145 ≥ 133,5 (TEE_TA65 köşesi Y-595 sabit).
- BRK_A65_T2 (-2060,-800,-300) -> (-2060,-880,-420); neden: H20H2 Z bacağı 530; H20R2 Y bacağı 140 ≥ 90,5.
- TEE_T2R (-2060,-660,-420) -> (-2060,-740,-560); H20R2 [(-2060,-880,-420),(-2060,-880,-560),(-2060,-740,-560)].
- H20H hortum_uzunluk 1050 -> 1250, H20H2 1270 -> 1460; neden: üst vuruş yolu 1200/1410 + 50 (fazla 50..200 sarkma).
- A160 H20H2 u_halka (seg0, x, -1, W450) -> kaldırıldı; neden: Rb 450 ile U-halka 6 büküm ihlali üretiyordu. Not: `hat_senkron --u-ara` tekrar U seçebilir -> H20H2 için U aranmamalı.
- A176 braket: T/T2 plakası Z -328/-316 -> -448/-436 (`plate_z_T` yeni), Y min -870 -> -950, delikler T (-2060,-740), T2 (-2060,-880); P/PL plakası X -2008 -> -2130 (web üstüne); T plakasında H02R d48 için r30 geçiş kesiği (ilk deneme 1,5 cm³ ÇAKIŞMA A160_4×A176_1); bbox y min -870 -> -950.
- Sonuç: tarama H20H/H20H2 bukum_ihlal 0, eksik 0; check HATA 0 UYARI 0 (301).

## Detaylandırma 15 parça (dims.detay) – 2026-12-15 (olcu-mimari)
- Kapsam: her parçaya yalnız yeni `parts.<ID>.dims.detay` eklendi; mevcut dims, instance pos/rot/bbox, portlar, hatlar.json DEĞİŞMEDİ (eski -> yeni: yok -> detay). Tek istisna: A67 instance'larına `proses_dis_ciz` (A67_1 true, A67_2 false). Tümü DESIGN ASSUMPTION (2026-12-15, katalog/standart; saha verisi yok). Hesap dökümü out/olcu_2026-12-15_detay15.txt.
- Ortak: `detay.civata_modeli` (ISO 4762/4017/4032 baş 0,1 gömülü, diş yok), A130 `tapalar.model` (DIN 908 havşada gömülü, bbox değişmez), `kanallar.egik_delik` (cyl+rot formülü).
- A130: ISO 7368 NG16 boşluk ×4 (D1 32×43, D2 25, toplam 56; ağız/eksen A132 ile aynı), M6 diş dibi delikleri d5×14; iç kanal ağı 24 delik (P, PK, A, B, T, A2, B2→T, Pi, manometre) + 10 DIN 908 tapa; OCP: farklı net et ≥ 5 mm, her net bağlı. İşlev eşlemesi temsili (`islev_eslemesi`), neden: 4×2-yollu kartuşla tam 4/3 kurulamaz.
- A132: blok içi kartuş gövdesi d31,8/24,8 (boşluktan 0,1 radyal), O-halka kanalı, 4×M6 ISO 4762 10.9 desen 40×40. Sapma: ISO 7368 NG16 kapağı 65 / 46×46 M8 mevcut 56 flanşa sığmaz -> kompakt kapak (52,9 kN ön germe ≥ 16,9 kN). Beklenen bbox (y iç uç 44,2) `detay.beklenen_bbox`'ta; A130 ile AYNI turda çizilmeli.
- A133: bobin 52 + somun 8 (coil.len 60 zarf korunur), DIN EN 175301-803 Form A kutusu korunur + M3 vida yuvası + M16×1,5 (PG9) kablo rakoru; bbox değişmez.
- A131: z=0 yatay ayrım 2 mm, bilezik başına 2×ISO 4762 M12 10.9 + ISO 4032 somun (y ±116, havşa d20, oturma z ±30); bbox değişmez; A35'e 10,2 mm.
- A52: water bloğu tutarlı -> korundu; ISO 1179-1 G1/4 port yüzü (r54 düz, d26) + diş d13,2×12, DIN 2353 GE08-LR1/4 rakor çizilmez (A144 içinde, hareketli), ISO 3601 O-halka kanalı (uç-kol), ayrım izi; bbox değişmez.
- A101: spline DIN 5480 W38×2×18 ve W30×2×14 (`splines_din5480`, eski `splines` korunur); kaplin A101 scripti İÇİNDE: mil uçları arası 10 mm (A62/A120 sabit) ROTEX E≈35'e izin vermez -> bombeli dişli kaplin (BoWex tipi): motor göbeği d75,4/110×70, taç d128, pompa göbeği d90×62, manşon 165/124×73. T_N 354,9 Nm, S 1,8; boşluk kampana 52,5, A98 pilotu 2,0, A120 hub 56. Beklenen bbox [2647.5,221,-902.5,2812.5,728,-737.5]. Ayrı parça (A101K) önerisi: bom/STEP 301->302, eklenmedi.
- A61: üst kapak 32×ISO 4017 M10 + pul (aralık ≤150, kenar 20 içeride), sınır izi 1×1 oluk; yan kapak 16×M8 (dolum ağzı/filtre kapağına ≥6 mm). Conta NBR 3/2 mm çizilmez. Beklenen bbox z max -605 -> -596,7 (A11 üst plaka altına 26,7).
- A63: önde (−X) ayrım 4 mm + 2 gerdirme kulağı (31×8×50) + ISO 4017 M10×45 + ISO 4032; A56'ya 5,0 mm. Beklenen bbox x min -3136 -> -3166.
- A64: riser alt flanşı ISO 6162-2 Kod 62 -24 (100×60×30, 79,4×36,5, 4×M16 ISO 4762), A56 üst yüzüyle yüz teması (hacim 0); riser–header kaynaklı (80 mm boyda flanş çifti sığmaz); A65 uç flanşı `ciz:false` (OLCU_TALEBI-3). Dirsek değişmedi. bbox değişmez.
- A183: B uç flanşları (mevcut 100×90×25) 4×ISO 4762 M12 10.9, (±41,±36) (Kod 61 3" deseni sığmaz; 222 kN ≥ 155 kN); PA ara flanşı 4×d17,5 delik (saplamalar çizilmez). bbox değişmez.
- A123: A123_1 DIN 3015-2 gr.5 gövde 100×64×40 + 2×M10 ISO 4017; A123_2 DIN 3015-1 gr.3 58×44×30 + 2×M6. Beklenen bbox A123_1 x min 2921,7; A123_2 y 676..734, z max -674,1.
- A182: taban ankrajı 2×ISO 4017 M12 + ISO 7089 (x -454, y ±52); instance bbox yok.
- A143: dozaj bloğu 40×40×32 (raf altı), EN 10305-4 6×1 hat (0,-85,55)->(0,-62,55)->(0,-62,96) mevcut nipele; uç A141 yaka dış yüzü (izinli temas). A51'e 9,9 mm. Beklenen bbox z min -78 -> -110 (@alt).
- A67: conta d19×2, SW27 altıgen, gövde d30, M12×1 konnektör; G1/4 proses dişi yalnız A67_1 (A65 `sensor_portu` G1/4 ISO 1179-1 ile aynı turda). Beklenen bbox (x ±15,6, y ±15) `detay`'da.
- A65: 10 kartuş için ISO 7368 boşluk tablosu (`ciz:false`), G1/4 sensör portu (`ciz:true`), kanal topolojisi; iç kanallar `ciz:false` -> OLCU_TALEBI-3: A64 iniş noktası (lokal 190,-130) blok kenarından 25 mm taşar ve T2 portunun üstünde; NG50 yatay boşluklar (z 180..270) galeri bırakmıyor; Y1.7 AD yolunu kesiyor; A67_1 B portunun üstünde.
- Kontrol: `uv run python checks/check.py` -> 301 instance, HATA 0, UYARI 0.

## A23 yan duvar + A31 kanat/pabuç + VR1 cetveli – 2026-12-16 (olcu-mimari/Opus, DESIGN ASSUMPTION)
- Kullanıcı kararı (gerçek makine fotoğrafı): A23'e tek parça döküm yan duvarlar, A31'e kanat + kayar pabuç, VR1 cetveli yan duvarda. Ayrıntı ve tablolar: `out/olcu_2026-12-16_a23_a31_kanat.txt`.
- Koridor (kinematik, s 0..1 21 adım): kanat X aralığı göbekle aynı (±70) kaldıkça A32 zarfı |Z| ≤ 252 (10 mm et); kolonlar |Y| 290..410'da Z ≥ 320; A41 s=1'de göbeğe 13 mm. Tek katlı kanat yeterli; ancak -Y'de H06/H07 hortumlarının A41 dönüş bacakları duvar düzlemini Z -50..+48 bandında kestiği için duvar Z ≥ 70, kanat Z 100..199 (üst bant) seçildi; kök bloğu Z ≥ 60 (Z -130'a inen kök H06'ya 1 mm kalıyordu).
- Pabuç: 364 kg (A31+kanat 127, A36×4, D pimleri, %50 mafsal kolları+pimler, %50 A37) -> W 3568 N, pabuç başına 1784 N; alt bronz 160×38 -> 0,29 MPa (×2 dinamik 0,59 ≤ 5); boy kılavuzlama için 160; kızak boyu 237,98 + 160 + 2×15 = 428.
- Duvar t60: kolona 17, A71/A165'e ≥ 13 (Y); öne uzanma 525 (ön uç X 1100, s=1 A22/A28 X 1020'ye 80); kök gerilmesi ≤ 1 MPa (kalınlık döküm + yuva derinliğiyle belirlendi).
- VR1: manyetostriktif profil 36×28, ölçü 300 (mıknatıs yolu lokal 30..268), X 1230..1600 + kafa 1168..1230 + M12 1138..1168, eksen Z 268, +Y duvar iç yüzü; mıknatıs–profil hava boşluğu 3 mm (temassız, fonksiyonel).
- Açık: VR1 çapraz kafa yolunu (0..238) ölçer, kalıp açıklığı (0..420) doğrusal değil -> elektrik.json AI10.1 ölçek/bagli_id (A187, A31) elektrik-mantik'e; kızak yağlama hatları H53/H54 (A171 13./14. çıkış) hidrolik-muhendisi'ne.
- Kontrol: check.py HATA 2 (BBOX_SAPMA A23_1, A31_1 — scriptler eski geometride) + UYARI 1 (EKSIK_SCRIPT A187); motion_check 8: 0, --kalip-yuksekligi: 0.
