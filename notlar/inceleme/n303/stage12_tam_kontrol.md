# N303 kontrol: stage12_tam (yuva deneme: teslim/tek/h12t_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-90,1076)->(167,1010): 368 br, ekran ici ~239 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (390,-22)->(448,259): 400 br, ekran ici ~400 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [2, 5, 6, 7, 8, 9, 10] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(909,631) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h12t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 3.5 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.854, '667x375': 0.834, '1050x450': 0.875}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.994 olcek 0.7832 (beklenen 0.783) kayma [165.9, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h12t_onhazirlik] YESIL: istem 6 bolum, renk katmanlari {'kirmizi': 1330, 'mavi': 8175, 'turuncu': 2403}, kirmizi X 2 (hepsi eslesti + doldur), FORBIDDEN en sonda |
