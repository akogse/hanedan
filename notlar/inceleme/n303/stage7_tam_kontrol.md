# N303 kontrol: stage7_tam

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,1007)->(883,1045): 1608 br, ekran ici ~1212 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1758,1044)->(1805,64): 2128 br, ekran ici ~2128 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (163,719)->(-17,483): 504 br, ekran ici ~456 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); gereksiz (dusuk kapsama/yol disi) [6]; bilgi: yedekli/ortusen aday [1, 3, 4, 9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(190,438) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h07t.json); F-yol sonu 6 px; dE yol(70 br geri)-F zemini 1.2 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 plaka [1, 2, 3] tasiyor; 1050x450 plaka [1, 2, 3] tasiyor |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 8 aday, ornek [(523, 831), (523, 855), (547, 831)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.984 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h07t] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 9408, 'yesil': 6577, 'turuncu': 2500}, kirmizi X 4 (hepsi eslesti + doldur), FORBIDDEN en sonda |
