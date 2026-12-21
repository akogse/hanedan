# Görsel denetim raporu (48 ekran, 2796x1290)

Kutular yaklaşık, özgün piksel: (x0,y0)-(x1,y1). Kırpık betiği: ../bg_betik/kirp.py. P/T numaraları ret profilinden.

## Yüksek

| # | Ekran | Yer | Ne yanlış | Neden rahatsız eder |
|---|---|---|---|---|
| 1 | brifing_1, _5, _16, _32 | Takviye adları, y 1080-1142, x 555-1571 | "Hazine / Sur Taşı / Bomba / Haberci" adlarının çevresinde parlak MOR (magenta) dikdörtgen çerçeveler. Gerçek piksel; hata ayıklama/denetim işareti gibi duruyor. Kareleri alan araç çizdiyse oyun hatası değil, yine de doğrulanmalı (P1, P8) | Oyun bozuk/test sürümü sanılır; ilk bölümde görülür |
| 2 | brifing_1/5/16/32 | y 1080-1150, x 530-1600 | Ad satırı ile açıklama satırı iç içe: "+150 altın", "Toplu hasar" harfleri üstteki adın altına ve çerçevesine biniyor (P3) | Sıkışık, amatör |
| 3 | brifing_16, brifing_32 | (1090,750)-(1470,840) | "Meydan: ... +188 / +316 hazine" ikinci satırı TAKVİYELER levhasının ALTINDA kalıyor; "kule kur" / "türü kullan" yarı kapalı (P3) | Meydan koşulu okunamıyor |
| 4 | brifing_32 | (1800,610)-(2250,690) | "Kemik Dev" ile "Kemik Kral" bitişik: "Kemik DevKemik Kral"; "Ata" alta sarkıyor | İki ad tek ad gibi okunur |
| 5 | Hemen bütün pencereler (ayarlar, brifing, güç, tac, takvim, kahraman, detay_*, çanta, mağaza, duraklat vb.) | Pencere iç köşeleri, ör. ayarlar (1040,375)-(1080,405); takvim (2400,380)-(2450,420) | İç zeminin dört köşesinde keskin kenarlı düz MAVİ KARE yamalar; altın köşe süsünden taşıyor (P1, P2, T1) | Her pencerede tekrarlanan yama/glitch |
| 6 | kule_menu | (0,200)-(640,900) | Kule menüsünde iç içe iki büyük halka; halka bilgi kartının arkasında kesiliyor; kulenin üstünde sarı nokta+çizgi artığı (370,540)-(440,560) (P10) | Bozuk çizim gibi |
| 7 | kur_menu, kur_secili | (370,560)-(800,630) | Harita üstünde ince düz sarı çizgi (kodla çizilmiş nişan/bağlantı çizgisi) (P1, P10) | Ekran çiziği gibi |
| 8 | kur_secili | (690,1150)-(930,1200) | "Seviye 1 · Gözcü Kulesi" yazısı alt yetenek madalyonlarının altında: yalnız "zcü Kulesi" görünüyor (P3) | Yarım yazı |
| 9 | kur_menu, kur_secili | (230,700)-(1330,1120) | Menü halkası HUD ve düğmelerle çakışıyor: dalga borazanı "100" kulesinin üstünde (240,760)-(350,880); kalkan/kılıç düğmeleri "130" fiyatını kapatıyor (520,1070)-(720,1120); üst "70" seçeneği altın sayacına değiyor (P3) | Fiyat okunmuyor, yanlış dokunma |
| 10 | harita | (2390,790)-(2760,830) | "Devler Yürüyor" yazısının üstüne SONSUZ madalyonunun tacı biniyor (P3) | Ana ekranda ilk bakışta görünür |
| 11 | takvim | (880,1150)-(1400,1180) ve pencere (290,320)-(2510,1250) | Arkadaki harita alt düğmeleri ("Kal...", "...rlar") ve sağ madalyonlar ("ABERCİ", "ft ödül") pencere kenarından yarım yarım sızıyor (P3) | Kesik kelimeler, kalabalık |
| 12 | detay_aldric, detay_sarya, detay_velmora | (1760,1120)-(2270,1190) | "5 yıldızda üstün biçim" sağ alt köşe süsüne ve mavi yamaya biniyor, çerçeveye yapışık (P2) | Yazı kutudan taşıyor |
| 13 | etkinlik, etkinlik_talim | (620,1090)-(2180,1220) | Kart alt kenarları ve "Başla/Oyna" düğmeleri pencerenin alt çerçevesine biniyor; kart çizgisi altın çerçeveyi kesiyor (P2, P3) | Pencereye sığmamış |
| 14 | kahraman | (1430,925)-(1700,965) ve (1840,925)-(2140,965) | İtalik "Rün Bilgesi" ve "Dağ Demircisi" sonundaki "i" noktası dikine KESİK (T1) | Açık yazı hatası |
| 15 | reklam, ikinci reklam kareleri (murekkep, secim, reklam) | (990,580)-(1810,720) | Oyuncuya "(Demo: burada gerçek bir reklam oynar.)" yazısı gösteriliyor (P11) | Yarım ürün; mağaza reddi |
| 16 | magaza_hazine, magaza_ayricalik | (530,1100)-(920,1150) | "Demo: örnek fiyatlar" yazısı (P11) | Satın alma ekranında güveni yıkar |
| 17 | mini_ors | (1520,285)-(1600,425) | Zamanlama işareti (mavi taşlı iğne) "dokun!" yazısındaki "o"nun üstüne biniyor (P3) | Talimat okunmuyor |
| 18 | runler sekmesi (run) | (1400,540)-(2320,1160) | Kule adları yuva halkalarının tacıyla üst üste: "Gözcü Kulesi", "Kışla", "Ejder Ocağı" vb. (P3) | Sıkışık, her satırda tekrar |
| 19 | emanet | (1260,510)-(2240,1080) | Kilitli emanet kartlarında "?" madalyonunun arkasında düzensiz SİYAH lekeler (P10, T1) | Bozuk doku gibi |

## Orta

| # | Ekran | Yer | Ne yanlış | Neden rahatsız eder |
|---|---|---|---|---|
| 20 | basarim, emanet, run, ustalik (Şan Salonu) | (650,345)-(2150,440) | Sekme düğmeleri pencerenin üst çerçevesi ve başlık kurdelesinin üstüne biniyor, seçili olmayanların üstü soluk şeritle kesik (P3) | Yapıştırılmış görünüm |
| 21 | canta, canta_dolu | (270,20)-(2520,200) | Pencere üst HUD'un üstüne biniyor: taç altın sayacını kapatıyor, "Güç" yazısı "Güç" yarım kalıyor (P3) | Profilde açıkça reddedilen örnek |
| 22 | mini_mahzen, mini_okcu, mini_ors | (380,20)-(2420,200) | Aynı: pencere sayaçların ve "Güç 3.36.." yazısının üstünde | Kesik sayı |
| 23 | mini_mahzen/okcu/ors | (390,225)-(2400,1140) | İç görsel çerçeveye oturmuyor: üstte ve altta koyu/mavi bantlar, görsel köşelerde sert kesik | Çerçeveye sonradan konmuş resim |
| 24 | Savaş haritaları (kur_menu, kule_bilgi, sonsuz, savas, dal_bilgi, kisla_bilgi) | Sol şerit x 0-360; ör. sonsuz (0,370)-(560,720) | Arka plan sola AYNALANARAK uzatılmış: simetrik ağaç/ev/kemik çiftleri ve dikey yarı saydam dikiş şeritleri (T1) | Gözle belli kopya doku |
| 25 | sonsuz | (2130,770)-(2400,900) vb. | Sağ tarafta da aynalanmış tepe/meşale çifti | Aynı |
| 26 | harita | (1780,0)-(2270,480) | "3. ÇAĞ" kilidi çevresinde sert kenarlı büyük koyu DAİRE (kodla karartma) (P1) | Yuvarlak leke |
| 27 | harita | (0,400)-(90,570) | Sol kenarda bölüm madalyonu ve yıldız şeridi ekran dışına kesik | Yarım öğe |
| 28 | harita | (2330,720)-(2760,830) | "GÜNÜN SAVAŞI / Devler Yürüyor" plakasız, haritanın üstünde; kendi madalyonundan kopuk, SONSUZ'a yapışık (P2) | Hangi düğmenin yazısı belli değil |
| 29 | zafer | (790,1040)-(2000,1180) | Dört düğme sıkışık, çerçeveleri birbirine değiyor; SONRAKİ farklı boyda ve küçük; "Tekrar/Harita" kutuyu dolduruyor (P2, P9) | Parmakla yanlış basılır; ana eylem öne çıkmıyor |
| 30 | zafer | (1440,840)-(2000,1010) | "SEVİYE 2!" portre süsü ile deneyim çubuğu arasına sıkışmış; çubuk dolgusu düz sarı kutu (P1, P2) | Seviye atlama hissedilmiyor |
| 31 | zafer | (820,1020)-(1270,1070) | "Hazine" ile "Şimşek Rünü" farklı boy, farklı hizada, düğmelere yapışık (P5, P12) | Hizasız |
| 32 | zafer | (0,450)-(260,560) | Şövalyenin kılıcı ekran kenarında kesik | Kırpılmış görsel |
| 33 | duraklat | (1180,570)-(1600,760) | "Yeniden Başla" plakayı taşıyor; "Haritaya Dön" plakada aşağı kaymış, alt çerçeveye değiyor (P4, T2) | Düğme yazıları üç düğmede üç farklı hizada |
| 34 | ayarlar, duraklat | (1140,455)-(1650,520) / (1150,915)-(1630,985) | Anahtarın yeşil dolgusu düz renk kutu (P1) | Sanatın içinde yama |
| 35 | ikinci_sans | (720,840)-(1500,890) | "Reklamla · yarı can" ve "Tam can" alt çerçeveye yapışık; ilki düğmesine ortalı değil (P2) | Sıkışık |
| 36 | ikinci_sans | (740,720)-(850,800) | "Haberci" (reklam) düğmesinde oynat simgesi yerine kalkan/taç simgesi | Reklam izleneceği anlaşılmıyor (O7) |
| 37 | brifing_1/5/16/32 | (560,380)-(1040,720) | NORMAL ve "N DALGA" etiketleri harita küçük resminin sol kenarından taşıyor, "N DALGA" plakasında sayı plakanın soluna yapışık (P2) | Yamuk yerleşim |
| 38 | brifing_* | (650,1000)-(1600,1060) | Haberci takviyesinin fiyat şeridinde yalnız silik küçük üçgen (P4) | Ne ödeneceği belli değil |
| 39 | brifing_* | (2280,1010)-(2320,1050) | "sürülere karşı" sonunda ne olduğu anlaşılmayan minik simge (P4) | Yazım artığı gibi |
| 40 | brifing_16/32 | (1100,420)-(1470,800) | Orta sütun yedi-sekiz satır küçük yazı duvarı, satır kırılımları kötü ("Aldric / · Kalkan Kıran Balta") (P4, O1) | Okunmadan geçilir |
| 41 | magaza_ayricalik | (1650,555)-(2290,1170) | Aylık Mühür kartı pencerenin sağ çerçevesine biniyor; kartlar ortalı değil (P3) | Taşma |
| 42 | magaza_hazine | (970,530)-(2290,750) | Paket kartı sağ çerçeveye değiyor; "+ 1.000 hazine" süslü görselin üstünde; "EN ÇOK SEÇİLEN" hangi karta ait belli değil, ilk karttan uzakta (P3, P4) | Yanıltıcı |
| 43 | magaza_hazine | (970,1050)-(2280,1170) | Fiyat düğmeleri ve elmas sayıları küçük; kartlarda "elmas" birimi yok (P4) | Küçük fiyat açıkça reddedilen |
| 44 | etkinlik | (750,1010)-(2100,1090) | Ödülde tek elmas simgesi iki satırın ("hazine" + "elmas") ortasında; hazine simgesi yok | 40 hazine elmas sanılır |
| 45 | etkinlik | (1080,470)-(1330,495) | Seçili sekmede düz altın alt çizgi (kodla), diğer pencerelerde yok; etkinlik_talim'de Talimler seçili görünmüyor, iki sekme de soluk (P1, P9) | Hangi sekmede olduğu belli değil |
| 46 | secim / run_sec ("RÜN SEÇ") | (940,370)-(1850,850) | Rün simgeleri ve adları küçük, düğme/kart yok, geniş boşlukta yüzüyor, kapatma düğmesi yok (P2, P9) | Dokunulabilir olduğu anlaşılmıyor |
| 47 | kahraman | (700,800)-(2100,850) | Boş yıldızlar karakterlerin ayaklarının üstünde (P3) | Profildeki "bacaklara bindi" örneği |
| 48 | kahraman | (690,1100)-(960,1170) | Seçili karttaki "Geliştir" diğerlerinden aşağıda (P12) | Hizasız |
| 49 | kisla_bilgi, dal_bilgi, kule_bilgi | (1660,150)-(2760,1110) | Bilgi panelinde kapatma düğmesi yok; kışla panelinin tacı arkadaki bayrakla karışıyor; alt kenar "Dalgayı Başlat"a yapışık (P3, O2) | Nasıl kapanacağı belli değil |
| 50 | yeni_dusman | (660,210)-(2140,520) | Kart kahramanı ve oyun alanını kapatıyor; kapatma işareti yok (P3) | Kahraman yarım görünür |
| 51 | sonsuz_son | (1340,450)-(1480,570), (1040,620)-(1760,690) | Dev "0" ve altında "DALGA DAYANDIN" bozuk cümle okunuyor; "+0 deneyim", "Rekor: 0 dalga" kutlama ışığıyla (O12) | "0 dalga dayandın" alay gibi |
| 52 | takvim | (2180,560)-(2470,930) | 7. gün kartının tacı şeride binip "7. Gün" yazısını aşağı itiyor; diğer günlerle aynı hizada değil (P12) | Profilde geçen örnek |
| 53 | ustalik | (500,560)-(2280,1150) | İlerleme çubukları ince düz çizgi; "0 / 100 düşman" sağa taşarak çubukla hizasız (P1, T2) | Çubuk olduğu anlaşılmıyor |
| 54 | basarim | (520,540)-(2300,1140) | Simgeler çok koyu/silik ve çerçeveye binik; "İlk Zafer" kartında ilerleme yok, başlık ile açıklama aynı biçimde (P4, P12) | Başlık seçilmiyor |
| 55 | basarim | (640,1040)-(1660,1100) | "6 / 6" tamamlanmış görünürken üstte "Kazanılan 0/20", ödül alma işareti yok (T5) | Ödül kayıp sanılır |
| 56 | basarim | (640,930)-(1530,1030) | "Altı bossun hepsini yen" içinde İngilizce "boss" (run ekranında da); oyunda başka yerde "komutan" (T7) | Tutarsız terim |
| 57 | vakayiname | (0,0)-(2796,1290) | Kitap ekranı tam ekran değil: yanlarda harita ve HUD kesik ("Gü", "96") görünüyor | Yarım pencere |

## Düşük

| # | Ekran | Yer | Ne yanlış | Neden rahatsız eder |
|---|---|---|---|---|
| 58 | ayarlar | (1010,950)-(1700,1050) | E-posta mavi, sürüm düz beyaz; web bağlantısı görünümü | Teknik ekran havası |
| 59 | harita | üst sağ (2280,90) | "+" düğmesi küçük, sade mavi daire (P1, O9) | Zor basılır |
| 60 | harita | genel | Bölüm numaraları madalyon süsüne binik, küçük (16, 18, 30, 32 zor okunuyor) (P4) | Bölüm seçmek zor |
| 61 | detay_* | (1760,540)-(2250,900) | "3/5 yıldızda açılır" soluk gri, kilitli yuvalar birbirine binik (P4) | Okunmuyor |
| 62 | detay_* | (560,1020)-(930,1140) | Yıldız açıklaması üç satır sıkışık, düğmeye yapışık (P2) | Yazı yığını |
| 63 | sonsuz_son, yenilgi | (2090,0)-(2760,200) | Yırtık sancak görselinin kenarında mor hale; ekran üstüne yapışık (T1) | Kötü dekupe |
| 64 | konusma | (1960,1000)-(2020,1060) | "Devam" üçgeni küçücük; "1 / 3" ortalı değil (O2) | Nasıl ilerleneceği belirsiz |
| 65 | harita arkaplanlı pencereler | sol alt (0,1220)-(430,1290) | Karartma katmanında dikdörtgen basamak/dikiş (secim, ayarlar) (T1) | Leke |
| 66 | guc | (1500,620)-(2210,700) | "Lord" vurgusu düz kahverengi kutu + ince çerçeve (P1) | Yama |
| 67 | tac_agaci | (240,900)-(2500,1000) ve (200,520)-(2700,660) | Dal plakalarında meşe süsleri uzun yazıya yapışık ("Kahramanlık", "Simya Bilgisi"); puan noktaları plakaya değiyor (P2) | Sıkışık |
| 68 | emanet_toreni | (900,780)-(1900,940) | Açıklama ile "Tamam" düğmesi bitişik; savaş HUD'u borazan düğmesi karartmanın üstünde parlak kalıyor (30,740)-(150,890) (P3) | Tören bölünüyor |

Not: perde_karti ekranında belirgin kusur görmedim. Duran karelerden geçiş, animasyon ve ses (P6, P7) denetlenemedi.
