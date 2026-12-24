# N303 kontrol: stage13_donus

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-292,18)->(306,77): 824 br, ekran ici ~421 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (-287,1026)->(744,1020): 1392 br, ekran ici ~1004 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); gereksiz (dusuk kapsama/yol disi) [5]; bilgi: yedekli/ortusen aday [1, 2, 4, 9, 10, 11, 12] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 2 cift [(3, 9, 31, 159), (6, 11, 12, 154)] |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1173,391) tol 25 px (ko10/notlar/inceleme/n299/kopru_ayagi/h13d.json); F-yol sonu 25 px; dE: resim/yol sonu yok (olculmedi) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.703, '1050x450': 0.796}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.977 olcek 0.7827 (beklenen 0.783) kayma [166.8, 191.4]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [ko10/teslim/tek/h13d] KIRMIZI: turuncu katmanin 156 px F/rampa dikdortgeninin (1053,351)-(1213,431) DISINDA (turuncu YALNIZ F/rampa) / N327: LOCKED listesinde eksik kalem: ['castle', 'file name'] (harita istemi) |
