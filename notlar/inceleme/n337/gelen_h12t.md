# N337 gelen h12t (yol verisi + sahne okumasi)

Resim 1536x1024 (inceleyen: SIFT 1.0000, kayma 0). Model (kol D SIFT): px=(X+319.5)/1.916, py=(Y+453)/1.916 (1 px = 1,916 birim); F dunya [1363.0, 707.0] = px [878.1, 605.4]: boyali yol ucu F'ye birkac px icinde (kisa kalma yok; onceki 30-40 px notu eski 3:2 modelinden kaynaklaniyordu, GECERSIZ).

Sahne: alacakaranlik, kizil gokyuzu, ufukta yanan kale/koyler ve duman, ortada duz kuru cayirlik (kale alani). Uc boyali yol kolu (sol, ust, alt-sol) sol-ortada birlesip tek yol olarak sag-ortaya, F tasli kapi koruguna kadar gidiyor; sag ve alt kenarda kayalik/sonbahar agaclari ve sis. Plaka yok, avlu yok.

Yol: gozle secilen noktalar + ridge oturtma (araclar/n337_yol.py); kol sayisi 3; oyun yolundan (yol_duzeni) px sapma ort/maks: [(33.5, 58.1), (47.0, 83.9), (31.3, 62.2)]. Veri: notlar/inceleme/n337/yol_h12t.json (px ve dunya), kontrol resmi yol_h12t.jpg (kirmizi boyali orta cizgi, yesil mevcut oyun yolu).
