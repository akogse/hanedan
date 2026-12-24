# N303 kontrol: stage13_tam

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,49)->(286,78): 776 br, ekran ici ~386 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [1, 4, 5, 6, 7, 8, 9, 10, 11, 12] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 1 cift [(1, 3, 6, 154)] |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1142,494) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h13t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 5.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.667, '1050x450': 0.785}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 2 aday, ornek [(1363, 519), (1387, 543)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.979 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [ko10/teslim/tek/h13t] KIRMIZI: turuncu katmanin 169 px F/rampa dikdortgeninin (1022,454)-(1182,534) DISINDA (turuncu YALNIZ F/rampa) / N327: LOCKED listesinde eksik kalem: ['castle', 'file name'] (harita istemi) |
