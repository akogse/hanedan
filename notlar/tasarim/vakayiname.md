# HANEDAN VAKAYİNAMESİ — imza özelliği (inceleyen tasarımı, 21 Ara)

FİKİR: Oyuncunun kendi savaşları, hanedanın deri ciltli kroniğine el yazısıyla işlenir. Harita = kitabın kapağı açık hali; her bölüm bir sayfa.
Oyuncu oynadıkça kendi destanını yazar. Başka oyunlar skor tutar, biz TARİH tutarız.

SAYFA NASIL DOĞAR (her zaferden sonra, zafer ekranından sonra 4-5 sn, atlanabilir):
1. Boş parşömen sayfa açılır (sayfa çevirme animasyonu — görsel asset).
2. Mürekkep kendiliğinden akar, 2-3 cümlelik kayıt yazılır (yazılış animasyonu = harf harf açılan maske, kalem sesi).
3. Mühür basılır (mevcut alindi_muhru + muhur_basma sesi). Yıldız sayısı mührün rengini belirler: bronz / gümüş / altın.

KAYIT CÜMLELERİ — oyunun gerçek verisinden, şablonla (çeviri dostu, TR+EN):
- Kahraman anı: savaşta en çok hasar veren / son canı kurtaran kahraman.
  "Kurtların yılında, Sarya'nın okları Ulu Kurt'u surlara üç adım kala düşürdü."
- Kıl payı anı: kale canı %20'nin altına indiyse. "Surlar çatırdadı ama düşmedi; o gece 3 can kalmıştı."
- Kusursuz zafer: hiç can kaybı yoksa. "Tek taş yerinden oynamadı."
- Boss ilk kez yenildiyse büyük harfli başlık + boss'un mürekkep çizimi (asset).
- Bir kahraman ilk kez sahaya çıktıysa: "Bu savaşta Velmora ilk kez sancağımız altında yürüdü."
Öncelik sırası: boss > kıl payı > kusursuz > kahraman ilk kez > kahraman anı. Bir sayfada en fazla 2 kayıt.
Yıl sayacı: "Hanedanın 1. yılı" — her 5 bölüm 1 yıl.

KİTAP EKRANI (ana menü/harita'dan "Vakayiname" düğmesi):
- Sayfalar arasında kaydırma, tekrar oynayınca daha iyi sonuç gelirse kayda "Yeniden yazıldı" notu + yeni mühür (eski mühür silik kalır — tarih silinmez).
- Bölüm sonlarında (her bölge bitişi) tam sayfa illüstrasyonlu "Çağ sonu" sayfası.
- Paylaş: sayfanın görüntüsü (oyunun reklamı kendiliğinden yapılır).

NEDEN İŞE YARAR: kayıp kaçınması (kitabımı yarım bırakmam), kişisel hikâye, tekrar oynama sebebi (mührü altına çevirmek), paylaşılabilir an.

GEREKEN GÖRSELLER (paket olarak istenecek, kod çizimi YOK): kitap cildi kapalı/açık, boş sayfa (sol/sağ), sayfa çevirme animasyonu,
mürekkep lekesi/süs başlıkları, bronz-gümüş-altın mühür, her boss için mürekkep gravürü (8), çağ sonu illüstrasyonları (bölge sayısı kadar),
"Vakayiname" düğme ikonu. Sesler: kalem cızırtısı döngüsü, sayfa çevirme, kitap kapanma.
