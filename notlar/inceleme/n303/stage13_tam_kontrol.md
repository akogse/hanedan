# N303 kontrol: stage13_tam

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,49)->(286,78): 776 br, ekran ici ~386 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [1, 4, 5, 6, 7, 8, 9, 10, 11, 12] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 1 cift [(1, 3, 6, 154)] |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | OLCULEMEDI | n298 onbellegi yok: araclar/n298_koprü_ayagi.py ile (tarayici, RAM<%85) uretilmeli |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.667, '1050x450': 0.785}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 2 aday, ornek [(1363, 519), (1387, 543)] |
| 7. E kenar uzatma | KIRMIZI | TABLO.genis_resim yok/0 (E bagli degil) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [ko10/teslim/tek/h13t] KIRMIZI: sozluk disi renk: cam gobegi katman 585 px (avlu cizgisi SARI olmali) / istem avlu cizgisini turuncu/cyan diye tanimliyor; SARI ince cizgi olmali / turuncu katmanin 419 px F/rampa dikdortgeninin (1010,482)-(1170,562) DISINDA (turuncu YALNIZ F/rampa) / TASK 2 is diyor, listelenen is 3 (numarali 2 + REMOVE/ADD/BRIDGE FOOT paragraflari) |
