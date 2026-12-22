# Büyük plaka görseli isteği (N151)

Kural: yazı rol boyunda kalır (küçültme yok); plaka yazıya göre büyür. Yuvası yetmeyen görseller için daha büyük/yüksek görsel istenir.

## 1. hud_kaynak_plakasi (üst çubuk: hazine / elmas / yıldız; savaş HUD'ı)
- Görsel 1024x290 (oran 3,53). Yazı yuvası (yuvalar.json [1]) x 0,38-0,82, y 0,33-0,68: yuvanın yüksekliği plaka yüksekliğinin yalnızca %35'i.
- 39 birimlik rakamın harf yüksekliği ≈ 28 birim. Dikeyde en çok %70 kuralı için yuva ≥ 40 birim, yani plaka yüksekliği ≥ 114, plaka genişliği ≥ 434.
- Şu an genişlik ekran genişliğine göre 392-560 arası. 16:9 gibi dar ekranlarda 392'de kalır ve rakam yuvaya %87 dolar.
- İSTEK: iç mavi yuvası plaka yüksekliğinin ≥ %50'si olan, aynı süs dilinde (altın kabartma, safir, kanatlar) HUD plakası; oran ~ 3,0. Yatayda yuva genişliği ≥ %50.

## 2. karsi_saldiri_karti (576x768, karşı saldırı seçimi)
- Saydam pencere x 54-523, y 105-537 (piksel). Pencere çapraz kılıçların alt yarısını ve yan safir süslerini kesiyor; harita resmi çerçevenin süsünün üstüne düz dikdörtgen olarak biniyor.
- Kırpık: notlar/inceleme/kullanici_gorsel/n151_karsi_kart_pencere.jpg (pembe = saydam alan).
- İSTEK: pencere yalnızca süssüz iç alanı (x 70-506, y 135-520) açan, kılıçlar ve yan safirler çerçeveye ait kalan yeni kart görseli.

## 3. z_fiyat_plakasi (260x87)
- Yuva [0,13-0,87] x [0,19-0,81] → yüksekliğin %62'si. Fiyat/sayı plakalarında dikey %70 kuralı için plaka yüksekliği ≥ rakam harf yüksekliği / (0,7*0,62) ≈ 65 birim; bileşen şu an 80-84 kullanıyor, sorun yok. Üç parçalı daha uzun bir sürüm (ikon yuvalı) istenir.

## F50 (N173, P1): giriş kimlik seçimi kartları — resim yok

Üç kimlik kartında (Hükümdar/Komutan/... `identity.*`) kart amacı olan resim görünmüyor: resim yuvası ince gökyüzü şeridi, iç alan düz koyu mavi metin kutusu. Kodla çözülmez (resim çizilmez). İSTEK: 3 adet kimlik kartı resmi (her biri kimliği anlatan portre/simge sahnesi, kart oranı yaklaşık 3:4, üstte ~%55 resim penceresi, altında yazı yuvası) + `araclar/yuvalar.json` için iç yuva ölçüsü. Kod tarafı hazır olunca resim dosyası eklenir; o zamana kadar metin kutusu kartın alt yarısında dengeli kalır.
