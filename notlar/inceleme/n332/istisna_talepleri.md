# ISTISNA TALEPLERI (kol A; yetki yalniz inceleyende, esik gevsetilmedi)

## h12t: n303 madde 1 KIRMIZI (korumasiz giris koridoru 224 br, esik 150)
- Olcum: ust kol (3. yol) (390,-22)->(401,140) 224 br ekran ici, ilk plaka G1 (330,380) yaninda baslar. Dogus (390,-22) oyun alani disinda (madde 10 yesil), boyali yol zaten ormana giriyor (silme yok).
- Neden: korumak icin ust kola plaka (y<350) koyunca 1050x450 bantta tasiyor (olcum: (300,300),(520,300),(470,260),(560,330) adaylarinda bant [12]/[1,4] kirmizi; y=365-372 plaka bant temiz ama menzile 224 br'yi indirmiyor: korumasiz 2 kalir). Dogusu (400,140)'a cekmek madde 1'i yesil yapar ama madde 10 (dogus alan disi) KIRMIZI olur.
- Alternatifler: (a) plaka/yol: yolu (400,140)'tan baslatmak (madde 10 istisnasi, dogus boyali yolun ormana girdigi yerde, 3 ekranda da kadraj icinde); (b) kamera: B+ acilis ust siniri ~25 br yukari alinirsa y<350 plaka bantta sigar (kol C/D karari). Varsayilan: dogus disarida (390,-22), madde 1 istisnasi.

## h14d: n303 madde 10 alt kol dogus 667x375'te 25 br kadraj icinde
- Olcum: alt kol dogus (918,1195): 844x390 kadraji y 1193'e kadar, 1050x450 1143'e kadar (ikisinde disinda); 667x375 y 1220'ye kadar (25 br icinde). Oyun alani (0..2304 x 0..1296) icinde -> madde 10 KIRMIZI.
- Neden: dogusu y>1296'ya alinca madde 1 KIRMIZI 264 br; plaka yakinina (800,1060)/(1030,1060) konunca ust sira (1,2,3,4) 844x390 ve 1050x450 bantta tasiyor.
- Alternatifler: (a) plaka/yol: alt kolu tamamen kaldirmak ya da ust/sol kollara baglamak (yol duzeni degisir); (b) kamera: 667x375'te alt siniri 25 br yukari. Varsayilan: dogus (918,1195) ile madde 10 istisnasi.

## h08t: n303 madde 1 KIRMIZI (sol alt kol korumasiz parca (-90,934)->(188,895): 384 br, ekran ici ~259 br; esik 150)
- Neden: G7/G10 (330,770)/(420,500) yola -15/-26 px (yolun uzerinde) oldugu icin tasindi (n330 madde 9 kurali, yola >=30 px). Kolu koruyacak her aday ((100..300, 800..880)) ya yola -25 px biner ya da 667x375/1050x450 bandini tasirir; yola 30 px uzak aday kapsama disi.
- Alternatif: (a) yol/plaka: alt-sol kolun baslangicini (188,895)'e cekmek (yol duzeni); (b) kamera: yok. Varsayilan: madde 1 istisnasi; G1 (510,631) yola 21 px (30 istenen) kalir.

## h99t (stage99_tam): n303 madde 6 (G8h) KIRMIZI + madde 4 KIRMIZI
- Madde 6: iki kol arasi sagda (1459,807..855) bos yuva yeri 15 aday; oraya konan plaka (1470,839) kule kopru/kapi alanini ortuyor (madde 9). Alternatif (a): F'yi sola/yukari almak; (b) yok.
- Madde 4: dE 17.4 (esik 12): F cayirlik zeminde, yol ile zemin dokusu farkli; istemdeki tas gecis boyatilir.
- G11 (740,690) iki kol arasinda yola 11 px (g8h icin tutuldu).

## h12t (N334 guncel): madde 1 KIRMIZI: alt kol korumasiz (-90,1076)->(167,1010) 368 br, ekran ici ~239 br (esik 150/G8a 270). Plakalar yeniden yerlesti (G1 G4 G5 G9 G10 G11 yola/kule ihlali giderildi; G10 cikarildi: (80..150,850..990) adaylari yola -26 px / bant tasmasi / SERT). Ust kol artik korunuyor.

## h16d (N334): madde 1 KIRMIZI 'gereksiz' G7 (1251,840) dusuk kapsama; madde 6 KIRMIZI (g8h bos yer 3 aday = merkez kemik obegi, korunacak); madde 4 dE 22.8. Plaka yerlestirme: kemik/kaya dokusu skoru (n334_zemin.py) ile G3 G5 G8 tasindi; G7 (130,870) kaya cikintisi ve G9 (870,730) kemik ucu: istemde temizleme cumlesi. Plaka sayisi 9.

## h08d (N334): n303 8/8 ama madde 9 plaka-yola ihlalleri COZULEMEDI: G4 6 px, G5 -26, G8 13, G9 -26, G12 6 (n330_ara r<=400 temiz aday yok; elle denemeler ust sirayi 1050x450 bandina tasiriyor); G11 (1190,860) rihtim kenari: g8h icin gerekli (kaldirilinca 14 bos aday), istemde duz tas yama cumlesi. Alt kol oyun yolu x<135 boyali yola oturtuldu (y 919 -> 962/947). Halka ici direk/gemi/iskele temizleme cumlesi eklendi.

## h14d (N334): yol F'ye soldan-asagidan baglandi (sol kule tabani degil), istemde ROAD END cumlesi; G4 (1080,330) yola -4 px: (1140,330)'a alinca ust kol korumasiz 160 br (madde 1 kirmizi) -> -4 px tercih edildi (inceleyen karar).

ISTISNA TALEBI h11t_e: madde 1 giris kolu 401 br (G9 530,770 ile 364 ama madde 5 kirmizi) (esik 270): 11. plaka (130,1040) eklenince madde 1 yesil ama madde 5 kirmizi (G1,G2,G3,G8 bant tasar); yapisal catisma, 10 plakali duzen secildi. Yuvalar yola>=30 px (G3,G5,G9 tasindi).

ISTISNA TALEBI h08d: madde 6 G8h 7 bos aday (1195-1243,543-591) iki kol arasi: o bolgede plaka yola 2-25 px (kural 30) oldugundan yuva konamaz; 9 plaka. Zemin: G3/G7 direk, G8 rihtim+sandal 'cover' cumlesiyle (N335).

ISTISNA TALEBI h99t: madde 6 G8h 6 bos aday (715-787,687) iki kol arasi, yeni ust kol baglantisi (1150-1178,500-690) ve alt yol arasinda: o noktada plaka yola 11-23 px; 9 plaka. madde 4 dE 28.0: yol sonu zemini istemde tas-toprak gecisle boyatiliyor, resim sonrasi olculecek.

ISTISNA TALEBI h08t: madde 1 giris kolu 395 br ekran ici (esik 270): bant (y 344-910) yuvalarin giris tarafina ek plaka (y 1050/270) eklenmesine izin vermiyor (m5 kirmizi olur). Ayrica COVER plaka sayisi 9 (>4): harita ates/cit/krater dolu, bant y araligi disinda temiz zemin yok; 'yalniz cover' cozumu kabul edilirse sorun yok.

ISTISNA TALEBI h09d: madde 1 giris kolu 432 br (esik 270): sol kenar ile ilk plaka arasi lav/ucurum; sag-sol yuva alani yok. Zemin: G4,G7,G8,G9 lav/ucurum COVER cumlesi (4 plaka).

ISTISNA TALEBI h14d: madde 1 ust giris kolu 160 br (esik 150): G4 yola -4 px duzeltmesi icin (1130,340) yapildi; (1080,330) yola -4 px, (1086-1100,330) yola 0-9 px: ikisi birden saglanamiyor.

ISTISNA TALEBI h09d: sağlam zeminde yalniz 7 yuva rahat (yola/halka/bant/HUD temiz); 9 plaka icin G7 ve G9 lav nehri uzerinde dar bir yere 'platform' cumlesiyle konuldu; nehri tikayan genis COVER yerine dar platform. Min 9 kurali.

## GUNCEL (N335 goz 4) - bayat satirlarin yerine
ISTISNA TALEBI h12t (guncel): madde 1 KIRMIZI iki kol: alt kol (-90,1076)->(311,937) 584 br, ekran ici ~452 br; ust kol (390,-22)->(448,259) 400 br, ekran ici ~400 br (esik 150/G8a 270). Onceki '239 br' satiri BAYAT. Neden: giris koridoru ile ust sira plaka/bant/HUD yapisal catismasi; yuva yola>=30 px ve HUD temiz (3 ekran).
ISTISNA TALEBI h11t_e (guncel): madde 1 korumasiz giris kolu (-288,947)->(335,790) 896 br, ekran ici ~481 br (onceki '401' BAYAT). G3 kripta kapisi ustunden (1330,540)'a tasindi (kule G9'u ortmuyor, HUD temiz). Mavi halka E modeliyle duzeltildi (x 955-1351, y 432-639).
ISTISNA TALEBI h14d (guncel): madde 1 ust kol (1070,-20)->(1041,90) 160 br, ekran ici ~160 br (esik 150); G9 (1220,880)'e alindi (G7 kulesi orter kurali). m10 alt kol istisnasi ayni.
ISTISNA TALEBI h16d (guncel): madde 1 'gereksiz' G7 (1251,840) (G6 (1160,700)'e alinca G6/G7 kule ortmesi giderildi, G7 baska yere tasininca kopru/kapi alanini ortuyor); madde 4 dE 22.8 (resim sonrasi olculur); madde 6 artik YESIL.
ISTISNA TALEBI h11d: ust kaynak cubugu: G8 (244,404) kulesi 844x390'da %40 (plaka %0); G8 kripta cephesi uzerinde, baska yer yola <30 px ya da cephe ustunde: kabul istenir.

NOT: h13t m8 (3_/1_sablon tuval hizasi) n303_kontrol.py hizalama destegiyle kokten cozuldu (esik degismedi), istisna YOK.
ISTISNA TALEBI h13d: madde 1 alt kol giris (-287,1026)->(143,1033) 584 br, ekran ici ~194 br (esik 150/G8a 270): G10 (260,800) kahraman HUD cercevesi 667x375'te plaka ortusmesi yuzunden (200-255,805-830 adaylari %3-16 ortuyor); yapisal catisma. Ust bar yumusak: 1050x450 G2 %45, G3 %37 (plaka %0); ust giris korumasi icin ust sira plakalar y~290-335.

## N336 (yuva optimizasyonu resim sonrasi)
h08d: G8 (deniz/sandal ustu) KALDIRILDI, 8 plaka; m1 KIRMIZI (plaka 8<9 + giris kollari korumasiz ~248 br) + m6 KIRMIZI (15 bos aday): kaide ayri varlik, yuva optimizasyonu resim gelince.
h09d: G7 (500,520) dunya (880,470) = Image 3 px (587,488) duz bazalta alindi (onceki 'basalt (622,488)' iddiasi birim karisikligiydi: 622,488 piksel degil dunya birimiydi), G9 (320,800) lav ustunde KALDIRILDI, lav platform/kapatma cumleleri cikarildi (kale halkasi ici nehir haric); 8 plaka; m1 KIRMIZI (plaka 8<9, giris kolu (-90,476)->(382,682) ekran ici ~595 br): resim sonrasi yeniden yerlesir.
h15t (E asset, N336): m1 KIRMIZI (sol giris 968 br ekran ici ~578 br + F onu 248 br: kaide ayri, resim sonrasi); m7 KIRMIZI: TABLO.genis_resim satiri yok (E asset var, tablo_stage15_tam_e): ISTISNA TALEBI kol C/D TABLO satiri. 12 plaka, HUD gercek 3 ekran temiz.
h04t (N336 goz 6): G5 kaldirildi (boyali yola biniyor), G7 -> ~(706,528)=dunya (1003,521) -> HUD icin (1105,520); 11 plaka; m1 KIRMIZI: giris kolu korumasiz (12,-432)->(403,434) 1576 br ekran ici ~1576 br (yol cok uzun, kaide ayri, resim sonrasi); gercek HUD 3 ekran temiz.
h04d (N336, E asset): m1 KIRMIZI: iki giris kolu korumasiz (ust kol 1472 br ekran ici ~1351 br; sol kol 880 br ekran ici ~463 br): kolun iki yani nehir/kaya/ormanli, sol kenar plakalari HUD kutusuna biniyor; kaide ayri, yuva yeri resim sonrasi kodda. m7 KIRMIZI: TABLO.genis_resim satiri yok (E asset var). 10 plaka, HUD gercek 3 ekran temiz, 3 sahne: eski avlu 5 X.
h02t (N336, E asset): m1 YESIL (12 plaka), m5 YESIL, gercek HUD temiz; kule-ortme notu: G1/G7/G8 kuleleri G4/G3/G1 plakalarini ortuyor (kaide ayri, yuva yeri resim sonrasi kodda); m7 KIRMIZI: TABLO.genis_resim satiri yok (E asset var).
h14t (N336, 3:2 + E): F (1705,860) 844x390 ekrana sigmadi (HUD/ekran, G946 bulunamadi): F (1235,700)'e alindi (yol alt kolun sonundan yukari-saga kavisle, ~496 br kayma, n318_takim2 adayi); m1 KIRMIZI: korumasiz ust giris 592 br (ekran ici ~197 br) + alt U 262 br (kaide ayri); m5/m6/m2/m4/m7/m8 YESIL; gercek HUD plaka sorunsuz, kule G3/G8/G11/G12 baska plakalari ortuyor (yuva yeri resim sonrasi kodda); kale arka kismi runik daire sol kenarini ortuyor (depth: kale onde).
h03d (N336, 3:2 + E; asset tablo_stage3_donus_boyali = t270 TABLO, ko10 TABLO eski: n303 icin N303_IMG ortam degiskeni eklendi, esik yok): F (1890,1003) 844x390'a sigmadi (G YOK) -> F (1700,700) kavisli kuyruk (G946); 10 plaka; m1 KIRMIZI: ust giris kolu korumasiz 1016 br (ekran ici ~618 br) ve orta kol: ust kol cevresinde plaka ancak y<~300 (ust bar) ya da yola <30 px: kaide ayri, resim sonrasi; m5 KIRMIZI: 1050x450 G10 (660,290) ust bar %23 (844x390'ta %30; yola >=30 px icin daha asagi alinamaz); gercek HUD: G2 kulesi G7 plakasini ortuyor; m7 YESIL (SIFT, dogru asset ile).
N339 (goz 8): E y sabiti 722 -> 698 duzeltildi (n335_paket_e/e2/e3, n330/n335_onizleme, n325_tablo lim, n299 kopru_ayagi json h15t/h04d/h02t/h04t). h15t/h04d/h02t/h03t/h04t yeniden uretildi, h11t_e isaretler -10 px kaydirildi. h08d/h09d/h13t vb. (3:2+E, D.geom) etkilenmedi.
ISTISNA TALEBI h04d m4: dE yol-F zemini 18.5 > 12: F'nin yaninda boyali yol taş döseme ile birleşiyor; istem 'repaint that stretch (orange rectangle) as the same dirt road' diyor (tas gecis istemde boyattiriliyor).
h15t/h04d/h02t m7: TABLO.genis_resim satiri yok (kol C/D eklemeli).
h04t: takim G 946 -> 1190 (n318_takim cap 1500; 844x390 siniri), sari kutu/halka 497 px; yuva 11 yeni (e3fast), m1 KIRMIZI giris 1480 br (eski istisna), m5 yesil. h03t G 946 (en fazla 710 sigar; F sag kenara yakin): buyutme yapilamadi.
