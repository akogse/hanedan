# TEK İSTEM KARTI: stage99_tam (h99) — kol B

SAHNE OKUMASI: bu kart, haritanın N280 sayfası (notlar/inceleme/n280/stage99_tam.jpg) ve oyuncu gözüyle yazıldı; ölçüm değil önce görünen: aşağıdaki yuva satırı oyuncunun "kule nereye konur" sezgisini yansıtır.

## SONUÇ: YALNIZ GENİŞLETME (E, yan şerit G11) + kod yuva düzeltmesi (resim hakkı gitmez).

## (1) Yuva
N280 SORUNLU (KOD): plaka 8,16,20,23 menzil dışı, 22 kale kutusunda. Kod düzeltmesi hazır (n287/stage99_tam.jpg): 8,16,23 yola alındı; 22 kale kutusundan çıkarılır. Yuva sayısı 24; resim hakkı gitmez.

## (2) Avlu / kale boyu
avlu yok; kaleMax 1000 (açık meydan; G1000'de yuva 19 ve 22 kale kutusuna çakışır: 22 zaten çıkarılıyor, 19 da kontrol edilmeli). Eski 580 geçersiz (avlu yokken G_max). Avlu genişletme GEREKMEZ.

## (3) Kenar genişletme (E)
E kapsamda (stage99_tam_e.zip). YAN ŞERİT 85 px sol+sağ (G11, genis_resim yok): şerit kod ile dolmaz tam; E resmi bu şeridi kapatır -> E RESMİ GEREKİR (yoksa şerit kalır).

## (4) Video
Orta değişmez (kod düzeltmesi): video yeniden GEREKMEZ.

Kaynak: n280/NIHAI.md (resim kolu, 9ed265b8), <harita>.hesap.json (okçu sev.1 elips 300, dy*1,15), kol B nabız hükümleri. G_hedef: kol C n277/g_hedef.md gelince doldurulacak; G_max resim kolunun avlu ölçümü.

## GEÇERLİ YEŞİL (kol B doğrulaması, güncel TABLO 1a8d2a10; kural: yola 70-150, plaka/N249 çakışması yok, avlu/kale/yasak alan dışı, x 115-2208, B+ 3 ekran temiz hem E'siz hem E dikey pay 264,9)
Çıkarılan plaka: [8]. Resim kolunun yeşilleri: -.
Geçerli adaylar: YOK. (2059,494), (1963,422), (1843,446) kale sprite alanında (kale ayak ~1892,574, G340): KULLANMA. Yuva 8 için kol C konumu (1888,850) kullanılır.
Not: zemin (resimde düz boş yer) gözle doğrulanmadı; ChatGPT istemi öncesi kol A resimde kontrol etmeli.



## G_max güncellemesi (N289)
Kaynak: resim kolu n270_kale_sinir.py çıktısı, n270-avlu-olcum 9274a3f6 (avlu poligonu göz düzeltmesi, 20:31). Önceki G_max (NIHAI.md 9ed265b8) buna göre değişti/doğrulandı; bu kart güncel.


## G_hedef (kol C n277/g_hedef.md, n270-avlu e18cc5f1)
G_hedef 340 (üst); G_max/G_hedef 1000/340=2,94: AVLU GENİŞLETME GEREKMEZ. Yuva 8 yeni konumu (1888,850) kale kutusu dışı (kol C). Maden plakaları 20 ve 22 (mines 0 tabanlı [19,21]) kale kutusunda, yerinde bırakıldı.


## AVLU SATIRI KESİN (kol B, N288 final)
G_hedef YOK/340 (üst) ve avlu yok, tavan 1000 -> avlu genişletme GEREKMEZ. (2059,494) ve diğer eski yeşiller kale sprite alanında (ankraj 1892,574): geçerli yeşil listesinden ÇIKARILDI; yuva 8 -> (1888,850).

## EK (kol A, N289; kaynak kol C n289/h99_dikey_E.md): DİKEY E ÜST BANT
Yalnız yan şerit değil: üst plaka ekranda HUD sınırının üstüne taşıyor (844x390 z=1,0: ~12 dünya br eksik; 1050x450 z=1,1: ~44; 667x375: gerekmez). Gerekli UST BANT >= 45 dünya birimi (~%3,5 yükseklik; güvenli 60): plaka/yol/maden koordinatları aynı kadar aşağı kayar (y0 += bant). Maden plakası 22 resimde boyalı, kodla oynatılamaz: bu yüzden resim genişlemesi tek çözüm (kod-yalnız seçeneği: kol C seritYok ile çözdü ama dikey bant için YETMEZ). E hakkı GEREKİR.


## GÜNCELLEME (N290, kol A OZET.md n270-avlu-olcum b5f0b058; G_max TEK ÖLÇÜ: taban >=%97 gerçek ayak, n289_kale_sinir.py)
E ZIP'i kullanıcıda (E_grup5), resim dönmedi. Kol C: yan şerit seritYok bayrağıyla çözüldü; AMA h99 için ÜST BANT >=45 dünya br dikey E gerekir (n289/h99_dikey_E.md): E hakkı GEREKİR. Kol A'nın eklediği DİKEY E satırı gözden geçirildi, kart tutarlı.
