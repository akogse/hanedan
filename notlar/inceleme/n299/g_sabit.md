# G_sabit tablosu (N299): kale boyu HARITA BASINA SABIT tek G = en dar dikey gorunumde (21:9, 1050x450) G_hedef

G_sabit = notlar/inceleme/n277/g_hedef.json 1050x450 degeri (tepe o ekranda bile ust HUD altinda +8 px; kenar/alt HUD icinde; digerlerinde sigar; 4:3 iPad'de buyumez). 1050x450 olmayan haritada G_hedef.
G_max_mevcut = bugunku avlu siniri (ayak izi >= %97 kurali, N289/g_hedef). oran = G_max/G_sabit; < 0,9 -> AVLU GENISLETME ISTEMI (yeni gorsel).

| harita | G_sabit | kaynak/sinirlayici | G_max (mevcut) | oran | avlu istemi | TABLO bagli | mevcut kaleMax |
|---|---|---|---|---|---|---|---|
| stage10_tam | **815** | 1050x450 / ust | 500 | 0.61 | EVET | hayir | - |
| stage11_tam | **1030** | 1050x450 / ust | 840 | 0.82 | EVET | hayir | - |
| stage15_tam | **960** | 1050x450 / ust | 800 | 0.83 | EVET | hayir | - |
| stage10_donus | **940** | 1050x450 / ust | 680 | 0.72 | EVET | evet | 842 |
| stage13_tam | YOK | YOK: G=300 bile sigmiyor (F ust cubuga/yasak alana cok yakin; avlu harita ustunde) | - | - | EVET (konum/avlu yeniden) | - | - |
| stage13_donus | YOK | YOK: G=300 bile sigmiyor (F ust cubuga/yasak alana cok yakin; avlu harita ustunde) | - | - | EVET (konum/avlu yeniden) | - | - |
| kizilay_tam | **470** | 1050x450 / ust | 1000 | 2.13 | hayir | hayir | - |
| stage12_donus | **935** | 1050x450 / ust | 1000 | 1.07 | hayir | hayir | - |
| stage14_tam | **640** | G_hedef (1050x450 yok) / sag | 900 | 1.41 | hayir | hayir | - |
| stage15_donus | **300** | 1050x450 / sag | 440 | 1.47 | hayir | hayir | - |
| stage16_tam | **985** | 1050x450 / sag | 1000 | 1.02 | hayir | hayir | - |
| stage1_donus | **980** | 1050x450 / ust | 1000 | 1.02 | hayir | hayir | - |
| stage1_tam | **960** | 1050x450 / ust | 1000 | 1.04 | hayir | hayir | - |
| stage2_donus | **415** | 1050x450 / ust | 700 | 1.69 | hayir | hayir | - |
| stage2_tam | **685** | 1050x450 / ust | 500 | 0.73 | EVET | evet | 666 |
| stage3_donus | **765** | 1050x450 / sag | 1000 | 1.31 | hayir | hayir | - |
| stage3_tam | **860** | 1050x450 / ust | 760 | 0.88 | EVET | evet | 645 |
| stage4_donus | **600** | 1050x450 / sag | 640 | 1.07 | hayir | evet | 615 |
| stage4_tam | **760** | 1050x450 / ust | 700 | 0.92 | hayir | evet | 665 |
| stage5_tam | **1195** | 1050x450 / ust | 680 | 0.57 | EVET | hayir | - |
| stage6_donus | **985** | 1050x450 / ust | 380 | 0.39 | EVET | hayir | - |
| stage6_tam | **930** | 1050x450 / ust | 480 | 0.52 | EVET | hayir | - |
| stage7_donus | **500** | 1050x450 / ust | 660 | 1.32 | hayir | hayir | - |
| stage7_tam | **500** | 1050x450 / ust | 660 | 1.32 | hayir | hayir | - |
| stage99_tam | **340** | G_hedef (1050x450 yok) / ust | 1000 | 2.94 | hayir | hayir | - |
| stage9_tam | **885** | 1050x450 / alt | 1000 | 1.13 | hayir | hayir | - |

## Uygulanan kaleG ve kaleGSabit (N299 karari)
Oyunda UYGULANAN `TABLO.avlu.kaleG = min(G_sabit, bugunku G_max)` (bugunku avluya SIGAR, eski avlu tasmaz); hedef `TABLO.avlu.kaleGSabit` = G_sabit (yeni avlu resmi gelince kaleG = kaleGSabit tek satir).
| harita | kaleG (uygulanan) | kaleGSabit |
|---|---|---|
| stage2_tam | 666 | 685 |
| stage3_tam | 645 | 860 |
| stage4_tam | 665 | 760 |
| stage4_donus | 600 | 600 |
| stage10_donus | 842 | 940 |
(avlu bagli olmayan haritalarda kaleG oyunda yok; G_sabit yalniz tablo/hayalet/istem icin.)

## stage13_tam / stage13_donus (G_sabit YOK)
G=300 bile sigmiyor (F ust cubuga/yasak alana cok yakin: avlu harita ustunde). ONCE konum/yuva duzeltmesi gerekir. Kol A'ya not: "G_sabit yok: avlu istemi G700 STANDARDI". Hayalet icin G=700 ONERISI (yalniz hayalet; oyun G'si degil): G10c kale/kule orani genislik kosulu (0,95G >= 2,5 x 235 = 588 -> G >= 619) 700'de saglanir; yukseklik kosulu (0,92G >= 2 x 374 -> G >= 813) saglanmaz (644 < 748): avlu istemi icin 700 ALT STANDART, F ust HUD sorunu cozulunce G_hedef yeniden olculur. Hayalet: n299/hayalet/stage13_tam.png, stage13_donus.png (G=700, F TABLO ankraj; F'nin konumu konum duzeltmesinde degisebilir, hayalet o zaman yeniden uretilir: `python araclar/n299_hayalet.py stage13_tam:700`).

## stage15_donus G=300 (sag sinir) NEDENI
Kale F'si (2224,280 ankraj) kamera gorus alaninin SAG kenarina cok yakin (G.w=2304 icinde ~80 birim); sprite F'den saga 0,88G uzandigi icin sag kenar siniri G'yi 300'e indiriyor. Ayna (kapi yonu) bu degil: kapi sol-asagi, yol soldan geliyor, kale sagda kalmak zorunda. Kok neden: avlu 15d resminde harita sagina dayali; boyali avlu de resim kenarinda kirpik. Cozum kod degil: ankraj/avlu sola alinmali (7d gibi) ya da kale yukari alinmali; yeni avlu isteminde 15d avlusu sola ~250 birim kaydirilmali; o zaman G_sabit yeniden olculur. Simdilik 15d icin G_sabit=300 GECERSIZ SAYILMALI (tabloda 'sag sinir, yerlesim sorunu').

## stage15_donus (N306 (3): avlu 250 birim sola)
Avlu oneri ankraji (2224,280) -> (1974,280). n277 kamera sinirlari: 844x390 G 670, 1050x450 G 675 (sinirlayici sag) -> **G_sabit = 670** (onceki 300 gecersizdi; F'nin kenara yakinligi kalkti). Plaka cakismasi yok, en yakin plaka (5) kale kutusundan 143 birim. Hayalet: notlar/inceleme/n299/hayalet/stage15_donus.png/.json (F_dunya 1974,280; avlu cercevesi resim px (2376,556)-(3020,792) 3072x2048 resimde; sag kenara 52 px kalir). Hayalet kilidi (istem modu) 0 bulgu (tautolojik: gercek cerceve JSON'u kol A'dan bekleniyor). UYARI: G10c yukseklik kosulu G>=813 ister; 670 <813. 813 icin F en az (-380,+80) kayar = (1844,360) ve o konumda plaka 5 kale kutusuna girer (kutu icinde); yani G10c 15d'de ancak plaka 5 tasinarak saglanir. Yol ucu bu avluda yeni kapiya (kapi merkezi ~ (2098,183)) uzatilmali (mevcut yol ucu (2083,402)).
