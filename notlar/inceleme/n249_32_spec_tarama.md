# N249 kule-ust-uste taramasi (32 spec, harita_paket --n249)

Kural: SERT |dx|<60 ise |dy| >= 150-24*|dx|/60; UYARI |dx|<80 ise |dy| >= 180-54*|dx|/80; muafiyet spec `kule_komsu_muaf`. Onayli resimli haritalarin TABLO yuvalari bu dosyada YOK (oyun tablosu json verilmedi: `--n249 tablo.json`).
Yerlestirici (yakin_mi) artik SERT kurali da uygular.

## Bekleyen ZIP adaylari (ayri)

- harita_stage5_donus yuva 9 UYGUN [] | uyari(gorunurluk) 1 cift, tepe_tasma [1, 2, 3, 4, 5, 6]
- harita_stage8_donus yuva 8 IHLAL 1 cift [(3, 5, 12, 132, 145)] | uyari(gorunurluk) 0 cift, tepe_tasma [3, 5]
- harita_stage9_donus yuva 11 UYGUN [] | uyari(gorunurluk) 0 cift, tepe_tasma [4, 5, 8]
- harita_stage11_donus yuva 12 UYGUN [] | uyari(gorunurluk) 2 cift, tepe_tasma [5, 6, 8, 11]
- harita_stage16_donus yuva 12 IHLAL 1 cift [(1, 9, 12, 132, 145)] | uyari(gorunurluk) 0 cift, tepe_tasma [2, 3, 6, 10, 12]

Durum: s5d (547,641 yuva 7 nudge), s9d (zaten uygun) ve s11d (yuva yeniden yerlestirildi, yuva_y_max 825) --kontrol ve ZIP gecti (teslim/s5_donus.zip, s9_donus.zip, s11_donus.zip). s11d yuvalari DEGISTI: onceki bot kaniti gecersiz, bot yeniden gerekir (RAM sonrasi). s8d: yeni kuralda yerlestirici 7 yuva buluyor (min 8), mevcut 8 yuvada (3,5) dx12 dy132 gereken 145 ihlal; kule_komsu_muaf (3,5) ya da yuva_min 7 karari gerek. s16d: deneme yuvasi (1,9) ihlal.

## Tum tasarim yuva dosyalari (tam/donus, en siki: eksik = gereken_dy - dy)

- harita_stage1_tam yuva 12 IHLAL 3 cift [(1, 4, 0, 132, 150), (1, 7, 36, 132, 136), (3, 10, 24, 132, 140)] | uyari(gorunurluk) 0 cift, tepe_tasma [4, 8, 11]
- harita_stage1_donus yuva 12 IHLAL 4 cift [(1, 5, 36, 132, 136), (3, 11, 24, 132, 140), (5, 8, 24, 132, 140), (6, 9, 24, 132, 140)] | uyari(gorunurluk) 0 cift, tepe_tasma [6]
- harita_stage2_tam yuva 12 IHLAL 3 cift [(1, 4, 36, 132, 136), (1, 8, 36, 132, 136), (3, 7, 12, 132, 145)] | uyari(gorunurluk) 0 cift, tepe_tasma [11]
- harita_stage2_donus yuva 12 IHLAL 4 cift [(1, 3, 0, 132, 150), (1, 7, 36, 132, 136), (2, 12, 36, 132, 136), (4, 9, 12, 132, 145)] | uyari(gorunurluk) 0 cift, tepe_tasma [11]
- harita_stage3_tam yuva 12 IHLAL 1 cift [(10, 11, 12, 132, 145)] | uyari(gorunurluk) 1 cift, tepe_tasma [6]
- harita_stage3_donus yuva 12 IHLAL 1 cift [(9, 10, 0, 132, 150)] | uyari(gorunurluk) 0 cift, tepe_tasma [7, 9]
- harita_stage4_tam yuva 12 IHLAL 2 cift [(1, 5, 24, 132, 140), (2, 3, 0, 132, 150)] | uyari(gorunurluk) 1 cift, tepe_tasma [9, 11, 12]
- harita_stage4_donus yuva 12 IHLAL 2 cift [(1, 5, 24, 132, 140), (2, 3, 0, 132, 150)] | uyari(gorunurluk) 1 cift, tepe_tasma [9, 11, 12]
- harita_stage5_tam yuva 9 IHLAL 1 cift [(7, 9, 24, 132, 140)] | uyari(gorunurluk) 1 cift, tepe_tasma [1, 2, 3, 5]
- harita_stage6_donus yuva 10 UYGUN [] | uyari(gorunurluk) 0 cift, tepe_tasma [5, 8]
- harita_stage7_donus yuva 10 IHLAL 1 cift [(9, 10, 0, 132, 150)] | uyari(gorunurluk) 2 cift, tepe_tasma [4]
- harita_stage8_tam yuva 9 IHLAL 1 cift [(3, 5, 0, 132, 150)] | uyari(gorunurluk) 1 cift, tepe_tasma [3, 5]
- harita_stage9_tam yuva 11 IHLAL 1 cift [(4, 8, 0, 132, 150)] | uyari(gorunurluk) 0 cift, tepe_tasma [3, 6]
- harita_stage10_tam yuva 12 IHLAL 1 cift [(1, 4, 24, 132, 140)] | uyari(gorunurluk) 0 cift, tepe_tasma [8, 12]
- harita_stage10_donus yuva 12 IHLAL 1 cift [(1, 4, 24, 132, 140)] | uyari(gorunurluk) 0 cift, tepe_tasma [8, 12]
- harita_stage11_tam yuva 11 UYGUN [] | uyari(gorunurluk) 0 cift, tepe_tasma [1, 2, 3, 4, 5, 6]
- harita_stage12_tam yuva 9 IHLAL 3 cift [(2, 7, 12, 144, 145), (3, 5, 0, 132, 150), (4, 8, 0, 144, 150)] | uyari(gorunurluk) 2 cift, tepe_tasma [4, 6, 9]
- harita_stage12_donus yuva 9 IHLAL 3 cift [(2, 7, 12, 144, 145), (3, 5, 0, 132, 150), (4, 8, 0, 144, 150)] | uyari(gorunurluk) 2 cift, tepe_tasma [4, 6, 9]
- harita_stage13_tam yuva 12 IHLAL 4 cift [(1, 3, 12, 132, 145), (2, 11, 36, 132, 136), (5, 9, 36, 132, 136), (7, 12, 36, 132, 136)] | uyari(gorunurluk) 0 cift, tepe_tasma []
- harita_stage13_donus yuva 12 IHLAL 1 cift [(1, 8, 36, 132, 136)] | uyari(gorunurluk) 1 cift, tepe_tasma []
- harita_stage14_tam yuva 12 IHLAL 4 cift [(1, 5, 12, 132, 145), (2, 6, 24, 132, 140), (7, 12, 12, 132, 145), (11, 12, 0, 132, 150)] | uyari(gorunurluk) 2 cift, tepe_tasma [5, 10]
- harita_stage14_donus yuva 11 IHLAL 3 cift [(2, 6, 0, 132, 150), (2, 9, 0, 144, 150), (4, 9, 12, 132, 145)] | uyari(gorunurluk) 1 cift, tepe_tasma [6]
- harita_stage15_tam yuva 12 IHLAL 1 cift [(10, 12, 12, 132, 145)] | uyari(gorunurluk) 2 cift, tepe_tasma [6, 7, 9, 12]
- harita_stage15_donus yuva 9 UYGUN [] | uyari(gorunurluk) 0 cift, tepe_tasma [3, 5, 6, 8]
- harita_stage16_tam yuva 12 IHLAL 1 cift [(1, 9, 24, 132, 140)] | uyari(gorunurluk) 1 cift, tepe_tasma [2, 4, 8, 10]

## Paketleme tavani (rastgele 600 deneme, eski elips vs yeni kural; hafif, bot yok)
Dusenler: s1d 14->13, s1t/s2t 16->15, s10d 12->11, s11t/s11d 17->16, s12t/s12d 9->8 (min 9 siniri riskli), s13t 15->14, s14d 11->10, s15d 11->10, s8d 8 (yerlestirici 7 buldu). Digerleri ayni. Tavan 9-12 aralikli haritalarin cogunda dusmez; s12 (9->8) ve s8d sorunlu.
