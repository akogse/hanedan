# Kale G araligi (N277/N278)

kaleMax = ekrandan bagimsiz ust sinir (avlu ayak izi, yuva ortusmesi, G8g); ekrana bagli sinirlar calisma aninda (n278KaleOlcek).

| harita | kaleMax | kaleMin | su anki | sinirlayici |
|---|---|---|---|---|
| stage2_tam | 967 | 543 | 815 | ayak izi avlu disi |
| stage3_tam | 1037 | 543 | 514 | ayak izi avlu disi |
| stage4_tam | 829 | 578 | 547 | yuva ortusmesi |
| stage4_donus | 927 | 532 | 503 | ayak izi avlu disi |
| stage10_donus | 844 | 444 | 420 | ayak izi avlu disi |

## Calisma ani sonucu (n278KaleOlcek, F sabit; G = min(ust, sol, sag, alt, kaleMax); olcum: araclar/../n249_w/n278_olc.py)

| harita | 667x375 | 844x390 | 1050x450 | bagli kural | kaleMin |
|---|---|---|---|---|---|
| stage2_tam | 768 | 621 | 576 | ust HUD (+8 px) | 543 |
| stage3_tam | 914 | 906 | 861 | sag kenar (667), ust | 543 |
| stage4_tam | 829 (kaleMax) | 806 | 761 | ust | 578 |
| stage4_donus | 448 ALT | 456 ALT | 463 ALT | sag kenar | 532 |
| stage10_donus | 347 ALT | 265 ALT | 230 ALT | ust HUD | 444 |

stage2_tam ek ekranlar: 1024x768 786, 960x540 784, 812x375 619, 800x360 600, 840x360 568, 933x400 573, 1280x800 792 (hepsi ust HUD kurali).
ALT = kaleMin altinda: F (ankraj) sag kenara / ust cubuga cok yakin; cozum konumu (dx/dy) ya da avlu resmi: ayak izi avlu icinde kalacak sekilde F'yi asagi/sola almak (arama araci konum eksenini henuz gezmiyor).
