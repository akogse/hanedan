# G_HEDEF tablosu (N288)

G_hedef = kalenin AVLU SINIRSIZ cikabilecegi en buyuk G (ust HUD +8 px, sol/sag kenar, alt HUD; 844x390 ve 1050x450 acilis kamerasi, ikisinin dar olani). G_max = avlu siniri (resim kolu kale_sinir.kaleMax, >=%60 kurali, arama tavani 1000). AVLU GENISLETME = G_max < 0,9 x G_hedef.
F (ayak): TABLO baglisinda TABLO konumu, degilse avlu poligonu merkezi (n270_tablo_bagla kurali). Ekran sutunu: 844 / 1050 ayri G_hedef.

| harita | G_hedef (bagli kural) | 844 / 1050 | G_max | G_max/G_hedef | AVLU GENISLET | F kaynagi |
|---|---|---|---|---|---|---|
| kizilay_tam | 470 (ust) | 530 / 470 | 1000 (meydan: tavan 1000) | 2.13 | hayir | poligon merkezi |
| stage10_donus | 940 (ust) | 985 / 940 | 680 | 0.72 | EVET | TABLO F |
| stage10_tam | 815 (ust) | 865 / 815 | 500 | 0.61 | EVET | poligon merkezi |
| stage11_tam | 1030 (ust) | 1040 / 1030 | 840 | 0.82 | EVET | poligon merkezi |
| stage12_donus | 935 (ust) | 980 / 935 | 1000 (meydan: tavan 1000) | 1.07 | hayir | poligon merkezi |
| stage13_donus | YOK (G=300 bile sigmiyor: F ust/kenar/plaka sinirinda) | - | 360 | - | EVET (konum/avlu) | poligon merkezi |
| stage13_tam | YOK (G=300 bile sigmiyor: F ust/kenar/plaka sinirinda) | - | 380 | - | EVET (konum/avlu) | poligon merkezi |
| stage14_tam | 640 (sag) | 640 / - | 900 | 1.41 | hayir | poligon merkezi |
| stage15_donus | 300 (sag) | - / 300 | 440 | 1.47 | hayir | poligon merkezi |
| stage15_tam | 960 (ust) | 1010 / 960 | 800 | 0.83 | EVET | poligon merkezi |
| stage16_tam | 980 (sag) | 980 / 985 | 1000 (meydan: tavan 1000) | 1.02 | hayir | poligon merkezi |
| stage1_donus | 980 (ust) | 1025 / 980 | 1000 (meydan: tavan 1000) | 1.02 | hayir | poligon merkezi |
| stage1_tam | 960 (ust) | 1005 / 960 | 1000 (meydan: tavan 1000) | 1.04 | hayir | poligon merkezi |
| stage2_donus | 415 (ust) | 465 / 415 | 700 | 1.69 | hayir | poligon merkezi |
| stage2_tam | 685 (ust) | 730 / 685 | 500 | 0.73 | EVET | TABLO F |
| stage3_donus | 760 (sag) | 760 / 765 | 1000 (meydan: tavan 1000) | 1.32 | hayir | poligon merkezi |
| stage3_tam | 860 (ust) | 905 / 860 | 760 | 0.88 | EVET | TABLO F |
| stage4_donus | 595 (sag) | 595 / 600 | 640 | 1.08 | hayir | TABLO F |
| stage4_tam | 760 (ust) | 805 / 760 | 700 | 0.92 | hayir | TABLO F |
| stage5_tam | 1195 (ust) | 1250 / 1195 | 680 | 0.57 | EVET | poligon merkezi |
| stage6_donus | 975 (ust) | 975 / 985 | 380 | 0.39 | EVET | poligon merkezi |
| stage6_tam | 930 (ust) | 980 / 930 | 480 | 0.52 | EVET | poligon merkezi |
| stage7_donus | 490 (ust) | 490 / 500 | 660 | 1.35 | hayir | poligon merkezi |
| stage7_tam | 490 (ust) | 490 / 500 | 660 | 1.35 | hayir | poligon merkezi |
| stage99_tam | 340 (ust) | 340 / - | 1000 (meydan: tavan 1000) | 2.94 | hayir | poligon merkezi |
| stage9_tam | 885 (alt) | 990 / 885 | 1000 | 1.13 | hayir | poligon merkezi |

## Notlar / sinirlar
- F (ayak) bagli olmayan avlu haritalarda avlu poligonu merkezinden TAHMIN (n270_tablo_bagla kurali), nihai el ayari degil; G_hedef ust sinir bilgisi. TABLO F baglilarda (stage2, 3, 4t, 4d, 10d) gercek konum.
- 'YOK (G=300 bile sigmiyor)': F ust cubuga/yasak alana cok yakin (stage13_tam/donus: avlu harita ustunde) ya da kale kutusu yuva plakasiyla ortusur (stage99: 8 nolu plaka (yeni konum 1888,850 kale disi; ek: 22 maden plakasi kale kutusunda)). Konum/avlu duzeltmesi gerekir.
- meydan (avlu yok): kale F = TABLO ankraj; G_max = arama tavani 1000; kizilay G_hedef 470 (ust HUD; yuva 12 kale kutusunda degil).
- stage4_tam oran 0,92 (>=0,9: genisletme gerekmez); stage2_tam 0,87 ve stage3_tam 0,88: esikte, genisletme EVET (kucuk).
- Kamera: 844x390 ve 1050x450 acilis kamerasi gercek oyundan (n249_w/n288_kamera.py -> kamera_b.json); 667x375 alinmadi (daha genis tolerans).
- N289: TABLO F artik yeni dx/dy (s2 -43/47, s4d -83/161, s10d -216/42): G_hedef s2 575->685, s4d 455->595, s10d 800->940; G_max resim kolunun kale_sinir.kaleMax'i (optimum ankrajla, ayak izi >=%60) - kendi kale_ara kaleMax'im (>=%97 taban, gercek ayak) 685/615/842: iki olcu farkli, uzlasma gerek.
