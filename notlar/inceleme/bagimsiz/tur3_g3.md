# Arayüz denetimi: MALZEME ve YAZI (bg3_kareler, 49 ekran)

Yöntem: 49 karenin tamamı küçük sayfalarda, ortak bileşenler büyütülmüş kırpıkla incelendi (betikler bu klasörde). "Çözüm" sütunu yalnız ekran görüntüsünden yapılan tahmindir; kod ve asset klasörü okunmadı.

Genel hüküm: Dış çerçeveler, arma kurdeleleri, madalyon halkaları ve portreler boyalı ve aynı elden. Kopukluk çerçevenin İÇİNDE: cam yüzler, koddan çizilmiş küçük haplar ve tek tip yazı.

Sıralama: en çok görülenden / en ağır olandan başlar.

## A. Ortak bileşenler

### 1. Düğme ve sekme cam yüzü: hacim var, malzeme yabancı
- Ekranlar: ayarlar, duraklat, takvim, ikinci_sans, reklam, zafer, yenilgi, sonsuz_son, konusma, harita/murekkep alt bar, emanet/run/ustalik/basarim, canta(2), etkinlik(2), magaza(2), kahraman, secim, detay(4), brifing(4), Dalgayı Başlat'lı savaş kareleri.
- Düz alan değil, ama "jel/akrilik": üstte beyaz-camgöbeği sert bir bant, çevrede neon mavi halka, kenarda merdivenli (tırtıklı) parlama. Sıcak ışıklı, fırça dokulu altın çerçevenin yanında soğuk ışıklı bir vektör efekti gibi duruyor. Bant her boyda aynı, köşe pahını izlemiyor.
- Yapılması gereken: tek ışık yönü (üst-sol, sıcak), yumuşak specular, çerçevenin yüze düşürdüğü iç gölge. Mine/lapis ya da boyalı cam dokusu.
- Çözüm: YENİ GÖRSEL (mavi, kırmızı, pasif üç yüz; 9-dilim). Geçici olarak kodla: bandın opaklığını düşür, iç gölge ekle, kenarı yumuşat.

### 2. Pasif/gri yüz bozuk: "Al", "Yeniden Başla"
- Ekranlar: takvim, duraklat.
- "Al" yüzünde yatay sürtme izleri ve iki uçta ayrı tonda kare yamalar var (germe/dilimleme artığı gibi). Takvimde asıl eylem olduğu hâlde devre dışı görünüyor.
- Çözüm: YENİ GÖRSEL (ya da doğru dilim payıyla mevcut görsel); "Al" için mavi/altın yüz kodla seçilebilir.

### 3. Panel başlığı (kurdele üstü yazı)
- Ekranlar: kurdeleli bütün paneller (ayarlar, şan salonu x4, brifing x4, çanta, detay x4, etkinlik, mağaza, zafer, yenilgi, bilgi panelleri...).
- İnce gölgeli düz krem dolgu. Kumaşa işlenmiş/kabartma hissi yok, kurdelenin eğrisini izlemiyor, kurdeleye göre küçük ve sönük. Ekranın en önemli yazı rolü gövde yazısından ayrışmıyor.
- Çözüm: KODLA (dikey altın gradyan, 1 px üst ışık + alt koyu kenar, yumuşak gölge, punto artışı). Sabit başlıklar için görsel yazı gerekmez.

### 4. Düğme/sekme etiketi: tek reçete
- Ekranlar: 1. maddedekilerin hepsi.
- Krem-altın dolgu + her yerde aynı koyu kontur. Cam yüzün altında ya da içinde değil, üstüne yapıştırılmış. Mavi, kırmızı ve gri yüzde aynı.
- Çözüm: KODLA (kontur incelsin; yüz rengine göre koyu gölge tonu; üst iç ışık, alta 2 px düşen gölge).

### 5. Çok satırlı yazıda renk gradyanı paragrafın tümüne biniyor
- Ekranlar: dal_bilgi ("vurur. Havaya ve yere." altın), ikinci_sans (3. satır altın), tac_agaci (2. satır ve dal etiketlerinin alt satırı koyu), kisla_bilgi, kule_bilgi.
- Cümlenin ortasında renk değişiyor; vurgu varmış gibi okunuyor. Işık işlemesi değil, hata etkisi veriyor.
- Çözüm: KODLA (gövde yazısında düz renk; gradyan yalnız tek satırlık başlık/sayıda, satır bazında). Neden gradyan olduğu görüntüden çıkarımdır.

### 6. Gövde, istatistik ve açıklama yazıları
- Ekranlar: hemen hepsi (brifing, detay, bilgi panelleri, ustalik, basarim, guc, etkinlik).
- Aynı serif, aynı kalınlık; krem/altın/açık mavi/somon renkleri düz dolgu. Koyu zeminde okunur ve kontur ağır değil, ama hiyerarşi yalnız renkle kuruluyor. brifing_16/32'de beş renk ve italik bir sütunda üst üste.
- Çözüm: KODLA (üç rol: başlık kabartma altın, gövde düz krem kontursuz, sayı kabartma; en fazla iki vurgu rengi).

### 7. Koddan çizilmiş düz haplar ve rozetler
- "Güç 3.360": harita, murekkep ve harita üstü açılan bütün menüler. Düz lacivert + tek altın çizgi; hemen üstündeki zengin isim plakasıyla en sert zıtlık.
- "1×" hız hapı: bütün savaş kareleri.
- "NORMAL" hapı: brifing x4.
- Geri sayım "9" halkası: ikinci_sans (düz çizgi daire).
- Çözüm: MEVCUT GÖRSEL (üst bar yuvası / "3 DALGA" plakası / kırmızı mühür küçültülerek).

### 8. Madalyon içleri tek renk disk
- Ekranlar: harita, murekkep, reklam (yan üçlü: kahverengi ve mor düz daire); kur_menu, kur_secili, kule_menu (düz lacivert), secim/brifing zorluk daireleri.
- Halka boyalı ve hacimli, iç düz boya; ikon yüzer gibi. Sonsuz ve Günün Savaşı ikonları ayrıca küçük ve soluk.
- Çözüm: KODLA (radyal gradyan + halkadan iç gölge); daha iyisi MEVCUT koyu mine dokusu.

### 9. Fiyat/sayaç şeritleri ve yan plakalar
- Ekranlar: kur_menu, kule_menu, harita yan plakaları, brifing "3 DALGA", takviye kartları, takvim.
- Çerçeve pürüzsüz vektörümsü altın, yüz yine camgöbeği bantlı jel. Ana paneldeki dövme altından farklı el. Brifing takviye kartlarında fiyat (120/150/60/İzle) süslemenin üstüne biniyor ve okunmuyor.
- Çözüm: YENİ GÖRSEL (küçük boy plaka) ya da üst bar yuvasının MEVCUT görseli; takviye fiyatı için KODLA yuva boşalt.

### 10. Pasif durumlar yalnız opaklıkla
- Ekranlar: emanet, run, ustalik, basarim, etkinlik (pasif sekmeler), rün kilit yuvaları, detay yıldız düğümleri, guc kilitli unvanlar.
- Sekme yazısı zeminle karışıyor; "kapalı metal" değil "yarı saydam katman" hissi.
- Çözüm: KODLA (opaklık yerine doygunluk düşür, yüzü koyulaştır, yazı mat gümüş) ya da sekme için YENİ pasif yüz.

## B. Ekrana özgü

| # | Ekran | Bulgu | Çözüm |
|---|---|---|---|
| 11 | ayarlar, duraklat | Açma-kapama yuvası düz mat yeşil, iç gölge yok, topuz küçük; "Açık/Müzik" düz yazı | KODLA iç gölge ya da YENİ yuva görseli |
| 12 | secim | Harita küçük resmi sert dikdörtgen olarak kart çerçevesinin üstüne biniyor, boyalı süsü kesiyor | KODLA maske / katman sırası |
| 13 | mini_ors, mini_okcu, mini_mahzen | Talimat ve skor doğrudan resmin üstünde plakasız; okçudaki "28 sn · 0 isabet" gün batımında kayboluyor | MEVCUT parşömen/plaka |
| 14 | dal/kule/kisla_bilgi, zafer raporu | Tablo satırları 1 px düz çizgiyle ayrılıyor, web tablosu gibi | MEVCUT süslü ayraç (guc'taki) |
| 15 | basarim | Başarım kartları ince, pürüzsüz çerçeve + gradyan lacivert; diğer kartlardan düz | MEVCUT etkinlik kartı çerçevesi |
| 16 | zafer, ustalik, basarim | İlerleme çubuğu dolgusu düz sarı şerit, boş çubuk ince çizgi | KODLA (silindirik ışık, iç gölge) |
| 17 | emanet_toreni, perde_karti | "EMANET BULUNDU" tören başlığı kurdelesiz düz yazı. Perde kartı yazısı sinematik olarak kabul edilebilir, başlık yine düz | MEVCUT kurdele; KODLA kabartma |
| 18 | takvim | "n. Gün" yazısı kart tacına biniyor; kırmızı üstünde koyu "7. Gün" okunmuyor | KODLA konum ve renk |
| 19 | vakayiname | Mürekkep koyu kahve ve sayfayla uyumlu; küçük iyileştirme multiply harmanı | KODLA (düşük öncelik) |

## İyi örnekler (ölçü alınmalı)
- Üst bar sayıları (999.999, 27, 425, 0/5): kabartmalı altın rakam, yuvaya oturuyor.
- Ana çerçeve, arma, köşe taşları; savaş ekranı alt sol yuvarlak düğmeler; sonsuz_son kırmızı kurdele ve yenilgi parşömeni.

## Önerilen sıra
1. Cam yüz seti (1, 2, 9) tek görsel işiyle. 2. Yazı rolleri (3-6) tek kod işiyle. 3. Düz hap ve diskler (7, 8). 4. Ekrana özgüler.
