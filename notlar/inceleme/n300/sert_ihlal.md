# N300: kule ust uste (N249) SERT ihlal listesi (kol B)

SAHNE OKUMASI: oyuncu "kuleler birbirini kapatiyor" diyor. SERT kural (|dx|<60 icin dikey >=150-24*dx/60, ust kule ~%50 gorunur) yalniz h01t (4 cift) ve h01d (2 cift) icinde ihlal ediliyor; ZIP-siz/ikinci uretim listesindeki diger haritalarda SERT ihlal YOK. Ama UYARI esigi (|dx|<80, dikey >=180-54*dx/80, ust kule >=%58 gorunur) cok haritada asiliyor, h10t B (kullanicinin begendigi) icinde de: kullanicinin gordugu orttusme SERT esigin ALTINDA kalan %40-50 kapanmadir. Karar inceleyende: SERT esigi 150->180 mi (SERT=UYARI) yoksa tasima yalniz SERT icin mi.

Veri: TABLO yuva koordinatlari = origin/n270-avlu 1a8d2a10 (kaynak/oyun.js); kural = araclar/harita_paket.py kule_komsu_olc (SERT dy0=150/dxe=60, UYARI 180/80). Ust kule gorunen orani = N249 olcumu (dy=126 %46,5; 150 %50,5; 180 %59; 225 %66; dy=372 %100) + dx telafisi (dx=60 icin +%13,5); yaklasik. Kule sprite en uzun 372 birim.
KODLA COZULEBILIR MI (yalniz not): geometri sorunu; dokunma dogrulugu N249 duzeltmesiyle var, derinlik siralamasi (alttaki kule onde) degismez, gorunen oran konumdan gelir; sprite kucultme/saydamlik cozum degil. Kesin cozum konum tasimasi.
Onerilen yer: en yakin gecerli yer (<=450 birim; N294 mantigi: band + B+ 3 ekran dikey 0/264,9, TABLO yasak poligon, kale 260 br, yola 70-150 br, SERT+UYARI komsuluk yok, yalniz o yuvanin korudugu yol hucrelerinin >=%80 i korunur). Harita bazinda iki yuvadan dusuk kapsamali olan tasinir.

## Ozet (34 harita)

| harita | kategori | yuva | SERT cift | UYARI cift | tasinan yuva | cozulemeyen cift |
|---|---|---|---|---|---|---|
| h01d | TEMIZ | 12 | 2 | 2 | 4 | 0 |
| h01t | TEMIZ | 12 | 4 | 0 | 4 | 0 |
| h02d | TEMIZ | 12 | 0 | 1 | 1 | 0 |
| h02t | TEMIZ | 12 | 0 | 1 | 1 | 0 |
| h99 | KOD-YALNIZ | 22 | 0 | 0 | 0 | 0 |
| kizilay | KOD-YALNIZ | 12 | 0 | 0 | 0 | 0 |
| h04t | YALNIZ AVLU (opsiyonel) | 12 | 0 | 1 | 1 | 0 |
| h10d | YALNIZ AVLU | 12 | 0 | 1 | 1 | 0 |
| h10t | YALNIZ AVLU (B secildi) | 12 | 0 | 1 | 1 | 0 |
| h11t | YALNIZ AVLU (avlu-4 girisi, haric) | 11 | 0 | 0 | 0 | 0 |
| h15t | YALNIZ AVLU | 12 | 0 | 1 | 1 | 0 |
| h03t | IKINCI URETIM | 12 | 0 | 0 | 0 | 0 |
| h05t | IKINCI URETIM | 9 | 0 | 1 | 1 | 0 |
| h06d | IKINCI URETIM | 10 | 0 | 0 | 0 | 0 |
| h06t | IKINCI URETIM | 10 | 0 | 0 | 0 | 0 |
| h12d | IKINCI URETIM | 11 | 0 | 0 | 0 | 0 |
| h16t | IKINCI URETIM | 12 | 0 | 0 | 0 | 0 |
| h03d | ILK URETIM (birlesik) | 13 | 0 | 0 | 0 | 0 |
| h04d | ILK URETIM (E_grup5) | 12 | 0 | 1 | 1 | 0 |
| h07d | ILK URETIM (birlesik) | 10 | 0 | 0 | 0 | 0 |
| h07t | ILK URETIM (birlesik) | 11 | 0 | 0 | 0 | 0 |
| h09t | ILK URETIM (birlesik) | 11 | 0 | 0 | 0 | 0 |
| h13d | ILK URETIM (E_grup6) | 12 | 0 | 2 | 2 | 0 |
| h13t | ILK URETIM (E_grup6) | 12 | 0 | 1 | 1 | 0 |
| h14t | ILK URETIM (birlesik) | 12 | 0 | 0 | 0 | 0 |
| h15d | ILK URETIM (E_grup5) | 9 | 0 | 0 | 0 | 0 |
| h05d | YENI RESIM BEKLIYOR | 17 | 0 | 1 | 0 | 1 |
| h08d | YENI RESIM BEKLIYOR | 19 | 0 | 0 | 0 | 0 |
| h08t | YENI RESIM BEKLIYOR | 19 | 0 | 2 | 1 | 1 |
| h09d | YENI RESIM BEKLIYOR | 17 | 0 | 0 | 0 | 0 |
| h11d | YENI RESIM BEKLIYOR | 19 | 0 | 0 | 0 | 0 |
| h12t | YENI RESIM BEKLIYOR | 20 | 0 | 1 | 1 | 0 |
| h14d | YENI RESIM BEKLIYOR | 20 | 0 | 4 | 2 | 2 |
| h16d | YENI RESIM BEKLIYOR | 21 | 0 | 0 | 0 | 0 |

Toplam SERT ihlal: 6 cift (h01d:2, h01t:4); toplam UYARI cift: 21 (15 harita); cozulemeyen: 4.

## Cift ayrintilari

### h01d (TEMIZ) - harita_stage1_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| SERT | 8/3 | 47 | 126 | %57 | %43 | 8 | 8: (805,506) -> (799,476) |
| SERT | 7/4 | 24 | 127 | %52 | %48 | 4 | 4: (1623,706) -> (1591,728) |
| UYARI | 6/5 | 27 | 141 | %55 | %45 | 5 | 5: (1163,510) -> (1087,512) |
| UYARI | 11/6 | 33 | 137 | %56 | %44 | 11 | 11: (1223,232) -> (1249,224) |

### h01t (TEMIZ) - harita_stage1_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| SERT | 1/3 | 46 | 126 | %57 | %43 | 1 | 1: (806,512) -> (817,494) |
| SERT | 7/6 | 28 | 131 | %54 | %46 | 6 | 6: (1624,716) -> (1591,728) |
| SERT | 9/8 | 22 | 139 | %54 | %46 | 8 | 8: (1184,514) -> (1267,530) |
| SERT | 10/9 | 14 | 135 | %51 | %49 | 10 | 10: (1220,240) -> (1249,224) |

### h02d (TEMIZ) - harita_stage2_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 2/5 | 57 | 140 | %62 | %38 | 5 | 5: (1520,586) -> (1555,584) |

### h02t (TEMIZ) - harita_stage2_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 3/7 | 17 | 154 | %55 | %45 | 7 | 7: (1049,806) -> (997,800) |

### h04t (YALNIZ AVLU (opsiyonel)) - harita_stage4_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 7/3 | 6 | 150 | %52 | %48 | 7 | 7: (1000,538) -> (889,548) |

### h10d (YALNIZ AVLU) - harita_stage10_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 11/9 | 54 | 129 | %59 | %41 | 9 | 9: (1131,393) -> (1177,386) |

### h10t (YALNIZ AVLU (B secildi)) - harita_stage10_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 4/1 | 53 | 131 | %59 | %41 | 1 | 1: (1124,397) -> (1177,404) |

### h15t (YALNIZ AVLU) - harita_stage15_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 6/7 | 0 | 178 | %58 | %42 | 7 | 7: (1758,526) -> (1681,512) |

### h05t (IKINCI URETIM) - harita_stage5_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 6/9 | 28 | 161 | %60 | %40 | 9 | 9: (790,667) -> (781,800) |

### h04d (ILK URETIM (E_grup5)) - harita_stage4_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 8/10 | 4 | 152 | %52 | %48 | 8 | 8: (1002,538) -> (889,566) |

### h13d (ILK URETIM (E_grup6)) - harita_stage13_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 3/9 | 31 | 159 | %60 | %40 | 9 | 9: (544,408) -> (745,530) |
| UYARI | 11/6 | 12 | 154 | %54 | %46 | 11 | 11: (1341,680) -> (1285,674) |

### h13t (ILK URETIM (E_grup6)) - harita_stage13_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 1/3 | 6 | 154 | %53 | %47 | 1 | 1: (1347,680) -> (1267,674) |

### h05d (YENI RESIM BEKLIYOR) - harita_stage5_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 7/6 | 12 | 168 | %58 | %42 | - | cozulemedi (gecerli yer yok) |

### h08t (YENI RESIM BEKLIYOR) - harita_stage8_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 15/16 | 0 | 168 | %56 | %44 | 16 | 16: (1506,1075) -> (1645,728) |
| UYARI | 17/18 | 12 | 168 | %58 | %42 | - | cozulemedi (gecerli yer yok) |

### h12t (YENI RESIM BEKLIYOR) - harita_stage12_tam

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 9/8 | 17 | 156 | %56 | %44 | 9 | 9: (762,370) -> (673,368) |

### h14d (YENI RESIM BEKLIYOR) - harita_stage14_donus

| tip | cift (ust no/alt no) | dx | dy | ust kule gorunen | kapali | tasinacak | eski -> onerilen yer |
|---|---|---|---|---|---|---|---|
| UYARI | 6/7 | 0 | 156 | %52 | %48 | 7 | 7: (750,819) -> (781,836) |
| UYARI | 10/9 | 24 | 156 | %58 | %42 | - | cozulemedi (gecerli yer yok) |
| UYARI | 13/12 | 7 | 156 | %54 | %46 | 12 | 12: (1110,831) -> (1069,836) |
| UYARI | 14/15 | 12 | 156 | %55 | %45 | - | cozulemedi (gecerli yer yok) |

