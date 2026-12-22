# 11c-1 prototip sonucu (N187): bağlama + oyun içi + kale önü düzlüğü

## Bağlama (`harita_baglama.py ... --yaz`, asıl asset'e YAZILMADI; `.yeni` dosyalar silindi, yeniden üretilir)
- Gelen: 1536x1024 (3:2, kırpma yok), 3072x2048'e x2 büyütme (1:1 keskinlik yok; 3072 gelirse kalite artar).
- **Yol ekseni**: medyan 9,4, p90 17,9, azami 27,4 birim (tolerans p90 <=16) -> DIŞINDA ama sınırda (şimdiki dönüş tabanı p90 24,8: iyileşme). Düzeltme önerisi: yol kontrol noktaları ölçülen sapma kadar kaydırılır (yürüme çizgisi DEĞİŞİRSE dengeye dokunur: önerilmez); boyalı yol zaten yürüme çizgisine 18 birim p90 yakın: kabul edilebilir (düşman yolun kenarında değil, genişliğinin (76 px = 57 birim) içinde yürür).
- **Plaka merkezi**: otomatik ölçüm medyan 7,4; "aşan" 7, 9, 12 numaralı yuvalar (93/37/39 birim) ve 20 yuvanın tamamı "zayıf eşleşme". GÖZLE doğrulandı (`s12_spot_overlay` mantığı, yuva noktaları 1536 px üstüne çizildi): 20 yuvanın 20'si plaka halkasının içinde, sistematik ~6 birim yukarıda (plaka merkezi ile yuva noktası arasında). 7/9/12 eşleştirici hatası (komşu çit/ateşe kilitlenmiş). Sonuç: plaka TOLERANS İÇİNDE (gözle), spots verisi DEĞİŞMEZ; otomatik eşleştirici bu doku için güvenilmez (kör nokta).
- Yuva/yol verisi düzeltmesi gerekmiyor -> bot32 yeniden koşusu GEREKMEZ (yol/yuva değişmedi, denge etkilenmez). Plaka 20 = yuva 20.

## Oyun içi (geçici DENEME: `plakaBoyali: true` + görsel bağlı; geri alındı, commit edilmedi)
- Kareler: `ekran/24_844x390_deneme_hud.jpg` (HUD'lu), `ekran/24_844x390_deneme_hudsiz.jpg`, `ekran/24_4x3_1024x768_deneme_hud.jpg`, `..._hudsiz.jpg`.
- Plakalar yuva halkasıyla oturuyor; plaka yuvası halka alfa .55 olarak görünür; yol-plaka dili tutarlı. Kale (kod sprite'ı) düzlüğün sol-üstüne oturuyor: yol kale köprü ayağına boyalı varıyor, ayak izi (kar tabanı) düzlükle uyumlu. Kale 19 numaralı plakanın bir kısmını örtüyor (ankraj kale boyu 540; yuva 19 (1590,466) kale gövdesinin altında): AYRI bulgu, yuva verisine dokunulmadı (yuva yararlılık denetiminde ele alınır).
- Denetim (yeni görsel, `harita_denetim`): yol sonu 0,486 -> 0,733 (bulgu KALKTI), sertlik 0,30 -> 0,29 (hâlâ >0,28), dokusuz, yapıştırma (DoG -0,42/-0,47/-0,55/-0,55 hâlâ alt eşik altı), plaka karşıtlığı 1,05 (3:1 altında), kenar (19,5:9 yan şerit 196 px: ex genişletmesi). Bulgu sayısı 6 -> 5 (yol sonu düştü).

## İnceleyenin kuşkusu: kale önü düzlüğü (ÖLÇÜLDÜ, kuşku DOĞRU)
- Düz alan: 144.327 px = görüntünün %9,2'si (bbox x989-1535, y248-741); yerel doku enerjisi (9x9 std) 8,8; plakalı zeminde 25,9 (3 kat düz); sınır gradyanı 51 (görüntü ortalaması 94: sınır sert değil, DÜZ GEOMETRİK çizgi olarak görünüyor: sağ yarı boyunca).
- Oyunda kale çizilince: kale yalnız ~üçte birini örtüyor; 4:3'te karenin %6,1'i, 19,5:9'da %6,7'si hâlâ düz kahverengi (`../h` maskeleri). Kale ayak izi elipsine göre ölçüm: ayak izi düzlüğün yalnız %4-9'unu örtüyor (kale gövdesi yukarı taştığı için oyunda daha çok örter: yukarıdaki %6).
- KARAR (çalışan): KÖTÜ -> İKİNCİ TUR istemi hazır: `istem.md` (TR/EN) + `duzen_dar_avlu_1536.jpg` (pembe = doldurulacak, yeşil elips = kalacak avlu) + `ilk_gorsel_kale_onu_1to1.jpg` + `ref_kar_kaya_1to1.jpg`.
