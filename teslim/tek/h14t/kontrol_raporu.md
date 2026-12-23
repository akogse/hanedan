# KONTROL RAPORU h14t (stage14_tam)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | once {'yol_ge1': 77.1, 'yol_ge2': 47.0, 'yol_ge4': 12.8, 'min_plaka': 0.0, 'n': 12, 'menzil_disi': [10]} -> sonra {'yol_ge1': 89.6, 'yol_ge2': 55.1, 'yol_ge4': 12.8, 'min_plaka': 7.5, 'n': 12, 'menzil_disi': []} |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [] sonra [] |
| 3 avlu + hayalet (N299) | YESIL | avlu genisletme gerekmiyor (G700 yeterli) ya da istemde ikinci is; sabit hayalet bu harita icin gerekmiyor |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi 3_duzeltme_isaretli.png; 2x kirpma 4_kopru_ayagi_2x.png; F = avlu.json kapi dis noktasi |
| 5 bant ve HUD | YESIL | bant once {'21:9': (False, 112.7), '19,5:9': (False, 48.9)} sonra {'21:9': (False, 112.7), '19,5:9': (False, 48.9)} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | 1_sablon.png + 2_kenar_referansi.png, E_sablon_kok SIFT assert N294 ZIP uretiminde gecti |
| 8 tek istem + isaretli | YESIL | istem.txt (EN) FORBIDDEN sona yakin, OUTPUT FILE NAME son; 3_duzeltme_isaretli.png kirmizi X / yesil daire / turuncu F |

Oncekinden fark: Bu harita daha once kullaniciya verilmedi (birlesik-2/avlu-4 grup ZIP'i iptal); N298 maddesi + N300 kontrolu eklendi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 1, istemde "repaint that plate pad as plain ground" cümlesi 1 -> YESIL
