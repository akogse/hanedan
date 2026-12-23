# N258 madde 10: assert tablosu (G8h x mesafe SERT x bant SERT/UYARI)

G8h yalniz yol verisi olan kroki tasarimlarinda (spec). Mesafe SERT (N249) yalniz YENI/BOYANMAMIS krokilerde zorunlu; ONAYLI oyun TABLO ve ONAYLI RESIM geriye donuk degil (bilgi). Bant SERT = yalniz dikey T200 pay 40; UYARI = T316 + yasak alan (assert degil). Uretim: k5/assert_tablo.py

## A. Kroki tasarimlari (spec, boyanmamis/bekleyen)

| harita | yuva | G8h | mesafe SERT | bant SERT | bant UYARI |
|---|---|---|---|---|---|
| s1_tam | 12 | UYGUN | IHLAL 1-4(dy132<150), 1-7(dy132<136), 3-10(dy132<140) | SERT IHLAL 21:9 67.0px / 19,5:9 6.5px | UYARI T316 21:9 168.7px/19,5:9 100.9px; yasak - |
| s1_donus | 12 | UYGUN | IHLAL 1-5(dy132<136), 3-11(dy132<140), 5-8(dy132<140), 6-9(dy132<140) | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| s2_tam | 12 | UYGUN | IHLAL 1-4(dy132<136), 1-8(dy132<136), 3-7(dy132<145) | SERT IHLAL 21:9 35.5px / 19,5:9 OK | UYARI T316 21:9 137.2px/19,5:9 71.7px; yasak 2[buyu_] |
| s2_donus | 12 | UYGUN | IHLAL 1-3(dy132<150), 1-7(dy132<136), 2-12(dy132<136), 4-9(dy132<145) | SERT IHLAL 21:9 35.5px / 19,5:9 OK | UYARI T316 21:9 137.2px/19,5:9 71.7px; yasak - |
| s3_tam | 12 | UYGUN | IHLAL 10-11(dy132<145) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s3_donus | 12 | UYGUN | IHLAL 9-10(dy132<150) | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| s4_tam | 12 | UYGUN | IHLAL 1-5(dy132<140), 2-3(dy132<150) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s4_donus | 12 | UYGUN | IHLAL 1-5(dy132<140), 2-3(dy132<150) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s5_tam | 9 | UYGUN | IHLAL 7-9(dy132<140) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s5_donus | 9 | UYGUN | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s6_donus | 10 | UYGUN | UYGUN | SERT IHLAL 21:9 88.0px / 19,5:9 26.0px | UYARI T316 21:9 189.7px/19,5:9 120.4px; yasak - |
| s7_donus | 10 | UYGUN | IHLAL 9-10(dy132<150) | SERT IHLAL 21:9 88.0px / 19,5:9 26.0px | UYARI T316 21:9 189.7px/19,5:9 120.4px; yasak - |
| s8_tam | 9 | UYGUN | IHLAL 3-5(dy132<150) | SERT UYGUN | UYARI T316 21:9 11.2px/19,5:9 OK; yasak - |
| s8_donus | 8 | UYGUN | IHLAL 3-5(dy132<145) | SERT UYGUN | UYARI T316 21:9 11.2px/19,5:9 OK; yasak - |
| s9_tam | 11 | UYGUN | IHLAL 4-8(dy132<150) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s9_donus | 10 | UYGUN | UYGUN | SERT UYGUN | UYARI T316 21:9 95.2px/19,5:9 32.7px; yasak 2[buyu_] |
| s10_tam | 12 | UYGUN | IHLAL 1-4(dy132<140) | SERT UYGUN | UYARI T316 21:9 0.7px/19,5:9 OK; yasak - |
| s10_donus | 12 | UYGUN (g8h_engel muaf) | IHLAL 1-4(dy132<140) | SERT UYGUN | UYARI T316 21:9 0.7px/19,5:9 OK; yasak - |
| s11_tam | 11 | IHLAL 75 | UYGUN | SERT IHLAL 21:9 172.9px / 19,5:9 104.8px | UYARI T316 21:9 274.6px/19,5:9 199.2px; yasak 8[buyu_]; 9[buyu_] |
| s11_donus | 12 | UYGUN | UYGUN | SERT UYGUN | UYARI T316 21:9 95.2px/19,5:9 32.7px; yasak 2[buyu_] |
| s12_tam | 9 | UYGUN | IHLAL 2-7(dy144<145), 3-5(dy132<150), 4-8(dy144<150) | SERT UYGUN | UYARI T316 21:9 11.2px/19,5:9 OK; yasak - |
| s12_donus | 9 | UYGUN | IHLAL 2-7(dy144<145), 3-5(dy132<150), 4-8(dy144<150) | SERT UYGUN | UYARI T316 21:9 11.2px/19,5:9 OK; yasak - |
| s13_tam | 12 | UYGUN | IHLAL 1-3(dy132<145), 2-11(dy132<136), 5-9(dy132<136), 7-12(dy132<136) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s13_donus | 12 | UYGUN | IHLAL 1-8(dy132<136) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s14_tam | 12 | UYGUN | IHLAL 1-5(dy132<145), 2-6(dy132<140), 7-12(dy132<145), 11-12(dy132<150) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s14_donus | 11 | UYGUN | IHLAL 2-6(dy132<150), 2-9(dy144<150), 4-9(dy132<145) | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak 7[buyu_] |
| s15_tam | 12 | UYGUN (g8h_engel muaf) | IHLAL 10-12(dy132<145) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s15_donus | 9 | UYGUN | UYGUN | SERT UYGUN | UYARI T316 21:9 21.7px/19,5:9 OK; yasak - |
| s16_tam | 12 | UYGUN | IHLAL 1-9(dy132<140) | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| s16_donus | 12 | UYGUN | IHLAL 1-9(dy132<145) | SERT IHLAL 21:9 77.5px / 19,5:9 16.2px | UYARI T316 21:9 179.2px/19,5:9 110.7px; yasak 4[buyu_] |

## B. ONAYLI oyun TABLO (geriye donuk degil; G8h yok: yol verisi yok)

| harita | yuva | mesafe (bilgi) | bant SERT | bant UYARI |
|---|---|---|---|---|
| harita_stage1_donus | 12 | UYGUN | SERT UYGUN | UYARI T316 21:9 84.7px/19,5:9 22.9px; yasak 1[kahra]; 4[buyu_] |
| harita_stage1_tam | 12 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| harita_stage2_tam | 11 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| harita_stage3_tam | 13 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| harita_stage4_tam | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| harita_stage5_tam | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| harita_stage6_tam | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 21.7px/19,5:9 OK; yasak - |
| harita_stage7_tam | 19 | UYGUN | SERT IHLAL 21:9 67.0px / 19,5:9 6.5px | UYARI T316 21:9 168.7px/19,5:9 100.9px; yasak 1[kahra]; 7[buyu_]; 19[dalga] |
| harita_stage8_tam | 19 | UYGUN | SERT IHLAL 21:9 67.0px / 19,5:9 6.5px | UYARI T316 21:9 168.7px/19,5:9 100.9px; yasak 1[kahra]; 5[buyu_] |
| harita_stage2_donus | 11 | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| harita_stage3_donus | 13 | UYGUN | SERT UYGUN | UYARI T316 21:9 63.7px/19,5:9 3.4px; yasak - |
| harita_stage5_donus | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| harita_stage6_donus | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| harita_stage7_donus | 19 | UYGUN | SERT UYGUN | UYARI T316 21:9 74.2px/19,5:9 13.2px; yasak 2[kahra]; 5[buyu_] |
| harita_stage9_tam | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak - |
| harita_stage10_tam | 15 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak 6[buyu_] |
| harita_stage11_tam | 19 | UYGUN | SERT UYGUN | UYARI T316 21:9 84.7px/19,5:9 22.9px; yasak 9[buyu_] |
| harita_stage14_tam | 20 | UYGUN | SERT IHLAL 21:9 35.5px / 19,5:9 OK | UYARI T316 21:9 137.2px/19,5:9 71.7px; yasak 6[buyu_] |
| harita_stage15_tam | 20 | UYGUN | SERT IHLAL 21:9 77.5px / 19,5:9 16.2px | UYARI T316 21:9 179.2px/19,5:9 110.7px; yasak 5[buyu_]; 8[buyu_]; 10[buyu_]; 20[dalga] |
| harita_stage16_tam | 21 | UYGUN | SERT IHLAL 21:9 14.5px / 19,5:9 OK | UYARI T316 21:9 116.2px/19,5:9 52.2px; yasak 6[buyu_] |
| harita_stage9_donus | 17 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak 2[kahra] |
| harita_stage10_donus | 18 | UYGUN | SERT UYGUN | UYARI T316 21:9 53.2px/19,5:9 OK; yasak 5[buyu_] |
| harita_stage11_donus | 19 | UYGUN | SERT UYGUN | UYARI T316 21:9 32.2px/19,5:9 OK; yasak - |
| harita_stage12_donus | 20 | UYGUN | SERT IHLAL 21:9 88.0px / 19,5:9 26.0px | UYARI T316 21:9 189.7px/19,5:9 120.4px; yasak 1[kahra]; 4[buyu_]; 7[buyu_] |
| harita_stage15_donus | 20 | UYGUN | SERT IHLAL 21:9 98.5px / 19,5:9 35.8px | UYARI T316 21:9 200.2px/19,5:9 130.2px; yasak 2[kahra]; 6[buyu_]; 7[buyu_] |
| harita_stage16_donus | 21 | UYGUN | SERT IHLAL 21:9 98.5px / 19,5:9 35.8px | UYARI T316 21:9 200.2px/19,5:9 130.2px; yasak 1[kahra]; 6[buyu_] |
| harita_stage99_tam | 24 | UYGUN | SERT IHLAL 21:9 119.5px / 19,5:9 55.2px | UYARI T316 21:9 221.2px/19,5:9 149.7px; yasak 1[kahra]; 5[buyu_]; 8[buyu_]; 9[buyu_]; 23[dalga] |
| harita_kizilay_tam | 12 | UYGUN | SERT UYGUN | UYARI T316 21:9 OK/19,5:9 OK; yasak - |
| harita_stage4_donus | 17 | UYGUN | SERT IHLAL 21:9 119.5px / 19,5:9 55.2px | UYARI T316 21:9 221.2px/19,5:9 149.7px; yasak 6[buyu_]; 17[dalga] |
| harita_stage8_donus | 19 | UYGUN | SERT IHLAL 21:9 119.5px / 19,5:9 55.2px | UYARI T316 21:9 221.2px/19,5:9 149.7px; yasak 2[kahra]; 4[buyu_] |
| harita_stage12_tam | 20 | UYGUN | SERT IHLAL 21:9 67.0px / 19,5:9 6.5px | UYARI T316 21:9 168.7px/19,5:9 100.9px; yasak 6[buyu_]; 7[buyu_] |
| harita_stage13_tam | 19 | UYGUN | SERT UYGUN | UYARI T316 21:9 42.7px/19,5:9 OK; yasak - |
| harita_stage13_donus | 19 | UYGUN | SERT IHLAL 21:9 77.5px / 19,5:9 16.2px | UYARI T316 21:9 179.2px/19,5:9 110.7px; yasak 3[buyu_] |
| harita_stage14_donus | 20 | UYGUN | SERT IHLAL 21:9 67.0px / 19,5:9 6.5px | UYARI T316 21:9 168.7px/19,5:9 100.9px; yasak 8[buyu_] |

## C. Bekleyen resim v1 (plaka_resimden, zayif tespit: dunya = resim*1,875-288 / -432; spot = plaka merkezi - 24)

| harita | yuva | mesafe (bilgi) | bant SERT | bant UYARI |
|---|---|---|---|---|
| h08t_v1 | 9 | UYGUN | SERT IHLAL 21:9 184.1px / 19,5:9 115.3px | UYARI T316 21:9 285.8px/19,5:9 209.7px; yasak 6[buyu_] |
| h12t_v1 | 9 | UYGUN | SERT IHLAL 21:9 51.2px / 19,5:9 OK | UYARI T316 21:9 152.9px/19,5:9 86.3px; yasak - |
| h14d_v1 | 11 | UYGUN | SERT IHLAL 21:9 107.0px / 19,5:9 43.7px | UYARI T316 21:9 208.7px/19,5:9 138.1px; yasak 7[kahra]; 10[buyu_] |

Not: resim v1 tespiti zayif (min skor ~11-14); h08t, h12t, h14d duzeltme paketi resim kolundan (a)(b) bekleniyor. Onayli resim: h11_tam (TABLO stage11_tam satiri oyun verisi; resimden bagli veri kol-baglama-n250 resimden_s11_tam.json ayri).
