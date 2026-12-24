# N303 kontrol: stage13_tam (yuva deneme: teslim/tek/h13t_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | YESIL | plaka 10, kapsama min %10.9 ort %18.5, korumasiz 0, yigilma 0; bilgi: yedekli/ortusen aday [1, 4, 6, 7, 9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | KIRMIZI | dE yol-F zemini 32.4 > 12 (yol ile kopru ayagi zemini renk/doku olarak uyumsuz: tas gecis boyanmali) / F=(1056,567) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h13t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 32.4 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.788, '667x375': 0.667, '1050x450': 0.785}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.976 olcek 0.7832 (beklenen 0.783) kayma [165.9, 110.9]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [ko10/teslim/tek/h13t_onhazirlik] KIRMIZI: turuncu katmanin 169 px F/rampa dikdortgeninin (976,527)-(1136,607) DISINDA (turuncu YALNIZ F/rampa) |
