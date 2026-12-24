# N303 kontrol: stage9_tam

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,-101)->(333,-83): 840 br, ekran ici ~450 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (914,-91)->(1723,-85): 1088 br, ekran ici ~1088 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1295,685)->(1129,760): 256 br, ekran ici ~256 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); menzil disi/yola uzak yuva [3]; gereksiz (dusuk kapsama/yol disi) [3] |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(189,649) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h09t.json); F-yol sonu 16 px; dE yol(70 br geri)-F zemini 5.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 plaka [1, 2] tasiyor; 1050x450 plaka [1, 2] tasiyor |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.962 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [../../../../n303zip_h8sgexzp/h09t] KIRMIZI: N327: "YOUR ARTISTIC JUDGEMENT" bolumu yok / ZIP icerigi yalniz ChatGPT girdileri (png/jpg + istem.txt) |
