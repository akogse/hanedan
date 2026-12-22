# A3 kuyruğu kompozisyon notu — F17, F18, F23, F25, F26, F34/F35, F43, F44, F36-F38 (kol-takim)

Genel: kap büyür, yazı/görsel küçülmez (ANAYASA 4). Göz yolu: başlık -> ana içerik -> ana eylem. Gate: tr,en 932x430 tek ekran, 1:1 göz.

| F | Eski | Yeni | Durum |
|---|---|---|---|
| F17 mağaza sekmeleri | Sekmeler x=RX+RW/2-170, sağ kurdele kuyruğuna biniyordu | x=RX+RW/2-340 (340 birim aralık aynı), kurdele altında kalıyor | tr,en gate 0, göz tamam |
| F18 "En çok seçilen" | Plakasız yazı, hangi karta ait belli değil | z_fiyat_plakasi (yazı genişliği+90, 76 yükseklik) yazının arkasında, seçili kartın üstünde | gate 0 |
| F23 yenilgi öneri | Tek satır "Dene: ... · Velmora ...", genişlik 980, kenara dayalı, kırılım bozuk | Kahraman önerisi ayrı satır, sütun 860; Tekrar "gold" (ana eylem parlak) | tr,en gate 0 |
| F25 zafer en zor an | sigdir ile küçülüyordu | Sarma + rapor paneli +48 yükseklik, yazı küçülmez | gate 0 |
| F26 harita sütunu | SONSUZ plakası Ayarlar düğmesine biniyor | sutunY: ust 128->116, ofsetler [-18,-10,26]; sütun 20 birim yukarı | tr,en 932 ve tr 844 gate 0; EN'de HERALD 3 satırı pusula tacına çok yakın (kalan not) |
| F34/F35 etkinlik | Alt yazı kart çerçevesine biniyor | alt yazı 40 birim yukarı | tr gate 0. Başla düğmesi iç çerçeve >=24 ölçülmedi |
| F43 ayarlar | Alt düğmeler y=250, çerçeveye ~14 | y=226 (24 yukarı) | tr,en gate 0 |
| F44 takvim | PW 1840: 7 kart köşe süsüne değiyordu | PW 2040 | tr,en gate 0; "Gün" etiketi konum denemesi (-0.27) yuva ihlali verdi, geri alındı |
| F36-F38 Şan Salonu | -- | Başarımlar/Ustalık/Emanetler bugünkü yerleşimde kart yazıları kutu içinde, sekmeler 39+ (kucuk 0) | kod değişikliği gerekmedi; Tamamlandı işareti (c) onay_bekleyen |

## Tur 3 eki (F22, F32, F33, F35, F37, F47, F49)
| F | Eski | Yeni | Durum |
|---|---|---|---|
| F22 zafer | "Tekrar oynama ödülü" plakasız | z_fiyat_plakasi (yazı+50, 56 yükseklik), sol sınır -440 | tr,en gate 0 |
| F32 çanta | Kapat madalyonu 6. eşyanın "!" rozetine biniyor | ızgara UST +40 | tr,en gate (canta, canta_dolu) 0 |
| F33 taç ağacı | Ad plakaları farklı boy/hiza | hepsi iki satırlık boyda, aynı hizada; iki sözcüklü adlar iki satır | tr,en gate 0 |
| F35 etkinlik | Başla düğmesi çerçeveye ~18 birim | KH/2-130 (6 yukarı) | tr,en gate 0, ölçü ~30+ |
| F37 ustalık | Sayı çubuğun altında uzakta, alt satıra yapışık | sayı y+68, satır aralığı 190 | tr,en gate 0 |
| F47 duraklat/ayarlar | Ses etiketleri plakasız | z_fiyat_plakasi; duraklatta anahtarlar -150/158 | tr,en gate 0 |
| F49 açılış | Dil/Bilgi madalyonu 116, etiket plakasız; duyuru kurdelesi yazıyı küçültüyor | madalyon 150, simge 92, etiketli plaka; kurdele yazıya göre büyür, kenara 24 pay; gate'e acilis ekranı + yuvalar.json (menu_ad_plakasi, ana_kurdele) | tr,en gate 0 |
