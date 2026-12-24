# N335(2) KAIDE HAVA KAYNAGI ENVANTERI (kol C)
Kaynak: kol D n323-kold 605d1ad4 (araclar/n335_kaide.py, assets/kaide*.webp: 288x176, plaka genisligi 264 px) + TABLO.kaleHava + HAVA tablosu (donus haritasi: HAVA[harita]; tam harita: kaleHava yoksa/null = normal). Kaide = onayli resimdeki BOYALI plakadan kesilmis alfa maskeli parca (piksel URETILMEZ).
## Hava -> onayli kaide kaynagi (kol D kesimi)
| hava | dosya | onayli kaynak harita (plaka) | durum |
|---|---|---|---|
| normal | kaide.webp | h10t tablo_stage10_tam_t, yuva (1488,337) | VAR |
| gece | kaide_gece.webp | h01d stage1_donus_e, yuva 0 | VAR |
| kis (kar) | kaide_kis.webp | h10d stage10_donus_t, yuva 1 | VAR |
| firtina | kaide_firtina.webp | h02d stage2_donus_e, yuva 1 | VAR |
| mor/lav | kaide_mor.webp | h16t stage16_tam_e, yuva 4 | VAR (TABLO'da 'mor' havasi yok: gece/kis/firtina/null; mor yalniz TABLO.kaide.hava: "mor" ile baglanir) |
Kaynak harita ONAYI (GOREVLER.md satirlari): h10t = N236 listesinde harita10_tam resim onayli; h01d = N220 ONAYLI (gelen/harita01_donus.png); h02d = N236 resim+video ONAYLI; h10d = N283 E GRUP 4 ONAY; h16t = N283 E GRUP 4 ONAY (+ N240 video onay). Hepsinde inceleyen onayi VAR (onaysiz kaynak yok). Kesilen resim: onayli E asset (tablo_*_e/_t), kol D n335_kaide.py.
Kaynagi OLMAYAN hava: LAV (h09d). Gece kaidesi gri-soguk tas; h09d lav isigi/kizil tonda: kol D 'lav icin kaynak yok' diyor => URETIM GEREK (1 kaide parca cizimi, N327 part prompt: outline/position/scale/transparency LOCKED).
## Kaide isteyen haritalar (plakaBoyali olmayan, 9 yeni + kizilay) ve havalari
| harita | kale havasi | kullanilacak kaide | uretim gerek |
|---|---|---|---|
| h08t (stage8_tam) | normal | kaide | 0 |
| h99t (stage99_tam, kaleHava null) | normal | kaide | 0 |
| h12t (stage12_tam, kaide: satiri var) | normal | kaide | 0 |
| h09d (stage9_donus, HAVA gece) | LAV | kaide_lav (YOK) | 1 (kaide parcasi; kol D karari: kaynak yok) |
| h05d (stage5_donus, HAVA firtina) | firtina | kaide_firtina | 0 |
| h08d (stage8_donus, firtina) | firtina | kaide_firtina | 0 |
| h11d (stage11_donus, firtina) | firtina | kaide_firtina | 0 |
| h14d (stage14_donus, firtina) | firtina | kaide_firtina | 0 |
| h16d (stage16_donus, HAVA firtina) | firtina (resim mor/kemik) | kaide_mor onerilir (kaide.hava: "mor") ya da kaide_firtina | 0 (secim kol D'nin) |
| kizilay_tam (kaleHava gece) | gece | kaide_gece | 0 (ayri sefer; plaka duzeni resimde mi bakilmadi) |
Boyali plakali diger 23 harita (plakaBoyali true): kaide cizilmez (cift plaka olmasin), uretim 0.
## Uretim sayisina etkisi
Kaide cizimi: 1 (yalniz LAV, h09d icin). Diger 4 hava (normal gece kis firtina) + mor kesimden, uretim 0. h09d'nin HARITA resmi zaten sayili (9 yeni haritadan biri); lav kaide ek PARCA cizimi => tek sayi 24 -> 25 (harita 18 + hasar 6 + lav kaide 1). Aralik 22-26.
Yedek: gece/mor kaidesi gozle reddedilirse hava basina +1 (paylasilir).
KTX2: 5 kaide (kaide, _gece, _kis, _firtina, _mor) ktx-avlu-tetik'e eklendi (43e3230 / n323-kold 605d1ad4 dosyalari), cikti ktx-avlu-cikti.
SINIRLAR: kaynak plakalarin ayni hava icinde onayli resimden olusu kol D'nin bildirimine dayanir (n335_kaide.py KAYNAK tablosu okundu); olusan kaide resimlerine bu turda gozle bakmadim; HAVA tablosu oyun.js 15119 (n323-kold) okundu.
