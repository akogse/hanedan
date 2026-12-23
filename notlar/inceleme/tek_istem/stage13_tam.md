# TEK İSTEM KARTI: stage13_tam (h13t) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage13_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: E + AVLU GENİŞLETME + kale konumu/avlu düzeltmesi aynı istemde (yuva TEMİZ)

## (1) Yuva
N280: inceleyen TEMİZ (h13t_v2). Yuva değişmez (sol-üst giriş kabul).

## (2) Avlu / kale boyu
G_max 380 (eski 500, poligon düzeltildi; meydan dahil 620). G_hedef kol C gelince: G_max < G_hedef x 0,9 ise (G_hedef > 422) AVLU GENİŞLETME GEREKİR; yön ve ölçü (sur/kapı yeri) G_hedef gelince, resim kolunun yeni poligonuyla hesaplanır (eski +201/+34 ölçüsü 500 içindi, GEÇERSİZ).

## (3) Kenar genişletme (E)
E: grup 5 (21 h13t) kullanıcıya VERİLDİ; resim bekleniyor/üretimde; bağlama resim kolunda.

## (4) Video
Orta değişmez: video yeniden GEREKMEZ.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: -. Resim kolunun yeşilleri: (192,168) GEÇERLİ; (672,72) GEÇERSİZ: yola binmis; (1560,1032) GEÇERLİ.
Geçerli adaylar (kazanç sırası): (331,158) +27 hücre; (211,158) +24 hücre; (691,62) +12 hücre; (763,158) +9 hücre.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max güncellemesi (N289)
Kaynak: resim kolu n270_kale_sinir.py çıktısı, n270-avlu-olcum 9274a3f6 (avlu poligonu göz düzeltmesi, 20:31). Önceki G_max (NIHAI.md 9ed265b8) buna göre değişti/doğrulandı; bu kart güncel.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef YOK (G=300 bile sığmıyor: F üst/kenar/plaka sınırında); G_max/G_hedef -: AVLU GENİŞLETME EVET (konum/avlu). Avlu harita üstünde; konum düzeltmesi resim kolu/kol C ile karara bağlanacak.


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef YOK (G=300 bile sığmıyor: kale F harita üst sınırında/kenarda/plaka sınırında). Mevcut avlu iç 356 x 125 (G300 için 270 x 99 yeter) ama konum yanlış: avlu harita üstünde, kale ayak noktası ve yasak üst HUD pay (8 px) yüzünden G tavanı düşük. Ölçü hesaplanamaz; KONUM düzeltmesi gerekir (avlu aşağı ya da kale F aşağı); karar resim kolu + kol C. Kart sonucu: E + avlu genişletme/konum aynı istemde. h13d (360) aynı durum.


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
E: ZIP kullanıcıda (E_grup6), resim dönmedi, bağlı değil. G_max (tek ölçü) 645, G_hedef YOK (G=300 bile sığmıyor): önce kale/avlu KONUM düzeltmesi; 'küçük kalsın' ile çözülmez. Not: ön sur kutusu avluya sayıldığı için 645 iyimser olabilir. E sonucu gelmeden düzeltme istenirse aynı resim iki kez üretilmiş olur: inceleyen karar.
