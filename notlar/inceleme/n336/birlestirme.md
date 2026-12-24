# N336 birlestirme notu (kol C icin): asagidaki uc kirmizi birlestirmeden once de vardi

Kosu: `python -X utf8 araclar/gerileme.py --sec t_kapi_yol,t_zoom_uclari,t_alan_ex`

| Surum | Bulgu / kontrol |
|---|---|
| 2f78627b (n323-kold'un baslangici) | 49 / 3 |
| 069fdb0c | 49 / 3, bulgu satirlari tabanla birebir ayni |
| e4871a86 (guncel, kale boyu duzeltmesi) | 36 / 3: tabandan 21 satir eksik, 8 satir fazla |

Sonuc: uc kirmizi da 2f78627b'de var; 069fdb0c'ye kadarki kol D isi yeni bulgu eklemedi. main'de araclar/gerileme.py olmadigi icin main'de KOSULMADI.
069fdb0c'nin ilk tam kosusunda bir satir fazlaydi (1_normal: kapi noktasi 32,7 birim sapmis); tek basina tekrar kosuda cikmadi. Nedeni arastirilmadi.

## Kok neden
- **t_alan_ex**: denetimin formulu eski. `b_alan_ex` olcegi `max(zc*0.8, sig)` diye hesapliyor; oyunun setupCamera'sinda bundan sonra N225 (ex), N260 B+ (yuva bandi), N292 ve N316 kurallari geldi. Bolum 24: oyun 0,6380, eski formul 0,8367. (Kod okumasi.)
- **t_zoom_uclari**: denetim calismadan dusuyor: `birebirOlcek` None iken `max()` icinde sayiyla karsilastiriliyor. zoom_olcum.OLC, `TB.img` dokusu bellekte yoksa None donduruyor. Hangi bolumde ve dokunun neden olmadigi (parcali resim olabilir) olculmedi.
- **t_kapi_yol** (47 satir): kopru ayagi yol cizgisinden 12 birimden uzak (12,2-66) ya da kapi noktasi yuvalar.json'dan sapmis (16-88). Haritalar 1, 3, 4, 7, 9, 10, 12, 13, 15, 17, 24-28, 30, 31. Veri mi eski, kusur gercek mi harita harita ayrilmadi.

Hicbir kilit gevsetilmedi, denetim kodu degistirilmedi.

## Guncel dalin ayrimi (e4871a86)
- **Giden 21 satir**: "kapi noktasi yuvalar.json degerinden sapmis" bulgularinin hepsi. Veri eski degilmis, gercek kusurmus: kale boyu kaydi (n278AV) savaslar arasinda sifirlanmiyor, avlusuz harita onceki savasin kale boyunu aliyordu (bolum 13: 440 yerine 549-795 birim). Duzeltildi.
- **Yeni 8 satir** (bolum 11, 14, 22, 99): yeni takim haritalari. Denetim yolu boyali yolun son noktasina kadar sayiyor, takimda kopru ondan sonra geliyor. Karelerde yol kopruye variyor. Denetim DEGISTIRILMEDI.
- **Kalan eski satirlar** (1, 3, 4, 7, 9, 13, 15, 17, 24-26, 30, 31): kopru ayagi yol cizgisinden 12-66 birim uzakta. Kirpikla bakilan 1, 3, 9, 25, 30'da yol kopruye baglaniyor; **24'te (h12d) gorunur kusur: yol kalenin sol duvarina variyor**. 4, 7, 15, 17, 26, 31'e bakilmadi.
