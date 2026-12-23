# TEK İSTEM KARTI: stage11_tam (h11t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage11_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: yuva TEMİZ; E + AVLU GENİŞLETME aynı istemde (hiçbir şey gerekmez DEĞİL: avlu genişletme eklendi; video yeniden gerekmez, orta alan avlu için değişirse yeniden)

## (1) Yuva
N280 TEMİZ: 11 plaka %7-23, yol %84 kapsanır. Yuva değişmez (sol-alt giriş, kripta üstü küçük eksik: gerekmez).

## (2) Avlu / kale boyu
G_max 840 (avlu sığar). G_hedef: kol C tablosu bekleniyor (n277/g_hedef.md). Karar kuralı: G_max < G_hedef x 0,9 ise AVLU GENİŞLETME. G_hedef <= 933 ise genişletme gerekmez.

## (3) Kenar genişletme (E)
E paketi kapsamda (grup 3, ZIP hazır).

## (4) Video
Video 4 paketinde (01_harita11_tam), duzeltme yok: GİDEBİLİR.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: -. Resim kolunun yeşilleri: (1680,624) GEÇERSİZ: yola binmis; (1056,216) GEÇERLİ; (0,840) GEÇERSİZ: x<115 kenar, yola binmis.
Geçerli adaylar (kazanç sırası): (139,782) +23 hücre; (1747,566) +20 hücre; (1075,206) +18 hücre; (115,110) +18 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max doğrulaması (N289)
kale_sinir (n270-avlu-olcum 9274a3f6) ile uyumlu: kartta yazan G_max aynı.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 1030 (üst); G_max/G_hedef 840/1030=0,82: AVLU GENİŞLETME EVET. Ölçü/yön (sur, kapı yeri) resim kolunun avlu poligonundan G_hedef için hesaplanacak (önceki +N ölçüleri G700 içindi).


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef 1030; ihtiyaç G = 0,9 x 1030 = 927; ayak izi 0,90G = 834 genişlik, derinlik 0,33G = 306. Mevcut avlu iç 638 x 390. EKSİK: genişlik +196, derinlik +0. yön: avlu sağ resim kenarında kesik -> E sağ bandı (288 birim) avluyu sağa taşır; +196 genişlik E bandı içinde kalır; derinlik yeterli (390 >= 306).


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
E düzeltmesi: E ÜRETİLMİŞ ve TABLO'YA BAĞLI (grup 3); önceki 'ZIP hazır' satırı yanlıştı. Avlu: G_max (tek ölçü) 920, G_hedef 1030, oran 0,89 SINIRDA (ihtiyaç G 927): eksik ~+8; yalnız avlu için ikinci üretim; 'kale küçük kalsın' seçeneğinde ortadan kalkar.

## AVLU GENİŞLET (N296, kullanıcı kararı)
h11t (G_hedef 1030): avlu genişletme YAPILACAK. Yeni sur, kapı ve avlu zemini kalenin boyuna göre boyanır (0,90G x 0,33G); KALE ÇİZDİRİLMEZ, zemin boş. Tek ZIP: E_avlu-4.zip (teslim/e_paketi_v2/kullanici/5x_*_avlu). Üretim sayısına dahil.

## KÖPRÜ AYAĞI / HAYALET (N298-N300)
KÖPRÜ AYAĞI: HAFİF (yol sol-alta sıkışır, plaka kenarı keskin). İstemde BRIDGE FOOT TRANSITION + turuncu F. N299: hayalet G 1030 + mavi çerçeve.
