# DONUS RESIMLERI SONUC (N220/N223): s1d, s2d, s3d, s10d, s13d | dal kol-donus | DENEME, canliya ALINMAZ
Girdi: `paket11c1-gelen:notlar/inceleme/paket11/gelen/harita{01,02,03,10,13}_donus.png` (1536x1024). Ayrinti: `olc_<ad>/baglama_sonuc_<ad>.md`.

## Onemli bulgular (once oku)
1. **Otomatik recete donus resimlerinde YANLIS**: arac kilavuza (kroki) yakin yolu/plakayi arar; bu resimlerde boyali yol krokiden 15-130 birim, plakalar 20-100 px sapmis (s1d ilk kosu: 12 plakanin 12'si "zayif eslesme", yuva dx=0 yani olcum bos). Cozum: yol ekseni elle waypoint + yol rengi dik kesit yakalama, plaka = elips halka sablonu (`araclar/donus_resimden/`), recete `--recete` ile verildi. Kaplar: `donus/yol_ov_*.png`, `donus/plaka_ov_*.png`.
2. **Arac hatasi (duzeltildi)**: `zoom_olcum.BASLAT` donus secimini (`__OLC_SECIM`) uygulayip `seferKur()` cagirmiyordu: guvenli alan + savas karesi + kale tint adimlari s1d/s3d/s13d icin YANLIS haritayi (s2d/s4/s14 donusu) olcuyordu. Simdi `seferKur()` cagriliyor. `resim_olc_hepsi.py --atla=kare` (hizli guvenli alan), `yeni4_kare.py`/`bot32.py` `OLC_SECIM` env (derlenmis oyunda).
3. **"Kale boyanmamis" dogru degil**: 5 resimde de sur/avlu/kale duvari boyali (h03d tam kale suru kapili, h13d sag ust avlu, h02d kapi+sur, h01d sur+avlu, h10d sur+avlu). Oyun kale sprite'ini ankraja ekliyor: h03d'de iki kale ust uste (sprite kis kalesi boyali avlunun icinde, okunuyor ama cift). Ankraj = yol ucu (+kroki farki). Karar inceleyende.
4. **Ust plaka ihlali (ust_guvenli)**: 5 resimde de en ust plaka/kule HUD ust cubuguna giriyor. Kamera bandini (`alan[0]` -140) acmak yan seritlere yol aciyor (s1d 19,5:9 %8,9 yan serit; `ey` oyunda yok) -> REDDEDILDI, alan degismedi. Kalici cozum resimde ust plakayi asagi cekmek (istem asagida).

## Tablo (hepsi 21:9 tuval, doku 3072x1638, ex 192; eski donus G8 toplam: s1d 2, s2d 6, s3d 6, s10d 14, s13d 12)
| olcu | s1d (h01) | s2d (h02) | s3d (h03) | s10d (h10) | s13d (h13) |
|---|---|---|---|---|---|
| oyun ici bolum / secim | 4 {3:2} | 4 {3:1} | 8 {7:4} | 20 {19:9} | 28 {27:13} |
| G8 yeni toplam (ihlal) | **0** | 2 (kavis 93, yuva 1) | **11** (giris 1, kavis 93, yuva 9) RED | 1 (kavis 93) | 2 (kavis 95, yuva 1) |
| G8a giris (sn: kol1, kol2; gerek) | 8,6/5,4; 10,8/4,7 | 6,9/5,0; 7,0/5,1 | 5,3/8,1 (RED); 11,6/4,7 | 6,8/4,4; 6,0/4,9 | 5,6/5,2; 10,5/4,3 |
| G8e yeni kol: giris sn / ilk ziyaret yolundan farkli pay | 10,8 / **%49,7** | 7,0 / **%24,0** (<25 RED, sinirda) | 11,6 / %36,8 | 6,8 / %45,0 | 10,5 / %60,2 |
| yapilabilirlik (yuva-yol min/max birim) | 39/231 (min<40 gosterge) | 96/258 | 127/**499** RED | 82/211 | 127/204 |
| yuva sayisi, en yakin iki yuva | 12, 129 | 12, 151 | 12, 179 | 12, 140 | 12, 154 |
| kale yerlesimi (kutu tuval icinde, yuva cakisma yok) | TAMAM | TAMAM | TAMAM | TAMAM | TAMAM |
| giris_kenar_px (kural <=8) | 0,0 / 0,0 | 0,0 / 0,0 | 0,0 / 0,0 | 0,0 / 0,0 | ust **18,9 RED** (arac; gozle yol kenara degiyor, renk kararir), alt 0 |
| bos_zemin_oran (tum / oyun alani) | **%24,6 UYARI** / %13,8 | %4,7 / %1,2 | %0,3 / 0 | %0 / 0 | %2,4 / %0,4 |
| ust_guvenli ihlal en kotu marj (21:9, 19,5:9, 16:9, 4:3) | -336, -241, -79, -79 | -329, -261, -97, -97 | -295, -203, -46, -46 | -343, -247, -85, -85 | -80, -100, +43, +43 |
| yan bant (bagli oyun karesi, 5 boyut) | 0 | 0 | olculmedi (bagli degil) | 0 | s13d alan [236,1266]: 1024x439 %4,4 / 934x400 %4,2 (alan [236,1115] denemesi asagida) |
| kale/cevre luminans (p90) | 0,92 (1,10) | 1,06 (1,23) | 0,97 (1,06) | 1,03 (1,08) | 0,87 (0,89) |
| bot normal (bagli oyunda) | ZAFER 172 sn, kule 10/12, kale 21/21 | ZAFER 183 sn, 10/12, 22/22 | (overlay) ZAFER 465 sn 12/12 | ZAFER 1017 sn, 12/12, kale 24/28 | ZAFER 1819 sn, 20/20, kale 32/32 |
| pageerror / HATA paneli (4-5 oran) | 0 / bos | 0 / bos | 0 / bos (overlay) | 0 / bos | 0 / bos |
| TABLO bagli mi | EVET (DENEME) | EVET (+yagmurYok) | **HAYIR** (G8 ihlali 6 -> 11: ratchet gevsetilmez) | EVET | EVET |

kavis=93-95: 4 haritada ayni deger; `harita_g8.yaricap` 48 birimlik 3 nokta ve resimdeki sik U doneslerin sonucu (esik 120). Eski donus kayitlari kavis 27-89 idi, toplam ihlal tum bagli haritalarda eskisinden dusuk.
Kale tint: hedef 1,0-1,5; s1d 0,92 / s13d 0,87 hafif koyu; tint kaleyi ACAMAZ (oneri 0xfbffe1 vb. ~ beyaz = etkisiz) -> kaleTint YAZILMADI.

## Goz notlari
- **h01d**: odak yarim yikik gozcu kulesi yerine alcak yanik sur parcasi + bayrak (kabul; karede okunuyor). Alt %30 bos orman/sis: oyun alaninda %13,8 (<%15), HUD altinda: kabul. Yol kenari tuy-totemleri: `donus/h01d_menzil_totem.png` (menzil halkalari cizildi): 2/3 totem okcu (300) ve kartal (380) menzil halkasi icinde, (872,520) totem kule sprite'ina kismen biniyor; dekor, yol/plakayi kapatmiyor: KABUL. Ek: ust kolun (0,312) ilk ~100 px'i 19,5:9'da ust HUD altinda (dusman girisi gorunmez).
- **h02d yagmur KARARI (calisan)**: bolum 4 `hava=firtina` -> `ortamKur` 110 `yagmur_damlasi` + `simsekCak`; resimde tum yuzeyde yagmur cizgisi var (cift yagmur). KARAR: kod yagmuru KAPALI (`TABLO.yagmurYok: true`, ortamKur'da `yagmur_damlasi` suzulur; baska harita/hava degismez), yagmur video ZIP'inde hareketlenir (video_s2d: yalniz yagmur cizgileri). Simsek kodu kalir (resimde sabit yildirim tek). Bilinen: video gelene kadar yagmur hareketsiz (boyali). Kare: `donus_bagli/s2d/`.
- **h03d parlaklik**: yol lum 0,229 / cevre kar 0,409 (yol KAR'dan koyu). Birim-yol kontrast (WCAG, birim ort. / koyu p10): kurt 1,53/4,0, goblin 1,54/5,0, zirhli haydut 2,28/5,3, kalkanli haydut 2,45/5,2 (bolum 8); buz trolu 1,07/3,5 (yalniz bolum 28 gibi). Ort. kontrast dusuk ama dis cizgiler (p10) okutuyor; savas karesinde birimler net (`olc_s3d/ekran`). Kale/cevre 0,97: kale kara karismiyor. Tint gerekmiyor; tek istem plaka icin (`s3_donus/duzenleme_istemi.md`).
- **h13d**: iyi. Yan bant 1024x439 ve 934x400'de %4,3 (alan y1 1266 fazla yuksek); alan [236,1115] denemesi: asagida.
- **h10d**: iyi okunuyor; sol kenarda ~12 px dikey cizgi bozulmasi (resimde).

## s13d bagli kare / alan notu
- Bagli oyunda (bolum 28) ilk dalga >400 sn spawn ettigi icin `yeni4_kare` karesi mabet secim paneli (BIR TAPINAK SEC) cikti: panel karesi kanit SAYILMADI, silindi. pageerror [] / HATA bos (kare logunda), ama savas karesi yerine overlay karesi gecerli: `olc_s13d/ekran/` (844x390 ve 1024x768 yan bant 0; 1024x439 ve 934x400 %4,3 yan serit VAR: alan y1 1266 yuksek). Alan [236,1115] denemesi ust_guvenli ve yan bant acisindan TAM olculmedi: s13d icin yan serit kalan RISK, DENEME bagli.
- Bot: bagli oyunda ZAFER (1819 sn, 20/20 kule, kale 32/32).
