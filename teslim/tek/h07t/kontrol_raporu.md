# N303 kontrol: stage7_tam (yuva deneme: C:\Users\User\AppData\Local\Temp\n306_yuva_h07t.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,1007)->(883,1045): 1608 br, ekran ici ~1212 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1758,1044)->(1805,64): 2128 br, ekran ici ~2128 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [1, 3, 4, 9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 1 cift [(6, 7, 51, 138)] |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(190,438) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h07t.json); F-yol sonu 6 px; dE yol(70 br geri)-F zemini 1.2 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 plaka [1, 2, 3] tasiyor; 1050x450 plaka [1, 2, 3] tasiyor |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 8 aday, ornek [(523, 831), (523, 855), (547, 831)] |
| 7. E kenar uzatma | ZIP_ONCESI | MOD ZIP ONCESI: E genisletme resim dondukten sonra (TABLO.genis_resim yok beklenen). Plan var: istemde EXTEND THE FRAME isi + 1_sablon.png + 2_kenar_referansi.png; SIFT kok testi (e_sablon_kok.py) ve 3:2/genis_resim kontrolu RESIM SONRASI (--e-modu=sonra). KARAR: inceleyen |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h07t] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 2356, 'yesil': 1640, 'turuncu': 2500}, kirmizi X 1 (hepsi eslesti + doldur), FORBIDDEN en sonda |
