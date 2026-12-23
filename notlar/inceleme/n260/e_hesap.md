# N261 (a) E seçeneği: yan şerit genişleme hesabı (tarayıcısız)

Tanım: açılış zoom = zc * taban (taban 0,8 ya da 0,85), zc = max(W/G.w, H/G.h) (mevcut doldurma zoom'u). G = bugünkü resim (mevcut ex/ey payı DAHİL). Görünen dünya genişliği W/zoom; resmin dışına taşan pay = (W/zoom - G.w)/2 her yan; dikey pay = (H/zoom - G.h)/2 (varsa). Birim: dünya birimi; resim pikseli = dünya/k, k = 2304/sw. Oyun alanı, yuva, yol, kale koordinatları değişmez; yalnız resmin kenarı dışa genişler (araç: `araclar/harita_genislet.py --birlestir ORJ YENI CIKTI --ex N --feather 48`, orta alan piksel piksel aynı).

Tablo: her haritanın yalnız yan genişleme payı (dünya birimi, her yan), taban 0,8; sondaki sütunlar 0,85 ve video. Dikey pay yalnız >0 ise yazıldı.

| harita | video | ex bugün | 844x390 yan | 667x375 yan | 1050x450 yan | 1050 yan (0,85) | 1050 resim px (0,8, her yan) | dikey (1050, 0,8) |
|---|---|---|---|---|---|---|---|---|
| stage1_donus | var | 192 | 360 | 268 | 360 | 254 | 240 | 3 |
| stage1_tam | var | 191 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage2_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage3_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage4_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage5_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage6_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage7_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage8_tam | var | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage2_donus | var | 192 | 360 | 268 | 360 | 254 | 240 | 3 |
| stage3_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage5_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage6_donus | - | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage7_donus | - | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage9_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage10_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage11_tam | - | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage14_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage15_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage16_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage9_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage10_donus | var | 192 | 360 | 268 | 360 | 254 | 240 | 3 |
| stage11_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage12_donus | var | 190 | 359 | 359 | 359 | 254 | 239 | 0 |
| stage15_donus | - | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage16_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage99_tam | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| kizilay_tam | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage4_donus | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage8_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage12_tam | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |
| stage13_tam | var | 192 | 360 | 360 | 360 | 254 | 240 | 0 |
| stage13_donus | var | 192 | 360 | 268 | 360 | 254 | 240 | 3 |
| stage14_donus | - | 0 | 288 | 288 | 288 | 203 | 192 | 0 |

## Özet (yan pay, dünya birimi / her yan)

| ekran | taban | en az | medyan | en çok | pay > 0 olan harita |
|---|---|---|---|---|---|
| 844x390 | 0.8 | 288 | 360 | 360 | 34/34 |
| 844x390 | 0.85 | 203 | 254 | 254 | 34/34 |
| 667x375 | 0.8 | 268 | 360 | 360 | 34/34 |
| 667x375 | 0.85 | 167 | 254 | 254 | 34/34 |
| 1050x450 | 0.8 | 288 | 360 | 360 | 34/34 |
| 1050x450 | 0.85 | 203 | 254 | 254 | 34/34 |

Okuma: pay, bugünkü genişletilmiş resme (ex dahil) EK olarak gerekir. Bugünkü sayfa genişliği 2304+2*ex*1,5 dünya birimi; örn. 1050x450 / 0,8 için tüm haritalar ~%25 genişlik ekler.

## Video maskesi ve kenar etkisi

- `TABLO_VIDEO` kayıtlı video+maske, kodda "Canlı video ve maske yalnız orta (orijinal) alana oturur" (setupCamera üstündeki G tanımı yorumu, `vOy` ile hizalı). E kenarı dışa boyar, orta alan aynı kalır: video ve maske koordinatları ETKİLENMEZ. Yalnız video kenarı genişleyen kenarla birleşim çizgisi görünür olabilir (video kenar piksel değeri resimle uyumlu mu, `--feather 48` bandı yeni resimle yumuşatıyor, ama video orta alan içinde kalıyor: kenarda video resim geçişi aynı renk değilse keskin çizgi riski, kare ölçümü yapılacak).
- Videolu harita: 20/34. Videolu haritada resim yan şeridi için video üretmek gerekmez (kenarda canlı efekt olmaz, ama ortada olur).
- Genişletilen kenarda oyun öğesi yok (yuva/yol); yolun girişi x=-288 civarında sol kenara denk geliyorsa giriş yolu yeni kenara doğru uzar: yolun görünen girişi için yeni resimde yol dış kenara kadar sürmeli (outpaint isteminde belirtilmiş).

## Outpaint istem şablonu (yalnız metin, kullanıcıya ChatGPT için)

```
Ekli resim bir mobil kule savunma oyununun savaş haritasıdır. Resmi SOLA {SOL_PX} px ve SAĞA {SAG_PX} px genişlet (üst ve alt aynı kalsın). Orta alan (orijinal resim) piksel piksel AYNI kalacak: orada hiçbir şeyi değiştirme, yeniden çizme, kaydırma.
Yeni yan şeritler orijinalin kenarındaki çizimin doğal devamı olsun: aynı ışık yönü, aynı renk paleti, aynı fırça dokusu, aynı ufuk çizgisi ve aynı sis/duman derinliği. Kenardaki yol, nehir, kayalık, ağaç sırası dışarıya doğru devam etsin (yol dış kenara kadar sürsün; yolun görünen girişi kesilmesin).
YASAK: yeni kule plakası, yuva, bina, kale, karakter, yazı, logo, sınır çizgisi, vinyet. Yeni şeritte oyun öğesi olmayacak, yalnız manzara. Çıktı: tek PNG, {TOPLAM_GEN}x{YUK} px, kenarda şeffaflık ya da beyaz bant yok.
```

Sonra: `python araclar/harita_genislet.py --birlestir ORJ YENI CIKTI --ex {EX} --feather 48 --hizala`; TABLO girdisinde `ex: {EX}` (yuva/yol/kale DEĞİŞMEZ).
## N261 (b) kod doğrulaması (node modeli; commit edilen N260 kodunun matematiği)

Bayraklar: `?bplus=0.8` (zoom tabanı) ve `?c1=1`. Aşağıda kodun yeni z0 ve cy kuralları modele işlendi; sayı = açılışta o maddeyi GEÇEN harita (34 içinde). Madde 2 ve 3 açılış görüntüsüne göre (dalga başı kamera turu bunları ayrıca gösterir, modelde yok).

| ekran | senaryo | madde 1 | madde 2 | madde 3 | 1+2+3 |
|---|---|---|---|---|---|
| 844x390 | Mevcut | 2 | 22 | 26 | 1 |
| 844x390 | B+ 0,8 | 20 | 26 | 32 | 15 |
| 844x390 | B+ 0,85 | 18 | 26 | 32 | 13 |
| 844x390 | B+ 0,8 + C1 | 25 | 26 | 32 | 17 |
| 844x390 | B+ 0,85 + C1 | 25 | 26 | 32 | 17 |
| 667x375 | Mevcut | 11 | 25 | 32 | 7 |
| 667x375 | B+ 0,8 | 25 | 27 | 32 | 18 |
| 667x375 | B+ 0,85 | 23 | 27 | 32 | 16 |
| 667x375 | B+ 0,8 + C1 | 29 | 28 | 32 | 22 |
| 667x375 | B+ 0,85 + C1 | 29 | 28 | 32 | 22 |
| 1050x450 | Mevcut | 0 | 22 | 25 | 0 |
| 1050x450 | B+ 0,8 | 17 | 25 | 32 | 11 |
| 1050x450 | B+ 0,85 | 16 | 25 | 32 | 10 |
| 1050x450 | B+ 0,8 + C1 | 21 | 26 | 32 | 15 |
| 1050x450 | B+ 0,85 + C1 | 19 | 26 | 32 | 13 |

DÜZELTME (önceki belge `n260_secenekler.md` bölüm D): "B+ + C1 -> 28/34, B+ + C2 -> 32/34" sayıları yalnız dikey sığma ölçütüydü (tablo 3). Kodun gerçek kuralıyla (x taşması, kafa/plaka bandı, ekran dışı dahil) açılışta madde 1 geçen: 844x390 B+0,8: 20, B+0,8+C1: 25; 1050x450 B+0,8: 17, +C1: 21; 667x375: 25 / 29. Doğru sayılar bu tablodadır. Not: B+ yalnız açılış kamerasını değiştirir; plakaların erişilebilir olduğu (alt hizalı) ama kafaların üst çubuğa girebildiği durumlar madde 1'i geçmez sayılır.
