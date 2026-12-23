# N306 isaretli resim SAHNE OKUMASI (kol A, 10 harita, 3_duzeltme_isaretli.png TAM BOY acilip bakildi)

Bakis: her resim 1536x1024 tam boy acildi. Soru: isaretler yuvasinda mi, cerceve hayaleti sariyor mu, turuncu F yol ucunda mi, kirmizi X gercekten plaka mi.

## h10t
Sag ortada yari saydam mavimsi kale hayaleti, altinda mavi cerceve; sari ince cizgi eski avlu. Tek kirmizi X (R1) gercek bir plakanin uzerinde, yol S kivriminin ust ucunda: dogru. SORUN: mavi cerceve hayaletin yalniz alt seridini (zemin+rampa) sariyor; hayaletin ust kulleri/kayaliklari cercevenin ustune tasiyor (cerceve ayak izi zarfi, bina yuksekligi degil: kasitli, istemde "ground footprint" yaziyor). Turuncu F yol ucunda (yol F kutusuna giriyor), yalniz sag ust kosesi mavi cerceveyle kesisiyor: kabul.

## h09t
Sol alt kose: kale duvari + rampa hazir, F kutusu sol kenara yapisik (x=10 kirpik) rampanin hemen altinda, yol ucunda: dogru ama kutu cerceveye degiyor (kenar). R1, R2 gercek plakalar. YESIL UYARI: G1 ve G2 halkalari mezar tasi uzerine oturuyor (G1 (843,660) tas, G2 (1275,297) tas): ChatGPT plakayi tasin ustune boyar, tas kaybolur/cakisir; kabul edilebilir ama not.

## h07t
Sol ustte avlu+rampa hazir, F kutusu yol ucunda, rampa ayagi kutunun sag ustunde: dogru. R1 gercek plaka (cadir ustunde). G1 bos zeminde, ustundeki plakaya 30 px yakin (halka kenarlari neredeyse degiyor): sikisik ama gecerli (SERT yok). Hayalet yok (avlu zaten buyuk).

## h07d
F kutusu yol ucunda; AMA kutu sag kenari R2 halkasina ~20 px giriyor (kutu ile kirmizi halka ortusuyor): X boyaliysa F karisabilir. R1-R4 gercek plakalar. G3 halkasi R2'nin hemen altinda, G2 halkasi yol kenarinda (yola biniyor), G1/G4 bos zemin. 7d dogrulayici 250/bant ile yeniden kosulmadi: yesil riskli.

## h03d
Kar haritasi, 6 kirmizi X hepsi gercek plaka; geriye yalniz 4 plaka kaliyor, 6 yesil. G5 halkasi enkaz/mancinik propunun ustune (830,400) biniyor, G1 yolun kenarinda, G3 kayaya degiyor. R3 etiketi R5/G5 etiketleriyle ust uste okunmuyor. Kale + kapi + rampa hazir, F yok (kapi disi). Hayalet yok.

## h14t
Sol yan: R1 gercek plaka (sag ortada), G1 U yolunun sol seridinde, halkanin sol kenari yola ~15 px giriyor. F kutusu rampa ayaginda ama yarisi kaya/ucurum uzerinde (kutunun alt yarisi kaya): yol ucu kutunun sol ust yarisinda: kabul, yol tam kutunun ortasina girmiyor.

## h04d
Kuzeyde R2,R4,R5, orta R3, sagda R1: hepsi gercek plaka. G1/G2/G3/G5 nehir kenari kaya uzerinde (halkalar kayanin ustunde: ChatGPT'nin kayayi silmesi gerekir), G4 duvar dibinde yol bukumunde. F kutusu yol ucunda dogru, alt kenari R1 halkasina giriyor.

## h11t
Sag altta hayalet+mavi cerceve duvar+avlu zeminini sariyor; sari cizgi eski avlu. SORUN (KIRMIZI): turuncu F kutusu (960-1120, 597-680) icinde bir BUILD PLAKASI duruyor (~1020,650): kopru ayagi zemini ile plaka cakisiyor. Yol ucu kutunun sag ust kosesinde (1050,610) ve cerceve ile kesisiyor. Plaka ya kaldirilmali ya F kutusu kayacak: karar gerek.

## h15t
Sag ortada hayalet + mavi cerceve dogru sariyor; F kutusu yol ucunu (alt-sag ucunda) tutuyor, sol kenari solundaki plakanin kenarina degiyor (915-1005 plaka, kutu 1010'dan): bitisik ama ortusmuyor. Kale zeminine bakan kucuk plaka ile cerceve 30 px: kabul.

## h10d
Sag ortada hayalet+mavi cerceve; sari avlu eski. SORUN (KIRMIZI/SARI): turuncu F kutusu (915-1075, 590-675) yolun ALTINDA kaliyor ve gargoyl heykelinin basini kapsiyor; yol ucu (1000,575) kutunun UST kenarinin ustunde. F yeri yolu degil heykeli isaretliyor; 20-60 px yukari/sola alinmali.

## N306 (f) UYARI yesil tasima sonucu (arac: yd/n306_yesil.py, aday gorselleri n306/aday_h*.jpg, SAHNE OKUMASI ile secildi)
- h07t (6,7): COZULDU. Yuva 7 (286,476) kirmizi X ile kalkti, yeni yesil (379,830): bos toprak, kutuklerin yaninda (R2 artik F kutusuna biten plaka, kopru ayagi temizlendi). Kapsama kaybi 2 hucre, menzil_disi [] , SERT/UYARI 0, bant asilmaz. Ilk aday (139,830) kayaligin ustundeydi, reddedildi.
- h04d (2,5): COZULDU. Yuva 5 (1868,187) kirmizi X ile kalkti (R6), yeni yesil G6 (1243,566): yol bukumunun icindeki cayir, patika izlerinin yaninda. Kapsama kaybi 0, SERT/UYARI 0. Diger adaylar nehir/koprunun ustune, R4 uzerine ya da yola biniyordu.
- h09t (4,10): GECERLI ADAY YALNIZ 1 ve o da catlak kaya/lahit kenarinda (1435,566): reddedildi, UYARI (4,10) KALDI -> kol C oyun-ici kare.
- h15t (6,7): adaylar gul kemeri uzerine (211,206) ya da mancinik uzerine (187,38): reddedildi, UYARI KALDI -> kol C.
- h10d (9,11): tek aday kirik sutun ustune (115,326): reddedildi, UYARI KALDI -> kol C.
- h13t (1,3), h13d (6,11): hic gecerli aday yok; h13d (3,9): aday (595,854) gorsel dogrulanmadi (h13 beklemede) -> kol C.

## N306 karar uygulamasi (2. tur)
- h11t: F kutusundaki plaka (yuva 11) KALDIRILDI (kirmizi X + REMOVE/doldur cumlesi, yesil yok). Gecerli temiz yesil yok: adaylar kale duvarina/yola/kemere dusuyor. Plaka 11->10 (min 9), benzersiz kapsama kaybi 9 hucre. Yeni sahne: X plakanin ustunde, F kutusu yol ucunda.
- h10d F: kol C hayalet donusumu F'yi 80 px asagi veriyordu (F y=598); yol ucu TABLO yolundan (1037,586) ile yeniden turetildi, kutu (900,545)-(1060,615): yol ucunu sariyor, heykel disarida. n298_kopru.py F_OVR.
- h14t G1 (187,638) -> (307,614): yol kenarindan cep icine alindi (doku 51 -> 45), kazanc 39.
- h09t G2 (2107,110) -> (1771,38) (doku 41): mezar tasi ustunden bos zemine. G1 (1291,782) mezar tasi ustunde KALDI: temiz aday yok (adaylar catlak kaya/mezar tasi/ust sira).
- h03d G5, h07d G2, h04d G1/G2/G3/G5: doku/engel vetosu ile YENI temiz aday bulunamadi (3d: tek aday doku 79.9; 7d: aday yok; 4d: nehir kayaligi yani yogun, adaylar kayalik/koprubasi/stake ustu). Yesil bu haritalarda DEGISMEDI, engel ustunde: inceleyen karari (G'yi dusurup menzil_disi plakayi birakmak ya da elle konum).

## N308 (h09t, h11t, h15t) sahne okumasi
- h09t: G2 (1222,314), G3 (522,312), G4 (801,314) px mezar tasi alaninda, bayrak/kale duvarina degmiyor; istem gravestones temizletiyor. Mezar tasi yan yana oldugu icin yatay aralik >=250 dunya br (yigilma kurali).
- h11t: G8h bosluk kripta/yol catalinin ici; elle aday (547,467) px plakayla ve yol kenariyla ortusuyor, kripta cati (726,416) yesil olamaz: yerlesimle cozulmedi, inceleyen karari gerekir. Plaka 11 kaldirilmis (F kutusu icinde) olarak kaldi.
- h15t: G1 (735,447) px bahce, cesme ile yanan mancinik enkazi arasi cimen; enkaz temizletiliyor (CLEAR), plaka 6 sag koldan (1021,446) buraya tasindi, G8h 0.

## N310 kopru ayagi (6 harita, gozle 3x + 600x400 kirpma; n306/f3_*.jpg, f_genis.jpg)
- h06d: buzlu su uzerinde ahsap iskele yolu sag ustte tas merdivene baglaniyor; F (1316,598) orta. h02d: kaldirim yolu kapi onundeki tas zemine birlesiyor, yol zaten tas; F (1187,418) yuksek.
- h05d, h16d: yol kirpmada soluk iz olarak zeminde eriyor, kale resmi yok; F (1105,345), (1090,558) dusuk. h08t: yol dikey inip saga donuyor ve kirik cit arasinda soluyor, F (1215,742) dusuk. h12t: yol soldan gelip bozkirda eriyor, F (1205,683) orta.
