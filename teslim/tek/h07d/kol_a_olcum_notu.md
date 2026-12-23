# KONTROL RAPORU h07d (stage7_donus)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | once {'yol_ge1': 55.5, 'yol_ge2': 29.5, 'yol_ge4': 0.0, 'min_plaka': 0.0, 'n': 10, 'menzil_disi': [6]} -> sonra {'yol_ge1': 63.3, 'yol_ge2': 32.7, 'yol_ge4': 2.1, 'min_plaka': 5.9, 'n': 10, 'menzil_disi': []} |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [] sonra [] |
| 3 avlu + hayalet (N299) | YESIL | avlu genisletme gerekmiyor (G700 yeterli) ya da istemde ikinci is; sabit hayalet bu harita icin gerekmiyor |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi 3_duzeltme_isaretli.png; 2x kirpma 4_kopru_ayagi_2x.png; F = avlu.json kapi dis noktasi |
| 5 bant ve HUD | YESIL | bant once {'21:9': (False, 348.1), '19,5:9': (False, 267.5)} sonra {'21:9': (False, 148.6), '19,5:9': (False, 82.2)} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | 1_sablon.png + 2_kenar_referansi.png, E_sablon_kok SIFT assert N294 ZIP uretiminde gecti |
| 8 tek istem + isaretli | YESIL | istem.txt (EN) FORBIDDEN sona yakin, OUTPUT FILE NAME son; 3_duzeltme_isaretli.png kirmizi X / yesil daire / turuncu F |

Oncekinden fark: Birlesik-1 ZIP'i kullaniciya VERILMISTI: bu ZIP ayni yuva/yesil/E isleri + YENI: BRIDGE FOOT TRANSITION maddesi (N298) + turuncu F cercevesi, N300 SERT/UYARI kontrolu. Yuva/yesil/E degismedi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 6, istemde "repaint that plate pad as plain ground" cümlesi 6 -> YESIL


YESIL ENGEL USTU: istem temizletiyor (inceleyen onayi bekler): G1=rock and ember debris; G5=rim of the green acid pool (the pool itself stays unchanged); G2=dirt road edge (the road course and width stay exactly as they are, clear only the roadside ground next to it)
