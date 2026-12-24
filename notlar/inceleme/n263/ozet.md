# N263 kalan (B+ zoom ?bplus=0.8 ile koşuldu; bu koşu kapı eklenmeden ÖNCEKİ derlemeyle, yani B+ bayraksız açık)

h14dv2: 844x390 koşuldu, 1050x450 ve 667x375 YARIM KALDI (kapı derlemesi araya girdi, süreç durduruldu).

| hücre | kafa/plaka sorunu (px) | dalga turu: kale y aralığı | kale bantta | giriş y aralığı (bant) | boss örtülme maks / örnek | model tepe fark | model taban fark | ust girdi gerçek/model | alt girdi gerçek/model |
|---|---|---|---|---|---|---|---|---|---|
| h06d_844x390 | {'plaka_hud_alt': [[10, 0.1]], 'kafa_hud_ust': [[1, 16.7], [2, 24.3]]} | 229-289 | 24/24 | 75-135 (40-336) | 0 / 70 | -22.3..3.0 | -0.7..2.3 | 26.8 / 24.3 | 0.6 / 0.1 |
| h06d_1050x450 | {'plaka_hud_alt': [[10, 0.1]], 'kafa_ekran_disi': [[1, 1.8], [2, 11.1]], 'kafa_hud_ust': [[3, 20.7]]} | 269-360 | 24/24 | 77-168 (46-388) | 0 / 70 | -27.7..3.8 | -0.9..2.9 | 60.1 / 56.9 | 0.7 / 0.1 |
| h06d_667x375 | {'kafa_hud_ust': [[1, 0.5], [2, 7.1]]} | 218-256 | 24/24 | 81-119 (38-323) | 0 / 70 | -19.7..2.7 | -0.6..2.1 | 9.4 / 7.1 | 0 / 0 |
| h16t_844x390 | {'kafa_hud_ust': [[1, 0.8]]} | 197-308 | 24/24 | 265-376 (40-336) | 0 / 70 | -23.6..3.5 | -0.5..2.5 | 1.3 / 0.8 | 0 / 0 |
| h16t_1050x450 | {'plaka_hud_alt': [[10, 0.1]], 'kafa_hud_ust': [[1, 4.7]]} | 223-358 | 24/24 | 303-437 (46-388) | 0 / 70 | -27.7..4.1 | -0.6..2.9 | 5.3 / 4.7 | 0.7 / 0.1 |
| h16t_667x375 | {'kafa_hud_ust': [[1, 1.8]]} | 195-288 | 24/24 | 258-351 (38-323) | 0 / 70 | -22.0..3.2 | -0.5..2.3 | 2.3 / 1.8 | 0 / 0 |
| h14dv2_844x390 | {'kafa_ekran_disi': [[1, 6.2]], 'kafa_hud_ust': [[2, 21.0]]} | 240-281 | 24/24 | 182-223 (40-336) | 0 / 70 | -27.8..4.1 | -0.9..2.9 | 46.5 / 45.9 | 0 / 0 |

Yorum:
- Dalga başı kamera turu ÇALIŞIYOR: kale ve giriş y'si zamanla değişiyor (önceki "sabit" ölçüm yanlıştı, `kale_alt_hud` yalnız kale alt girdisini bakıyordu ve tur boyunca 0 kalıyor). Kale tüm tur boyunca bantta (24/24 örnek). Giriş y'si h16t'de (265-376, bant alt sınırı 336/388) turun sonunda alt bandın altına iniyor: tur sonu "açılış konumu" girişi HUD altında bırakıyor.
- Bant kalibrasyonu (6 hücre, h06d ve h16t, 3 ekran): taban modeli -0,9..+2,9 px; tepe modeli -27,7..+4,1 px (model uzun kuleye göre güvenli yönde); üst HUD girdisi model gerçekten ~0,1-3 px yakın (h06d 1050: 60,1 / 56,9), alt girdisi 0,6-0,7 / 0,1. Önceki 3 harita ile toplam 5 harita.
- Boss örtülme: 70 örnek/hücre, örtülme oranı 0 çıktı. Pozitif kontrol yapılmadı; ölçüt (boss kutusu ile kulenin iç kutusunun kesişimi, kule derinliği boss derinliğinden büyükken) çalışıyor mu emin değilim: bu sonucu "örtülme yok" diye okumayın.
- Madde 5 (halka/hasar yazısı) 1:1 kırpmalar `h*/..._f_halka_hasar_1x1.jpg` kareleri üretildi, GÖZLE İNCELENMEDİ.
