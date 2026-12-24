# N303 kontrol: stage99_tam (yuva deneme: teslim/tek/h99t_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | YESIL | plaka 9, kapsama min %11.7 ort %18.7, korumasiz 0, yigilma 0; bilgi: yedekli/ortusen aday [3, 4, 8] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | KIRMIZI | dE yol-F zemini 28.0 > 12 (yol ile kopru ayagi zemini renk/doku olarak uyumsuz: tas gecis boyanmali) / F=(924,631) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h99t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 28.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.834, '1050x450': 0.875}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 6 aday, ornek [(715, 687), (739, 687), (763, 687)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.991 olcek 0.7832 (beklenen 0.783) kayma [165.9, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h99t_onhazirlik] YESIL: istem 6 bolum, renk katmanlari {'kirmizi': 1289, 'mavi': 8196, 'turuncu': 2392}, kirmizi X 2 (hepsi eslesti + doldur), FORBIDDEN en sonda |
