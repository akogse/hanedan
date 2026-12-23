# G10c sigma olcumu (N274): kale G 750-850

SAHNE OKUMASI: kale 440-545 iken oyuncu "kale ufak" diyor; G10c ile kale en uzun kulenin >=2 kati yukseklik, ~2,5 kati genislik olmali (G 750-850). Ama boyali avlular 360-700 dunya birimi genis, 170-390 derin; kale taban ayak izi G x 0.90 genis (G750 = 678, G850 = 768 birim).

Tanimlar: ayak izi = kale sprite alt %38 (taban) ve alt %65 (genis) alfa pikselleri; >=%60 avlu poligonunda; sprite tamami resim icinde (12 pay) ve kopru ayagi kapiya <=0,9 G. Yukseklik arka surun ustune tasabilir (kontrol edilmedi). G_max = tum kosullari saglayan en buyuk G (20 adim). "E sonrasi" = resme her yanda +399 (yatay) / +266 (dikey) dunya birimi E genisletme payi (stage2-4 degerleri) eklenmis sinirlar. Resim siniri kale sag/alt kenarlari icin ana kisit: kale sprite kopru ayaginin sagina 0,885 G, altina 0,085 G uzanir.

| harita | avlu ic genislik | derinlik | G_max simdi | G_max E sonrasi | G750 (simdi/E) | G850 (simdi/E) | cakisan yuva G750/G850 (E) | durum | onerilen |
|---|---|---|---|---|---|---|---|---|---|
| kizilay_tam | - | - | 960 | 1000 | sigar/sigar | sigar/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage10_donus | 469 | 298 | 680 | 680 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 680) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage10_tam | 375 | 228 | 500 | 500 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 500) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage11_tam | 638 | 390 | 720 | 840 | sigmaz/sigar | sigmaz/sigmaz | 0/0 | G750 sigar, G850 sigmaz (E sonrasi) | G750 kullan |
| stage12_donus | - | - | 1000 | 1000 | sigar/sigar | sigar/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage13_donus | 431 | 200 | 500 | 500 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 500) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage13_tam | 431 | 199 | 500 | 500 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 500) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage14_tam | 712 | 367 | 780 | 880 | sigar/sigar | sigmaz/sigar | 0/0 | sigar (E sonrasi) | E genisletme sonrasi G850 sigar |
| stage15_donus | 431 | 182 | 400 | 440 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 440) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage15_tam | 488 | 386 | 540 | 780 | sigmaz/sigar | sigmaz/sigmaz | 0/0 | G750 sigar, G850 sigmaz (E sonrasi) | G750 kullan |
| stage16_tam | - | - | 880 | 1000 | sigar/sigar | sigar/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage1_donus | - | - | 820 | 1000 | sigar/sigar | sigmaz/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage1_tam | - | - | 900 | 1000 | sigar/sigar | sigar/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage2_donus | 619 | 317 | 640 | 680 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 680) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage2_tam | 574 | 220 | 460 | 500 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 500) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage3_donus | - | - | 880 | 1000 | sigar/sigar | sigar/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage3_tam | 574 | 324 | 600 | 740 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 740) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage4_donus | 562 | 241 | 540 | 640 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 640) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage4_tam | 611 | 256 | 580 | 700 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 700) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage5_tam | 619 | 238 | 680 | 680 | sigmaz/sigmaz | sigmaz/sigmaz | 1/1 | sigmaz (G_max 680) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage6_donus | 356 | 171 | 340 | 380 | sigmaz/sigmaz | sigmaz/sigmaz | 0/None | sigmaz (G_max 380) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage6_tam | 375 | 228 | 380 | 480 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 480) | avlu resim duzeltmesi (genislet/derinlestir) veya ic kale + meydan kompozisyonu |
| stage7_donus | 656 | 229 | 660 | 660 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 660) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage7_tam | 656 | 229 | 660 | 660 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 660) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |
| stage99_tam | - | - | 580 | 1000 | sigmaz/sigar | sigmaz/sigar | 0/0 | acik meydan | kale meydanda; G750-850 resim sinirina bagli: E sonrasi sigar |
| stage9_tam | 675 | 212 | 620 | 620 | sigmaz/sigmaz | sigmaz/sigmaz | 0/0 | sigmaz (G_max 620) | kale avlu disindaki meydani da kullanir (taban avluya %60, yukseklik sur ustu) ya da ic kale+meydan; avlu resim duzeltmesi gerekmez |

Yuva cakismasi: kale sprite alfa maskesi (G750/G850 ankraji; sigmayan haritalarda ayak izi oraninin en yuksek oldugu "en iyi caba" ankraji) ile yuva plakasi (yaricap 26 dunya) ornekleme noktalarinin kesisimi; 0 = kale kutusunda yuva yok, None = ankraj bulunamadi. N249 mesafe, G8c ve B+ bant kontrolleri bot gerektirir: BU TABLO YALNIZ GEOMETRI, yeni yuva yeri onerilmedi (cakisan yuva en cok 1: stage5_tam, stage16_tam).
Not: G_max simdi stage2_tam 460 (derinlik 220 dar), stage13/15d/6d 340-500; ayak izi poligonu (avlu zemini) dar oldugundan avlu icinde 750 sigmaz; yalniz stage14_tam, stage11_tam (E sonrasi), stage15_tam (E sonrasi) G750 sigar.

Ozet: 19 avlulu haritada E genisletme SONRASI G750 sigan: stage11_tam, stage14_tam, stage15_tam (G850: yalniz stage14_tam). Diger 16 avlu G750 sigmaz; G_max 340-740. 7 acik meydanin 6'si E sonrasi G850 sigar (stage99_tam simdi sigmaz). Ana kisit resim siniri ve dar avlu zemini: kale sag-alta 0,885 G / 0,085 G tasiyor.

## N277/N278: kaleMin / kaleMax (calisma-ani araligi) ve avlu+meydan

SAHNE OKUMASI: kale artik sabit boy degil; oyun her ekranda G'yi [kaleMin, kaleMax] icinde secer. Avlu icinde (G_max avlu) kale duvardan duvara; avlu +80 birim halkasi (meydan, yaklasik guvenli) ile G_max 660-1000 arasi. stage2_tam'de avlu disi dogrudan orman: halka sadece 80 birim, daha fazlasi guvenli degil. Acik meydanlarda ust sinir 1000 (arama tavani).

Kurallar: kaleMin = ayak izi genisligi (0,90 G) >= %50 avlu ic genisligi (acik meydan 440); kaleMax(avlu+meydan) = taban ve genis ayak izi >=%60 (avlu U meydan) icinde, ankraj icinde, sprite E sonrasi resim icinde (12 pay), kapi mesafesi <=0,9 G (avlu), yol koridoru (r 60) ve yuva elipsleri (115x53) meydandan cikarilmis. Meydan = avlu poligonu +80 (sol/sag/yukari, on sur alt sinirini asmaz) YAKLASIK; stage2/3/4_tam gozle bakildi, digerleri bakilmadi. Veri: avlu.json "kale_sinir" (avlu_poligon_ic, ayak_izi_oran_kural, meydan_poligonu, yasak{yol,yuva}, kenar_pay, kenar_kural, kaleMin, kaleMax, on_sur_maske_kapsama). Arac: araclar/n270_kale_sinir.py.

| harita | kaleMin | kaleMax (avlu+meydan) | G_max yalniz avlu (E sonrasi) | taban avluda (kaleMax) | cakisan yuva (kaleMax, alfa) |
|---|---|---|---|---|---|
| kizilay_tam | 440 | 1000 | None | 0.0 | [] |
| stage10_donus | 260 | 920 | 680 | 0.57 | [] |
| stage10_tam | 210 | 740 | 500 | 0.5 | [] |
| stage11_tam | 350 | 1000 | 840 | 0.71 | [] |
| stage12_donus | 440 | 1000 | None | 0.0 | [4] |
| stage13_donus | 240 | 760 | 500 | 0.58 | [] |
| stage13_tam | 240 | 740 | 500 | 0.59 | [] |
| stage14_tam | 390 | 1000 | 900 | 0.85 | [] |
| stage15_donus | 240 | 740 | 440 | 0.57 | [] |
| stage15_tam | 270 | 1000 | 800 | 0.62 | [] |
| stage16_tam | 440 | 1000 | None | 0.0 | [5] |
| stage1_donus | 440 | 1000 | None | 0.0 | [12] |
| stage1_tam | 440 | 1000 | None | 0.0 | [11] |
| stage2_donus | 340 | 980 | 700 | 0.68 | [] |
| stage2_tam | 320 | 820 | 500 | 0.64 | [] |
| stage3_donus | 440 | 1000 | None | 0.0 | [] |
| stage3_tam | 320 | 1000 | 760 | 0.6 | [] |
| stage4_donus | 310 | 920 | 640 | 0.6 | [] |
| stage4_tam | 340 | 980 | 700 | 0.66 | [] |
| stage5_tam | 340 | 920 | 680 | 0.71 | [7] |
| stage6_donus | 200 | 660 | 380 | 0.54 | [] |
| stage6_tam | 210 | 760 | 480 | 0.58 | [] |
| stage7_donus | 360 | 960 | 660 | 0.7 | [1, 4] |
| stage7_tam | 360 | 960 | 660 | 0.7 | [4] |
| stage99_tam | 440 | 1000 | None | 0.0 | [19, 22] |
| stage9_tam | 370 | 900 | 640 | 0.68 | [1] |

Notlar: (1) kaleMin 200-330 olan dar avlularda (stage6/10/13/15) formul bugunku 440'tan kucuk; 440 alt tavani istenirse kaleMin=min(440,kaleMax). (2) kaleMax 1000 = arama tavani (harici HUD siniri oyun-testi aracinda). (3) Ust HUD / dugme / portre yasak alani oyun-testi aracinda. (4) On sur maske kapsamasi (kale alfasinin opak maskeyle ortusme orani) kaleMax'ta %0-6: kale taban kismi sur arkasinda kaliyor, sur kaleyi ortmuyor (4 haritada olculdu: stage9_tam, 7_tam, 7_donus, 14_tam); diger haritalar avlu.json icinde. (5) Kenar kurali: ankraj + 0,885 G + 12 <= resim sagi (E sonrasi), ankraj - 0,115 G - 12 >= sol, ankraj + 0,085 G + 12 <= alt; ust serbest (arka sur). 21:9/2.33:1/katlanirda resim E payiyla yatay genisler, ankraj dunya sabiti: ek kisit yok.

## N281: kaleMax = YALNIZ avlu siniri; AVLU GENISLETME onerisi

Karar: avlu disi meydan KULLANILMAZ; "avlu+meydan" sutunu yalniz bilgi. kale_sinir.kaleMax = G_max_avlu (acik meydan haritalarinda meydan dikdortgeni). Avlu genisletme ihtiyaci: G_hedef icin ayak izi genisligi 0.90 G, derinligi ~0.33 G (alt %38 alfa); ayak izi tamami avluda olsun diye iki olcu de >= bu degerler, %60 kuralinda alt sinir %60 yani en az 0.54 G x 0.20 G.

| harita | avlu ic gen. | derinlik | G_max (avlu, E sonrasi) | G_hedef 815: gerekli ic gen./derinlik (tam) | G_hedef 815: genislet? | G_hedef 700: gerekli ic gen./derinlik | genislet? |
|---|---|---|---|---|---|---|---|
| stage10_donus | 469 | 298 | 680 | 736 / 272 | evet: +267 gen, +0 der | 632 / 233 | evet: +163 gen, +0 der |
| stage10_tam | 375 | 228 | 500 | 736 / 272 | evet: +361 gen, +44 der | 632 / 233 | evet: +257 gen, +5 der |
| stage11_tam | 638 | 390 | 840 | 736 / 272 | hayir | 632 / 233 | hayir |
| stage13_donus | 431 | 200 | 500 | 736 / 272 | evet: +305 gen, +72 der | 632 / 233 | evet: +201 gen, +33 der |
| stage13_tam | 431 | 199 | 500 | 736 / 272 | evet: +305 gen, +73 der | 632 / 233 | evet: +201 gen, +34 der |
| stage14_tam | 712 | 367 | 900 | 736 / 272 | hayir | 632 / 233 | hayir |
| stage15_donus | 431 | 182 | 440 | 736 / 272 | evet: +305 gen, +90 der | 632 / 233 | evet: +201 gen, +51 der |
| stage15_tam | 488 | 386 | 800 | 736 / 272 | evet: +248 gen, +0 der | 632 / 233 | hayir |
| stage2_donus | 619 | 317 | 700 | 736 / 272 | evet: +117 gen, +0 der | 632 / 233 | hayir |
| stage2_tam | 574 | 220 | 500 | 736 / 272 | evet: +162 gen, +52 der | 632 / 233 | evet: +58 gen, +13 der |
| stage3_tam | 574 | 324 | 760 | 736 / 272 | evet: +162 gen, +0 der | 632 / 233 | hayir |
| stage4_donus | 562 | 241 | 640 | 736 / 272 | evet: +174 gen, +31 der | 632 / 233 | evet: +70 gen, +0 der |
| stage4_tam | 611 | 256 | 700 | 736 / 272 | evet: +125 gen, +16 der | 632 / 233 | hayir |
| stage5_tam | 619 | 238 | 680 | 736 / 272 | evet: +117 gen, +34 der | 632 / 233 | evet: +13 gen, +0 der |
| stage6_donus | 356 | 171 | 380 | 736 / 272 | evet: +380 gen, +101 der | 632 / 233 | evet: +276 gen, +62 der |
| stage6_tam | 375 | 228 | 480 | 736 / 272 | evet: +361 gen, +44 der | 632 / 233 | evet: +257 gen, +5 der |
| stage7_donus | 656 | 229 | 660 | 736 / 272 | evet: +80 gen, +43 der | 632 / 233 | evet: +0 gen, +4 der |
| stage7_tam | 656 | 229 | 660 | 736 / 272 | evet: +80 gen, +43 der | 632 / 233 | evet: +0 gen, +4 der |
| stage9_tam | 675 | 212 | 640 | 736 / 272 | evet: +61 gen, +60 der | 632 / 233 | evet: +0 gen, +21 der |

Not: derinlik = avlu poligon alani / ic genislik (ortalama); gerekli olcu ayak izinin TAMAMI avluda olsun diye; yatay genisleme E genislemesine eklenir (resim kenari); dikey genisleme ustte arka sur ile sinirli. Duzeltme istemi: harita basina TEK istem (avlu genislet + yuva yeri).

## N289 poligon goz duzeltmesi (1:1 kirpma ile dogrulandi; yukaridaki satirlari BUNLAR gecersiz kilar)
Kontrol edilen avlu poligonlari: stage2_tam, 6_tam, 7_tam, 10_tam, 15_donus, 6_donus = ic zemin DOGRU (G_max degisti degil: stage2_tam 500, stage6_tam 480 gercek). Yanlis bulunanlar:
| harita | eski poligon | duzeltme | ic gen / derinlik (dunya) | kaleMin / G_max | G815 gerekli | G700 gerekli |
|---|---|---|---|---|---|---|
| stage9_tam | kapi/sur seridi (y 440-560 px) | ic zemin (sol kenardan sura, y 209-458 px) | 825 / 396 | 460 / 1000 (tavan) | genislet GEREKMEZ | GEREKMEZ |
| stage13_tam | sur ustu + dis zemin dahil (cok genis) | yalniz ic oval zemin | 356 / 125 | 200 / 380 | evet: +380 gen, +147 der | evet: +276 gen, +108 der |
| stage13_donus | ayni (-8,-104 kayik) | ayni duzeltme | 356 / 125 | 200 / 360 | evet: +380 gen, +147 der | evet: +276 gen, +108 der |

## N289 TEK OLCU (gecerli): G_max artik kol C kurali (taban >=%97 avlu U on sur kutusu, yuva ortusmesi, G8g; TABLO bagli 5 haritada kale_g.json). Eski %60 olcusu `kale_sinir.kaleMax_eski`. Yukaridaki G_max sutunlari ESKI.
