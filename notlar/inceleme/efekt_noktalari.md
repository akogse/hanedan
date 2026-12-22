# EFEKT NOKTALARI (B plani: EFEKT KUTUPHANESI) | dal kol-efekt | TASLAK, onay bekliyor

Efekt adlari `efekt_kutuphanesi.md` ile aynidir. Koordinatlar resmi GOZLE okuyarak (kilavuz izgarali kopya uzerinde) cikarildi: **±15 px** (resimde) = **±28 dunya birimi**; tablolar yerlestirme TASLAGIdir, oyunda ilk denemede 1:1 ayar gerekir.

## Donusum
- 21:9 tuval, 1536x1024 resim: dunya x = px_x / 0,5333 - 288 = px_x * 1,875 - 288; dunya y = px_y * 1,875 - 432 (araclar/tuval.py `21x9`).
- GENISLETILMIS resim (s1t, s12d; 1920x1280): once ORIJINAL piksele cevir `ox = px - ofset_x`, `oy = py - ofset_y`; sidecar `paket11/genis/*_genis_hizala.json`: s1t ofset (191,127), s12d (190,126), olcek 1,0 (orta alan 1:1). Sonra ayni formul. Yani oyunda `ex`/`ey` kipine dokunmadan dunya koordinati aynidir.
- Olcek sutunu: efektin resimdeki kaplama kutusu (px) -> dunya birimi (x1,875). Kutuphanedeki kare boyutuna oyunda `setDisplaySize(w,h)` ile oturtulur.
- Butce puani (benim olcum): kar/yagmur 3, yangin_buyuk 2, mesale/duman/sis/su/selale/parcacik/huzme 1 (ayni tur ve ayni doku TEK parti: ayni cizim grubu), kor/yildirim/pencere 0,5, goz 0,25. HEDEF: bir haritada toplam <=10 puan, ayni anda EKRANDA <=6 satir (kamera tum haritayi gostermez: gorunmeyen satir gizlenir/duraklar). Satir sayisi <=8.
- Yogunluk: alfa/gorunurluk oneri; "orta" ~0,4-0,6, "dusuk" ~0,2-0,35, "yuksek" ~0,7-0,9.

## s1t: Bolum 1 ilk ziyaret (sabah sisi) GENIS 1920x1280
Resim: `harita01_tam_genis.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | isik_huzmesi | 1 | (260,190) | (-159,-314) | 720x520 -> 1350x975 | orta (a 0.35, 6 sn nefes) | ADD | sol ustten egik gun isigi; resimde ayni yer (0..640,0..400); yonu resimdekiyle ayni, ~35 derece |
| 2 | sis_bandi | 1 | (330,330) | (-27,-51) | 640x160 -> 1200x300 | dusuk (a 0.25) | SCREEN | kule arkasi/orman dibi sis; resimde zaten sis var, yalniz kayma |
| 3 | sis_bandi | 1 | (1500,870) | (2166,961) | 760x180 -> 1425x338 | dusuk (a 0.2) | SCREEN | sag alt orman dibi sisi |
| 4 | sis_bandi | 1 | (800,1010) | (854,1224) | 1000x160 -> 1875x300 | dusuk (a 0.2) | SCREEN | alt orman sisi (kamera disindaysa kapali) |
| 5 | mesale | 6 | (801,298); (858,285); (1006,288); (1227,300) +2 | (856,-111); (963,-136); (1240,-130); (1654,-108) +2 | 44x70 -> 82x131 | orta, 6 adet tek parti, faz ayri | ADD | ust orman kenari alevli mesaleler (resimde sapin ucunda) |
| 6 | mesale | 2 | (262,780); (342,800) | (-155,792); (-5,830) | 44x70 -> 82x131 | orta, 2 adet | ADD | sol altta barikat yanindaki iki mesale |
| 7 | duman_sutunu | 1 | (1135,205) | (1482,-286) | 90x220 -> 169x412 | dusuk | ADD/NORMAL | ormandan yukselen ince duman (1120..1150, 130..300) |
| 8 | goz_parlamasi | 8 | (935,296); (1075,270); (1110,276); (1282,287) +4 | (1107,-115); (1370,-164); (1435,-153); (1758,-132) +4 | 22x12 -> 41x22 | cok dusuk, 8 adet | ADD | orman kenarinda sari parlayan gozler; kirpma 4 kare, rastgele goz kirpma |

Satir: 8, butce puani toplam: 7.25 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Sol orman (0..420, 380..860): agac/dal BUKME veya dalgalandirma YOK; agaclar sabit resimdir.
- Mesalelerin cevresine koyu yuvarlak hale YOK: ADD + siyah=seffaf, alt bolgeyi karartma yok.
- Sis icin elips/dikdortgen bolge kenari YOK: 4 kenar da yumusak alfa (kenara dogru 0), alani kayan doku, bukulen degil.
- Kule (540..650, 240..520), sur ve cit (1330..1750, 380..640) HAREKETSIZ; efekt yalniz kenar disi.
- Yola/yuvalara yakin (850..1330, 330..870) alanda efekt koymak YOK (okunurluk).

## s1d: Bolum 1 donus (gece, yanik kale)
Resim: `harita01_donus.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | mesale | 10 | (150,130); (210,152); (270,172); (330,185) +6 | (-7,-188); (106,-147); (218,-110); (331,-85) +6 | 28x44 -> 52x82 | orta, 10 adet tek parti (tepe yolu, kucuk) | ADD | tepe yolundaki mesale dizisi (150..670,130..225); dizinin perspektifi kucuk |
| 2 | yangin_buyuk | 1 | (500,405) | (650,327) | 190x120 -> 356x225 | yuksek, olcek 0.45 | ADD | sol yanan sur parcasi (440..560, 370..430); yangin ve kor |
| 3 | duman_sutunu | 1 | (495,300) | (640,130) | 120x200 -> 225x375 | orta | NORMAL (koyu) + ADD ust | sol surdan yukselen duman (470..540, 270..400) |
| 4 | yangin_buyuk | 2 | (1075,455); (1165,405) | (1728,421); (1896,327) | 130x90 -> 244x169 | orta, olcek 0.35, 2 adet | ADD | sag cit boyunca yanan cit (980..1200, 330..490) |
| 5 | duman_sutunu | 2 | (1150,340); (1255,290) | (1868,206); (2065,112) | 100x180 -> 188x338 | orta, 2 adet | NORMAL (koyu) | sag cit dumanlari |
| 6 | isik_huzmesi | 1 | (290,190) | (256,-76) | 300x260 -> 562x488 | dusuk (mavi ay isigi) | ADD tint mavi | ay (160,35)den sol ust agaca inen isik huzmesi (200..360, 120..250) |
| 7 | sis_bandi | 1 | (300,830) | (274,1124) | 900x160 -> 1688x300 | dusuk | SCREEN (mavi) | alt orman sisi |
| 8 | parcacik_seti | 2 | (500,400); (1100,440) | (650,318); (1774,393) | 120x160 -> 225x300 | dusuk, kivilcim | ADD | iki yangin ustunde kivilcim/kul |

Satir: 8, butce puani toplam: 10 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Yanan surlar: yuvarlak turuncu leke YOK; alev dili sekli (yangin_buyuk) ve kor; leke yalniz kor_isigi icin ve kenari yumusak.
- Gece zemini: bolgeyi aydinlatan/karartan koyu yuvarlak hale YOK.
- Tepe yolundaki mesale dizisi cok kucuk: cizgi/hat halinde parlak seridle degil tek tek alevle.
- Kuzgun sancaklari (830..860, 230..300), (860..880, 470..590), (290..380, 560..670) bukulmez.

## s2t: Bolum 2 ilk ziyaret (yanan degirmen)
Resim: `harita02_tam_v3.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | yangin_buyuk | 1 | (330,250) | (331,37) | 420x300 -> 788x562 | yuksek, ana efekt | ADD | yanan degirmen (190..540, 120..340): ana alev cati ve kolden; kendi sekliyle yamuk degil |
| 2 | duman_sutunu | 1 | (540,100) | (724,-244) | 330x330 -> 619x619 | yuksek | NORMAL (koyu) + ADD alt | degirmenden kalkan kalin duman (400..700, 0..200) |
| 3 | parcacik_seti | 1 | (430,60) | (518,-320) | 300x200 -> 562x375 | orta, kivilcim | ADD | alevin ustundeki kivilcim/kul (350..560, 20..140) |
| 4 | su_parilti | 1 | (90,340) | (-119,206) | 230x150 -> 431x281 | orta | SCREEN | soldaki dere (0..230, 270..420), alev yansimasi da |
| 5 | mesale | 6 | (155,138); (712,150); (800,155); (868,152) +2 | (3,-173); (1047,-151); (1212,-141); (1340,-147) +2 | 40x64 -> 75x120 | orta, 6 adet tek parti | ADD | ust orman kenari mesaleleri |
| 6 | mesale | 3 | (210,925); (608,960); (1243,925) | (106,1302); (852,1368); (2043,1302) | 40x64 -> 75x120 | orta, 3 adet | ADD | alt orman kenari mesaleleri |
| 7 | pencere_isigi | 4 | (232,271); (302,278); (1232,376); (1328,397) | (147,76); (278,89); (2022,273); (2202,312) | 40x50 -> 75x94 | dusuk titrek, 4 adet | ADD | degirmen pencereleri ve kapi fenerleri |
| 8 | kor_isigi | 1 | (480,305) | (612,140) | 120x70 -> 225x131 | dusuk | ADD | alevin tabaninda kor (440..540, 290..330) |

Satir: 8, butce puani toplam: 8 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- YANGIN yuvarlak turuncu LEKE olarak YOK: alev dil dil, yukari dogru incelen, kenari yumusak ve gurultulu olmali.
- Bugday alanlari (0..470, 470..650), (0..1536, 770..900), (1170..1536, 640..740): dikdortgen/elips bolgede bukme veya dalga YOK. Bugday statik kalir (ruzgar etkisi gerekirse yalniz tek tek basak parlamasi, bolge bukmesi degil).
- Degirmen carki (370..470, 235..330) ve cati kirisleri bukulmez; yalniz ustune alev biner.
- Mesalelerin cevresinde koyu halka YOK.

## s2d: Bolum 2 donus (yagmur, sel)
Resim: `harita02_donus.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | yagmur | 1 | (768,512) | (1152,528) | 1536x1024 -> 2880x1920 | orta tam ekran, 2 katman | NORMAL/ADD | resimde yagmur var; yalniz egik cizgi kayan doku, aci resimdeki ile ayni (yaklasik 12 derece sagdan) |
| 2 | yildirim | 1 | (1190,45) | (1943,-348) | 260x160 -> 488x300 | seyrek (8-14 sn) | ADD | sag ustteki simsek (1090..1250, 0..100), kisa parlama |
| 3 | isik_huzmesi | 1 | (230,70) | (143,-301) | 260x200 -> 488x375 | dusuk | ADD | sol ustten gelen soguk isik (150..330, 0..180) |
| 4 | su_parilti | 1 | (280,320) | (237,168) | 560x280 -> 1050x525 | orta | SCREEN | sel altinda kalan sol arazi (0..560, 180..470): halka dalgacik ve parilti |
| 5 | su_parilti | 1 | (640,840) | (912,1143) | 560x120 -> 1050x225 | dusuk | SCREEN | sel altindaki saman yigini alani (350..900, 780..900) |
| 6 | duman_sutunu | 1 | (375,170) | (415,-113) | 100x120 -> 188x225 | dusuk | ADD (gri-beyaz) | yikik degirmenden ince duman (350..400, 130..200) |
| 7 | mesale | 5 | (720,155); (800,160); (990,165); (1245,175) +1 | (1062,-141); (1212,-132); (1568,-123); (2046,-104) +1 | 36x56 -> 68x105 | dusuk (yagmurda sonuk), 5 adet | ADD | ust mesaleler |
| 8 | kor_isigi | 2 | (175,505); (360,605) | (40,515); (387,702) | 70x50 -> 131x94 | dusuk, 2 adet | ADD | sulara dusmus dumanli mesaleler (160..200, 490..520), (340..390, 585..620) |

Satir: 8, butce puani toplam: 9 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Yagmur dikdortgen bandi olarak gorunmesin: tum ekrana kayan doku, kenar yok.
- Sel/su yuzeyine elips alan bukme YOK; yalniz acik parilti.
- Kamisliklar (270..350, 320..400), (440..600, 390..480), (260..440, 490..560) bukulmez.
- Yildirim bulut sekli cizmesin; yalniz acik parlama.

## s3t: Bolum 3 ilk ziyaret (daglik, selale)
Resim: `harita03_tam_v3.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | selale_kopuk | 1 | (1270,200) | (2093,-57) | 120x280 -> 225x525 | orta, selale boyunca dikey | ADD | selale (1210..1320, 80..350): dikey akis ve alt kopuk |
| 2 | su_parilti | 1 | (1265,350) | (2084,224) | 150x70 -> 281x131 | dusuk | SCREEN | selale dibindeki havuz (1180..1320, 330..370) |
| 3 | sis_bandi | 1 | (1260,330) | (2074,187) | 220x100 -> 412x188 | dusuk | SCREEN | selale buhari/serpinti |
| 4 | isik_huzmesi | 1 | (1030,40) | (1643,-357) | 320x200 -> 600x375 | dusuk | ADD | kuzgun kayaligi ustunde gun isigi (900..1200, 0..150) |
| 5 | sis_bandi | 1 | (250,70) | (181,-301) | 700x140 -> 1312x262 | cok dusuk | SCREEN | sol ust daglarda ince sis (0..600, 0..150) |

Satir: 5, butce puani toplam: 5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Dag/kaya yuzeyine bukme YOK; kayalik sabit.
- Kuzgunlar (860..1160, 10..190) resimde sabit; hareketli kus YOK (G9b: figur yok, ayri is).
- Selalenin kenari sert dikdortgen olmasin: seritin iki yani alfa 0.

## s3d: Bolum 3 donus (kar firtinasi)
Resim: `harita03_donus.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | kar | 1 | (768,512) | (1152,528) | 1536x1024 -> 2880x1920 | orta, 2 katman (ondeki iri, arkadaki ince) | NORMAL/ADD | tam ekran yavas kar; resimde kar var, kaydirma dokusu |
| 2 | su_parilti | 1 | (1280,210) | (2112,-38) | 170x260 -> 319x488 | dusuk (mavi-beyaz buz parilti) | SCREEN | donmus selale (1150..1380, 60..340): parilti kayar, buz kirilmaz |
| 3 | duman_sutunu | 1 | (1015,350) | (1615,224) | 60x90 -> 112x169 | cok dusuk | ADD | mancinik yaninda ince duman (1000..1030, 330..380) |
| 4 | sis_bandi | 1 | (200,100) | (87,-244) | 700x140 -> 1312x262 | dusuk (mavi) | SCREEN | sol ust kar sisi |
| 5 | sis_bandi | 1 | (700,880) | (1024,1218) | 1000x150 -> 1875x281 | dusuk (mavi) | SCREEN | alt kar sisi |

Satir: 5, butce puani toplam: 7 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Kar katmani sert dikdortgen/serit gibi gorunmesin; tum ekran.
- Buz selale sekli bozulmaz; parlak elips leke YOK.
- Yuvalarin (koyu halkalar) uzerine kar parcacigi kalinlasmasin (okunurluk).

## s4t: Bolum 4 ilk ziyaret (maden vadisi, dere)
Resim: `harita04_tam.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | su_parilti | 4 | (230,180); (430,300); (450,650); (700,830) | (143,-94); (518,130); (556,787); (1024,1124) | 180x420 -> 338x788 | orta, 4 parca (dere boyunca, doner) | SCREEN | dere (150..300, 0..450), (330..560, 520..1000): akis yonunde parilti |
| 2 | selale_kopuk | 2 | (400,545); (560,720) | (462,590); (762,918) | 180x120 -> 338x225 | orta, 2 adet | ADD | kopruden sonra ve ikinci akinti kopugu (330..470, 520..600) |
| 3 | duman_sutunu | 3 | (470,130); (1370,60); (150,690) | (593,-188); (2281,-320); (-7,862) | 80x150 -> 150x281 | dusuk, 3 adet | ADD (acik) / NORMAL | maden bacalari: (460..510,80..170), (1360..1400,20..90), (110..170,650..720) |
| 4 | pencere_isigi | 3 | (603,205); (1330,130); (188,800) | (843,-48); (2206,-188); (64,1068) | 50x50 -> 94x94 | dusuk titrek, 3 adet | ADD | maden girisi fenerleri |

Satir: 4, butce puani toplam: 3.5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Dere yuzeyine elips/dikdortgen bukme YOK: akis, kiyiyi keser; tas kenarlarina tasma YOK (kayalar sabit).
- Kopru (330..450, 420..520) ve tas kemer sabit.
- Agaclar (ozellikle alt sag orman 1100..1500, 740..1000) dalgalanmaz.

## s10t: Bolum 10 ilk ziyaret (sonbahar harabe)
Resim: `harita10_tam_v2.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | kor_isigi | 2 | (330,525); (1255,650) | (331,552); (2065,787) | 180x90 -> 338x169 | orta, 2 adet; kor catlak sekilli | ADD | yanan yer catlaklari (250..410, 480..570), (1150..1330, 600..690) |
| 2 | duman_sutunu | 2 | (345,485); (1280,595) | (359,477); (2112,684) | 70x110 -> 131x206 | dusuk, 2 adet | ADD (gri) | catlaklardan ince duman |
| 3 | isik_huzmesi | 1 | (740,60) | (1100,-320) | 260x150 -> 488x281 | dusuk | ADD | buyuk yuz heykelinin ustunden ince gun isigi (660..830, 0..110) |
| 4 | parcacik_seti | 3 | (1400,200); (120,210); (1300,850) | (2337,-57); (-63,-38); (2150,1162) | 300x260 -> 562x488 | dusuk, yaprak dusmesi, 3 bolge | NORMAL | kirmizi/turuncu agac altinda dusen yapraklar (1280..1536,80..320),(30..250,100..320),(1200..1450,760..950) |
| 5 | sis_bandi | 2 | (200,70); (700,940) | (87,-301); (1024,1330) | 700x130 -> 1312x244 | cok dusuk | SCREEN | ust sol ve alt orman sisi |

Satir: 5, butce puani toplam: 4.5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Heykel yuzu (810..1100, 10..260), sutunlar, gargoyllar sabit; yuz/tas bukme YOK.
- Lav catlagi ELIPS leke gibi olmasin: catlak cizgisini izleyen, kenari yumusak.
- Yaprak parcacigi yola/yuva uzerinde yogunlasmasin.

## s10d: Bolum 10 donus (kar, kamp)
Resim: `harita10_donus.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | kar | 1 | (768,512) | (1152,528) | 1536x1024 -> 2880x1920 | orta, 2 katman | NORMAL/ADD | tam ekran kar |
| 2 | yangin_buyuk | 2 | (488,212); (425,790) | (627,-34); (509,1049) | 110x90 -> 206x169 | orta, olcek 0.3, 2 adet | ADD | kamp atesleri (450..530,190..235), (385..470,770..820) |
| 3 | duman_sutunu | 1 | (480,160) | (612,-132) | 70x120 -> 131x225 | dusuk | ADD (gri) | kamp atesi dumani (460..500,130..210) |
| 4 | parcacik_seti | 2 | (488,200); (425,780) | (627,-57); (509,1030) | 100x120 -> 188x225 | dusuk, kivilcim | ADD | kamp atesleri ustunde kivilcim |
| 5 | isik_huzmesi | 1 | (770,60) | (1156,-320) | 280x220 -> 525x412 | dusuk (mavi ay isigi) | ADD | ust orta soguk huzme (700..830, 0..170) |
| 6 | su_parilti | 1 | (700,820) | (1024,1106) | 360x150 -> 675x281 | dusuk (buz) | SCREEN | donmus havuz (520..880, 740..890): buz parilti |

Satir: 6, butce puani toplam: 9 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Kamp atesinin cevresine koyu halka veya turuncu yuvarlak leke YOK.
- Kar yuvalari (koyu halkalar) gizlemesin: on katman ince.
- Buyuk yuz heykeli ve gargoyllar bukulmez.

## s13t: Bolum 13 ilk ziyaret (demirci/Kale, alacakaranlik)
Resim: `harita13_tam_v2.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | yangin_buyuk | 1 | (745,238) | (1109,14) | 220x130 -> 412x244 | yuksek, ocak agzi, olcek 0.55 | ADD | ocak (650..830,190..290): alev ve isik; sekli ocak agzina uyar |
| 2 | parcacik_seti | 2 | (690,265); (800,170) | (1006,65); (1212,-113) | 160x160 -> 300x300 | orta, kivilcim | ADD | ors ustu (640..740,250..290) ve ocak ust (780..830,150..200) |
| 3 | duman_sutunu | 3 | (830,120); (150,375); (238,612) | (1268,-207); (-7,271); (158,716) | 70x150 -> 131x281 | dusuk-orta, 3 adet | ADD (acik) | ocak bacasi (810..860,70..180), kulübe bacasi (130..170,340..420), kazan buhari (215..260,590..630) |
| 4 | selale_kopuk | 1 | (130,160) | (-44,-132) | 110x160 -> 206x300 | orta | ADD | sol ust selale (95..175, 80..230) |
| 5 | su_parilti | 1 | (400,215) | (462,-29) | 170x40 -> 319x75 | dusuk | SCREEN | degirmen kanali (330..470,195..230) |
| 6 | pencere_isigi | 4 | (130,533); (250,520); (60,640); (95,645) | (-44,567); (181,543); (-176,768); (-110,777) | 46x50 -> 86x94 | dusuk titrek, 4 adet | ADD | iki ev pencereleri |
| 7 | mesale | 2 | (795,180); (905,212) | (1203,-94); (1409,-34) | 36x56 -> 68x105 | orta, 2 adet | ADD | ocak yanindaki meshale/alev (780..820,150..200), (895..920,200..225) |
| 8 | sis_bandi | 1 | (1250,140) | (2056,-170) | 500x100 -> 938x188 | cok dusuk (mor) | SCREEN | uzak tepelerdeki sis (1100..1450,100..170); hayaletler resimde sabit |

Satir: 8, butce puani toplam: 8.5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Hayaletler/golgeler (1165..1450, 110..170) bukulmez; uzerlerine yeni figur yok.
- Ocak alevi YUVARLAK turuncu leke olmasin: dil dil alev + ocak agzi kenarina oturan isik.
- Pencereler dikdortgen sari leke degil: pencere seklini izleyen parilti, yumusak kenar.
- Su cark (200..270,125..200) dondurulmez/bukulmez (statik).

## s13d: Bolum 13 donus (gece, donmus demirci)
Resim: `harita13_donus.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | yangin_buyuk | 1 | (745,238) | (1109,14) | 220x130 -> 412x244 | yuksek, olcek 0.55 | ADD | ocak (650..830,190..290) |
| 2 | parcacik_seti | 2 | (690,265); (800,170) | (1006,65); (1212,-113) | 160x160 -> 300x300 | orta, kivilcim | ADD | ors ustu ve ocak ust |
| 3 | duman_sutunu | 7 | (470,110); (630,95); (760,85); (1020,95) +3 | (593,-226); (893,-254); (1137,-273); (1624,-254) +3 | 60x120 -> 112x225 | dusuk, 7 adet tek parti | ADD (acik) | evlerin bacalari ve kazan buhari |
| 4 | pencere_isigi | 9 | (130,525); (250,520); (60,640); (105,645) +5 | (-44,552); (181,543); (-176,768); (-91,777) +5 | 40x45 -> 75x84 | dusuk titrek, 9 adet tek parti | ADD | ev pencereleri |
| 5 | kar | 1 | (768,512) | (1152,528) | 1536x1024 -> 2880x1920 | cok dusuk, 1 katman (don tozu) | NORMAL/ADD | gece hafif kar |
| 6 | su_parilti | 1 | (140,170) | (-26,-113) | 100x130 -> 188x244 | dusuk (buz mavisi) | SCREEN | donmus selale/cark (95..180,80..230) |
| 7 | goz_parlamasi | 1 | (1370,65) | (2281,-310) | 90x50 -> 169x94 | dusuk nabiz, mor | ADD tint mor | sag ustteki mor tac isigi (1320..1420, 45..80); yanip sonme |

Satir: 7, butce puani toplam: 8.75 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Evlerin cati buz saplari ve duman bukulmez.
- Pencere isigi koyu halkayla cevrilmesin.
- Mor tac isigi buyuk elips haleye donusmesin (maks 90x50 px).

## s12d: Bolum 24 (s12 donus; kis alacakaranlik) GENIS 1920x1280
Resim: `harita12_donus_genis.png` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | kar | 1 | (960,640) | (1156,532) | 1920x1280 -> 3600x2400 | dusuk-orta, 2 katman | NORMAL/ADD | tam ekran; resimde kar var; genis yanlarda da devam eder |
| 2 | isik_huzmesi | 1 | (1380,300) | (1943,-106) | 220x260 -> 412x488 | orta (a 0.45) | ADD | bulut aralindan inen gun isigi (1300..1470,190..420) |
| 3 | yangin_buyuk | 1 | (1505,410) | (2178,100) | 130x80 -> 244x150 | orta, olcek 0.3 | ADD | yanan sur (1470..1560,385..435) |
| 4 | duman_sutunu | 1 | (1500,330) | (2168,-50) | 160x170 -> 300x319 | orta, KOYU | NORMAL (alfali RGBA) | yanan surdan kalkan KOYU duman (1440..1560,270..400): ADD karanlik duman cizmez |
| 5 | yangin_buyuk | 1 | (463,462) | (224,198) | 70x50 -> 131x94 | dusuk, olcek 0.2 | ADD | yanan ahsap kopru (440..490,440..480); kucuk alev + ince duman |
| 6 | su_parilti | 1 | (400,545) | (106,354) | 280x160 -> 525x300 | dusuk (buz mavisi) | SCREEN | donmus nehir (250..560,380..610): buz parilti |
| 7 | kor_isigi | 3 | (860,455); (1015,450); (1160,445) | (968,185); (1259,176); (1531,166) | 70x170 -> 131x319 | dusuk-orta, mavi, 3 adet | ADD tint mavi | uc buz yarigi mavi isigi (780..900,390..520),(950..1060,390..520),(1110..1220,390..510) |
| 8 | sis_bandi | 1 | (700,290) | (668,-124) | 900x70 -> 1688x131 | cok dusuk | SCREEN | vadi sisi (300..1100,260..320) |

Satir: 8, butce puani toplam: 11.5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Yanlar (0..190, 1730..1920 px genis serit): efekt YOK (orta alan resim, yanlar yalniz manzara); kenara tasan efekt dikis gosterir; kar disinda ekleme yok.
- Buz yariklari: yuvarlak mavi leke degil, yariga uzayan dar isik.
- Duman KOYU: ADD kullanilirsa gorunmez; NORMAL alfa.
- Bayrak (1355..1460,390..560) ve sancaklar bukulmez.

## s15t: Bolum 15 ilk ziyaret (gun batimi harabe) [resim: assets/harita_stage15_tam.webp 3840x2160 -> 1536 olcegine indirilmis; gelen klasorunde yok, ONAY DURUMU BELIRSIZ]
Resim: `s15tam (assets)` (paket11/gelen).

| # | efekt | adet | resim px (x,y) | dunya (x,y) | kaplama px -> birim | yogunluk | blend | neden |
|---|---|---|---|---|---|---|---|---|
| 1 | yangin_buyuk | 1 | (470,235) | (593,9) | 180x80 -> 338x150 | orta, olcek 0.4 | ADD | yikik yanan odun yigini (390..560,190..270) |
| 2 | yangin_buyuk | 1 | (1160,810) | (1887,1087) | 150x70 -> 281x131 | orta, olcek 0.35 | ADD | alt sag kamp atesi (1060..1230,770..840) |
| 3 | duman_sutunu | 2 | (490,150); (1150,760) | (631,-151); (1868,993) | 110x160 -> 206x300 | orta, 2 adet | ADD/NORMAL | iki atesten yukselen duman (440..520,90..210), (1130..1190,700..790) |
| 4 | kor_isigi | 1 | (600,330) | (837,187) | 240x80 -> 450x150 | dusuk | ADD | yanik zeminde kor (480..720,290..370) |
| 5 | isik_huzmesi | 1 | (1175,60) | (1915,-320) | 420x260 -> 788x488 | orta (gun batimi isinlari, ADD turuncu) | ADD | gunes (1175,60) etrafinda isin (1000..1350,0..160) |
| 6 | sis_bandi | 2 | (1150,150); (450,50) | (1868,-151); (556,-338) | 500x100 -> 938x188 | dusuk, 2 adet | SCREEN | vadi sisi (1000..1350,110..200), (300..640,0..100) |

Satir: 6, butce puani toplam: 7.5 (hedef <=10), ekranda ayni anda onerilen <=6 satir.

**KACINILACAK (video kusurlarindan):**
- Ates cevresine yuvarlak turuncu leke YOK.
- Mancinik (580..720,120..240), sancaklar (110..160,20..200) ve (1360..1450,700..880) bukulmez.
- Sag ortadaki yol ucu (1390..1460,380..440) ve yuvalar etkilenmez.

## OZET TABLO
| harita | satir | butce puani | toplam nokta (ornek) |
|---|---|---|---|
| s1t | 8 | 7.25 | 21 |
| s1d | 8 | 10 | 20 |
| s2t | 8 | 8 | 18 |
| s2d | 8 | 9 | 13 |
| s3t | 5 | 5 | 5 |
| s3d | 5 | 7 | 5 |
| s4t | 4 | 3.5 | 12 |
| s10t | 5 | 4.5 | 10 |
| s10d | 6 | 9 | 8 |
| s13t | 8 | 8.5 | 15 |
| s13d | 7 | 8.75 | 22 |
| s12d | 8 | 11.5 | 10 |
| s15t | 6 | 7.5 | 8 |

Genel: 13 harita (7 ilk ziyaret + 7 donus kaydi; s1t,s2t,s3t,s4t,s10t,s13t,s15t / s1d,s2d,s3d,s10d,s12d,s13d), satir 4-8; s12d butce 11,5 (>10): kar ikinci katmanini ve sis_bandi'ni kapatinca 8,5; bu haritada kar 1 katmana indirilmeli.; hicbiri 8 satiri asmiyor; kar/yagmur (3 puan) olan haritalar (s2d, s3d, s10d, s12d, s13d) toplam puani <=10 tutmak icin ikinci katmani kapatabilir (mobil dusuk mod).

## DURUST SINIRLAR
- Koordinatlar gozle okundu (±15 px); boyutlar kaplama kutusu tahmini. Alev/duman gercek sekli kutuphane varliginin kendisi belirler.
- s15t resmi `gelen/` altinda YOK; `assets/harita_stage15_tam.webp` (3840x2160) 1536x1024 olcegine indirilerek incelendi: gunluk onayli surum olmayabilir.
- Gelen resim surumleri: s2/s3 icin son surum (v3), s10/s13 icin v2 alindi; onayli surum farkliysa yerler cok kayabilir (zemin ayni sahne). `harita04_tam` tek surum.
- s1t icin hem 1536 hem genis resim var: genis (harita01_tam_genis.png) kullanildi; ofset sidecar (191,127).
- Yeni haritalar (s5-s9, s11, s14, s16 ...) bu tur kapsami disinda.
