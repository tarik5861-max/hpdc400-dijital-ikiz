# Fikir park alanı

Beyin fırtınasında çıkan, henüz kademeye girmemiş fikirler. Tek satır: tarih — fikir — ilgili kademe.

- 2026-11-15 — Tam döküm çevrimi animasyonu: kalıp aç, itici it, kapat, enjeksiyon pistonu — K0/K2
- 2026-11-15 — Mevcut HPDC simülasyon motoru (dolum, basınç eğrisi) ile piston hareketini bağlamak — K2/K8
- 2026-11-15 — Somun dişlisi boşalması / sıkışmasını kolon gerilme dengesizliğinden yakalamak — K7/K8
- 2026-11-15 — Ucuz ek sensörler: kritik basınç noktaları, pompa akım pensi + titreşim, yağ partikül sayacı — K8
- 2026-11-17 — Makinenin kontrol yazılımını (PLC/sıralama) kendimiz yazmak — K4

- 2026-11-18: Sabit plaka penceresi (gerçek makinede geniş dikdörtgen açıklık) modele eklensin mi; A21–şase enine kama (Y yük); A54 ön kafasını alt kolonlara bağlama (faz 3).
- 2026-11-18: Enjeksiyon ünitesi X-Y-Z ince ayar mekanizması (kovan hizalama); kepçe/robot erişimi üst konumda.
- 2026-11-19 — Hidrolik akış simülasyonu için döküm anı geçici basınç dalgalanmaları (waterhammer) modellemesi eklenebilir — K3

- 2026-11-20 — Hortumların kalıp yüksekliği/vuruşla gerçek takibi (esnek hortum animasyonu; geo.py'ye sweep) — K1/K7
- 2026-11-20 — Su soğutmalı plunger ucu için A52 içi su yolu + dönel rakor modeli — K1
- 2026-11-20 — A65 hızlı vuruş dönüşü için rejeneratif devre/yüksek debili dönüş alternatiflerinin hidrolik modelde karşılaştırılması — K3
- 2026-11-20 — Hortum hareketi: A160 hortumları (H06/H07: A130→A41) sabit grupta, platen açılınca (420 mm) ve kalıp yüksekliği ayarında A41'den ayrılıyor. Çözüm: hortumu pozisyona bağlı çiz (uçlar A130/A41'e bağlı, U-halka stroka göre), makro + kontrol güncelle; uzunluk/min bükülme açık-kapalı-kalıp yüksekliği uçlarında kontrol. Onay verildi, sıra bekliyor.
- 2026-11-20 — İtici: strok 145 (A41) vs kalıp limiti 65 → mekanik stop + ileri/geri proximity sensör parçası BOM'da yok; motion_check itici stroku taramıyor (out/itici_tarama.py ile elle tarandı, strok 65'te çarpışma 0).
- 2026-11-20 — A65 T dönüşü 1625,8 L/dk: A65'te T2 (d51, tapalı) ayrıldı; 2. DN51 dönüş hortumu mu, rejeneratif (kol→kapak) mı, ön-dolum/doğrudan tank valfi mi — KARAR 2026-11-20: 2. DN51 hortum (KARARLAR) — K3
- 2026-11-20 — 1000 t gibi baska tonajlar: Alt plan A (olculendir motoru) gerekir; elle 1000 t params kurmak mumkun ama uzun ve tahmin olur. Maca P basinc dusurucu (RV/PRV) karari saha ile.
- 2026-11-22: Plunger geri açık kalıpta / itici 300 mm açıklıkta geometrik doğrulama (cevrim.py s=0/s=1 kuralıyla çelişki); maça limit sensörü kanalı eklenmesi.
- 2026-11-23 — SolidWorks için parça/alt montaj bazlı STEP AP214 dışa aktarım makrosu ve açılış doğrulama testi — K1/K0
- 2026-11-25: Hızlı vuruş geri dönüşü için A65'te rejeneratif kol→kapak devresi yeniden değerlendirilsin mi (A65 blok zarfı genişlerken); KURAL_HIDR_* kuralları (kapama vanası/emniyet/deşarj/ölçüm) — K3
- 2026-12-15 — A54.A oval kesim derinliğini params'a ayrı alan olarak eklemek (script şu an en derin porttan alıyor); PB d38 seçeneği (4,33 m/s) — K1
- 2026-12-15 — CAD dağıtım hattı: Python+JSON (tek kaynak, kalır) → FreeCAD FCStd master → STEP; dosyalar HPDC_M4_MASTER.FCStd + COMPLETE/FRAME/INJECTION/CLAMPING/HYDRAULIC/ELECTRICAL.STEP (alt grup eşlemesi bom.json'dan) — K1/K0; 2026-11-23 STEP AP214 kararı ile birleşir (eski taslak plan 2026-12-15 planına aktarıldı ve silindi)
- 2026-12-15 — Temsili 15 parçanın detaylandırılması sıraya alındı (A65 A130 A131 A132 A133 A52 A101 A61 A63 A64 A183 A123 A182 A143 A67) — K1; CAD dağıtım hattından sonra
- 2026-12-15 — geo.torus ile büküm yarıçaplı boru dirseği (0,5·r kesik köşe kabul edildi; sphere yerine torus); geo.fuse'ta removeSplitter sonrası isValid düşerse unify'sız sonuç; check.py'ye FreeCAD arka ucu geçerlilik + BREP yaz-oku kontrolü — K1
- 2026-12-15 — STEP: aynı parçanın instance'larını paylaşımlı ürün (App::Link) olarak vermek (SolidWorks'te parça dosyası sayısı); renk/malzeme aktarımı; ELECTRICAL'a kablo kanalı/klemens geometrisi — K1/K2
- 2026-12-15 — A101 kaplinini ayrı bom parçası (A101K) yapmak (301 → 302, step_kabul güncellenir); A132 NG16 → NG25 (23 m/s oturma hızı); A130 tam 4/3 kapama+itici devresi için kartuş sayısı — K1/K3
- 2026-12-15 — PC'de MCP sunucuları için kalıcı venv (uv geçici ortamında pywin32 kilit hatası); FreeCAD saveImage beyaz görüntü → canlı pencere görüntüsü ya da GUI'de grabFramebuffer — araç
- 2026-12-16 — A65: et kuralını net basıncına bağlamak (A65 doğrulayıcısına/KURAL_HIDR_* basınç sınıfı alanı); ayrı Y drenaj portu ve hattı; B (487 bar) ve PB (275 bar) arıza basınçları için emniyet/kilitleme; Y1.4 X hattına mekik (mevcut düzende de risk); a65_ic_devre_hesabi iç kanal kayıplarını içersin; OCP A65 doğrulayıcısını checks/'e kalıcı almak — K1/K3
- 2026-12-16 — Canlı telemetri katmanı: PLC/OPC-UA/sensörden canlı veri alan operasyonel ikiz (şu an tasarım+simülasyon); elektrik.json kanal ID'leri (AI10.1 vb.) veri etiketlerine eşlenir — K8 (yol haritasında var, erken prototip düşünülebilir)
- 2026-12-16 — CI: GitHub Actions ile her commit'te check.py + pytest + hidrolik/elektrik testleri (OCP/uv; FreeCAD gerektiren step_kabul ve cad_export CI dışında ya da ayrı iş) — araç
- 2026-12-16 — Bakım: parts/ altında 106 script + _arsiv; tekrar eden flanş/pim/kapak/cıvata/tapa geometrisini geo.py'de ortak parametrik şablonlara toplamak; _arsiv'i temizlemek — araç
