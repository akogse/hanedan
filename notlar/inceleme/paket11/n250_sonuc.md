# N250 SONUC (kol-baglama-n250, kol-video 4ff173a3 uzerine; DENEME, canliya DEGIL)
Yapilan: yalniz h11 tam. s6d/s7d/s15d donus baglama, h09 video (s9t) YAPILMADI (zaman/RAM; asagida).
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
## KALAN
1. s6d, s7d, s15d: araclar/donus_deneme_uygula.py + araclar/donus_resimden/* okunup uygulanacak (gelen/harita06_donus, 07_donus, 15_donus kopyalandi).
2. s9t video (gelen/video/harita09_tam.mp4): Actions kodlama (video_kodla.yml), maske, hizalama, 844x390 8 sn olcum, ortamYok cift efekt kontrolu.
3. N246 alt yuva bandi: h09, s7, s16, s6, s14, s15 (h11 alt yuva sayilari yukarida).
