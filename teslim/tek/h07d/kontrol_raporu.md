# N303 kontrol: stage7_donus (yuva deneme: C:\Users\User\AppData\Local\Temp\n306_yuva_h07d.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (725,1038)->(1961,1033): 1664 br, ekran ici ~1664 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (2357,621)->(2257,326): 432 br, ekran ici ~432 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1823,68)->(1324,14): 680 br, ekran ici ~680 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1393,-432)->(1152,-79): 592 br, ekran ici ~592 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); gereksiz (dusuk kapsama/yol disi) [9]; bilgi: yedekli/ortusen aday [4, 5] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(180,418) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h07d.json); F-yol sonu 13 px; dE yol(70 br geri)-F zemini 3.0 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.649, '667x375': 0.608, '1050x450': 0.7}) |
| 6. G8h | YESIL | iki kol arasinda bos yuva yeri yok |
| 7. E kenar uzatma | ZIP_ONCESI | MOD ZIP ONCESI: E genisletme resim dondukten sonra (TABLO.genis_resim yok beklenen). Plan var: istemde EXTEND THE FRAME isi + 1_sablon.png + 2_kenar_referansi.png; SIFT kok testi (e_sablon_kok.py) ve 3:2/genis_resim kontrolu RESIM SONRASI (--e-modu=sonra). KARAR: inceleyen |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h07d] YESIL: istem 8 bolum, renk katmanlari {'kirmizi': 13916, 'yesil': 9821, 'turuncu': 2496}, kirmizi X 6 (hepsi eslesti + doldur), FORBIDDEN en sonda |

## Kol A istisna / gerekce notlari (N307)
- Madde 5 ve 6: yerlesimle cozuldu (araclar/n306_coz.py, kol C BM.tum + DO.g8h dogrudan): yuva 1 -> (1099,183), yuva 2 -> (523,831); kirmizi X R5/R6 + yesil G5/G6; N280 menzil_disi [] (n=10), SERT/UYARI 0.
- Madde 1 KIRMIZI KALDI: korumasiz yol parcalari harita kenarinda/ekran disina yakin (y~1035 alt yol, x<0 sol, y<30 ust); plaka tasimasiyla kapanmaz. Yazili istisna gerekir (bot verisi sizma 0 ise): inceleyen karari.
- Madde 7: ZIP_ONCESI (istemde EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var).
- YESIL ENGEL USTU: G1 kaya/kor, G2 yol kenari, G5 asit havuzu kenari: istem temizletiyor.
