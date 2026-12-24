# N313(2) HUD varyant olcumu (kol A; karar kullanicida, oneri yok)
Yontem: kol C n310 statik modeli (BM.acilis kamera, 34 harita x 3 ekran 667x375/844x390/1050x450; tasarim birimi H=1080). `araclar/n313_hud.py` (t270 modulleri salt okunur), ham: `n313/hud_varyant.json`. Temiz = giris yolu kapanmaz + plaka halkasi cakismaz + kale cakismaz (kol C 'temiz' tanimindan yol_son/HUD kosulu cikarildi; V0 giris sayisi kol C'nin 18/16/16 degeriyle ayni = model uyumlu).
ONEMLI BULGU: kol C kumesi tek dikdortgen (x10..933, y793..1076 = portre + 4 buyu yuvasi sinirlayici kutusu). Oyun kodu (`buildHeroPanel`): portre 286x283 solda, buyular ZATEN portrenin SAGINDA TEK SIRA (158 px aralikli, merkez y=1080-92, 4. yuva yalniz bomba varsa). Yani istenen V1 = bugunku oyun duzeni; kume yuksekligi portre ile belirleniyor (283), buyu sirasi yuksekligi artirmiyor. Gercek ayak izi L seklinde (portre + buyu seridi); tek kutu bos kosegeni (x301..933, y793..909) de sayip asiri tahmin ediyor.

## Sonuc (34 harita; 667 | 844 | 1050)
| varyant | giris yolu kapanan | plaka cakisan | kale cakisan | TEMIZ |
|---|---|---|---|---|
| V0 kol C tek kutu (mevcut, sinirlayici) | 18 / 16 / 16 | 25 / 17 / 16 | 2 / 1 / 1 | 6 / 9 / 8 |
| V1 mevcut L: portre + buyu tek sira sagda (4 yuva) | 16 / 11 / 11 | 4 / 6 / 5 | 0 / 0 / 0 | 17 / 20 / 21 |
| V1b ayni, 3 buyu | 16 / 11 / 11 | 3 / 3 / 2 | 0 / 0 / 0 | 17 / 23 / 23 |
| V2 portre solda, buyu sirasi Dalgayi Baslat soluna (dugme SABIT), 4 yuva | 15 / 8 / 8 | 5 / 9 / 6 | 2 / 3 / 3 | 15 / 18 / 20 |
| V2b ayni, 3 buyu | 14 / 8 / 8 | 4 / 7 / 5 | 2 / 3 / 3 | 16 / 19 / 21 |
Yorum (olcum, oneri degil): V1'in tek-kutu modelden farki yalniz olcum biciminden; oyunda hicbir sey degismiyor. V2 giris kapanmasini azaltir (844/1050'de 11->8) ama buyu seridi sag-alta tasininca 2-3 haritada kaleye biner (h14t, h03d, h05t) ve plaka cakisan harita sayisi artar (6->9 @844). Her iki varyantta portre yerinde kaldigindan giris kapanmasinin cogu PORTREDEN gelir (V2'de 8 harita kalir).
Sorunlu haritalar:
- V1 @844: 11t 12t 13d 14d 16d 16t 5d 5t 7d 7t 8d 99t 9d 9t (14 harita; giris: 11t 12t 13d 16d 16t 5d 5t 7d 7t 8d 99t; plaka: 14d 16d 5d 99t 9d 9t).
- V2 @844: 11d 12t 13d 14d 14t 16d 3d 5d 5t 6d 7d 7t 8d 8t 99t 9t (16 harita; giris: 12t 13d 16d 5d 7d 7t 8d 99t; plaka: 11d 12t 14d 6d 7t 8d 8t 99t 9t; kale: 14t 3d 5t).
(667 ve 1050 icin tam liste `hud_varyant.json`; script ozeti: `python -X utf8 -E araclar/n313_hud.py`.)

## Oyun-ici kareler (844x390; ortak bot kilidi alindi/birakildi; kod DEGISMEDI: V2'de sayfada buyu konteynerleri calisma zamaninda tasindi)
Dosyalar: `hud_stage2_tam_V1_844x390.jpg`, `hud_stage2_tam_V2_844x390.jpg`, `hud_stage1_tam_V1_844x390.jpg`, `hud_stage1_tam_V2_844x390.jpg` (araclar/n313_kare.py).
SAHNE OKUMASI (kareler tam boy goruldu):
- h02t V1: sol-altta portre halkasi, saginda mavi kure (41) ve onun altinda 2 buyu dugmesi tek sirada; yol sol-alttan basliyor, kuremin ve buyu sirasinin hemen ustunden gecip sagda yukseliyor: yol buyu sirasina ~30 px yakin ama kapanmiyor; kure yol uzerine binmiyor (yol ~10 px solunda). Dalgayi Baslat sag-altta, kale sag-ustte rahat. V2: buyu dugmeleri Dalgayi Baslat'in hemen soluna (x~535..640 px) gecti, sol-altta yalniz portre + kure kaldi; yol girisi acildi; sag-altta buyu+dugme birlikte kalabalik ama kaleye/plakaya binmiyor.
- h01t V1: yol sol-alttan giris, portre sagindaki kure ve buyu sirasi yola ~20 px yakin; tum haritada plaka kapanmiyor. V2: ayni kaydirma; sag-alt kume (2 buyu + dugme) orman zemini uzerinde, yol/plaka kapanmiyor.
- Not: mavi kure (41) iki varyantta da portrenin sag-ustunde; kod listesinde buyu dugmesi degil (portre cercevesi parcasi); olcumde V1/V2 icinde SAYILMADI (V2'de yerinde kalir).
- Her iki haritada V2 giris yolunu sol-altta bosaltir; fark gozle h02t'de belirgin (V1'de yol ile buyu sirasi arasi dar).
