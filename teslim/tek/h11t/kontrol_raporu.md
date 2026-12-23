# N303 kontrol: stage11_tam (yuva deneme: C:\Users\User\AppData\Local\Temp\n306_yuva_h11t.json)

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (1800,756)->(1944,748): 208 br, ekran ici ~208 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (-288,947)->(260,849): 768 br, ekran ici ~364 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (1803,756)->(1942,745): 200 br, ekran ici ~200 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); bilgi: yedekli/ortusen aday [2, 4, 7, 8] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1073,604) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h11t.json); F-yol sonu 26 px; dE yol(70 br geri)-F zemini 4.4 (esik 12; resim kirpmasi, kale sprite yok) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.635, '667x375': 0.522, '1050x450': 0.649}) |
| 6. G8h | ISTISNA | madde 6 G8h istisna ONAYLI: kripta catisi yuva alamaz (G8h bos yer kripta catisinda); bot 3/3 kale 30/30 / ham bulgu: iki kol arasi bos yuva yeri 37 aday, ornek [(619, 447), (619, 471), (643, 423)] |
| 7. E kenar uzatma | YESIL | E bagli: 3:2, genis_resim 399.4; e_sablon_kok stage11_tam OK 0.989 |
| 8. istek/isaretli resim + istem.txt | YESIL | [ko10/teslim/tek/h11t] YESIL: istem 7 bolum, renk katmanlari {'kirmizi': 2324, 'mavi': 5313, 'sari': 1928, 'turuncu': 2147}, kirmizi X 1 (hepsi eslesti + doldur), FORBIDDEN en sonda |

## Istisna / gerekce notlari (N309)
- Madde 1 (kol C n303 --bot, kol B son yerlesim botu): 3 tohum normal gecti, kale 30/30 x3, yer kacagi 0, yer kaynakli kale hasari 0; madde 6 G8h ISTISNA onayli: kripta catisi yuva alamaz. Kural: 3 tohum normal + yer sizintisi 0 + kale >=%70.
- ZIP yalniz ChatGPT girdileri (png/jpg + istem.txt); bu rapor ZIP disinda.
