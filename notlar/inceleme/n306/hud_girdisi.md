# N306 hud_girdisi (kol C)
SAHNE OKUMASI (h14t 844x390, hud_stage14_tam_844x390.jpg): kuzey kar haritasi, solda iki ayri yol, ortada meydan; kale sag altta (cyan kutu = kale govdesi kutusu). Kirmizi cizgi = alt HUD siniri, sari = kale govdesi alt kenari. Kale govdesinin alt duvari/kapi kismi kirmizi cizginin altina, "Dalgayi Baslat" dugmesinin soluna giriyor. Plakalar (en alt 342 px) ve kule tabanlari HUD'a girmiyor.

Olcum (ekran px, oyun ici, alt HUD siniri = H-150*H/1080):
- h14t (stage14_tam): 667x375 3.6 px | 844x390 54.2 px | 1050x450 94.0 px  -> GIREN: KALE GOVDESI (alt duvar + kapi, ~0.04G..); plaka/avlu degil.
- h03d (stage3_donus): 667x375 0 | 844x390 0 | 1050x450 0  -> bu olcumde girinti YOK (kale alt 267/270/319 px, HUD siniri 323/336/388).
Koordinatör'un 301 px (h03d) ve 218.9 px (h14t) rakamlari bu olcumle birebir tutmuyor: 301/218.9 buyuk olasilikla tasarim-birimi modeli (bplus m3px) degeri; model h14t icin m3px 133.8 (844) diyor. Oyun ici ekranda girinti yukaridaki kadar. Rakam tanimi icin kol A ile eslesme lazim.

Cozum onerisi (h14t): giren sey kale govdesi -> hayalet/avlu F'yi yukari cek. 844x390'da 54 px ekran = 54/0.76*... ~ 71 dunya birimi; 1050x450'de 94 px ~ 105 birim. F_y en az ~110 birim yukari (1718,858)->(1718,~748) gerekir; G_hedef (813) kutu icin F y>=... kontrol edilmedi, kol A solver ile dogrulanmali. HUD'a dokunulmadi.
