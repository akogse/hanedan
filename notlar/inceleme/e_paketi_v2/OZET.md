# E paketi v2 OZET (3:2 tuval, birlestirme yontemi)

Eski `e-paketi` dali ZIP'leri GECERSIZ (goz testi RED). Bu dal: `e-paketi-v2`.

## Yontem
- ChatGPT yalniz 1536x1024 (3:2) uretir. Sablon yeni 3:2 tuvaldir, 1536x1024'e KUCULTULMUS verilir; onayli resim ortada kucuk durur, 4 yan bos.
- Orta pikseli-ozdes sarti YOK. Donus `araclar/e_birlestir.py` ile hizalanir (olcek+kayma, SIFT+RANSAC), ONAYLI ORIJINAL tam cozunurlukte ortaya geri konur, ChatGPT'den yalniz kenarlar alinir; dikis 32 px yumusak gecis.
- Kontroller: (a) hizalama hatasi <=1 px, (b) dikis renk/parlaklik farki (kanal max <=6), (c) dikis surekliligi + goz karesi (`*_dikis.jpg`). Kendi sinamasi: `e_birlestir.py --sentetik` (sahte donus: hiza 0.15 px, renk 0.03, hepsi_ok).
- Istem INGILIZCE ve tam (yon, isik, ufuk, kenara dayanan yapilar, YASAK listesi); Turkce ozet ayri dosya (`ozet_tr.txt`, ZIP'te `README_tr.txt`).
- Video ve maske yerinde; plaka/yol (dunya koordinati) DEGISMEZ. Yeni G = eski G + 2*pad; `vx = G.x + yan_dunya`, `vy = G.y + dikey_dunya`, `vw/vh = eski G`. TABLO onerisi (ex, ey) genislesme.json > TABLO_oneri.
- px-dunya: dunya = px * G.w_eski / onayli_genislik. Taban: B+ zoom 0.8, en genis ekranlar (844x390, 667x375, 1050x450, 1000x430, 2520x1080).

## Kapsam
Haric (yeni resim geliyor): stage8_tam (h08t), stage12_tam (h12t), stage14_donus (h14d_v2), stage5_donus, stage8_donus, stage9_donus, stage11_donus, stage16_donus.
`kizilay_tam` ve `stage99_tam` OYUNDA: TABLO'da harita_kizilay_tam / harita_stage99_tam var, tablo resimleri yuklu; stage 99 'Sonsuz Kusatma' bolumu ve Kizil Ay (id 199, `getHaritaAnahtari` -> harita_kizilay_tam) kullanimda. Ikisi de E alir.
Birlesik (duzeltme + E) ZIP: stage9_tam (h09), stage7_tam (s7), stage7_donus (s7d), stage14_tam (h14t); isaretli duzeltme resmi ayri dosya (`5_correction_marked.png`). stage5_tam: duzeltme YOK, standart E (kale alt HUD'u kodla cozuluyor).

## Tablo
| harita | onayli px | yeni tuval px | yan px | ust/alt px | eski G | yeni G | ex/ey oneri | ZIP |
|---|---|---|---|---|---|---|---|---|
| stage1_tam | 1918x1278 | 2448x1632 | 265 | 177 | 2877x1917 | 3672x2448 | 456.0/304.0 | teslim/e_paketi_v2/stage1_tam_e.zip |
| stage2_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage2_tam_e.zip |
| stage3_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage3_tam_e.zip |
| stage4_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage4_tam_e.zip |
| kizilay_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | teslim/e_paketi_v2/kizilay_tam_e.zip |
| stage10_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | teslim/e_paketi_v2/stage10_donus_e.zip |
| stage10_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage10_tam_e.zip |
| stage11_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage11_tam_e.zip |
| stage12_donus | 1916x1277 | 2448x1633 | 266 | 178 | 2874x1916 | 3672x2450 | 456.0/304.5 | teslim/e_paketi_v2/stage12_donus_e.zip |
| stage13_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | teslim/e_paketi_v2/stage13_donus_e.zip |
| stage13_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage13_tam_e.zip |
| stage14_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage14_tam_e_duzeltme.zip |
| stage15_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage15_donus_e.zip |
| stage15_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage15_tam_e.zip |
| stage16_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage16_tam_e.zip |
| stage1_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | teslim/e_paketi_v2/stage1_donus_e.zip |
| stage2_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | teslim/e_paketi_v2/stage2_donus_e.zip |
| stage3_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | teslim/e_paketi_v2/stage3_donus_e.zip |
| stage4_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage4_donus_e.zip |
| stage5_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage5_tam_e.zip |
| stage6_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage6_donus_e.zip |
| stage6_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage6_tam_e.zip |
| stage7_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage7_donus_e_duzeltme.zip |
| stage7_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage7_tam_e_duzeltme.zip |
| stage99_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | teslim/e_paketi_v2/stage99_tam_e.zip |
| stage9_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | teslim/e_paketi_v2/stage9_tam_e_duzeltme.zip |

## ZIP HAZIR grup 1
stage1_tam, stage2_tam, stage3_tam, stage4_tam (onizleme: `notlar/inceleme/e_paketi_v2/<harita>/sablon_onizleme.jpg`).
