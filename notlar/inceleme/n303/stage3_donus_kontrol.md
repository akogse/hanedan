# N303 kontrol: stage3_donus (yuva deneme: teslim/tek/h03d_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-291,3)->(452,113): 1016 br, ekran ici ~618 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (890,107)->(1172,260): 512 br, ekran ici ~512 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (-293,233)->(115,982): 1400 br, ekran ici ~394 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); yigilma [(5, 9)]; menzil disi/yola uzak yuva [7]; gereksiz (dusuk kapsama/yol disi) [7]; bilgi: yedekli/ortusen aday [9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1060,604) tol 25 px (ko10/notlar/inceleme/n299/kopru_ayagi/h03d.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 4.8 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 1050x450 plaka [10] tasiyor |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.979 olcek 0.7832 (beklenen 0.783) kayma [166.0, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h03d_onhazirlik] YESIL: istem 6 bolum, renk katmanlari {'kirmizi': 3826, 'mavi': 6977, 'sari': 1222, 'turuncu': 2388}, kirmizi X 6 (hepsi eslesti + doldur), FORBIDDEN en sonda |
