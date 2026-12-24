# N303 kontrol: stage12_donus

| madde | durum | neden |
|---|---|---|
| 1. plakalar (N280) | KIRMIZI | korumasiz yol parcasi (158,-82)->(392,236): 544 br, ekran ici ~544 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (-90,495)->(527,518): 832 br, ekran ici ~710 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); korumasiz yol parcasi (-30,1095)->(598,878): 896 br, ekran ici ~853 br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi); yigilma [(1, 2), (3, 4), (3, 5)]; bilgi: yedekli/ortusen aday [1, 3, 4, 5, 6, 8, 9, 10] (kirmizi sayilmaz) |
| 2. SERT+UYARI (N300) | YESIL | SERT 0; UYARI 0 |
| 3. avlu + hayalet kilidi (N299) | YESIL | avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz |
| 4. kopru ayagi (N298) | YESIL | F=(1180,642) tol 15 px (ko10/notlar/inceleme/n299/kopru_ayagi/h12d.json); F-yol sonu 0 px; dE: resim/yol sonu yok (olculmedi) |
| 5. bant + HUD (N260/N257) | YESIL | B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom {'844x390': 0.637, '667x375': 0.523, '1050x450': 0.686}) |
| 6. G8h | KIRMIZI | iki kol arasi bos yuva yeri 47 aday, ornek [(523, 639), (523, 663), (523, 687)] |
| 7. E kenar uzatma | KIRMIZI | asset yok: tablo_stage12_donus_e |
| 8. istek/isaretli resim + istem.txt | KIRMIZI | [ko10/teslim/e_paketi_v2/kullanici/16_harita12_donus] KIRMIZI: isaretli resim (3_*isaretli*) yok / TASK baslikta is sayisi (one/two/three jobs) yok / BRIDGE FOOT bolumu yok / E: kenar referansi var ama "EXTEND THE FRAME" isi yok / N327: "YOUR ARTISTIC JUDGEMENT" bolumu yok |
| 9. plaka yerlesimi (N330 oyuncu gozu) | KIRMIZI | G8 yola DEGIYOR: yol ortasi elips kenarina normalize 0.69 (<1.1; onayli haritalar 1.13-1.5 araliginda; 1.0 = elips kenari) |
| 10. dogus noktasi kadraj disi (N333) | YESIL | 3 yol basi oyun alani disinda (3 ekranda acilis kadrajinda gorunmez/kenarda) |
