# Ekran denetimi: bg_kareler2 (49 kare, 2796x1290)

Yöntem: her kare sol/sağ yarı olarak 1:1 incelendi; şüpheli yerler büyütülmüş kırpıkla doğrulandı (`kirp.py`, `zoom.py`, `k/`).
Kutular: x1,y1,x2,y2 (tam kare pikseli, yaklaşık). Önem: Y = yüksek, O = orta, D = düşük.

## Yüksek

| # | Ekran | Kutu | Ne yanlış | Neden rahatsız eder | Önem |
|---|---|---|---|---|---|
| 1 | zafer | 55,480,520,720 (kılıç); 420,370,720,1220 (şövalye) | Zafer şövalyesi bulanık, düşük çözünürlüklü. Kılıcın üst kenarında dikdörtgen kahverengi parçalar kalmış (kötü dekupaj), kabzada koyu kare leke var, pelerin ve etekte dikdörtgen yama izi var. Yenilgi ekranındaki aynı şövalye keskin. | Oyunun en mutlu anında bozuk doku görünüyor (T1, P10). | Y |
| 2 | savas, sonsuz, kur_menu, kur_secili, dal_bilgi, kisla_bilgi ve diğer savaş kareleri | 0,0,246,1290 | Savaş zemininin sol şeridi aynalanmış: ağaç, diken ve kayalar x=246 ekseninde kelebek gibi simetrik, ton farkıyla dikey çizgi oluşuyor. En net: sonsuz, dal_bilgi, kur_menu. run yerine sonsuz karesinin sağ tarafında da aynalı tepe ve çift meşale var (x≈2543,750,2650,900). | Arka plan yetmediği için kopyalanmış gibi duruyor. Her savaşta görünüyor (T1). | Y |
| 3 | secim (üst üste iki pencere); reklam, murekkep (aynı reklam penceresi) | secim 620,100,2185,1260 | "Habercinin Hediyesi" reklam penceresi, arkadaki "Savun" seçim penceresinin üstüne açılmış. Arkada ikinci çerçeve, "Savun" düğmeleri ve "perdenin komutanı oraya yerleşir" yazısı görünüyor. secim ve murekkep adlı kareler asıl ekranlarını göstermiyorsa reklam penceresi kapanmadan kalmış demektir. | Aynı anda iki pencere (P3, P7). Oyuncu ne seçtiğini göremiyor. | Y |
| 4 | brifing_1/5/16/32 | 2200,840,2590,900 ("ÖNERİLEN") | "ÖNERİLEN" etiketi 3. ve 4. portrenin (Velmora/Thorgar) altında duruyor, oysa önerilen ve seçili olan Aldric (en solda). brifing_1'de etiket yok, 5/16/32'de var. | Oyuncu yanlış kahramanın önerildiğini sanır. | Y |
| 5 | magaza_hazine, magaza_ayricalik, reklam, murekkep, secim | 535,1105,920,1145 ("Demo: örnek fiyatlar"); 985,675,1810,720 ("Demo: burada gerçek bir reklam oynar") | Oyuncuya "Demo" notu gösteriliyor. | Oyun yarım ve sahte görünür. Mağaza reddi sebebi (P11, O11). | Y |
| 6 | brifing_32 (başlık ve gövde) | 370,170,2430,1220 | Pencere yarı saydam: arkadaki haritanın bölüm numaraları (25, 39, 31, 18, 16) metnin ve kartların arkasından okunuyor, "KEMİK ORMANI" kurdelesinden yatay çizgi geçiyor. Kare açılış animasyonunun ortasında alınmış olabilir; cihazda bakılmalı. | Durgun karede hata gibi (P10, P4). | Y (teyit gerek) |
| 7 | canta, canta_dolu | 400,545,990,715 (yuvalar); 410,305,970,425 (portreler) | Silah, zırh ve tılsım yuvaları düz, ince çizgili kod kutusu. İçindeki siluetler neredeyse görünmüyor. Portreler de çerçevesiz düz daire. Oyunun geri kalanındaki süslü yuvalarla uyuşmuyor. | Yer tutucu gibi (P1, P4). | Y |
| 8 | kur_menu, kur_secili, kule_menu | kur_secili 930,655,1230,705; kule_menu 150,895,615,940 | Kule adı haritanın üstünde plakasız çıplak yazı olarak yüzüyor. kule_menu'de "Gözcü Kulesi · Seviye 1" panelde zaten varken ters sırayla bir daha yazılmış ve kahraman madalyonuna yapışmış. | Yama ve tekrar (P1, P2, P3). | Y |

## Orta

| # | Ekran | Kutu | Ne yanlış | Neden rahatsız eder | Önem |
|---|---|---|---|---|---|
| 9 | brifing, canta, mini_*, ayarlar (harita üstü pencereler) | 0,0,430,90; 190,87,700,90 (yatay kenar); 0,1220,430,1290; 2780,0,2796,1290 | Karartılmış haritada dikdörtgen parça sınırları görünüyor: sol üstte daha açık kare bloklar, pencere çevresinde ikinci bir dikdörtgen gölge, sağ kenarda ayrı koyu şerit. | Dikiş izi (T1). | O |
| 10 | ayarlar, duraklat | ayarlar 1140,455,1330,525 ve 1470,455,1660,525; duraklat 1150,915,1360,985 | Aç/kapa anahtarının sağında gövdeden kopuk küçük altın parça duruyor. Yeşil iç zemin düz renk. | Kırpılmış veya taşmış görsel (T1, P1). | O |
| 11 | kule_bilgi, dal_bilgi | kule_bilgi 2530,865,2655,900; dal_bilgi 2525,865,2655,905 | Ondalık ayırıcı tutarsız: "2.10 sn" ve "3.64 sn" noktalı, açıklamada "2,5 kat" virgüllü. | Türkçe yazım hatası (T21). | O |
| 12 | kule_menu / kule_bilgi | kule_menu 580,475,1060,675 | Aynı kule için bir panel "Atış Orta, Menzil Uzun", öbürü "2.10 sn, 300" diyor. Satır sırası da farklı. | Karşılaştırma yapılamıyor (O8). | O |
| 13 | harita | 2370,680,2795,820 | "GÜNÜN SAVAŞI" plakası ekranın sağ kenarına dayanmış, diğer iki plakadan çok daha geniş. Alttaki madalyonların taçları üstteki plakalara değiyor. | Güvenli alan ve çentik riski, hizasız sütun (T2, T13). | O |
| 14 | harita | 760,320,1180,520; 1610,690,2040,880 | Bölüm madalyonları, yıldız şeritleri ve yol noktaları sıkışık, birbirine değiyor (27/25, 32/30, 29/31). Yıldız ve kırmızı düğümlerdeki numaralar (16, 28, 32) çok küçük ve soluk. | Dokunma hedefi karışıyor, okunmuyor (P3, P4, O9). | O |
| 15 | dal_bilgi, kisla_bilgi, kule_bilgi | 1680,215,2760,1085 | Bilgi paneli sonraki dalga düşman simgelerinin üstünü örtüyor, simgelerin alt yarısı panelin altından sızıyor (2300,1055,2620,1100). | Üst üste binme (P3). | O |
| 16 | kisla_bilgi, dal_bilgi | 2280,160,2380,210 | Panel tacının arkasından siyah bir bayrak parçası çıkıyor (arkadaki bir öğenin ucu). | Tacın parçası gibi bozuk duruyor (T1, P3). | D/O |
| 17 | brifing_* | 385,295,870,520 (bölüm resmi) | Küçük resmin içine üç zorluk simgesi, "NORMAL" rozeti ve "N DALGA" plakası tıkıştırılmış, üst üste yakın ve hizasız. "NORMAL" seçili simgenin altında ortalı değil. "N DALGA" açık mavi parlak zeminde altın yazı, kontrast düşük. | Okunurluk, sıkışıklık (P2, P4). | O |
| 18 | brifing_* | 1900,265,2560,360 | "BU BÖLÜMDE YENİ" ve "KOMUTANLAR" başlık plakasının üstüne madalyon taçları ve boynuzları biniyor, plakanın alt çizgisi kayboluyor. | Üst üste binme (P3). | O |
| 19 | brifing_* | 360,720,1360,790 | Hazine miktarı ve "20 Mn" elmas, "TAKVİYELER" plakasının iki yanına yapışmış. Elmas plakaya değiyor. | Sıkışık (P2). | D |
| 20 | kahraman | 2000,480,2140,1250 ve Sarya/Velmora/Thorgar kartları | Yalnız Aldric aydınlık. Diğer üç kahraman çok karanlık, kilitliymiş gibi (hepsinde "Geliştir" açık). Koyu zeminde figürler seçilmiyor. | Yanlış durum algısı (P9, P4). | O |
| 21 | kahraman | 480,340,760,420; 660,1185,1000,1215 | "Çanta" düğmesi pencere çerçevesinin üstüne oturtulmuş. Seçili kartın parıltısı ve alt ucu çerçeveye biniyor. | Üst üste binme (P2, P3). | O |
| 22 | canta, canta_dolu | 1020,200,1380,285; 1410,200,1780,285 | "Ganimetler" ve "Erzak" sekmeleri çerçeveye ve başlık kurdelesine biniyor. Şan Salonu ve Mağaza'da sekme konumu farklı. | Üst üste binme, tutarsızlık (P3, O8). | O |
| 23 | canta | 1080,340,2440,1150 | Sağ bölmede iki satır yazı dışında büyük boşluk. canta_dolu'da eşyalar tek sıraya sıkışmış ve küçük (~150 px), altı boş. | Boşlukta yüzen içerik (P2). | O |
| 24 | emanet | 1520,515,2200,1065 | Her emanet kartının altında boş mavi etiket plakası var. | Yazısı yüklenmemiş gibi (P11). | O |
| 25 | etkinlik, etkinlik_talim, magaza_* | 630,590,1115,1165 ve benzer kartlar | Etkinlik ve mağaza kartları düz ince sarı çizgili yuvarlak köşeli kod dikdörtgeni. Mini oyun portreleri düz daire. | Süslü pencere içinde yama (P1). | O |
| 26 | detay_* | 590,640,860,710 (portre altı yıldızlar) | Beş yıldız portre çerçevesinin üstüne binmiş. İlk yıldız küçük, ince ve diğerlerinden farklı çizimde. Kazanılmış yıldız boş yuvalardan zor ayırt ediliyor. | Okunmuyor (P3, P4). | O |
| 27 | detay_* | 1910,560,2200,630 ("Boş yuva / Dokun, rün tak") | Dokunulabilen yuvanın yazısı soluk gri, kilitli satırlardan daha sönük. | Kapalı sanılır (O2, P4). | O |
| 28 | ustalik, emanet (Rünler sekmesi) | ustalik 650,630,1035,1125 | "Henüz kademe yok" gibi ikincil yazılar soluk. İlerleme çubukları ince boş çizgi. | Telefonda zayıf okunur (P4). | D |
| 29 | yeni_dusman | 40,210,1500,520 | İç mavi plakada başlık üst kenara yapışık, "YENİ DÜŞMAN" ile ad farklı taban çizgisinde. Kapatma düğmesi kartın dışında yüzüyor (1450,170,1540,260). Kart oyun alanının üst yarısını kaplıyor. | Ahenk (P2). | O |
| 30 | zafer | 1420,975,2030,1045 | Deneyim çubuğunun altı "SONRAKİ" düğmesinin taç ve kılıçlarıyla çakışıyor. "Hediye ×3" düğmesi ödül etiketlerine yapışık. | Üst üste binme (P3). | O |
| 31 | konusma | 1945,985,2015,1070 | Devam oku konuşma kutusunun alt iç kenarına biniyor. | Sıkışık (P2). | D |
| 32 | vakayiname | 0,0,250,1290; 2545,0,2796,1290; 540,255,1315,700 | Kitap ekranı tam kaplamıyor, yanlarda yarım kesilmiş harita ve düğümler görünüyor. Resim etrafındaki ince çizgi çerçeve resimle eş merkezli değil. | Yarım iş görüntüsü (P1, T2). | O |
| 33 | savas | 40,520,160,675 | Dalga borusu çevresindeki geri sayım halkası düz kod halkası, sayı (26) küçük ve plakasız. ikinci_sans'taki 9 sayacı da düz halka (2005,385,2135,515). | Yama (P1, P4). | D |

## Notlar
- HUD değerleri (999.999, 20 Mn) test verisi sayıldı. Taşma görülmedi.
- Animasyon, ses ve dokunma tepkisi durgun karelerden değerlendirilemez.
