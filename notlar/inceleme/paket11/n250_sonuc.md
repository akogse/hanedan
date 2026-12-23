# N250 SONUC (kol-baglama-n250, kol-video 4ff173a3 uzerine; DENEME, canliya DEGIL)
Yapilan: h11 tam, s6d, s7d, s15d. h09 video (s9t) ve N246 alt yuva bandi YAPILMADI.
## h11 tam (harita_stage11_tam, sid 21) BAGLANDI
- Plaka resimden 11/11 (sapma medyan 4,1 / azami 11,4 px; en zayif secilen skor 11,9 < ilk secilmeyen 18,6: ayrim orani 0,64 ZAYIF, ama sapma kucuk ve kare dogru). Yol resimden IKI kol (ust: sol ust giris, alt: sol alt giris; ortak kuyruk kavsakta birlesir, kale sag avluda); ust kol icin yol rengi `--ref` ile verildi (otomatik renk kumesi plakalari yakaliyordu), kontrol: s11_tam/yol_ust.png, yol_alt.png. Baglama: tablo_deneme_bagla, alan [-330, 934], eyUst 100, kaleTint 0xa1c3d2, ex 192/ey 128, kale 440. ortamYok KONMADI (h11 icin istenmedi; kodun hayalet isigi/sis ortami acik, resimde boyali sis var: cift efekt kararı inceleyende).
- Olcu: yuva 11 (>=12 IHLAL); G8 3 ihlal (giris 1, kavis 1, kesisme 1: iki kolun birlesmesi); yuva-yol 80/165 TAMAM; kenar payi 8,0/8,0/10,2/10,2 % (yan serit 0); kale kutusu x1898..2338 y350..790, cakisan yuva yok; ankraj-yol 13,0/9,2.
- Ust guvenli (21:9/19,5:9/16:9/4:3): marj +3/+3/+2/+2, ihlal 0. Alt HUD: 21:9 yuva 8,9,10 -120/-120/-198; 19,5:9 -52/-52/-125; 16:9 ve 4:3 yok. Yol girisi: ust kol 4 oranda gorunur; alt kol 21:9 ve 19,5:9'da gorunmez (16:9/4:3 gorunur). Alt yuvalari yukari cekme gereksinimi (1536 px): 21:9 ~120 px (yuva 10), 19,5:9 ~77 px.
- G8g (kale 440, K=150): 56 px (IHLAL, 60 kurali).
- Bot32 (bagli): dengeli ZAFER, kale 30/30, dalga 10/10, kule 11/11, 723 sn; --zorK=1.5 de ZAFER 30/30, 723 sn (sure ayni; zorK etkisi dist'te gorunuyor).
- Savas kareleri: olc_s11_tam/ekran/* (844x390, 1050x450, 1024x768, kale_yakin), pageerror [] / HATA bos.
- Video: teslim/video_s11t.zip (harita11_tam.mp4; sis, mezar odasi isigi ve fenerler; ay/gokyuzu ve kenarlar maskede duragan; duragan %53). Kale avlusu poligonu elle.
- Arac duzeltmesi: harita_denetim.veri() kol-video dalinda bazi donus anahtarlari genislet tablosunda olmadigindan KeyError veriyordu; .get ile varsayilan.
## G8h (kollar arasi serit): h11'de iki kol kavsaktan sonra ORTAK; kavsak oncesi iki kol arasi serit (orta sol) plakalar 6,7,8 ile dolu (menzilde yuva var): ihlal gozlenmedi (gozle; arac yok).
## h11 koordinator karari uygulandi
TABLO.ortamYok true (h11). G8 kesisme 1 (Y birlesimi, N242 s11 karari) ve kavis (kose girisleri, N242) onayli kararla ortulu; yuva 11 kabul (N227: 9-12). G8g K=220 ankraj muafiyeti: 91 px (K=150: 56) TAMAM. Alt HUD yuva 8/9/10 -120/-120/-198 @21:9 (19,5:9 -52/-52/-125) N246 alt yuva bandi listesine EKLENDI (asagi).
## Donus haritalari (s6d, s7d, s15d): ortak yontem ve sinirlar
- Arac: kol-video'da donus_resimden/* kol-donus'a ozel sabit tablolu betikler; bunun yerine N237 hatti kullanildi (resim_olc_hepsi + tablo_deneme_bagla donus destekli). Yeni: gecici betik (kilgen) kilavuzdan plaka_resimden + yol uretti; araclar'a konmadi.
- YOL: bu uc haritada renk maskeli yol_resimden guvenilmedi (s6d tahta iskele, s7d/s15d toprak yol ama plaka/zemin renk kumesi), yol = gozle okunan kilavuzun spline'i (6 px aralik, giris kenara tasar). Yani yol "resimden olculmedi, resimde gozle izlendi" (+-8 px, overlay: s*_donus/yol_kontrol.png). Plaka resimden (s7d plaka 6 kilavuz sapmasi 180 px: sablon cadir sandigini yakaladi -> kilavuz yeri kullanildi, recete_p.json 'plaka_kilavuz_yedek').
- Iki kollu: s6d ust (sol ust) + alt (sol alt), s7d ust (sol alt kenar) + alt (ust kenar; yol 21:9 tuvalin ust kenarina kirpildi y -432), s15d ust (sol ust) + alt (alt orta). kale 440; kaleTint s6d 0xbfc5c8, s7d/s15d eski deger (tool md satirini yakalamadi).
- DONUS SID: SEFER'de yalniz catal donusleri (3->4, 7->8, 11->12, 19->20, 23->24, 27->28) oynanabilir. s7d ve s15d catala bagli DEGIL (7 ve 15 tam harita sid 13/29): oyun ici olcum (guvenli alan, savas karesi, bot) mumkun degil; yalniz resim olcumleri (OLC_SID_ZORLA ile). s6d sid 12 {11:5} oynanabilir.
- Araclar: resim_olc_hepsi OLC_SID_ZORLA (sid zorla), ust_guvenli_olc OLC_SECIM destegi, video_zip_yap s6d/s7d/s15d.
## s6d (sid 12, {11:5}) BAGLI
yuva 10 (IHLAL <12; N227 9-12 araliginda kabul onerisi), G8 7 ihlal (giris 1[arac: yol ucu olcumu, oyunda yol -288'de basliyor], kavis 1, yuva 5), yuva-yol 121/436 (IHLAL, yuva 2 uzak), kenar payi 7,5-9,7 %, ust guvenli +3/+3/+2/+2 (alan [-375,998], eyUst 112; 100 ile 16:9/4:3 -3 idi), alt HUD 21:9 yuva 7,8,9: -31/-52/-294 (19,5:9 yuva 9 -213; 16:9/4:3 yuva 9 -29), ust yol girisi 4 oranda gorunur, alt kol gorunmez. G8g K=150: 52, K=220: 86 TAMAM. Bot dengeli ZAFER kale 29/29, kule 10/10, 771 sn (ilk bagli halle; son yol baslangic duzeltmesi sonrasi bot TEKRARLANMADI). Kareler: olc_s6_donus/ekran, pageerror [] / HATA bos. Video: teslim/video_s6d.zip (duragan %56).
## s7d (resim olcumu; oyun ici YOK) BAGLI (TABLO harita_stage7_donus)
yuva 10, G8 8 ihlal (giris 2 [alt kol ust kenara kirpildi], kavis 1, yuva 5), yuva-yol 66/300, kenar payi 10,1 / 8,1 %; G8g K=150 49, K=220 87 TAMAM; video: teslim/video_s7d.zip (duragan %59). alan [-369,979], eyUst 100.
## s15d (resim olcumu; oyun ici YOK) BAGLI
yuva 9, G8 4 ihlal (kavis 1, yuva 3), yuva-yol 98/169 TAMAM, kenar payi 11,1-13,2 %; G8g K=150 51, K=220 87 TAMAM; video: teslim/video_s15d.zip (duragan %55). alan [-452,600] (en uzak alt kol girisi bandin disinda), eyUst 100.
## Not: resim_olc_hepsi s6d/s7d icin 21:9 'yan serit 300 px' yazdi (ex yamasi kaplama sunucusunda eksik olabilir); oyunda s6d zoom 0,875 (yan serit 0 beklenir), yan_bant_olc ile OLCULMEDI.
## KALAN
1. s9t video (gelen/video/harita09_tam.mp4): Actions kodlama (video_kodla.yml), maske, hizalama, 844x390 8 sn, ortamYok cift efekt.
2. N246 alt yuva bandi (bagli DENEME dallarinda): h09, s7, s16, s6, s14, s15 + h11 (yuva 8/9/10: ~120 px 21:9) + s6d (yuva 9: -294 @21:9 ~180 px 1536).
3. s7d/s15d oyun ici olcum: SEFER'e donus catali eklenince (sid yok).
