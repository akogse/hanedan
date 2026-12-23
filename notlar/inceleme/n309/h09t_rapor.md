# N303 kontrol: stage9_tam (yuva deneme: ../z311/h09t_yuva.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | ISTISNA | madde 1 istisna: bot sizinti 0, k_min=n301 yok (3 tohum normal gecti, kale ['28/28', '28/28', '28/28'], yer kacak 0, yer-duskani kale hasari 0, ucan (kapi/yol disi) kacak 0 hasar 0); yerlesim bulgusu: korumasiz yol parcasi (-288,-101)->(525,-83): 1096 br, ekran ici ~707 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (866,-91)->(1052,-88): 256 br, ekran ici ~256 br (G8a giris payi 270 br; ilk plakaya kadar giris |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(189,649) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h09t.json); F-yol sonu 16 px; dE yol(70 br geri)-F zemini 5.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.649, '667x375': 0.615, '1050x450': 0.7}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | YESIL | E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran 0.962 olcek 0.7829 (beklenen 0.783) kayma [166.7, 111.1]; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra) |
| 8. istek/isaretli resim + istem.txt | YESIL | [../../../../n303zip__kl9j9dp/h09t] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 9264, 'yesil': 6627, 'turuncu': 2496}, kirmizi X 4 (hepsi eslesti + doldur), FORBIDDEN en sonda / ZIP icerigi yalniz ChatGPT girdileri (png/jpg + istem.txt) |
