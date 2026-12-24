# N303 kontrol: stage7_donus

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,1034)->(815,1039): 1480 br, ekran ici ~1093 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1265,1056)->(1806,64): 2896 br, ekran ici ~2896 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (379,724)->(-25,398): 888 br, ekran ici ~833 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (382,724)->(-27,400): 888 br, ekran ici ~829 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); menzil disi/yola uzak yuva [6]; gereksiz (dusuk kapsama/yol disi) [6, 9]; bilgi: yedekli/ortusen aday [1, 4, 5] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(180,418) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h07d.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 2.4 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 plaka [1, 2, 3] tasiyor; 1050x450 plaka [1, 2, 3] tasiyor |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 23 aday, ornek [(523, 831), (523, 855), (547, 855)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.987 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [../../../../n303zip_jucz86b0/h07d] KIRMIZI: N327: "YOUR ARTISTIC JUDGEMENT" bolumu yok / ZIP icerigi yalniz ChatGPT girdileri (png/jpg + istem.txt) |
