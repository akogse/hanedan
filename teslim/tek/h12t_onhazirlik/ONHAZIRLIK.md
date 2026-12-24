# h12t ON HAZIRLIK (HAZIR DEGIL, kullaniciya verilmez)
n303 --paket (ko10 kopyasindan): 2,3,4,5,6,7,8 YESIL; madde 1 KIRMIZI (tek kalem).
- Yuva 20 -> 13 (yuva_dunya.json): SERT 0, kum250 0, bant 3 ekran 0, G8h 0, kapsama min %10.6.
- Madde 1 KIRMIZI nedeni: ust kol (3. yol, (390,-22)->(401,140), 224 br ekran ici) korumasiz. Ust kola plaka koyunca (300,300)/(480,300) 1050x450 bantta tasiyor; bant-yuva carpismasi. ACIK: kol C karari (G8a giris payi 270 br'ye gore 224 br 'bilgi' sayilir mi) ya da ust kolun TABLO'dan kaldirilmasi.
- Sahne okumasi (tam boy 3_duzeltme_isaretli.png): acik cayir, yuvalarin hepsi acik zeminde; G4 yanan kulube dumaninin yaninda (G(600,430)), G13 YOK. F kutusu (1102,758)-(1262,838) agac/kaya kenarinda; yol (1190,690)'da eriyor, TABLO yolu ~108 px asagi iniyor.
- F (1182,798) = TABLO yol sonu (madde 4 YESIL, dE 3.2). Istem aradaki yolu tas yola cevirir, F'den sonra duz bos zemin. ACIK: F kutusunun alt kismi koyu agac kenari.
- Avlu/hayalet: N325 geregi YAPILMADI.

## Madde 1 yerlesim denemesi (koordinator: istisna YOK)
Ust kol (390,-22)->(401,140) icin ~25 aday (x 250-560, y 250-420) denendi. y<=~350'ye konan her plaka 1050x450 bantta tasiyor (n318_yuva.py: bant {'1050x450':[plaka]}); y>=380'e konunca korumasiz parca 224 br kaliyor. (300,300) korumasiz 0 verir ama bant + hud_m3 35 px + g8h 17 bozulur. Yani 'madde 1 ust kol' ile 'madde 5 bant 1050x450' ayni anda saglanamiyor: ikisi birden olmuyor. Cozum kol C/D: ust kolun TABLO yolu baslangicini (390,-22) ekran icine (ornek y>=140) cekmek ya da G8a giris payini 270->~230 br yapmak. Yerlesimle cozulemedi.
