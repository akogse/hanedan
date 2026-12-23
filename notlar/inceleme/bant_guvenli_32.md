# Bant-guvenli taramasi (N257): gercek kule boyu 372 (tepe = y-316), taban = y, pay 40 px (toplam), yasak alanlar

Model: acilis kamerasi UST hizali, en iyi y0 (tepe pay/2 icinde). Mantiksal tuval 1080 yuksek; MENU_UST 110, MENU_ALT 150; 21:9 (2520 genis, zoom 0,875) ve 19,5:9 (2340, zoom 0,8125). Yasak alanlar (kaynak/oyun.js): kahraman portresi x10..296 y789..1072; buyu dugmeleri x301..775 y909..1067; dalga dugmesi (O-527..O-37) x 928..1048. Kule govdesi x+-60. Taban=yuva y (n255 kalibrasyonu).
Dikey asim px: yalniz span (en alt - en ust + 316) izin verilenden (menu araligi - pay) buyukse. Yasak: yuva no [alan].

| kaynak | harita | yuva | y aralik | 21:9 asan px | 19,5:9 asan px | yasak alan (21:9) | yasak alan (19,5:9) |
|---|---|---|---|---|---|---|---|
| kroki-spec | s1_tam | 12 | 99..867 | 168.7 | 100.9 | - | - |
| kroki-spec | s1_donus | 12 | 231..867 | 53.2 | OK | - | - |
| kroki-spec | s2_tam | 12 | 99..831 | 137.2 | 71.7 | - | - |
| kroki-spec | s2_donus | 12 | 99..831 | 137.2 | 71.7 | - | - |
| kroki-spec | s3_tam | 12 | 207..747 | OK | OK | - | - |
| kroki-spec | s3_donus | 12 | 111..747 | 53.2 | OK | - | - |
| kroki-spec | s4_tam | 12 | 155..719 | OK | OK | - | - |
| kroki-spec | s4_donus | 12 | 155..719 | OK | OK | - | - |
| kroki-spec | s5_tam | 9 | 239..743 | OK | OK | - | - |
| kroki-spec | s5_donus | 9 | 231..759 | OK | OK | - | - |
| kroki-spec | s6_donus | 10 | 75..867 | 189.7 | 120.4 | 9[buyu_dugmeleri] | - |
| kroki-spec | s7_donus | 10 | 39..831 | 189.7 | 120.4 | - | - |
| kroki-spec | s8_tam | 9 | 155..743 | 11.2 | OK | 6[buyu_dugmeleri] | - |
| kroki-spec | s8_donus | 8 | 155..743 | 11.2 | OK | 7[buyu_dugmeleri] | - |
| kroki-spec | s9_tam | 11 | 239..743 | OK | OK | - | - |
| kroki-spec | s9_donus | 11 | 135..867 | 137.2 | 71.7 | 2[buyu_dugmeleri] | 2[buyu_dugmeleri] |
| kroki-spec | s10_tam | 12 | 155..731 | 0.7 | OK | - | - |
| kroki-spec | s10_donus | 12 | 155..731 | 0.7 | OK | - | - |
| kroki-spec | s11_tam | 11 | -55..834 | 274.6 | 199.2 | 8[buyu_dugmeleri], 9[buyu_dugmeleri] | 9[buyu_dugmeleri] |
| kroki-spec | s11_donus | 12 | 63..819 | 158.2 | 91.2 | 2[buyu_dugmeleri] | 2[buyu_dugmeleri] |
| kroki-spec | s12_tam | 9 | 155..743 | 11.2 | OK | - | - |
| kroki-spec | s12_donus | 9 | 155..743 | 11.2 | OK | - | - |
| kroki-spec | s13_tam | 12 | 315..867 | OK | OK | - | - |
| kroki-spec | s13_donus | 12 | 303..867 | OK | OK | - | - |
| kroki-spec | s14_tam | 12 | 179..743 | OK | OK | - | - |
| kroki-spec | s14_donus | 11 | 231..867 | 53.2 | OK | 7[buyu_dugmeleri] | 7[buyu_dugmeleri] |
| kroki-spec | s15_tam | 12 | 179..743 | OK | OK | - | - |
| kroki-spec | s15_donus | 9 | 87..687 | 21.7 | OK | - | - |
| kroki-spec | s16_tam | 12 | 179..743 | OK | OK | - | - |
| kroki-spec | s16_donus | 12 | 39..819 | 179.2 | 110.7 | 8[buyu_dugmeleri] | 4[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage1_donus | 12 | 342..1014 | 84.7 | 22.9 | - | 4[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage1_tam | 12 | 197..833 | 53.2 | OK | 4[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage2_tam | 11 | 322..958 | 53.2 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage3_tam | 13 | 284..920 | 53.2 | OK | 3[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage4_tam | 17 | 326..890 | OK | OK | 5[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage5_tam | 17 | 528..1164 | 53.2 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage6_tam | 17 | 178..778 | 21.7 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage7_tam | 19 | 238..1006 | 168.7 | 100.9 | 1[kahraman_portresi], 5[buyu_dugmeleri] | 1[kahraman_portresi], 7[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage8_tam | 19 | 331..1099 | 168.7 | 100.9 | 1[kahraman_portresi], 5[buyu_dugmeleri] | 5[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage2_donus | 11 | 428..908 | OK | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage3_donus | 13 | 440..1088 | 63.7 | 3.4 | 3[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage5_donus | 17 | 367..883 | OK | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage6_donus | 17 | 141..621 | OK | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage7_donus | 19 | 258..918 | 74.2 | 13.2 | 5[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage9_tam | 17 | 405..1041 | 53.2 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage10_tam | 15 | 313..949 | 53.2 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage11_tam | 19 | 265..937 | 84.7 | 22.9 | 4[buyu_dugmeleri] | 9[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage14_tam | 20 | 380..1112 | 137.2 | 71.7 | - | 6[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage15_tam | 20 | 188..968 | 179.2 | 110.7 | 5[buyu_dugmeleri], 20[dalga_baslat_dugmesi] | 5[buyu_dugmeleri], 8[buyu_dugmeleri], 20[dalga_baslat_dugmesi] |
| ONAYLI TABLO (oyun) | harita_stage16_tam | 21 | 357..1065 | 116.2 | 52.2 | 6[buyu_dugmeleri] | 6[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage9_donus | 17 | 297..933 | 53.2 | OK | 4[buyu_dugmeleri] | - |
| ONAYLI TABLO (oyun) | harita_stage10_donus | 18 | 395..1031 | 53.2 | OK | - | 5[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage11_donus | 19 | 446..1058 | 32.2 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage12_donus | 20 | 130..922 | 189.7 | 120.4 | 1[kahraman_portresi], 4[buyu_dugmeleri], 7[buyu_dugmeleri] | 7[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage15_donus | 20 | 344..1148 | 200.2 | 130.2 | 6[buyu_dugmeleri] | 2[kahraman_portresi], 6[buyu_dugmeleri], 7[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage16_donus | 21 | 300..1104 | 200.2 | 130.2 | 1[kahraman_portresi], 3[buyu_dugmeleri] | 6[buyu_dugmeleri], 7[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage99_tam | 24 | 251..1079 | 221.2 | 149.7 | 5[buyu_dugmeleri], 8[buyu_dugmeleri] | 5[buyu_dugmeleri], 8[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_kizilay_tam | 12 | 484..1012 | OK | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage4_donus | 17 | 175..1003 | 221.2 | 149.7 | - | 17[dalga_baslat_dugmesi] |
| ONAYLI TABLO (oyun) | harita_stage8_donus | 19 | 188..1016 | 221.2 | 149.7 | 2[kahraman_portresi], 4[buyu_dugmeleri] | 2[kahraman_portresi] |
| ONAYLI TABLO (oyun) | harita_stage12_tam | 20 | 214..982 | 168.7 | 100.9 | 3[buyu_dugmeleri], 6[buyu_dugmeleri] | 7[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage13_tam | 19 | 445..1069 | 42.7 | OK | - | - |
| ONAYLI TABLO (oyun) | harita_stage13_donus | 19 | 404..1184 | 179.2 | 110.7 | 2[buyu_dugmeleri], 3[buyu_dugmeleri] | 3[buyu_dugmeleri] |
| ONAYLI TABLO (oyun) | harita_stage14_donus | 20 | 279..1047 | 168.7 | 100.9 | - | 8[buyu_dugmeleri] |

IHLALLI kroki-spec: 19 / 30

IHLALLI ONAYLI TABLO (oyun): 30 / 34
