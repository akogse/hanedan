# s5_donus (N246 kol-harita): yol/yuva tutuyor, bot kaniti TUTMADI (b12 zirh)

**KARAR (calisan):** alternatif (b) ikinci uzun kol: `guney` kolu alt kenarin SAG kisminden (x~1950) girer, kale kutusunun altindan (y~1040-1215) batiya gider, sol altta R~124 kavisle doner, kopru oncesi (ana idx 233) katilir. Kale ankraji (867,884) ve ana yol (onayli harita05_tam.png) DEGISMEDI. Esik parametresi GEREKMEDI (kavis 124 >= 120; alan %91): ESIK ONAYI gerekmiyor.
**Olcum:** G8e tam-disi %84 (>=25), G8g 62 px, kavis 124, kesisme 0, G8a ilk menzil 24 sn, yuva 9 (gereksiz 0, okcu payi min %9,2) - `yuva_yarar`/olc IHLAL yalniz `yuva_bot_kanit yok`.
**Yuva neden elle:** otomatik yerlestirici 8-9 ile takiliyordu (acgozlu); alt yari yarisi arazi katmanlari (kale_plato + kartal_yuvasi_kayalari + gozcu tepesi, onayli resimden) plaka yasagi: yalniz ust sira + sol ic dongu kullanilabilir. El yerlesimi: ust sirada 6 (x=523..1773, 250 aralik) + sol ic 3 = 9 (dosya `s5_donus_yuva.json`). Ikinci ust sira (y~110, 4 yuva, %8,2-8,7) da olc'u geciyor (12 yuva) ama bot'a yaramadi.

## Bot (bolum 11 = d1 dengeli, d3 zirh; `--hepsi --sadece=1,3`; yol/yuva = pakettten)
| duzen | b11 dengeli/zirh | b12 dengeli | b12 zirh |
|---|---|---|---|
| 9 yuva, uzun kol | 29/29, 29/29 | 29/29 | **0/29 (dusuyor)** |
| 9 yuva, uzun kol, zorK 1.5 | gecti, gecti | 25/29 | **0/29** |
| 12 yuva (+ikinci sira), uzun kol | gecti, gecti | 29/29 | **0/29** |
| 12 yuva, eski KISA kol | gecti, gecti | 28/29 | **0/29** |
| 12 yuva, yuva sirasi degisik | gecti, gecti | 19/29 | **0/29** |
Kontrol: ayni bolum 12, onayli tam yolu + tam yuvasi (s5_yuva.json, 9 yuva) = dengeli ve zirh GECTI; oyundaki eski bolum 12 duzeni (17 kule) de ikisi GECTI. Yani dusme yeni kol uzunlugundan degil, kuraldan gelen yuva yerlesiminden: tam yuvasinda (891,743) ve (915,611) kale kutusunun icinde (kale yakininda); kale kutusu +-125/60 kurali ve onayli arazi katmanlari kale ucunu kapatinca zirh (kisa menzilli karisim) son bacakta yetmiyor.
**Sonuc:** 10 deneyde (v1/v2 yol, tohum, cv_min 0,08/0,10, alcak yol, el yerlesimi, 12 yuva, kisa kol, sira) b12 zirh normal kosuda tutmadi -> `yuva_bot_kanit` YAZILMADI, spec ihlalli (paket/ZIP uretilmez). DUR.
**Karar bekleyen secenekler:** (a) b12 icin zirh stratejisi muaf (yalniz dengeli) kabulu - kullanici/inceleyen karari; (b) kale kutusu kuralini bu harita icin gevsetme (yuva kale yanina) - onayli resimdeki kale boyutuna bagli; (c) yuva menzil siniri 300->360 (kod) bu sorunu cozmez (engel arazi, menzil degil). Resim yeniden cizilmeyecek (N227).
