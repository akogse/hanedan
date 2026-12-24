# N337 gelen h99t (yol verisi + sahne okumasi)

Resim 1536x1024 (inceleyen: SIFT 1.0000, kayma 0). Model (kol D SIFT): px=(X+319.5)/1.916, py=(Y+453)/1.916 (1 px = 1,916 birim); F dunya [1386.0, 707.0] = px [890.1, 605.4]: boyali yol ucu F'ye birkac px icinde (kisa kalma yok; onceki 30-40 px notu eski 3:2 modelinden kaynaklaniyordu, GECERSIZ).

Sahne: sol yarida mor sisli olu topraklar (kilic/mezar, kuru agac), sagda gunes isikli yesil cayir ve mesaleler, ortada duz topraklik. Iki boyali yol sol kenardan girip (ust kol 770,490 egrisiyle asagi inip) alt yolla (800,618) birlesiyor, yol (898,600)te bitiyor (F 924,631: ~40 px asagi-sagda). Plaka yok.

Yol: gozle secilen noktalar + ridge oturtma (araclar/n337_yol.py); kol sayisi 2; oyun yolundan (yol_duzeni) px sapma ort/maks: [(32.2, 62.9), (46.0, 72.6)]. Veri: notlar/inceleme/n337/yol_h99t.json (px ve dunya), kontrol resmi yol_h99t.jpg (kirmizi boyali orta cizgi, yesil mevcut oyun yolu).
