# Bant-guvenli taramasi (N255): 21:9 ve 19,5:9 acilis kamerasi, MENU_UST 110 / MENU_ALT 150, kule gorseli plaka y-120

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
| s6_donus | 10 | 75..867 | OK | OK | 6: [1759, 867] |
| s7_tam | - | yuva dosyasi yok | | | |
| s7_donus | 10 | 39..831 | OK | OK | 5: [1135, 831] |
| s8_tam | 9 | 155..743 | OK | OK | 2: [1047, 743] |
| s8_donus | 8 | 155..743 | OK | OK | 1: [1575, 743] |
| s9_tam | 11 | 239..743 | OK | OK | 1: [1347, 743] |
| s9_donus | 11 | 135..867 | OK | OK | 7: [1663, 867] |
| s10_tam | 12 | 155..731 | OK | OK | 6: [1383, 731] |
| s10_donus | 12 | 155..731 | OK | OK | 6: [1383, 731] |
| s11_tam | 11 | -55..834 | 62.9 | OK | 11: [1750, 834] |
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
| s16_donus | 8 | 39..759 | OK | OK | 7: [703, 759] |

IHLALLI: 1 yuva takimi.

## Yontem ve varsayimlar
- Oyun-ici olcum (ust_guvenli_olc.py, alt_yuva_bandi.md) ile ayni geometri: mantiksal tuval 1080 yuksek; 21:9 zoom 0,875, 19,5:9 zoom 0,8125 (W/G.w, G.w=2880); acilis kamerasi UST hizali (alan ust y0 ekranda MENU_UST=110); kule gorseli tepe = plaka y - 120 (n249 olcumu yok, kolun varsayimi); plaka (spot) y <= MENU_ALT sinirinda (H-150). Kalibrasyon: h11 plaka (1750,834) alan[0]=-330 ile -198 mantiksal px (alt_yuva_bandi.md) tutuyor.
- Kamera y0 serbestse (binder alan[0] = en ust yuva - 120 secer) toplam tasma kamera yerinden bagimsizdir (alt_yuva_bandi: 'kamerayi bant ortasina almak ise yaramaz'): olcum EN IYI y0 icin yapilir; asan px >0 ise hicbir kamerayla duzelmez, yuvalar yukari alinmali. Muafiyet yok.
- Harita_paket entegrasyonu: `olc()` ihlal satiri 'BANT (N255)', `olcum.json` `bant_guvenli`, `zip_yap` assert'i; tarama `harita_paket.py --bant`.

## Sonuc
- Kroki yuvalariyla (resimsiz) 31 takimdan yalniz **s11_tam** ihlalli: 21:9'da 62,9 mantiksal px (en alt yuva 11 (1750,834), en ust yuva (252,-55)); bu takim onayli resimden (plaka_resimden) alindi, resim degistirilemez: yukari-cekme karari inceleyende (yuva 11'i ~63 px = 72 birim yukari al).
- s9d, s5d, s8d, s11d ve s16d (8 yuva) BANT temiz; s9d/s5d/s11d ZIP'leri assert'le yeniden uretildi.

## Bekleyen resimler (gelen/bekleyen/, plaka_resimden.py ile resimden olculdu; guven dusuk: kilavuz sapmasi buyuk)
| resim | en uygun n plaka y aralik | 21:9 asan px | 19,5:9 asan px | not |
|---|---|---|---|---|
| h08t_v1 (harita08_tam_v1) | 86..987 | **73,4** | 9,6 | en alt 3 plaka y ~982-987 (730,987 civari); tespit zayif (en dusuk skor 14, kilavuz sapma medyan 122 px): gozle dogrulanmali |
| h12t_v1 (harita12_tam_v1) | 78..828 | temiz | temiz | tespit makul (sapma medyan 25 px) |
| h14d_v1 (harita14_donus_v1) | 39..852 | temiz | temiz | tespit zayif (sapma medyan 119 px, 14 donus v1'de plakalar kilavuzdan farkli yerde); bant temiz olsa da bu resim ayrica G8h nedeniyle reddedildi |
