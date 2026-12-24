# N303 kontrol: stage9_donus (yuva deneme: teslim/tek/h09d_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | plaka 8 < 9; korumasiz yol parcasi (-90,476)->(382,682): 736 br, ekran ici ~595 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); yigilma [(1, 7), (3, 4)]; menzil disi/yola uzak yuva [7]; gereksiz (dusuk kapsama/yol disi) [7]; bilgi: yedekli/ortusen aday [1, 2, 3, 4, 5, 6] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(869,541) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h09d.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 4.8 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.937, '667x375': 0.834, '1050x450': 0.937}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.989 olcek 0.7832 (beklenen 0.783) kayma [165.9, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h09d_onhazirlik] YESIL: istem 5 bolum, renk katmanlari {'mavi': 7933, 'turuncu': 2419}, kirmizi X 0 (hepsi eslesti + doldur), FORBIDDEN en sonda |
