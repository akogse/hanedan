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
Hicbir havada kaynak eksigi YOK: 5 havanin 5'i onayli resimden kesildi.
## Kaide isteyen haritalar (plakaBoyali olmayan, 9 yeni + kizilay) ve havalari
| harita | kale havasi | kullanilacak kaide | uretim gerek |
|---|---|---|---|
| h08t (stage8_tam) | normal | kaide | 0 |
| h99t (stage99_tam, kaleHava null) | normal | kaide | 0 |
| h12t (stage12_tam, kaide: satiri var) | normal | kaide | 0 |
| h09d (stage9_donus, HAVA gece) | gece | kaide_gece | 0 (YUKSEK RISK: lav zemini; gece tas kaide gri-soguk, lav isigi altinda gozle bakilmali) |
| h05d (stage5_donus, HAVA firtina) | firtina | kaide_firtina | 0 |
| h08d (stage8_donus, firtina) | firtina | kaide_firtina | 0 |
| h11d (stage11_donus, firtina) | firtina | kaide_firtina | 0 |
| h14d (stage14_donus, firtina) | firtina | kaide_firtina | 0 |
| h16d (stage16_donus, HAVA firtina) | firtina (resim mor/kemik) | kaide_mor onerilir (kaide.hava: "mor") ya da kaide_firtina | 0 (secim kol D'nin) |
| kizilay_tam (kaleHava gece) | gece | kaide_gece | 0 (ayri sefer; plaka duzeni resimde mi bakilmadi) |
Boyali plakali diger 23 harita (plakaBoyali true): kaide cizilmez (cift plaka olmasin), uretim 0.
## Uretim sayisina etkisi
Kaide icin yeni cizim: 0. Tek sayi (24) DEGISMEZ. Yedek plan: kaide gozle reddedilirse (ozellikle h09d lav + gece, h16d mor) YALNIZ o hava icin TEK parca istemi (N327 'part prompt' kuralli: outline/position/scale/transparency LOCKED) = hava basina +1 cizim (en kotu durum +2: h09d lav, h16d mor); haritadan bagimsiz, paylasilir.
SINIRLAR: kaynak plakalarin ayni hava icinde onayli resimden olusu kol D'nin bildirimine dayanir (n335_kaide.py KAYNAK tablosu okundu); olusan kaide resimlerine bu turda gozle bakmadim; HAVA tablosu oyun.js 15119 (n323-kold) okundu.
