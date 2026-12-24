# N306: F dogrulama (kol A istem F  <->  TABLO yol SON noktasi  <->  hayalet JSON F)
Birim: 3:2 E resmi 1536x1024 px (x=(dunya+288)/1,875, y=(dunya+432)/1,875). Kol A F = ko10/teslim/tek/<harita>/istem.txt "road end F (about Image 3 (x,y))". Arac: bu tablo n306 oturumunda uretildi (kod hesabi, ham veri n299/hayalet/*.json + harita_denetim TABLO yollari).

| harita | kol A F | TABLO yol sonu (px) | fark A-yol | hayalet F (kale AYAGI, px) | hayalet F - yol sonu |
|---|---|---|---|---|---|
| h10d | (1055,600) | (1188,546) | **144** | (1135,520) | 59 |
| h11t | (1101,606) | (1193,632) | **96** | (1193,632) | 0 |
| h15t | (1149,585) | (1255,605) | **108** | (1255,605) | 0 |
| h10t | (1072,559) | (1155,579) | **86** | (1156,572) | 8 |
| h13d | (1142,483) | (1203,484) | **61** | (1139,733) | 256 |
| h09t | (150,660) | (209,645) | **60** | - | - |
| h14t | (1130,690) | (1063,689) | **67** | - | - |
| h04d | (1195,525) | (1245,520) | 50 | (1241,564) | 44 |
| h07d | (230,430) | (196,410) | 40 | - | - |
| h07t | (230,430) | (197,430) | 33 | - | - |
| h15d | (1280,470) | (1265,445) | 30 | (1206,380) | 87 |
| h13t | (1150,490) | (1147,492) | 4 | (1136,617) | 125 |
(esik 40 px: h10d, h11t, h15t, h10t, h13d, h09t, h14t, h04d ASILIYOR; h07d sinirda.)

## Gozle dogrulama (kirpmalar: F_h10d.jpg, F_h11t.jpg; KIRMIZI = kol A F, YESIL = TABLO yol sonu)
- **h11t**: kol A F (kirmizi) boyali yolun kapi ayagina OTURUYOR (dogru). TABLO yol sonu (yesil) kapinin ~100 px sag-asagisinda, sisli zeminde: TABLO yol ucu boyali yolun ucu DEGIL. Hayalet F = yol sonu ile ayni noktada (0 fark) -> hayalet F de ayni yere yanlis dusuyor.
- **h10d**: kol A F (kirmizi) yolun ALTINDA, gargoyl heykeline dogru kayik (kol A bulgusu DOGRU, yanlis). TABLO yol sonu (yesil) kapi duvarinin ustunde. Boyali yolun gercek ucu (merdiven/kapi ayagi) ikisinin arasinda: ~(1116,553) +-15 px (gozle). Hayalet F (1135,520) kale AYAGI (ankraj), kopru ayagi degil.

## Kok neden
1. Hayalet JSON F = TABLO **ankraj (+avlu dx,dy)** = KALE AYAGI (sprite KF noktasi). Kopru ayagi/yol ucu DEGIL. Avlu baglanan 6 haritada (h11t, h15t, ...) yol sonu = ankraj oldugu icin 0 fark cikiyor ama TABLO yol sonu boyali yolun ucuyla tutmuyor (yol_resimden.py tahmini + sonradan eklenen waypoint).
2. Kol A'nin istem F'si boyali resimden okunuyor (h11t'de dogru, h10d'de yanlis, h13d/h15t'de 60-108 px sapma).
3. Tek dogru kaynak yok: avlu.json 'kapi.dis_nokta_px' (h11t (1180,640) logik px; h10d (1130,470) +102 y-ofset) da 86 px sapiyor.

## Oneri (kod degistirilmedi; hayalet JSON'lar yeniden uretilmedi)
- Kopru ayagi F'si = BOYALI yolun ucu: gozle/piksel (yol rengi -> tas) ile resimden olculmeli; 'TABLO yol sonu' ve 'hayalet F' bunun yerine KULLANILMAMALI. h10d icin ~(1116,553), h11t icin kol A (1101,606) kabul.
- Hayalet JSON'daki 'F_resim_px' kale ayagi olarak kalir (dogru tanim); istemde 'road end F' ayri bir alan olmali (n299 JSON'a 'kopru_ayagi_resim_px' eklenecek: kol A olcumunu verince n299_hayalet.py okur).
- Kol A F > 40 px sapan haritalarda turuncu kutuyu resimdeki yol ucuna tasimali (n303 madde 8 simdi kutu-F tutarligini kontrol eder; F'nin resimle tutarligi icin eklenecek: kutu merkezinin 25 px icinde yol->tas gecisi).

## DUZELTME (kol A'nin kendi olcumu geldi)
Kol A, TABLO yol sonunu gercek 1536x1024 E resminde olcmus: h10t, h11t, h15t, h07t, h15d, h13t farki <= 10 px; h10d (1094,542) ile kendi F'si (1055,598) 56-80 px; h14t 73, h09t 57, h07d 43, h13d 113. Bu tablodaki h10t/h11t/h15t/h15d farklari (86-108 px) BENIM donusumumden: x=(dunya+288)/1,875 donusumu TABLO `ex` (E tuvali yan dolgusu, 192) olan haritalarda ~90-100 px saga kaydiriyor. Yani bu satirlarin YANLIS ALARM oldugu kol A olcumuyle gecerli; KOL A OLCUMU YETKILIDIR. Gecerli kalanlar: h10d (F yolun ~80 px altinda; kol A (1040,582) yol ucuna cekti), h14t 73, h09t 57, h07d 43, h13d 113 (h13d icin TABLO yol listesindeki son nokta baska yola ait olabilir: coklu yolda ben en yakin yol sonunu aldim; kol A'nin kapi yonu kontrolu gerekir). Kirpmalardaki 'yesil' nokta ex'siz donusumle cizildi, yorum yalniz kirmizi (kol A F) icin gecerli: h11t kirmizi kapi ayaginda dogru, h10d kirmizi yanlis. Hayalet JSON F (kale ayagi) tanimi degismedi; kol A'nin 3072x1638 dolu-kare sapma suphesi: hayalet JSON'daki resim_px=[3072,1638] h10d icin dogru (aj resim 1536x819 x2); 3072x2048 varsayimi n299_hayalet.py'de YOK (W,Hh = lw*fz, lh*fz).
