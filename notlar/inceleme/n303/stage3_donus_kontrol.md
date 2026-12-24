# N303 kontrol: stage3_donus

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | gereksiz (dusuk kapsama/yol disi) [13]; bilgi: yedekli/ortusen aday [1, 3, 4, 5, 6, 8, 9, 10, 11] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1135,765) tol 25 px (ko10/notlar/inceleme/n299/kopru_ayagi/h03d.json); F-yol sonu 22 px; dE yol(70 br geri)-F zemini 11.9 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 plaka [12] tasiyor; 667x375 plaka [8] tasiyor; 1050x450 plaka [2, 4, 12] tasiyor |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | KIRMIZI | E plani var ama SIFT kok assert BASARISIZ: {'eslesme': 15, 'inlier': 2, 'oran': 0.133, 'olcek': 1.2561, 'donme': -123.533, 'kayma': [-15.1, 1252.4], 'piksel_fark': 79.04} |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h03d] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 13884, 'yesil': 9812, 'turuncu': 2500}, kirmizi X 6 (hepsi eslesti + doldur), FORBIDDEN en sonda |
