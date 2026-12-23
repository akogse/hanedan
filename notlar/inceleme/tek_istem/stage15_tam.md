# TEK İSTEM KARTI: stage15_tam (h15t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage15_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: yuva TEMİZ; E + AVLU GENİŞLETME aynı istemde

## (1) Yuva
N280 TEMİZ (küçük: sağ sıra 2 plaka yola uzak %6). Taşıma gerekmez; isteğe bağlı: sağ sıradaki 2 plaka (1104,792) +12,7 / (1800,912) +11,9 yola yaklaşır (zorunlu değil).

## (2) Avlu / kale boyu
G_max 800. G_hedef: kol C tablosu bekleniyor (n277/g_hedef.md). Karar kuralı: G_max < G_hedef x 0,9 ise AVLU GENİŞLETME. G_hedef >= 889 ise avlu genişletme (ölçü resim kolunda yok).

## (3) Kenar genişletme (E)
E paketi kapsamda (grup 4, onay).

## (4) Video
Orta değişmez: video yeniden GEREKMEZ.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: -. Resim kolunun yeşilleri: (1104,792) GEÇERSİZ: yola binmis; (192,216) GEÇERLİ; (1800,912) GEÇERLİ.
Geçerli adaylar (kazanç sırası): (1123,782) +27 hücre; (1843,878) +26 hücre; (211,206) +24 hücre; (1075,926) +23 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max doğrulaması (N289)
kale_sinir (n270-avlu-olcum 9274a3f6) ile uyumlu: kartta yazan G_max aynı.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 960 (üst); G_max/G_hedef 800/960=0,83: AVLU GENİŞLETME EVET. Ölçü/yön (sur, kapı yeri) resim kolunun avlu poligonundan G_hedef için hesaplanacak (önceki +N ölçüleri G700 içindi).


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef 960; ihtiyaç G = 0,9 x 960 = 864; ayak izi 0,90G = 778 genişlik, derinlik 0,33G = 285. Mevcut avlu iç 488 x 386. EKSİK: genişlik +290, derinlik +0. yön: avlu sağ resim kenarında kesik -> E sağ bandı (288 birim) avluyu sağa taşır; +290 genişlik E bandı sınırında (288): sol ucu da biraz (~+10) uzat; derinlik yeterli (386 >= 285).


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
E düzeltmesi: E ÜRETİLMİŞ ve TABLO'YA BAĞLI (grup 4); önceki 'onay' satırı eksikti. Avlu: G_max (tek ölçü) 705, G_hedef 960, oran 0,73: avlu genişletme EVET (önceki +290 genişlik formülü: ihtiyaç G 864 -> güncel G_max 705: eksik ~+190 genişlik, derinlik yeterli). Yalnız avlu için İKİNCİ ÜRETİM.

## AVLU GENİŞLET (N296, kullanıcı kararı)
h15t (G_hedef 960): avlu genişletme YAPILACAK. Yeni sur, kapı ve avlu zemini kalenin boyuna göre boyanır (0,90G x 0,33G); KALE ÇİZDİRİLMEZ, zemin boş. Tek ZIP: E_avlu-4.zip (teslim/e_paketi_v2/kullanici/5x_*_avlu). Üretim sayısına dahil.

## KÖPRÜ AYAĞI / HAYALET (N298-N300)
KÖPRÜ AYAĞI: HAFİF (taş yol kale ayağına kadar, ton farkı). İstemde BRIDGE FOOT TRANSITION + turuncu F. N299: hayalet G 960 + mavi çerçeve.
