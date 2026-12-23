# N303 kontrol: stage14_tam (yuva deneme: C:\Users\User\AppData\Local\Temp\n306_yuva_h14t.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (1494,835)->(1695,861): 280 br, ekran ici ~280 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [2, 3, 4, 5, 6, 8, 9] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1080,693) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h14t.json); F-yol sonu 23 px; dE yol(70 br geri)-F zemini 11.6 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | KIRMIZI | 844x390 kale alt HUD girdisi 133.8px; 667x375 kale alt HUD girdisi 67.2px; 1050x450 kale alt HUD girdisi 133.8px |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 34 aday, ornek [(547, 663), (547, 687), (571, 687)] |
| 7. E kenar uzatma | ZIP_ONCESI | MOD ZIP ONCESI: E genisletme resim dondukten sonra (TABLO.genis_resim yok beklenen). Plan var: istemde EXTEND THE FRAME isi + 1_sablon.png + 2_kenar_referansi.png; SIFT kok testi (e_sablon_kok.py) ve 3:2/genis_resim kontrolu RESIM SONRASI (--e-modu=sonra). KARAR: inceleyen |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h14t] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 2368, 'yesil': 1656, 'turuncu': 2507}, kirmizi X 1 (hepsi eslesti + doldur), FORBIDDEN en sonda |
