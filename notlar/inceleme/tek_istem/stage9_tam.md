# TEK İSTEM KARTI: stage9_tam (h09t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage9_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: BİRLEŞİK TEK İSTEM: yalnız yuva 3 ve 10 taşıma + E (3:2 şablon). Avlu genişletme yok. Video yeniden (orta alan değişiyor).

## (1) Yuva
N280 SORUNLU. Taşınacak: 3 (krater yanı %0) ve 10 (alt, %4). Hedef (yeşil, resim kolu hesabı): (1320,792) +10,6; (2232,744) +9,5; (1752,0) +9,1 (üst yatay yol korumasız). Silinecek yok; yuva sayısı 11 (alt sınır korunur). UYARI: aday koordinatlar kenarda (y=0, x=2232): B+ güvenli bölge filtresiyle kesinleşmeli; istemden ÖNCE kol A + ben doğrularız.

## (2) Avlu / kale boyu
G_max 1000 (avlu poligonu düzeltildi; kaleMax 1000). Avlu yeterli: AVLU GENİŞLETME GEREKMEZ (eski +21 derinlik kalktı). G_hedef (kol C) 1000'e kadar yeterli (G_max >= G_hedef x 0,9 => G_hedef <= 1111).

## (3) Kenar genişletme (E)
HAYIR, yapılmadı: genişletilmemiş harita. E ZIP: e_paketi_v2/stage9_tam_e_duzeltme.zip (birleşik düzeltme+E).

## (4) Video
Orta alan değişiyor (plaka zemini/duzeltme): video YENİDEN (düzeltilmiş orta resimden).

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: [3]. Resim kolunun yeşilleri: (1320,792) GEÇERLİ; (2232,744) GEÇERSİZ: x>tuval, yola binmis; (1752,0) GEÇERSİZ: y kenar.
Geçerli adaylar (kazanç sırası): (1291,782) +32 hücre; (1195,854) +32 hücre; (2107,110) +28 hücre; (1411,758) +28 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max güncellemesi (N289)
Kaynak: resim kolu n270_kale_sinir.py çıktısı, n270-avlu-olcum 9274a3f6 (avlu poligonu göz düzeltmesi, 20:31). Önceki G_max (NIHAI.md 9ed265b8) buna göre değişti/doğrulandı; bu kart güncel.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 885 (alt); G_max/G_hedef 1000/885=1,13: AVLU GENİŞLETME GEREKMEZ. 


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef 885 (alt), G_max 1000: oran 1,13 -> avlu genişletme GEREKMEZ.


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
G_max/G_hedef 0,96: avlu genişletme GEREKMEZ (G_max 1000 -> tek ölçüde oran 0,96, yine gerekmez). E: üretilmedi, düzeltmeyle aynı istemde (İLK üretim). Birleşik tek istem: yuva 3,10 + E.
