# N337 gelen h05d (yol verisi + sahne okumasi)

Resim 1536x1024 (inceleyen: SIFT 1.0000, kayma 0). Model (kol D SIFT): px=(X+319.5)/1.916, py=(Y+453)/1.916 (1 px = 1,916 birim); F dunya [1443.0, 606.0] = px [919.9, 552.7]: boyali yol ucu F'ye birkac px icinde (kisa kalma yok; onceki 30-40 px notu eski 3:2 modelinden kaynaklaniyordu, GECERSIZ).

Sahne: firtina, simsek, yagmur, mor funda, dikili taslar; tek yol sol alttan yukari tepeye (700,478) cikip (925,553)te bitiyor; sagda duz islak toprak alan (kale alani). Plaka yok.

Yol: gozle secilen noktalar + ridge oturtma (araclar/n337_yol.py); kol sayisi 1; oyun yolundan (yol_duzeni) px sapma ort/maks: [(27.2, 47.5)]. Veri: notlar/inceleme/n337/yol_h05d.json (px ve dunya), kontrol resmi yol_h05d.jpg (kirmizi boyali orta cizgi, yesil mevcut oyun yolu).
