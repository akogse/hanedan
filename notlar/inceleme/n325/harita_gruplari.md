# N328(4) harita gruplari (ON SONUC, sablon halkasi; plaka/HUD/yol kosullari AYRI, bkz harita_tablosu.md)
Olcu: araclar/n325_tasma.py: eski boyali avlu poligonu (N270, git gecmisinden) kale takimi halkasi (sablon.py, kale G ve F serbest +-300 br) altinda en az ne kadar TASIYOR (br = dunya birimi; "tasan alan" = poligon alaninin halka disi orani). G780 / G946 (avlu_normal gercek olcusu) / G1100.
| harita | avlu bbox br | G780 | G946 | G1100 | grup |
|---|---|---|---|---|---|
| h10t stage10_tam | 356x318 | 0 br | 0 br | 0 br | A |
| h04d stage4_donus | 536x309 | 16 br %2 | 0 br | 0 br | A (G>=946) |
| h10d stage10_donus | 506x347 | 20 br %2 | 10 br %0 | 0 br | A (G~1100; G946'da 10 br tasar) |
| stage4_tam | 583x356 | 32 %6 | 0 | 0 | A (G>=946) |
| stage3_tam | 601x412 | 55 %11 | 6 %0 | 0 | A (G>=946, 6 br) |
| stage2_tam | 808x228 | 78 %15 | 28 %2 | 0 | A yalniz G1100; G946'da 28 br tasar |
| h15t stage15_tam | 498x412 | 68 %15 | 25 %2 | 14 %0 | sinirda: G1100'de bile 14 br tasar; B ya da C |
| h11t stage11_tam | 723x403 | 123 %24 | 80 %12 | 51 %8 | C adayi (en genis avlu; G1100'de bile 51 br) |
B (avlusuz onceki resim depoda mi): assets'te tablo_<k>.webp (duz) / _boyali / _e var; hepsinin ICINDE eski kucuk avlu boyali (N270 poligonu bunlardan cikarildi); git gecmisinde (c5dbffa8~1 h10t/h10d, a025586c~1 h11t/h15t, 24f40d6b~1 h04d, 9032ae80 stage2-4) yalniz avlulu surumler gorundu. AVLUSUZ surum BULUNAMADI (gozle her dosyaya bakilmadi: teslim/tek/<h>/1_resim.png, 11c1/11c2, genis_parcalar kaynagi taranmadi). Bu nedenle B bos; ek tarama yapilirsa guncellenir.
SINIRLAR: (1) tablo G ve F'yi SERBEST birakiyor; harita_tablosu.md'deki plaka/yol/HUD/ekran kosullariyla birlikte A'dan dusen harita olabilir (h10d, h11t, h15t, stage2-4 tam kosulla YOK cikti). (2) "A" = taşma yok demek, yeni takim eski avluyu ortuyor; yine de takimin kenarinin eski avlu cizgisinden DISARI cikan kismi tuval resmine gore gozle bakilmadi. (3) h11t tasmasi 51-123 br: eski avlu kalintisi takimin yanindan gorunur kalir -> yeniden uretim (C) gerekebilir.
Halka araci kol A'ya: araclar/n325_tablo.py (halka(F,G) fonksiyonu, sablon.py geometrisi).
