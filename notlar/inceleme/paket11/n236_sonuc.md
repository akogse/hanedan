# N236 SONUC (kol-metin, DENEME; canliya DEGIL)
Girdi: gelen/ harita14_tam, 16, 05, 06, 07 (commit 6f42f1d ve paket11c1-gelen b2b33d7), 15_tam_v2, 04_donus_v2. Plaka/yol RESIMDEN: kilavuz = gozle okunan kaba nokta (+-8 px'e oturdu), plaka_resimden (elips-halka) + yol_resimden (yeni `--koridor N` dar kilavuz koridoru, `--ara x,y;..` ara noktalar: s5'te yol kestirmesi/kisa devre onlendi). Baglama: tablo_deneme_bagla (tam 21:9 tuval, ex 192/ey 128, plakaBoyali, kale 440, kaleTint, alan). Oyun ici: ust_guvenli_olc (bagli, 4 oran), bot32 normal (bagli), goz kareleri. Ham: olc_s*_tam/baglama_sonuc_*.md, ust_guvenli_bagli.json, bot_bagli.json.
Not: coordinator 'h05 11 plaka' dedi; resimde 9 plaka sayiliyor (G8 'yuva >= 12' kurali ihlal). h06 10, h07 11. h04d ve h15 12.
| harita | yuva | yol ucu kenara | G8 ihlal | yuva-yol min/max (40-260) | kale kutusu-yuva | kaleTint | bos zemin % | bot (bagli) |
|---|---|---|---|---|---|---|---|---|
| s14 (sid 26) | 12 | 0 | 4 (giris1 kavis1 alan1 yuva1) | 91/292 IHLAL | yuva 10 cakisiyor | 0xd2e1ff | 0,7 | ZAFER 32/32 |
| s16 (sid 30) | 12 | 0 | 3 (kavis1 yuva2) | 90/545 IHLAL | yok | 0xceb9fa | 14,7 (esik 15) | ZAFER 31/34 |
| s5 (sid 9) | 9 | 1,7 | 4 | 118/272 IHLAL | yuva 6 ve 9 cakisiyor | 0xcdc5c3 | 10,0 | ZAFER 29/29 |
| s6 (sid 10) | 10 | 7,9 | 4 | 104/391 IHLAL | yok | 0xd2e4e2 | 6,7 | ZAFER 29/29 |
| s7 (sid 13) | 11 | 0 | 9 (giris1 kavis1 yuva7) | 96/272 IHLAL | yok | 0xf9e4da | 2,9 | ZAFER 30/30 |
| s15 v2 (sid 29) | 12 | 0 | 5 | 121/218 TAMAM | yok | 0xdfe2ba | 1,8 | ZAFER 34/34 |
| s4 donus v2 (sid 8, {7:3}) | 12 | ust 28 RED (elle 28 px uzatildi), alt 5,6 | 4 | 114/259 TAMAM | yok | 0xf6ffd9 | 4,5 | olculmedi |
Plaka-zemin karsitligi hepsinde < 3:1 (WCAG 1,08-1,56; boyali plaka dogasi). Plaka secimi 12/12 (9/10/11) her haritada kilavuzla 4-8 px.
## Ust/alt guvenli alan (oyun ici, bagli; ihlalli kule: yuva, marj px; 21:9 / 19,5:9 / 16:9 / 4:3)
- s14: ihlal yuva 0 (y -42): -5 / -12 / -30 / -30; alt (21:9) yuva 11 -27. alan degeri sonucu DEGISTIRMEDI: kamera ust siniri dunya ust kenarinda (-432) kilitli; yuva 1 resimde en ust kenara cok yakin (resim isi; ~30 px (1536) asagi cekilmeli).
- s16: yuva 0 (y -81): -40 / -45 / -57 / -57; alt (21:9) yuva 9,10,11: -94/-92/-56 (19,5:9: -19/-18). Yol girisi alt-sol, acilista gorunmez (pan ile).
- s5: ihlal YOK (marj +3 / +33 / +67 / +67), alt yok; yol girisi (alt-sol) acilista gorunmez.
- s6: yuva 1 (y -68): -29 / -35 / -48 / -48 (+ yuva 0 16:9/4:3 -10); alt 21:9 yuva 7 -33, yuva 9 -13.
- s7: yuva 0,1 (y -92/-94): -50 / -54 / -64 / -64 (+ yuva 2 16:9/4:3 -13); alt 21:9 yuva 8,9,10 -120/-212/-219 (19,5:9 -44/-129/-135); yol girisi 21:9/19,5:9 gorunmez.
- s15: ihlal 21:9 ve 19,5:9 YOK (marj +3); 16:9/4:3 yuva 0,1,2 -13/-16/-7; alt 21:9 yuva 9,10,11 -32/-36/-37.
- s4d ust guvenli: BAGLANMADI (tablo_deneme_bagla yalniz *_tam; donus icin arac genisletilmedi).
Yorum: en ust yuvalar (y < 0) 16:9 ve 4:3'te menu cubugu altina giriyor; kodla (zoom/alan) cozulmuyor, resimde yuvalarin 20-40 px (1536) asagi cekilmesi gerek (inceleyene oneri).
## Ozel goz testleri
- h16 sancaklar: goz/s16_sancak_birebir.jpg (oyun ici 1:1, 1024x768 @2x): kemerdeki mavi-altin fleur-de-lis sancaklari ve direkteki sancak secilir, kontrast orta (mor zemin). Kale sprite boyali kaplamanin sag altinda, yol bitisiyle arasi bosluklu degil. Kabul icin KARE sunulur (karar inceleyende).
- h05 kale/yol: goz/s5_kale_yol_yakin.jpg ve s5_genel.jpg. Kale sprite (440) cengelin icinde, yolun son ayagi (alt, sola-saga) kapiya iner; yol kaleyi TEK S/cengel olarak dolaniyor, "iki kez dolanma" okunmuyor (ust gidis + alt donus bir cengel gibi). Olcu: kale kutusu 440x440 yuva 6 ve 9 ile kutu-seviyesinde cakisiyor; karede sprite sol kenari yuva 9'un sag kenarina ~25 css px degiyor; boyali avlunun sag yarisi sprite disinda bos kaliyor. ayak izi-yol cakismasi: ankraj-yol 12,8 / 10,0 birim (yol sprite'a giriyor, cakisma yok).
## Video ZIP (N228/N231 kurallari; maske: siyah=duragan = yol, plaka, avlu, kenar; yumusak >= 60 px)
teslim/video_s14t.zip (dalga/buz kirintisi, sunak alevi, kar), video_s16t.zip (mor alev, sis, sancak kumasi), video_s5t.zip (firtina bulutu/sis, kule alevi+huzme, kuzgun, sancak), video_s6t.zip (sis, su, saglik kampi atesi/buhar, kandil), video_s7t.zip (balcik buhari/kabarcik, ates, duman, run parildisi, yanik orman komuru), video_s15t.zip (yanik mancinik alevi, yangin dumani, aksam sisi, cesme, sancak), video_s4d.zip (nehir, baca dumani, kandil, mehtap sisi, sancaklar). Dosya adi satirlari: harita14_tam.mp4, harita16_tam.mp4, harita05_tam.mp4, harita06_tam.mp4, harita07_tam.mp4, harita15_tam.mp4, harita04_donus.mp4 (inceleyen esleme gelene dek).
Maske yenileme (resimden gercek plaka/yol): s3t, s4t, s10t, s13t zip icindeki 2_maske.png (baska dosya degismedi); kontrol karesi `s*_tam/video_maske_kaplama.jpg`, arac araclar/video_zip_yap.py `--yalniz-maske`.
## Sinirlar
- s5/s6/s7/s15 icin savas kareleri (19,5:9, 21:9, 4:3) URETILMEDI (zaman; resim_olc_hepsi --atla=oyun); s14/s16'da bagli oncesi kareler var. s7 kale-ayak izi/alt HUD olcusu yalniz ust_guvenli_bagli.json (alt marj) ile.
- s4_donus TABLO'ya BAGLANMADI (arac yalniz *_tam; dönüs icin tablo_deneme_bagla genisletmesi gerekir); resimden plaka/yol, G8/yapilabilirlik olcumu ve video ZIP var.
- Yol cizgisi gozle kilavuzlu (rengi maske zemini yakaliyor); dar koridor + ara noktalar kullanildi, s5'te kontrol karesine bakildi.
- Videolar ChatGPT'de uretilmedi; maske kabul edilmezse yalniz kare kullanilir.
