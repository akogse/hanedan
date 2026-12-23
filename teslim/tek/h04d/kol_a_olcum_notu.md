# KONTROL RAPORU h04d (stage4_donus)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | once {'yol_ge1': 52.4, 'yol_ge2': 34.8, 'yol_ge4': 13.7, 'min_plaka': 2.7, 'n': 12, 'menzil_disi': [11]} -> sonra {'yol_ge1': 83.9, 'yol_ge2': 67.9, 'yol_ge4': 6.2, 'min_plaka': 7.7, 'n': 12, 'menzil_disi': []} |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [(8, 10, 4, 152)] sonra [(2, 5, 25, 163)] |
| 3 avlu + hayalet (N299) | YESIL | avlu genisletme gerekmiyor (G700 yeterli) ya da istemde ikinci is; sabit hayalet bu harita icin gerekmiyor |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi 3_duzeltme_isaretli.png; 2x kirpma 4_kopru_ayagi_2x.png; F = avlu.json kapi dis noktasi |
| 5 bant ve HUD | YESIL | bant once {'21:9': (False, 72.4), '19,5:9': (False, 11.5)} sonra {'21:9': (False, 38.3), '19,5:9': (False, 0)} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | 1_sablon.png + 2_kenar_referansi.png, E_sablon_kok SIFT assert N294 ZIP uretiminde gecti |
| 8 tek istem + isaretli | YESIL | istem.txt (EN) FORBIDDEN sona yakin, OUTPUT FILE NAME son; 3_duzeltme_isaretli.png kirmizi X / yesil daire / turuncu F |

Oncekinden fark: Bu harita daha once kullaniciya verilmedi (birlesik-2/avlu-4 grup ZIP'i iptal); N298 maddesi + N300 kontrolu eklendi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 5, istemde "repaint that plate pad as plain ground" cümlesi 5 -> YESIL


YESIL ENGEL USTU: istem temizletiyor (inceleyen onayi bekler): G1=river-bank rocks; G2=river-bank rocks; G3=river-bank rocks and stones; G5=river-bank rocks and stones
