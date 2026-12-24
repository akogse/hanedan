# N314/N315 avlu doluluk (araclar/n315_kilit.py hepsi; kural: ayak izi >=%90 boyali zemin icinde, zemin >=%60 dolu, F zemin sinirina <=20 br, kapiya <=150 br)
| harita | G once (kaleG) | G simdi | ic % | zemin dolu % | F-zemin sinir br | karar |
|---|---|---|---|---|---|---|
| h10t stage10_tam | 815 | 780 | 90 | 69 | 14 | TEMIZ (G kuculdu: avluda %90 sarti) |
| h10d stage10_donus | 940 | 920 | 91 | 73 | 10 | TEMIZ |
| h11t stage11_tam | 1030 | 1100 | 95 | 89 | 14 | TEMIZ (G buyutuldu; zemin genis) |
| h15t stage15_tam | 917 (kaleMax) | 1040 | 91 | 84 | 9 | TEMIZ |
| h04d stage4_donus | 600 | 880 | 90 | 74 | 9 | TEMIZ (G600 kale avlunun %28'ini kapsiyordu) |
| h07d, h09t | - | - | - | - | - | avlu bagli degil (hayalet/avlu istemi yok) |
| stage2_tam | 666 | - | 31 | 31 | 176 | BULGU (eski avlu poligonu, N316/4: yeniden olc) |
| stage3_tam | 645 | - | 88 | 56 | 70 | BULGU |
| stage4_tam | 665 | - | 87 | 69 | 61 | BULGU |
G ust sinirlari: h04d kisiti = avlu zemini sag kenara dayali ve ust duvar; yuva ortusmesi (1868,187) G_max 1259'da; HUD/ekran sinirlari calisma aninda n278KaleOlcek ile (3 ekranda G kuculur: h10d 844x390'da 907 gibi; sabit tablo G'si en buyuk degerdir).
Not: kaleGSabit (N299 hedefi) DEGISTIRILMEDI; kaleG = avluya sigan en buyuk G yazildi (kaleG=min(G_sabit,G_max) kuraliyla G_max burada boyali zemin %90 sarti).
