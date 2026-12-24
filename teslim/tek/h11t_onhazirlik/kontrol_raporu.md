# N303 kontrol: stage11_tam (yuva deneme: teslim/tek/h11t_onhazirlik/yuva_dunya.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (-288,947)->(260,849): 768 br, ekran ici ~364 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [2, 4, 7, 8] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | KIRMIZI | dE yol-F zemini 32.3 > 12 (yol ile kopru ayagi zemini renk/doku olarak uyumsuz: tas gecis boyanmali) / F=(1106,635) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h11t.json); F-yol sonu 0 px; dE yol(70 br geri)-F zemini 32.3 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.649, '667x375': 0.667, '1050x450': 0.7}) |
| 6. G8h | ISTISNA | madde 6 G8h istisna ONAYLI: kripta catisi yuva alamaz (G8h bos yer kripta catisinda); bot 3/3 kale 30/30 / ham bulgu: iki kol arasi bos yuva yeri 37 aday, ornek [(619, 447), (619, 471), (643, 423)] |
| 7. E kenar uzatma | KIRMIZI | E plani var ama SIFT kok assert BASARISIZ: {'eslesme': 33, 'inlier': 4, 'oran': 0.121, 'olcek': 0.9067, 'donme': -19.431, 'kayma': [-393.4, 579.6], 'piksel_fark': 41.53} |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h11t_onhazirlik] YESIL: istem 5 bolum, renk katmanlari {'mavi': 5837, 'turuncu': 2388}, kirmizi X 0 (hepsi eslesti + doldur), FORBIDDEN en sonda |
