# A65 Dönüş Devresi — Parametrik Olmayan Karar Raporu

**Tarih:** 2026-11-24  
**Kapsam:** H20H, H20H2, H20R, H20R2 A65 dönüş güzergâhı  
**Durum:** Karar bekliyor; kabul edilmedi  
**Kısıt:** Kullanıcı/saha verisi bulunmadığı için bu rapor yeni ölçü, koordinat, çap, debi veya hidrolik sonuç tanımlamaz.

## 1. Karar

A65 dönüş devresi mevcut kanıt seviyesiyle mühendislik olarak kabul edilmemiştir. Hiçbir güzergâh alternatifi uygulanmayacaktır.

A65 kabul testi kırmızı kalacaktır. Kırmızı sonuç, mevcut tasarım risklerini görünür kılar; tek başına üretim standardına göre kesin uygunsuzluk veya yeni bir geometri kararı anlamına gelmez.

## 2. Mevcut doğrulanmış bulgular

- Parametre muhasebesi tutarlıdır: H20H + H20H2 = H20R ve H20R2 = H20H2 (`checks/test_a65_donus_kabul.py`).
- Parametrelerdeki hız alanları mevcuttur: H20H/H20H2 6,69 m/s, H20R 5,39 m/s, H20R2 6,1 m/s (`params/hatlar.json`). Bu değerlerin bağımsız hesapla doğrulandığı veya kabul edildiği gösterilmemiştir.
- Ortogonal hortum taraması H20H ve H20H2 için bükülme ihlalleri raporlar: H20H 1, H20H2 6 (`lib/hortum_pose.py`, `checks/test_a65_donus_kabul.py`).
- H20R güzergâhında 65 mm ara bacak ve 133,5 mm minimum yarıçap kaydı vardır (`params/hatlar.json`). Mevcut test bunu tasarım uyarısı olarak görünür kılar.
- H20R2 mevcut ortogonal taramada geometrik ihlal raporlamamıştır; bu, 6,1 m/s hidrolik değerinin kabul edildiğini göstermez.
- `lib/hidrolik_ag_modeli.py` A65 dönüş ağını, debi bölünmesini ve dönüş basınç kaybını çözmemektedir; mevcut hesap A64 besleme kaybı kapsamındadır.

## 3. Kanıt gücü sınırları

| Bulg u | Kanıtladığı | Kanıtlamadığı |
|---|---|---|
| Debi eşitlikleri | JSON içindeki aritmetik bilanço | Gerçek valf/tee/topoloji akışı |
| Hazır hız alanları | Parametrede hız değerinin bulunduğu | `Q / iç kesit` bağımsız hesabı ve kabul limiti |
| Ortogonal hortum taraması | Mevcut polyline modelindeki ihlaller | Gerçek 3B büküm, fitting ve tangent geometrisi |
| H20R kısa bacak uyarısı | Güzergâh riski | Üretici fitting standardına göre kesin red |
| Statik/hareket kontrolleri | Genel montaj çakışma durumunu | A65 dönüş hidrolik kabulünü |

## 4. Değerlendirilen fakat uygulanmayan seçenekler

### 4.1 Mevcut güzergâhı koruma

Mevcut bükülme ve kısa-bacak uyarıları nedeniyle kabul edilmez. Yeni veri olmadan bu güzergâh “uygun” olarak işaretlenmeyecektir.

### 4.2 Fitting/dirsekli güzergâh

Potansiyel adaydır, fakat fitting tipi, merkez çizgisi, tangent length, dirsek yarıçapı, DN/PN sınıfı, yerel kayıp katsayıları ve çevre boşluğu tanımlı değildir. Uygulanmayacaktır.

### 4.3 Port/braket/raf koordinatlarını yeniden konumlandırma

Geometrik olarak olası bir çözüm alanıdır, fakat A65 portu, A176/BRK, T rafı, tee ve komşu parçaların gerçek ölçüleri yoktur. Koordinat değiştirilmeyecektir.

## 5. A65 mühendislik kabulü için zorunlu kanıtlar

1. Kaynak–tee–hedef bağlantı topolojisinin açık tanımı.
2. Her segment için parametrelerden bağımsız yeniden hesaplanmış debi ve hız bilançosu.
3. Hortum/boru üretici kataloğundan minimum bükülme yarıçapı, fitting tangent/straight-length şartı ve basınç sınıfı.
4. Fitting ve bağlantıların üretilebilir merkez çizgisi geometrisi.
5. Die-height, mafsal ve alt/orta/üst vuruş durumlarında tam hareket ve çakışma taraması.
6. Her segment için Darcy ve yerel kayıplar; toplam dönüş basınç kaybı.
7. 60 ms hızlı vuruş geçici durumunun ayrı değerlendirmesi.
8. 6,69 m/s ve 6,1 m/s değerleri için üretici veya saha kabul kriteri.
9. A65 dönüş ağının `lib/hidrolik_ag_modeli.py` içinde tek doğruluk kaynağına bağlı hesapla doğrulanması.

## 6. Kabul kapısı

Aşağıdaki koşulların tümü sağlanmadan A65 kabul edilmeyecektir:

- `checks/test_a65_donus_kabul.py` içindeki debi sürekliliği geçerli.
- Hızlar hazır JSON değerinden değil, iç çap ve debiden yeniden hesaplanmış.
- Hortum bükülme ve fitting geometrisi üretici verisiyle doğrulanmış.
- H20R kısa-bacak uyarısı fitting/tangent standardıyla çözümlenmiş veya belgeli olarak değerlendirilmiş.
- Tam hareket/vuruş taraması ve çakışma kontrolü geçerli.
- A65 dönüş ağının segment basınç kaybı hesabı geçerli.
- Kabul kriterleri kaynak gösterilerek belgelenmiş.

Mevcut durumda bu kapı **KIRMIZI** kalır.

## 7. Değişiklik ve yetki sınırı

Bu rapor hazırlanırken:

- `params/hatlar.json` değiştirilmedi.
- `params/params.json` değiştirilmedi.
- `params/hidrolik.json` değiştirilmedi.
- `lib/hidrolik_ag_modeli.py` değiştirilmedi.
- Parça veya güzergâh koordinatı değiştirilmedi.
- A65 için yeni hidrolik sonuç projeye eklenmedi.
- Commit ve push yapılmadı.

Yeni veri veya açık kullanıcı kararı gelmeden sonraki işlem yalnızca kanıt toplama ve kabul testinin yeniden çalıştırılmasıdır.
