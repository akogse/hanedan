# N293: giris-portre uzakligi, zafer yildizi, dusman konturu, ilk dalga hizi (kol C)

## 1) Zafer ekrani yildizi: HATA DEGIL
Kod: `ba(hp, max)` (oyun.js ~15138): kalan can >= %90 -> 3 yildiz, >= %40 -> 2, aksi 1. finish() bunu `stars` olarak yazar; zafer panelinde 5 yuva: ilk 3 = kampanya yildizi (`g < e.stars`), 4. = Kahramanca zaferi, 5. = Demir zaferi (rozet; ayri kural).
Kare (n290 uzun kaydin son 9 sn): `yildiz_seridi.jpg` + `_son.jpg`. Kale cani %96 -> 3 yildiz dolu, 4. ve 5. bos; panel zaten "4. yildiz: Kahramanca mod" yaziyor. Tek yildizli gorunum = yildizlarin animasyonu (her yildiz 380 + g*300 ms gecikmeyle yuvaya cakilir): sonuc ekraninin ilk karesinde yalniz 1. yildiz var, ~1 sn sonra 3.
"Ilk puanin" = savas raporundaki PUAN satiri ("rapor.ilk": bu bolumde onceki rekor yok), yildizla ilgisi yok; "Ilk puanin" tek basina yildiz metni gibi okunabiliyor.
ONERI (uygulanmadi, metin degisikligi; kayit formati/TABLO.zor etkilenmez): (a) `rapor.ilk` -> "Ilk rekorun" ya da "Ilk kayit"; (b) yildiz satirina esik yaz: "Kalan can %96: 3 yildiz (>=%90)" (`end.castleLeft` yanina 3 yildiz esigi); (c) animasyon bitmeden "Devam"/dugmeler tiklanabilir oldugu icin sorun yok.

## 2) Giris portreden uzak: olcum (alpha YOK)
?giris40 alfa kapisi KALDIRILDI (oyun.js; N291 giris40Kapali/giris_px silindi). Kalan: yalnizca onceki N275 yol-basi solmasi (dist 15-135 arasi, N291'den once vardi, flag n275Solma; dokunmadim).
Olcum (`araclar/n293_giris.py`): acilis kamerasinda yol baslangicinin ekranda portre halkasi (merkez 153,930 / r 140 tasarim px) kenarina uzakligi sd (px, + disarida), gorunur mu (ekran ici + HUD cubuklari arasi), d40 = sd>=40 olan ilk yol mesafesi (dunya birimi). Sutunlar: 844 / 667 / 1050.

| harita | sd(yol basi) | yol basi gorunur | ilk gorunen sd | d40 | hukum |
|---|---|---|---|---|---|
| stage2_tam | -12 / -8 / -8 | True / True / True | -12 / -8 / -8 | 240 / 365 / 175 | SORUN |
| stage3_tam | 190 / 166 / 229 | True / True / True | 190 / 166 / 229 | 0 / 0 / 0 | TEMIZ |
| stage6_donus | 171 / 143 / 218 | True / True / True | 171 / 143 / 218 | 0 / 0 / 0 | TEMIZ |
| stage10_tam | 98 / 95 / 115 | True / True / True | 98 / 95 / 115 | 0 / 0 / 0 | TEMIZ |
| stage11_tam | 176 / 154 / 220 | True / True / True | 176 / 154 / 220 | 0 / 0 / 0 | TEMIZ |
| stage15_tam | 127 / 115 / 151 | True / True / True | 127 / 115 / 151 | 0 / 0 / 0 | TEMIZ |
| stage16_tam | 71 / 21 / 107 | False / False / False | 97 / 30 / 150 | 710 / 575 / 795 | SORUN |
| stage10_donus | 154 / 141 / 184 | True / True / True | 154 / 141 / 184 | 0 / 0 / 0 | TEMIZ |
| stage12_donus | 265 / 205 / 324 | True / True / True | 265 / 205 / 324 | 0 / 0 / 0 | TEMIZ |
| stage1_donus | -5 / 2 / -4 | True / True / True | -5 / 2 / -4 | 220 / 310 / 160 | SORUN |
| stage2_donus | -11 / -5 / -9 | True / True / True | -11 / -5 / -9 | 235 / 330 / 175 | SORUN |
| stage5_tam | 26 / -15 / 51 | False / False / False | 8 / -18 / 23 | 565 / 595 / 505 | SORUN |
| stage6_tam | 134 / 122 / 160 | True / True / True | 134 / 122 / 160 | 0 / 0 / 0 | TEMIZ |
| stage1_tam | 33 / 20 / 48 | True / True / True | 33 / 20 / 48 | 35 / 130 / 0 | SORUN |
| stage4_tam | 290 / 242 / 354 | False / True / False | 261 / 242 / 304 | 125 / 0 / 175 | TEMIZ |

SORUN (sd<40): stage2_tam (h02), stage1_donus, stage2_donus, stage5_tam, stage1_tam (sd 33/20/48), stage16_tam 667 (30). Kalan 9 harita (3t, 6d, 10t, 11t, 15t, 10d, 12d, 6t, 4t) >= 95 px, temiz. 12d (3 yol) 205-324.

Neden h02/1d/2d: yolun baslangici resmin sol alt kosesinde, portrenin hemen yaninda; yol portrenin altindan cikiyor.
(a) Kamera: G11 kilidi sonrasi gorus genisligi = G.w (E tuvali disinda 687 birim pay var ama gorunmuyor); yatay kayma yol basini portreden uzaklastirmaz (yol sol kenardan giriyor); dikey: yol basini ~70 px yukari almak gerek, yuva bandi payi 844'te ~16 px (en ust yuva kule basi y=56, ust HUD 40) -> UYGULANAMAZ (plakalar/kule basi ust HUD'a girer).
(c) Spawn ekran disi: yol sol kenardan zaten portrenin ALTINDAN giriyor; yolu sola uzatmak ilk gorulme noktasini degistirmez (yine halka kenarindan cikar). Yalniz yol geometrisi (haritanin boyali yolu) degisirse olur -> kod degil, resim.
(b) HUD: portre + buyu dugmeleri giris sol alttaysa SAG ALTA alinsin (yalniz giris sol alt olan haritalarda: 2t, 1d, 2d, 1t, 5t). HUD degisikligi: KULLANICIYA SORULMALI; uygulanmadi. Etkisi: bu 5 haritada yol basi 90+ px bos kalir.
Kod yamasi (alpha) yok. G11/B+/BANT: bu degisiklikte kamera/zoom koduna dokunulmadi (yalniz solma blogu silindi), n292 tablosu gecerli.

## 3) Dusman konturu: KALICI
`N291` kontur varsayilan acik (flag yok gerekmez); `?dusman_oku=0` opsiyonel kapatma kaldi.

## 4) Ilk dalga kurtlari yavas
Kurt hizi 112 u/s; OYUN_TEMPO 0.85 tum hizi uniform yavaslatiyor (oyun.js 13050): gercek 1x hiz = 95 u/s. h02 yol uzunlugu 3273 -> kapiya 34,4 sn (tempo 1,0 ile 29,2 sn). Bot/simulasyon (`bolum_simulasyonu.js`: speed = 1/OYUN_TEMPO) tasarim hizinda kosar: 29,2 sn. Yani bot verisi oyuncunun gercek suresinden %15 hizli; denge etkilenmez (uniform), ama oyuncu hissi "yavas" (ilk dalga bos bekleme).
Yol uzunluklari (u): 2430 (12d) ... 7323 (5t); h02 3273.
ONERI (denge/TABLO.zor DEGISMEZ): (1) 1-3. bolumde ilk dalganin ilk 10 sn'sini otomatik 1,5x (ya da "Sonraki dalgayi cagir" zaten var: ilk dalga icin ipucu goster); (2) OYUN_TEMPO 0,85 -> 1,0 yalniz ilk bolum(ler)de; (3) kurt sürüsü yola yakin baslatilsin (yol basi ofset) = yurume suresi kisalir; dengeyi etkileyen secenek, inceleyende.
