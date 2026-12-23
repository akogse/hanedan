# TEK İSTEM KARTI: stage14_tam (h14t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage14_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: BİRLEŞİK TEK İSTEM (2 plaka taşıma + E genişletme); avlu genişletme gerekmez.

## (1) Yuva
N280 SORUNLU (küçük). Kırmızı 5 (kapı yanı %0) ve 10 (%11 zayıf); sol-alt köşe eksik: yeşil (168,648) +21,4; (1224,744) +11,6; (384,912) +11,6. Taşı: 5 -> (168,648), 10 -> (384,912) veya (1224,744). Yuva sayısı 12 sabit. Koordinat B+ güvenli bölge doğrulaması istemden önce.

## (2) Avlu / kale boyu
G_max 900: avlu sığar (G_hedef <= 1000 ise genişletme gerekmez). G_hedef: kol C tablosu bekleniyor (n277/g_hedef.md). Karar kuralı: G_max < G_hedef x 0,9 ise AVLU GENİŞLETME.

## (3) Kenar genişletme (E)
HAYIR, yapılmadı (E ZIP: stage14_tam_e_duzeltme.zip, birleşik).

## (4) Video
Orta alan değişiyor: video yeniden.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: [5]. Resim kolunun yeşilleri: (168,648) GEÇERLİ; (1224,744) GEÇERSİZ: yasak alan, yola binmis; (384,912) GEÇERSİZ: B+ ['yasak:buyu'].
Geçerli adaylar (kazanç sırası): (187,638) +42 hücre; (307,614) +39 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max doğrulaması (N289)
kale_sinir (n270-avlu-olcum 9274a3f6) ile uyumlu: kartta yazan G_max aynı.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 640 (sağ); G_max/G_hedef 900/640=1,41: AVLU GENİŞLETME GEREKMEZ. 


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef 640 (sağ), G_max 900: oran 1,41 -> GEREKMEZ.


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
Oran G_max/G_hedef 1,6: avlu genişletme GEREKMEZ. E: yok, düzeltmeyle aynı istemde (İLK üretim): birleşik tek istem.
