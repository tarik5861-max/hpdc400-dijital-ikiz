# HPDC-400 SolidWorks STEP Montajı Tasarımı

## Amaç

FreeCAD ürün ağacındaki mevcut HPDC-400 montajını, kullanıcının masaüstünde SolidWorks ile doğrudan açabileceği tek bir STEP dosyasına dönüştürmek.

Hedef çıktı:

```text
C:\Users\pc\Desktop\HPDC400_SolidWorks.step
```

## Başarı ölçütü

- Dosya masaüstünde mevcut olacak.
- SolidWorks dosyayı açabilecek ve HPDC-400 geometrisini gösterecek.
- Tüm mevcut montaj instance'ları, konumları ve yönleri korunacak.
- Üretim sırasında statik kontrol sonucu HATA 0 / UYARI 0 kalacak.
- Mengene ve kalıp yüksekliği hareket taramalarındaki 0 çarpışma sonucu değişmeyecek.

## Kapsam

- `params/params.json` ve `params/bom.json` tek doğruluk kaynağı olarak kullanılacak.
- `assembly/assemble.py` mevcut montaj üreticisi kullanılacak.
- Tüm mevcut parçalar tek STEP çıktısında birleştirilecek; parça kimlikleri STEP içindeki geometri/solid sırasına bağlı kalabilir.
- Çıktı kullanıcı masaüstüne yazılacak.

## Kapsam dışı

- SolidWorks `SLDASM` veya `SLDPRT` dosyaları oluşturulmayacak.
- SolidWorks FeatureManager içinde parametrik Sketch/Boss/Extrude geçmişi oluşturulmayacak.
- SolidWorks mate ilişkileri kurulmayacak.
- Mevcut FreeCAD parçaları yeniden çizilmeyecek.
- OBJ web aktarımı bu işin parçası değil.

## Yaklaşımlar

1. **Tek birleşik STEP — seçilen yaklaşım**
   - Mevcut `assembly/assemble.py` ile tüm instance'ları üretir ve tek STEP dosyasına aktarır.
   - En az yeni kod ve en düşük geometri sapması riski.
   - SolidWorks'te tek imported/multibody geometri olarak açılması beklenir.

2. **Parça ve alt montaj bazlı STEP paketi**
   - Her parça/alt montaj ayrı dosya ve ana montaj dosyası üretir.
   - Ürün ağacına daha yakın olur; ancak çok sayıda dosya ve aktarım yönetimi gerektirir.
   - Kullanıcının istediği masaüstünde tek dosya hedefiyle uyumlu değil.

3. **SolidWorks parametrik yeniden modelleme**
   - Her parçayı `SLDPRT`, montajı `SLDASM` olarak yeniden oluşturur.
   - Gerçek FeatureManager geçmişi ve mate yapısı sağlayabilir.
   - 301 instance için ayrı, uzun ve bu teslimatın kapsamını aşan bir çalışmadır.

## Uygulama kararı

Yaklaşım 1 uygulanacak. Önce mevcut montaj yeniden üretilecek, STEP doğrudan masaüstü hedef yoluna yazılacak ve dosya boyutu/oluşturulma durumu doğrulanacak. Üretim sonrasında repo içindeki kontroller tekrar çalıştırılacak; çıktı dosyası büyük olabileceği için repo içine eklenmeyecek.

## Not

STEP, geometri aktarım formatıdır. SolidWorks'te açıldığında FreeCAD'deki parametrik script geçmişi ve montaj mate'leri otomatik olarak oluşmaz. Geometriyi SolidWorks'te düzenlemek için imported body olarak kullanılabilir; parametrik yerel SolidWorks ağacı ayrı bir projedir.
