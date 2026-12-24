# N305 (3)(4) bellek analizi, 2. rapor TASLAK (kol C)
Veri: scratchpad/n305_ornek.csv, 266 ornek x 20 sn = 88,7 dk (00:18:00 - 01:48:06). Alanlar: kullanim %, bos GB, commit GB, sayfa okuma/sn, chrome/python surec sayisi ve MB. Is sayisi vekili: chrome surec sayisi (9-11 = 1 tarayici/bot hucresi, 18 = 2 hucre). llama-server/Opera BU SURE KAPALI (yalniz ollama 78 MB): "acikken" ayrica OLCULEMEDI.

## (b) Dagilim
| olcu | min | ort | p90 | max |
|---|---|---|---|---|
| RAM kullanim % | 75 | 83,5 | 89 | 96 |
| commit GB (tavan 28,8) | 21,5 | 24,5 | 27,1 | 30,0 (pagefile buyumesi) |
| bos GB | 0,67 | 2,6 | 3,3 | 3,9 |
- %85 ustu: 78/266 ornek (%29); >=%90: 20 ornek. Commit >26 GB: 60 ornek, >27 GB: 29 ornek. 26 ornek hem >26 GB hem >%85.
- Pagefile 1,3-1,9 GB arasi.

## (a) Sayfa okuma >1000/sn olaylari
37 olay (tepe 52230/sn 01:01:43, 49749/sn 01:00:42, 32937/sn 00:45:40, 26608/sn 00:21:45). Eslesme:
- 8 olay tarayicisiz (chrome=0, 01:06:10, 01:16:03, 01:18:05, 01:30:43, 01:36:10, 01:37:53, 01:45:23 ...): yalniz python (static arac, cv2/gorsel okuma, 170-540 MB) -> sayfa okuma tepesi TARAYICIYA bagli degil, buyuk dosya/gorsel okuma sirasinda da olusuyor.
- 3 olay iki tarayici hucresi (chrome 14-18) : 00:52:51 (kul %95, commit 30,0), 01:00:42 (%89, 27,7), 01:01:02 (%95, 28,6). 01:00:42-01:04:27 arasi 7 olaylik kume = iki hucrenin ust uste bindigi pencere; kullanim %95'e ve commit 28,6-30 GB'a vardi (tavan asimi, pagefile buyudu).
- 01:17:45 (7005/sn): chrome 9 + python 9 (tek hucre; bot ucu), commit 23,9, kul %83. Benim bot t1->t2 gecisi ile kol B botunun cakismasi zaman olarak uyuyor (o an iki bot 18 surec beklenirdi; ornekte chrome 9: gecis ani, ornekleme 20 sn, kesin eslesme DOGRULANAMADI). Kilit (bot_kilit_*.sh) sonrasi 01:20 -> 01:48 arasi chrome 18 ORNEGI YOK.
- Kalan olaylar tek hucre (chrome 9): tepeleri 1000-33000/sn; commit 25-27 GB, kul %79-88: tek is bile sayfa okumasi uretiyor, esik olarak >1000/sn tek basina "tavan" sinyali degil. Oneri: spill esigi = sayfa_okuma >1000/sn VE (commit >26 GB veya kul >%85) birlikte.

## (c) Is basina bellek ve eszamanli is -> ilk TAVAN tahmini
| eszamanli tarayici/bot hucresi | ornek | commit ort / max GB | kul ort / max % |
|---|---|---|---|
| 0 (yalniz statik/python) | 60 | 22,3 / 24,5 | 79,7 / 86 |
| 1 | 184 | 24,9 / 27,5 | 84,4 / 96 |
| 2 (chrome>=13) | 22 | 27,1 / 30,0 | 85,8 / 95 |
Is basina: statik arac <=0,2 GB WS; tarayici/bot hucresi ~1,1 ort / 1,7-2,0 GB tepe WS, ~2,5 GB commit (is_tipi_bellek.md). Bosta taban (diger her sey) ~22,3 GB commit -> 28,8 GB tavandan 6,5 GB pay = 2 hucre ~5 GB commit sinira dayanir, uc hucre tavani asar.
TAVAN (ara): kapaliyken (llama-server/Opera kapali) 2 hucre (1 bot + 1 tarayici) / commit ~27 GB, kul %86-95: sinirda, kalici calistirilmamali; guvenli 1 bot hucresi + hafif statik isler, commit ~25 GB / kul %84. Uc hucre: tavan asimi (OLCULMEDI, beklenen >30 GB). Acikken: OLCULEMEDI (programlar kapali); acilinca ayni sorgu tekrarlanmali, tabana ~+2-4 GB (tahmin, kanitsiz) eklenip tavan 1 hucreye iner.

## Yazili kapi kurali ve gerekcesi
Kural: yeni bot/tarayici hucresi baslatmadan once commit <26 GB, RAM <%85, tek bot kilidi (bot_kilit_al.sh), en fazla 2 agir is; ustu ise 60 sn bekle (en cok 10 dk).
- commit <26 GB: 2. hucre ~2,5 GB commit ekler; 26 + 2,5 = 28,5 ~ tavan 28,8. Veride >27 GB durumlari hep 2 hucre/pagefile buyumesi ile geldi.
- RAM <%85: p90=%89, 2 hucrede max %95; %85 uzerinde bos <=3 GB, bir hucre (1,7 GB WS) daha eklenince %90+.
- tek bot kilidi: iki bot ayni anda commit 27-30 GB'a cikarip %95 yapti (01:00-01:04); kilitten sonra benzer ornek yok.

## Sinirlar
Ornekleme 20 sn: olay-is eslesmesi yaklasik. Is sayisi chrome surec sayisindan turetildi. llama-server/Opera acik durumu olculmedi. Sabah son rapor icin veri uzatilacak.
