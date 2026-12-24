# N303 kontrol: stage14_tam (yuva deneme: teslim/tek/h14t_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-54,-432)->(27,-25): 592 br, ekran ici ~197 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (97,730)->(381,821): 488 br, ekran ici ~488 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [2, 4, 7, 8, 9, 10, 11] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(812,604) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h14t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 9.8 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.76, '667x375': 0.667, '1050x450': 0.76}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.977 olcek 0.7832 (beklenen 0.783) kayma [166.0, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h14t_onhazirlik] YESIL: istem 6 bolum, renk katmanlari {'kirmizi': 3230, 'mavi': 6940, 'sari': 691, 'turuncu': 2388}, kirmizi X 5 (hepsi eslesti + doldur), FORBIDDEN en sonda |
