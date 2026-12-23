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
