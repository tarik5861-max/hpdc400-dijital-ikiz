# Ürün Ağacı

Kaynak: params/bom.json (tools/adlar_tablo.py ile üretilir; elle düzenleme).

```
HPDC-400 Dijital İkiz
├── A10: Şase grubu
│   ├── A11: Ana şase (kaynaklı gövde)
│   ├── A12: Hareketli plaka kızak rayları ×2
│   ├── A13: Sabit plaka destek kolonu ×3
│   └── A14: Kolon arka dikmesi
├── A20: Kapama ünitesi
│   ├── A21: Sabit plaka
│   ├── A22: Hareketli plaka
│   ├── A23: Arka plaka (mafsal taşıyıcı)
│   ├── A24: Kolon ×4
│   ├── A25: Kolon ön somunu ×4
│   ├── A26: Kalıp yüksekliği ayar somunu (dişli) ×4
│   └── A28: Hareketli plaka kolon burcu ×4
├── A30: Mafsal mekanizması (5 noktalı çift mafsal)
│   ├── A31: Çapraz kafa
│   ├── A32: Büyük mafsal kolu ×4
│   ├── A33: Ön mafsal kolu ×4
│   ├── A34: Mafsal pimi ×12
│   ├── A35: Kapama silindiri
│   ├── A130: Kapama valf bloğu
│   ├── A131: Kapama valf bloğu konsolu
│   ├── A132: Kapama kartuş valf ×4
│   ├── A133: Kapama solenoid bobini ×2
│   ├── A36: Çapraz kafa bağlantı kolu ×4
│   ├── A37: Kapama silindiri piston kolu
│   ├── A187: Kalıp açma konum cetveli (VR1)
│   ├── A170: Mafsal merkezi yağlama pompası
│   └── A171: Mafsal yağlama dağıtıcı bloğu
├── A40: İtici ünitesi
│   ├── A41: Hidrolik itici silindiri
│   ├── A42: İtici plakası
│   ├── A161: İtici strok sınırlama manşonu ×4
│   └── A162: İtici konum sensörü ×2
├── A50: Enjeksiyon ünitesi
│   ├── A51: Dolum burcu
│   ├── A52: Enjeksiyon pistonu + piston kolu
│   ├── A54: Enjeksiyon silindiri
│   ├── A55: Basınç çarpanı
│   ├── A56: Akümülatör tüpü ×4
│   ├── A57: Enjeksiyon taşıyıcı konsol
│   ├── A65: Enjeksiyon valf bloğu
│   ├── A66: Enjeksiyon konum sensörü + LS2 sınır anahtarı
│   ├── A67: Enjeksiyon basınç vericisi ×2
│   ├── A140: Kamara flanşı cıvataları
│   ├── A141: Döküm ağzı hunisi
│   ├── A142: Kamara soğutma bağlantı uçları
│   ├── A143: Piston ucu yağlama ünitesi
│   ├── A144: Piston kolu koruyucu kapak
│   ├── A145: Enjeksiyon silindiri ön kafa saplamaları
│   ├── A182: Kamara arka desteği
│   ├── A183: Enjeksiyon bağlantı borusu ×2
│   └── A186: Enjeksiyon piston ve kolu
├── A60: Hidrolik ünite
│   ├── A61: Hidrolik tank
│   ├── A62: Motor-pompa grubu
│   │   ├── A120: Elektrik motoru M1 55 kW
│   │   ├── A98: Pompa ön gövde 45VQ
│   │   ├── A99: Giriş gövdesi (ortak emiş)
│   │   ├── A100: Arka kapak 20VQ
│   │   ├── A101: Pompa mili
│   │   ├── A102: 45VQ kam halkası
│   │   ├── A103: 45VQ rotor
│   │   ├── A104: 45VQ pompa kanadı ×10
│   │   ├── A105: 45VQ esnek yan plaka ×2
│   │   ├── A106: 45VQ giriş destek plakası
│   │   ├── A107: 45VQ çıkış destek plakası
│   │   ├── A108: 20VQ kam halkası
│   │   ├── A109: 20VQ rotor
│   │   ├── A110: 20VQ pompa kanadı ×10
│   │   ├── A111: 20VQ esnek yan plaka ×2
│   │   ├── A112: 20VQ giriş destek plakası
│   │   ├── A113: 20VQ çıkış destek plakası
│   │   ├── A114: Kartuş konum pimi ×4
│   │   ├── A115: Gövde bağlantı cıvatası ×4
│   │   ├── A116: Arka kapak cıvatası ×4
│   │   ├── A117: Emniyet valfi kartuşu
│   │   ├── A118: Emniyet valfi yayı
│   │   └── A119: Tapa (valf yuvası) ×2
│   ├── A121: Emiş hattı (sert boru)
│   ├── A122: Basınç hattı çıkış borusu ×2
│   ├── A123: Boru tespit konsolu ×2
│   ├── A160: Hidrolik hatlar (boru + hortum) ×46
│   ├── A59: Akümülatör sepeti + valf bloğu
│   ├── A63: Akümülatör kelepçe bantları ×2
│   ├── A64: Akümülatör toplayıcı borusu
│   ├── A172: Çek valf CV1
│   ├── A173: Basınç filtresi PF1
│   ├── A174: Dönüş filtresi RF1
│   ├── A175: Hat rafı konsolu ×6
│   ├── A181: Hat kelepçesi ×18
│   ├── A176: A65 hortum geçiş braketi
│   └── A177: A130 T hortum braketi
├── A70: Güvenlik ve elektrik
│   ├── A71: Operatör koruma kapısı
│   │   ├── A124: Kapı polikarbonat panelleri
│   │   ├── A125: Üst ray + makara arabaları + dikmeler
│   │   ├── A126: Pnömatik kapı tahrik silindiri
│   │   ├── A127: Kilitli güvenlik anahtarı
│   │   └── A128: Kapı kolu + koruyucu kenar
│   ├── A72: Elektrik panosu
│   ├── A163: Acil durdurma istasyonu ×4
│   ├── A164: Arka koruma kapısı paneli
│   ├── A165: Arka kapı alt iz + üst ray + dikmeler
│   ├── A166: Arka kapı kapalı limit anahtarı + dil ×2
│   ├── A178: Alarm lambası / sinyal kulesi (HL1)
│   └── A179: Operatör kontrol paneli + sehpa
├── A80: Kalıp
│   ├── A81: Sabit kalıp yarısı
│   ├── A82: Hareketli kalıp yarısı
│   ├── A83: Kalıp itici plakası
│   ├── A84: İtici pimi ×24
│   ├── A85: Geri dönüş pimi ×4
│   ├── A167: Maça çekme silindiri ×4
│   ├── A184: Maça çekirdeği ×4
│   ├── A168: Maça valf manifoldu
│   └── A169: Maça NG6 yön valfi ×4
└── A90: Kalıp yüksekliği ayar tahriki
    ├── A91: Merkez dişli
    ├── A92: Merkez dişli taşıyıcı yatak halkası
    ├── A93: Pinyon + mil
    ├── A94: Redüktör (helisel)
    ├── A95: Elektrik motoru 1,1 kW
    ├── A96: Motor-redüktör braketi
    └── A97: Motor enkoderi
```
