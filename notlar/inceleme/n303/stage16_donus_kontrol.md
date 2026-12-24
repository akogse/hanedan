# N303 kontrol: stage16_donus (yuva deneme: teslim/tek/h16d_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | gereksiz (dusuk kapsama/yol disi) [7]; bilgi: yedekli/ortusen aday [2, 4, 5, 9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | KIRMIZI | dE yol-F zemini 22.8 > 12 (yol ile kopru ayagi zemini renk/doku olarak uyumsuz: tas gecis boyanmali) / F=(935,587) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h16d.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 22.8 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.812, '667x375': 0.834, '1050x450': 0.875}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 3 aday, ornek [(763, 855), (787, 855), (931, 855)] |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.986 olcek 0.7832 (beklenen 0.783) kayma [165.9, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h16d_onhazirlik] YESIL: istem 5 bolum, renk katmanlari {'mavi': 8277, 'turuncu': 2388}, kirmizi X 0 (hepsi eslesti + doldur), FORBIDDEN en sonda |
