# N306 hud_girdisi (kol C)
SAHNE OKUMASI (h14t 844x390, hud_stage14_tam_844x390.jpg): kuzey kar haritasi, solda iki ayri yol, ortada meydan; kale sag altta (cyan kutu = kale govdesi kutusu). Kirmizi cizgi = alt HUD siniri, sari = kale govdesi alt kenari. Kale govdesinin alt duvari/kapi kismi kirmizi cizginin altina, "Dalgayi Baslat" dugmesinin soluna giriyor. Plakalar (en alt 342 px) ve kule tabanlari HUD'a girmiyor.

Olcum (ekran px, oyun ici, alt HUD siniri = H-150*H/1080):
- h14t (stage14_tam): 667x375 3.6 px | 844x390 54.2 px | 1050x450 94.0 px  -> GIREN: KALE GOVDESI (alt duvar + kapi, ~0.04G..); plaka/avlu degil.
- h03d (stage3_donus): 667x375 0 | 844x390 0 | 1050x450 0  -> bu olcumde girinti YOK (kale alt 267/270/319 px, HUD siniri 323/336/388).
Koordinatör'un 301 px (h03d) ve 218.9 px (h14t) rakamlari bu olcumle birebir tutmuyor: 301/218.9 buyuk olasilikla tasarim-birimi modeli (bplus m3px) degeri; model h14t icin m3px 133.8 (844) diyor. Oyun ici ekranda girinti yukaridaki kadar. Rakam tanimi icin kol A ile eslesme lazim.

Cozum onerisi (h14t): giren sey kale govdesi -> hayalet/avlu F'yi yukari cek. 844x390'da 54 px ekran = 54/0.76*... ~ 71 dunya birimi; 1050x450'de 94 px ~ 105 birim. F_y en az ~110 birim yukari (1718,858)->(1718,~748) gerekir; G_hedef (813) kutu icin F y>=... kontrol edilmedi, kol A solver ile dogrulanmali. HUD'a dokunulmadi.

## DUZELTME (h14t F kaydirma hesabi)
Yukaridaki "~110 birim yukari" yanlis hesapti. Girinti ekran px -> dunya: px/(zoom*s), s=canvas_h/1080. 844x390: 54.2/0.361/0.76 = ~197 dunya br; 1050x450: 94/0.4167/0.76 = ~297 dunya br (tasarim birimi: 150 / 225). F (1718,858) -> y~560 gerekir. G=813 icin kale tepesi F.y-0.889*813 = F.y-723 -> 560-723 = -163: dunya ustunden tasar (harita resmi disi, G11 ihlali). YANI G_hedef 813 ile h14t'de kale F yukari alinarak HUD'dan kurtarilamaz; secenek: G kucult (kale-avlu istemi etkilenir) veya HUD karari (kullanici). ekran_G/kamera_b ile dogrulama denendi, kamera_b mx/my birimi tutmadi (negatif cikti) -> kullanilamadi; hayalet JSON yeniden uretilmedi (F karari verilmeden anlamsiz).
Yetkili olcu: oyun ici ekran olcumu (3.6/54.2/94.0 px). 301/218.9 = bplus tasarim birimi modeli (m3px), N307(c) icin asil olcu oyun ici.
