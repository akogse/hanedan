# N340 kol C notlari (n340-kolc, YARIM: kod degisikligi derlenip push edildi, karesi/testleri sonra)
- (1) n179_kale_yol.py: takim acik haritalar (AVLUTAKIM.acikMi) avlu haritalari gibi ayri tutuluyor (bulgu uretmez; kilit n325_kilit/n325_takim_test).
- (3) EN 'Walls' -> 'Rampart Stone' (takvim.ad.sur, tk.sur.ad), tk.sur 'Wall Stones' -> 'Rampart Stones'. Gerekce: oge adi tek bir tas parcasi (TR 'Sur Tasi'); 'Walls' yapi gibi okunuyor, 'x1' ile madde adi olmuyor; 'Rampart' oyunun kendi sozlugunde (Ring of Ramparts, vaka metinleri) ve savunma/sur anlamini koruyor; 'Wall Stone' da olurdu ama 'rampart' daha dolgun/oyun diline uygun; tk.sur ile ayni terim.
- (4) maden: yeni kule penceresi ve bilgi kartinda hedef/oncelik satirlari (Does not attack / Does not target) saldirmayan kulede (target/priority none) gosterilmez, ayirici cizgi de.
- (2) '1. Gun' seridi: kare alinip bakilacak (bekliyor).
- (5) KTX2: bekliyor.

## Kapanis durumu (N343)
- (5) KTX2 sayilari: 4 E harita KTX2 = 8,25-9,02 MB her biri (toplam 34,4 MB), webp 1,24-1,41 MB (toplam 5,3 MB); KTX2 baglanir ve webp paketten cikarilirsa (N174 tek-bicim kurali) paket +29,1 MB. Not: mevcut KTXT'de hic tablo_ yok (ktx_uret.py TEKIL_HARIC 'tablo_' = haritalar 'sonraki tur'), yani 'haritalar oteki haritalarla ayni kural' simdilik webp-only; baglama kararinda 29 MB, AAB <=150 MB hedefine karsi. PSNR 49,1/49,4/49,3/51,8 dB. KTXT'ye baglama kol D'nin.
- kale_buyuk_firtina.ktx2 uretildi (PSNR 44,46 dB, 704,6 KB; origin/ktx-e-cikti).
- (2) '1. Gun' seridi: KARE ALINMADI (bot kilidi baska kollarda kaldi, kare scripti SP/tk340.py hazir). Kod degisikligi YOK; gereken: gun yazisi seridin ustune oturuyor, ilk kartta suslerin altinda kismi kesik (kol-telemetri h4_kalite_turu.md madde 2): yazi y orani bu/son/normal icin ayri sabit (-0.306/-0.31/-0.368) -> seridin ic yuvasina ortala + sigdir genisligi KW*0.54'u seride gore ac.

## Bulut (24 Ara aksam)
- Kosuldu: 5 node testi 0; gerileme --statik 15 bulgu/300 (tabandaki 16dan fark yalniz derleme_guncel: index.html yeniden derlendi). Tarayicili kontroller ve 3x kare KOSULMADI.
