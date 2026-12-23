# G8h ihlalleri: s15_tam ve s10_donus (N248 taramasi, 23 Ara)

Arac: `python -X utf8 -E araclar/harita_paket.py --g8h`; ayrintilar `g8h_olc` (olcum: aday yer okcu menzilinde iki bacaktan >=6'sar yol hucresi gorur). Her ikisi TESLIM EDILMIS, onayli resmi olan haritalar: plaka yeri resimde sabit, karar inceleyenin.

## s15_tam (U ic seridi)
- Konum: ana yolun U donusunun ic seridi, merkez ~ **(1291,651)** (ornek aday yerler (1291,651), (1327,651), (1339,675); toplam 22 aday). Bu yerden okcu menzili ana yolun iki bacagini (yay konumu ~1950 ve ~3150; 21-23'er hucre) birden gorur.
- Eklenebilir plaka: **(1291,651)** (alternatif (1327,651)). 13. yuva olurdu (mevcut 12).
- Engel: olc bu noktada plaka-engel cakismasi veriyor: `yapilabilirlik 2` mevcut arazi katmanlarindan cesme, koc_enkazi, odak vb. mevcut yuva-arazi cakismalarini da gosteriyor, yani `s15_yuva.json` (teslim edilen ZIP'in yuvalari) guncel s15 spec arazisiyle zaten uyumsuz gorunuyor (ZIP'teki resim onayli; spec'teki arazi katmanlari sonradan resimden yeniden cizildi). Bu nedenle ekleme olc'ten temiz gecmiyor; karar: (a) onayli resimde (1291,651) civari bos mu bakilsin, bossa plaka eklenir ve yeni ZIP; (b) resimde kaya/cesme vb. oradaysa `g8h_engel` (gerekce + kroki isareti) ile muaf.

## s10_donus
- Konum: aday **(711,191)** (komsu (687,203), (675,215)); ana kolun ve 'yan' kolun bacaklari birden menzilde (ana 8 hucre, yan 25 hucre).
- Eklenebilir plaka: **(711,191)** -> 13. yuva (mevcut 12), olc temiz (okcu payi min %12,0, G8h bos yer 0).
- Etki: yuva 12 -> 13; bot32 bolum 19+20 yeniden olculmeli. Ayrica dagitilmis ZIP'te yok, resimde bu nokta bos olmali (inceleyen resme baksin). Aday ancak 8 hucre ana kol gordugu icin SINIRDA bir ihlal (esik 6).

## Bot olcumu (N252: yuva eklemek sonucu anlamli degistiriyor mu?) — zorK 1.5, 3 tohum (0,1,2), dengeli/zirh, kale cani (kalan/toplam)
Plaka yok = teslim edilen yuvalar; plaka var = + G8h plakasi. Tum kosular GECTI.
| harita/bolum | strateji | plaka yok (t0/t1/t2) | plaka var (t0/t1/t2) |
|---|---|---|---|
| s15_tam, bolum 29 (+(1291,651)) | dengeli | 29 / 34 / 34 (/34) | 34 / 34 / 34 |
| s15_tam, bolum 29 | zirh | 34 / 34 / 34 | 34 / 34 / 34 |
| s10_donus, bolum 20 (+(711,191)) | dengeli | 26 / 26 / 26 (/28) | 24 / 26 / 24 |
| s10_donus, bolum 20 | zirh | 18 / 22 / 20 | 20 / 22 / 19 |
Yorum: s15_tam'da plaka yalniz bir tohumda dengeli kale canini 29 -> 34 yapiyor (zorK 1.5), digerlerinde fark yok; s10_donus'ta fark gurultu duzeyinde (+-2, ters yonde de). Bot'a gore iki ihlalde de plaka eklemenin oyun sonucuna anlamli etkisi yok; G8h bir gorsel/denge kuralidir, duzeltme karari inceleyende (onayli resim/video). Not: ihlal olcumu mevcut arazi katmanlariyla; s15_tam icin ekleme olc'ten temiz gecmiyor (yukaridaki not).
