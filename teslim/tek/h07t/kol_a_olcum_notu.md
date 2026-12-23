# KONTROL RAPORU h07t (stage7_tam)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | once {'yol_ge1': 51.9, 'yol_ge2': 24.1, 'yol_ge4': 1.0, 'min_plaka': 0.0, 'n': 11, 'menzil_disi': [6]} -> sonra {'yol_ge1': 57.6, 'yol_ge2': 27.0, 'yol_ge4': 2.7, 'min_plaka': 6.8, 'n': 11, 'menzil_disi': []} |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [] sonra [(6, 7, 51, 138)] |
| 3 avlu + hayalet (N299) | YESIL | avlu genisletme gerekmiyor (G700 yeterli) ya da istemde ikinci is; sabit hayalet bu harita icin gerekmiyor |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi 3_duzeltme_isaretli.png; 2x kirpma 4_kopru_ayagi_2x.png; F = avlu.json kapi dis noktasi |
| 5 bant ve HUD | YESIL | bant once {'21:9': (False, 349.8), '19,5:9': (False, 269.1)} sonra {'21:9': (False, 162.6), '19,5:9': (False, 95.2)} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | 1_sablon.png + 2_kenar_referansi.png, E_sablon_kok SIFT assert N294 ZIP uretiminde gecti |
| 8 tek istem + isaretli | YESIL | istem.txt (EN) FORBIDDEN sona yakin, OUTPUT FILE NAME son; 3_duzeltme_isaretli.png kirmizi X / yesil daire / turuncu F |

Oncekinden fark: Birlesik-1 ZIP'i kullaniciya VERILMISTI: bu ZIP ayni yuva/yesil/E isleri + YENI: BRIDGE FOOT TRANSITION maddesi (N298) + turuncu F cercevesi, N300 SERT/UYARI kontrolu. Yuva/yesil/E degismedi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 4, istemde "repaint that plate pad as plain ground" cümlesi 4 -> YESIL


YESIL ENGEL USTU: istem temizletiyor (inceleyen onayi bekler): G2=small rocks and stumps; G3=broken timber and rocks; G4=rocks and broken timber debris
