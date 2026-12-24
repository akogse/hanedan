# N303 kontrol: stage15_donus

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,-79)->(526,-53): 1096 br, ekran ici ~708 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1947,471)->(2075,406): 200 br, ekran ici ~200 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1461,1516)->(1621,625): 1240 br, ekran ici ~1240 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1949,471)->(2077,406): 200 br, ekran ici ~200 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [4, 5] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1231,465) tol 25 px (ko10/notlar/inceleme/n299/kopru_ayagi/h15d.json); F-yol sonu 35 px; dE yol(70 br geri)-F zemini 2.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.667, '1050x450': 0.779}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 152 aday, ornek [(643, 135), (667, 111), (667, 135)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.978 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h15d] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 6975, 'yesil': 4935, 'sari': 3013, 'turuncu': 2507}, kirmizi X 3 (hepsi eslesti + doldur), FORBIDDEN en sonda |
