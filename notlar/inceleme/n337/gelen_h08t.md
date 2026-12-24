# N337 gelen h08t (yol verisi + sahne okumasi)

Resim 1536x1024 (inceleyen: SIFT 1.0000, kayma 0). Model (kol D SIFT): px=(X+319.5)/1.916, py=(Y+453)/1.916 (1 px = 1,916 birim); F dunya [1408.0, 610.0] = px [901.6, 554.8]: boyali yol ucu F'ye birkac px icinde (kisa kalma yok; onceki 30-40 px notu eski 3:2 modelinden kaynaklaniyordu, GECERSIZ).

Sahne: kizil gunbatimi, yanmis orman, uzak daginda yanan kale, ortada duz kirmizi-kahve topraklik. Iki boyali kol sol kenardan girip (570,565)te birlesiyor, dikenli tel/engel cizgileri yolun yaninda; tek yol (905,553)te tasli kapi izinde bitiyor. Plaka yok.

Yol: gozle secilen noktalar + ridge oturtma (araclar/n337_yol.py); kol sayisi 2; oyun yolundan (yol_duzeni) px sapma ort/maks: [(28.8, 51.8), (35.5, 97.3)]. Veri: notlar/inceleme/n337/yol_h08t.json (px ve dunya), kontrol resmi yol_h08t.jpg (kirmizi boyali orta cizgi, yesil mevcut oyun yolu).
