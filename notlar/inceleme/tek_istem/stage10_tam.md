# TEK İSTEM KARTI: stage10_tam (h10t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage10_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: yuva kararı inceleyende (TEMİZ öneri); her durumda GENİŞLETME + AVLU GENİŞLETME AYNI İSTEMDE (SORUNLU seçilirse yuva düzeltmesi de aynı istemde)

## (1) Yuva
N280: resim kolu TEMİZ; ikinci göz (ben) SORUNLU; inceleyen kararı BEKLİYOR (öneri TEMİZ). 12 yuva hepsi menzilde %14-27; 8 plaka S cebinde örtüşüyor (tek-kapsam %0), sol giriş yolu korumasız. SORUNLU seçilirse: 2-3 plaka S cebinden sol girişe; geçerli yeşil (240,576) +22%; diğer yeşiller x<0 (geçersiz).

## (2) Avlu / kale boyu
G_max 500. G_hedef: kol C tablosu bekleniyor (n277/g_hedef.md). Karar kuralı: G_max < G_hedef x 0,9 ise AVLU GENİŞLETME. G_hedef >= 556 ise genişletme: +257 genişlik, +5 derinlik (resim kolu).

## (3) Kenar genişletme (E)
E paketi KAPSAMDA (grup 3, ZIP hazır; kullanıcıya verilmedi). Bağlama durumunu resim kolu doğrular.

## (4) Video
Orta alan değişmiyorsa (TEMİZ) video yeniden GEREKMEZ; SORUNLU seçilir ve plaka zemini çizilirse orta değişir.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: [1]. Resim kolunun yeşilleri: (0,552) GEÇERSİZ: x<115 kenar; (168,744) GEÇERLİ; (432,816) GEÇERLİ.
Geçerli adaylar (kazanç sırası): (259,566) +32 hücre; (115,662) +28 hücre; (187,470) +26 hücre; (379,614) +25 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max doğrulaması (N289)
kale_sinir (n270-avlu-olcum 9274a3f6) ile uyumlu: kartta yazan G_max aynı.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 815 (üst); G_max/G_hedef 500/815=0,61: AVLU GENİŞLETME EVET. Ölçü/yön (sur, kapı yeri) resim kolunun avlu poligonundan G_hedef için hesaplanacak (önceki +N ölçüleri G700 içindi).


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef 815; ihtiyaç G = 0,9 x 815 = 734; ayak izi 0,90G = 660 genişlik, derinlik 0,33G = 242. Mevcut avlu iç 375 x 228. EKSİK: genişlik +285, derinlik +14. yön: avlu sağ bölümü 2592 tuval kenarına 236 birim kalır; +285 genişlik sağa (E bandına, ~236) + sola ~50; derinlik ~+14 (ihmal edilebilir); kapı/yol tarafı değişmez (sur uzar, kapı yerinde).


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
E düzeltmesi: E ÜRETİLMİŞ ve TABLO'YA BAĞLI (grup 3); kartta önceki 'ZIP hazır, verilmedi' satırı YANLIŞTI. Bu yüzden yeni üretim İKİNCİ ÜRETİM sayılır (kullanıcıya sorulacak). G_max (tek ölçü) 730, G_hedef 815, oran 0,90 SINIRDA: eksik genişlik ~+10 (ihtiyaç G 734'e karşı 730): 'kale biraz küçük kalsın' seçeneğinde bu üretim ortadan kalkar. Yuva kararı inceleyende.

## AVLU GENİŞLET (N296, kullanıcı kararı)
h10t (G_hedef 815): avlu genişletme YAPILACAK. Yeni sur, kapı ve avlu zemini kalenin boyuna göre boyanır (0,90G x 0,33G); KALE ÇİZDİRİLMEZ, zemin boş. Tek ZIP: E_avlu-4.zip (teslim/e_paketi_v2/kullanici/5x_*_avlu). Üretim sayısına dahil.

## KÖPRÜ AYAĞI / HAYALET (N298-N300)
KÖPRÜ AYAĞI: SORUNLU (kullanıcı bulgusu doğru). İstemde 'BRIDGE FOOT TRANSITION' + turuncu F çerçeve. N300b: yuva 1 (S dönemeci üst kıvrım okçu) KALDIRILIR (2. kule örtüşmesi; yol>=1 %69.1 aynı, yuva 12->11). N299: hayalet G 815 + mavi çerçeve (kilit: ayak izi %100, taşma 0).
