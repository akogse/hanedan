# N302 OZET: 32 bolum bot telemetrisi (dengeli strateji, tam yuva, tohum 0, normal)

## SAHNE OKUMASI

Bot gozuyle 32 bolumun 31/32'i dengeli stratejiyle geciliyor; oyun cogu haritada FAZLA yuva veriyor: 17 bolumde yuvalarin %70'inden fazlasi gerekli degil (min kule yuvanin %30'undan az). Eksik/zorlayan: sizan olan bolumler h10t, h10d, h13d, h15d. Hasarin %45'inden fazlasini kule degil kahraman+buyu yapan bolumler (kuleler gorece zayif): h01t, h02t, h01d, h03t, h04t, h04d, h05t, h06t, h05d, h06d, h07t, h07d, h10t, h13t, h14t, h15t, h15d. 'Olu yuva' = hasar payi <%2 olan yuva: ortalama 58% yuva isleve girmiyor. Min kule siniri botun dengeli stratejisinden: insan degil, zirhli strateji daha az kuleyle geciyor.

| bolum | harita | yuva | gecti | kale | sizan | en zor dalga | olu yuva | en iyi yuva payi % | kahraman+buyu % | korumasiz yol % | bitis altin | min kule normal | min kule zor | pay |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | h01t | 12 | evet | 20/20 | 0 | 0 | 10 | 88 | 75 | 97 | 16 | 1 | 1 | 11 |
| 2 | h02t | 12 | evet | 22/22 | 0 | 0 | 11 | 100 | 45 | 94 | 46 | 1 | 1 | 11 |
| 3 | h01d | 12 | evet | 22/22 | 0 | 0 | 9 | 51 | 49 | 80 | 56 | 1 | 1 | 11 |
| 4 | h02d | 12 | evet | 22/22 | 0 | 0 | 7 | 45 | 36 | 83 | 127 | 2 | 2 | 10 |
| 5 | h03t | 12 | evet | 27/27 | 0 | 0 | 10 | 83 | 65 | 84 | 59 | 1 | 1 | 11 |
| 6 | h04t | 12 | evet | 28/28 | 0 | 0 | 6 | 39 | 66 | 70 | 22 | 1 | >1 | 11 |
| 7 | h03d | 13 | evet | 28/28 | 0 | 0 | 6 | 29 | 35 | 0 | 18 | 2 | >2 | 11 |
| 8 | h04d | 12 | evet | 28/28 | 0 | 0 | 9 | 66 | 47 | 82 | 233 | 2 | 2 | 10 |
| 9 | h05t | 9 | evet | 29/29 | 0 | 0 | 6 | 48 | 60 | 92 | 2314 | 2 | >2 | 7 |
| 10 | h06t | 10 | evet | 29/29 | 0 | 0 | 2 | 37 | 48 | 33 | 1557 | 6 | >6 | 4 |
| 11 | h05d | 17 | evet | 29/29 | 0 | 0 | 10 | 37 | 67 | 56 | 656 | 3 | >3 | 14 |
| 12 | h06d | 10 | evet | 29/29 | 0 | 0 | 4 | 32 | 52 | 81 | 3020 | 4 | >4 | 6 |
| 13 | h07t | 11 | evet | 30/30 | 0 | 0 | 8 | 55 | 64 | 76 | 3628 | 2 | >2 | 9 |
| 14 | h08t | 19 | evet | 30/30 | 0 | 0 | 11 | 19 | 29 | 9 | 5 | 4 | >4 | 15 |
| 15 | h07d | 10 | evet | 33/33 | 0 | 0 | 5 | 38 | 45 | 75 | 3744 | 2 | 2 | 8 |
| 16 | h08d | 19 | evet | 33/33 | 0 | 0 | 10 | 24 | 31 | 5 | 127 | 5 | >5 | 14 |
| 17 | h09t | 11 | evet | 28/28 | 0 | 0 | 7 | 44 | 38 | 62 | 4640 | 5 | 5 | 6 |
| 18 | h10t | 11 | evet | 22/28 | 3 | 2 | 8 | 61 | 59 | 75 | 1612 | 5 | 5 | 6 |
| 19 | h09d | 17 | evet | 28/28 | 0 | 0 | 13 | 57 | 42 | 3 | 2063 | 2 | >2 | 15 |
| 20 | h10d | 12 | evet | 26/28 | 1 | 4 | 5 | 44 | 41 | 44 | 3788 | 6 | 6 | 6 |
| 21 | h11t | 11 | evet | 30/30 | 0 | 0 | 6 | 52 | 40 | 58 | 3673 | 2 | >2 | 9 |
| 22 | h12t | 20 | evet | 30/30 | 0 | 0 | 10 | 19 | 31 | 18 | 721 | 7 | 7 | 13 |
| 23 | h11d | 19 | evet | 30/30 | 0 | 0 | 14 | 45 | 44 | 23 | 1797 | 6 | >6 | 13 |
| 24 | h12d | 11 | evet | 30/30 | 0 | 0 | 3 | 23 | 34 | 41 | 7336 | 6 | >6 | 5 |
| 25 | h13t | 12 | evet | 32/32 | 0 | 0 | 10 | 95 | 67 | 89 | 7536 | 3 | >3 | 9 |
| 26 | h14t | 12 | evet | 32/32 | 0 | 0 | 9 | 57 | 46 | 38 | 8823 | 6 | >6 | 6 |
| 27 | h13d | 12 | evet | 20/32 | 4 | 13 | 3 | 25 | 35 | 46 | 9490 | 11 | >11 | 1 |
| 28 | h14d | 20 | evet | 32/32 | 0 | 0 | 8 | 15 | 14 | 5 | 5481 | 8 | >8 | 12 |
| 29 | h15t | 12 | evet | 34/34 | 0 | 0 | 8 | 65 | 55 | 60 | 8498 | 5 | >5 | 7 |
| 30 | h16t | 12 | evet | 34/34 | 0 | 0 | 5 | 38 | 36 | 39 | 19088 | 9 | >9 | 3 |
| 31 | h15d | 9 | HAYIR | 0/37 | 24 | 15 | 3 | 41 | 56 | 83 | 15916 | None | None | None |
| 32 | h16d | 21 | evet | 37/37 | 0 | 0 | 11 | 18 | 21 | 7 | 13469 | 13 | >13 | 8 |

Not: bolum 18 icin tam yuva = 11 (TABLO 12 eksi #1), veri h10t olcumunden. Ayrinti: harita basina notlar/inceleme/n302/<harita>.md, sema SEMA.md. Yontem: notlar/inceleme/n301/YONTEM.md.
