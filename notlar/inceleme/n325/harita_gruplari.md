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
B (avlusuz onceki resim) ARAMA SONUCU (kucuk resimlere gozle bakildi, tam boy degil):
- h11t stage11_tam: YOK. tablo_stage11_tam.webp (duz) baska/erken bir kompozisyon (plaka/yol farkli, sag tarafta avlu yok ama bu onayli harita DEGIL, yol/plaka dogru degil: kullanilamaz); _boyali ve a025586c~1 _e: sagda tas plazali eski avlu VAR.
- h15t stage15_tam: YOK. a025586c~1 _e ve _boyali: sagda alcak duvarli avlu VAR; duz tablo_stage15_tam.webp erken kompozisyon.
- h10d stage10_donus: YOK. 3775518d _e (= c5dbffa8~1, ayni dosya): sagda duvarli tas daire avlu VAR. (Kol D'nin 'yama oncesi resim' bu avlulu resimdir.)
- h10t, h04d, stage2-4_tam: bakilmadi (bu turda); git gecmisinde yalniz avlulu surumler listelendi.
Sonuc: B grubu BOS gorunuyor; h11t ve h15t (ve h10d G946) C.
SINIRLAR: (1) tablo G ve F'yi SERBEST birakiyor; harita_tablosu.md'deki plaka/yol/HUD/ekran kosullariyla birlikte A'dan dusen harita olabilir (h10d, h11t, h15t, stage2-4 tam kosulla YOK cikti). (2) "A" = taşma yok demek, yeni takim eski avluyu ortuyor; yine de takimin kenarinin eski avlu cizgisinden DISARI cikan kismi tuval resmine gore gozle bakilmadi. (3) h11t tasmasi 51-123 br: eski avlu kalintisi takimin yanindan gorunur kalir -> yeniden uretim (C) gerekebilir.
Halka araci kol A'ya: araclar/n325_tablo.py (halka(F,G) fonksiyonu, sablon.py geometrisi).
