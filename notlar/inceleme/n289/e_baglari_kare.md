# E bagli haritalar: gercek oyun karesi (844x390 / 667x375 / 1050x450) - kol C, N289/N292

Olcum: `araclar/n289_*` + `n249_w/n292_kare.py` (fresh sayfa/hucre, acilis karesi; tur sonrasi dahil max). G11 = gorunen alanin resim disi orani (%). B+ = n260Bant acik mi. HUD = yuva merkezi ust cubuk+20 px ustu / alt cubuk altinda. Dikis = E/orijinal sinirinda 3 noktadan (sol, sag, ust/parca) 100x100 kirpma x3 (JPEG, `notlar/inceleme/n292/yeni/<harita>_dikis.jpg`).
G11 kilidi (N292): `z0 = max(z0, W / G.w + 0.0005)` (n260K haritalarinda), `?g11kilit=0` kapatir. Onceki sapma: stage6_donus 844 %6,0 / 1050 %12,8; stage11_tam 1050 %5,3.

| harita | B+ | G11 % (844/667/1050) | HUD yuva | resim disi yuva | kale | dikis | hukum |
|---|---|---|---|---|---|---|---|
| stage6_donus | ACIK | 0 / 0 / 0 | - | - | resim ici | iz yok | TEMIZ (kilit sonrasi; onceki 6,0 / - / 12,8) |
| stage10_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage11_tam | ACIK | 0 / 0 / 0 | - | - | resim ici | iz yok | TEMIZ (kilit sonrasi; onceki 0 / - / 5,3) |
| stage15_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage16_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage10_donus | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage12_donus | ACIK | 0 / 0 / 0 | - | - | resim ici | parca cizgisi (x=419) gorunmuyor, plaka/yol surekli | TEMIZ |
| stage1_donus | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage2_donus | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage5_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage6_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage1_tam | ACIK | 0 / 0 / 0 | - | - | resim ici | parca cizgisi (x=419) gorunmuyor, plaka/yol surekli | TEMIZ |
| stage2_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage3_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage4_tam | ACIK | 0.02 / 0.02 / 0.02 | - | - | resim ici | iz yok | TEMIZ |
| stage3_donus | KAPALI | 0 / 0 / 0 | [10, 11, 12] | - | resim ici | yok | SORUN (E degil, onayli resim: yuva 10,12 / 1050 10,11,12 ust HUD altinda; resim sorunu) |

SAHNE OKUMASI: kirpmalarda E bandi (kenar 90-110 px) orijinal sahne ile ayni isik/doku dilinde devam ediyor (sis, kar, orman, kaya); dikis cizgisi, ton sicramasi ya da tekrar eden desen gozle gorulmedi. stage12_donus (2 parca, 4896x3266) ve stage1_tam birlesme cizgisi 844 karesinde (x~419) yolun ve plakalarin ustunden gecse de surekli. Sinir: 3 nokta/harita, JPEG q70 kirpma, her dikis 1:1 degil 3x buyutme; ince renk farki (1-2 seviye) gozle yakalanmaz, sayisal dikis olcumu yapilmadi.

Bedel (G11 kilidi): 6d ve 11t zoom 0,597/0,649 -> 0,636/0,686; yuva y araligi 844: 90-319 (HUD siniri 60/336), 1050: 81-366 (66/387): HUD'a girme yok, band sigiyor. Diger 13 haritada kilit zaten saglaniyordu (z degismedi).
