# Bant-guvenli taramasi (N255): 21:9 ve 19,5:9 acilis kamerasi, MENU_UST 110 / MENU_ALT 150, kule gorseli plaka y-120, +40 px guvenlik payi (N256)

Her yuva takimi icin en iyi UST hizali kamera (y0 = en ust plaka y - 120) bile en alt plakayi menu bandina sokuyorsa IHLAL. Asan px = mantiksal px (1080 yuksek tuval). Yuva dosyalari: mevcut kroki yuvalari (kroki asamasi, resim yok).

| harita | yuva | y aralik | 21:9 asan px | 19,5:9 asan px | en alt yuva (no, x, y) |
|---|---|---|---|---|---|
| s1_tam | 12 | 99..867 | OK | OK | 6: [907, 867] |
| s1_donus | 12 | 231..867 | OK | OK | 7: [907, 867] |
| s2_tam | 12 | 99..831 | OK | OK | 10: [1747, 831] |
| s2_donus | 12 | 99..831 | OK | OK | 10: [1747, 831] |
| s3_tam | 12 | 207..747 | OK | OK | 4: [1075, 747] |
| s3_donus | 12 | 111..747 | OK | OK | 2: [871, 747] |
| s4_tam | 12 | 155..719 | OK | OK | 10: [1359, 719] |
| s4_donus | 12 | 155..719 | OK | OK | 10: [1359, 719] |
| s5_tam | 9 | 239..743 | OK | OK | 4: [639, 743] |
| s5_donus | 9 | 231..759 | OK | OK | 9: [655, 759] |
| s6_tam | - | yuva dosyasi yok | | | |
| s6_donus | 10 | 75..867 | 18.0 | OK | 6: [1759, 867] |
| s7_tam | - | yuva dosyasi yok | | | |
| s7_donus | 10 | 39..831 | 18.0 | OK | 5: [1135, 831] |
| s8_tam | 9 | 155..743 | OK | OK | 2: [1047, 743] |
| s8_donus | 8 | 155..743 | OK | OK | 1: [1575, 743] |
| s9_tam | 11 | 239..743 | OK | OK | 1: [1347, 743] |
| s9_donus | 11 | 135..867 | OK | OK | 7: [1663, 867] |
| s10_tam | 12 | 155..731 | OK | OK | 6: [1383, 731] |
| s10_donus | 12 | 155..731 | OK | OK | 6: [1383, 731] |
| s11_tam | 11 | -55..834 | 102.9 | 39.8 | 11: [1750, 834] |
| s11_donus | 12 | 111..867 | OK | OK | 7: [655, 867] |
| s12_tam | 9 | 155..743 | OK | OK | 2: [1299, 743] |
| s12_donus | 9 | 155..743 | OK | OK | 2: [1299, 743] |
| s13_tam | 12 | 315..867 | OK | OK | 10: [1111, 867] |
| s13_donus | 12 | 303..867 | OK | OK | 7: [1699, 867] |
| s14_tam | 12 | 179..743 | OK | OK | 2: [747, 743] |
| s14_donus | 11 | 231..867 | OK | OK | 11: [979, 867] |
| s15_tam | 12 | 179..743 | OK | OK | 2: [1107, 743] |
| s15_donus | 9 | 87..687 | OK | OK | 1: [1075, 687] |
| s16_tam | 12 | 179..743 | OK | OK | 7: [1383, 743] |
| s16_donus | 12 | 39..819 | 7.5 | OK | 7: [1207, 819] |

IHLALLI: 4 yuva takimi.

## N256 eki (+40 px guvenlik payi)
Payla ihlalli: s6_donus 18.0 px (21:9), s7_donus 18.0 px (21:9), s11_tam 102.9 px (21:9) / 39.8 (19,5:9; yuva 11 [1750,834], payasiz 62.9), s16_donus (deneme: yuva 7 [1207,819]) 7.5 px.
Temiz: s5d, s8d, s9d, s11d ve diger tum yuva dosyalari. Mevcut ZIP'ler (s5d, s9d, s11d) payla temiz. s6d/s7d ZIP degil (kroki yuva dosyasi), duzeltme: en alt yuva ~20 birim yukari.
Resim kapisi: `harita_paket.py --bant-resim <ad> <yuva.json>` (cikis 1 = ihlal).
