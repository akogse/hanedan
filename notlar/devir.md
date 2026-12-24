# DEVIR (N343 kapanis emri, 24 Ara 18:1x, bilgisayar -> bulut)

Kurallar: BULUT_DEVIR.md madde 6. main'e kod birlestirme kullanici onayi ister. Ayni dala iki taraf yazmaz.
Gorev metni: origin/main GOREVLER.md N340. Asagidaki siraya gore surdur.

| sira | is | dal @ commit | biten | kalan | siradaki ILK adim |
|---|---|---|---|---|---|
| 1 | birlestirme dogrulamasi (senin isin) | n336-birlestirme @ 2b70eea1; raporun bulut-dogrulama | statik gerileme 15/300, 5 node testi 0 | oyun ici dogrulama | kendi raporuna devam |
| 2 | h05d firtina kalesi (kol D) | n323-kold @ 628cfdcc | perde silindi, KTX2 yenilendi, goz GECER (webp kareleri) | inceleyen 3x onayi; KTX2 karesine bagimsiz goz; oteki firtina haritalari yeni kaleyle bakilmadi | n337/h05d_n340_kale_3x.jpg ve h05d_n340_ktx_844x390.jpg goze |
| 3 | kol C isleri | n340-kolc @ 7b8f0250 (n336'dan ayrildi) | t_kapi_yol takim ayri; EN Rampart Stone; maden satirlari; KTX2 sayilari | gerileme + node testleri + 3x kare KOSULMADI; gunluk odul "1. Gun" seridi yapilmadi | notlar/inceleme/n336/n340_kolc_notlar.md oku, testleri kos |
| 4 | paketler (kol A) | n270-avlu-olcum @ 0bdda8cb | h02t h03t h04d h04t h15t goz GIDEBILIR; hasar_firtina girdisi yenilendi (1:1 bakilmadi) | h11t_e kutusu buyumedi (n318_takim en fazla G 340); h14t B paketi yok (goz B'yi tercih etti, plaka dagilimi daralmali: karar inceleyen/kullanici) | notlar/inceleme/n332/istisna_talepleri.md ve paket_durumu.md oku |
| 5 | portre/buyu secenek kareleri (kol B) | kol-telemetri @ 0996e186; deneme kodu n340-hud-deneme @ cfe636c6 (main e girmez, n323-kold a commit yok) | mevcut duzende 18/34 harita girisi kapaniyor (1 2 3 4 9 11 12 13 14 15 16 21 22 24 27 30 32 99); A sayimi iki ekran, B yalniz 667x375; n340/sayim_*.json | B 844x390 ve C sayimi; harita 2,13,30 x 4 secenek x 2 ekran kareleri; yan yana gorsel; rapor. KARAR KULLANICININ | notlar/inceleme/kaldigim_yer_kolB.md oku; n340-hud-deneme ac, derle, notlar/inceleme/n340/olc.py |

KTX2: 4 E haritasi 34,4 MB (webp 5,3 MB); baglanip webp cikarilirsa paket +29,1 MB. Baglama karari acik.

## Bilgisayara ozel
Depoda olmayan gereken dosya yok. Yalniz bilgisayarda kalan eski deneme commitleri (gerekmez): kol-kural, kol-a1b (22 Ara), ko4g N195 denemesi.
Goz raporlari (scratchpad goz_n340.md, goz_h05d_v3.md) ozetleri yukarida.

## BULUT DURUMU (24 Ara aksam; bilgisayar acilinca buradan oku)
- is 1 BITTI: rapor bulut-dogrulama notlar/inceleme/bulut/dogrulama.md (3 bulgu). Bulgu 1 kapandi: n323-kold 628cfdcc -> n336-birlestirme 8615ffb6 (5 node testi 0, statik gerileme 15/300, h05d karesinde perde yok).
- is 3 KISMEN: n340-kolc testleri gecti. KALAN: 3x kare (EN Walls, maden penceresi), tarayicili t_kapi_yol, gunluk odul "1. Gun" seridi.
- is 2, 4, 5 BASLANMADI. Siradaki: is 3 kalani.
- main'e kod birlestirme YAPILMADI (kullanici onayi bekler).
- H1 (N344) BITTI: n336-birlestirme c60836e1 MAIN ONAYA HAZIR. SIRADAKI: H0 (N345 iPad, dal bulut-ipad, n336-birlestirme ustunden), sonra H8, H2... (N344/N346).
- H0 (N345) bulut-ipad 15fbb94e: ana ekranlar tamam; eksik listesi n345/bulut/rapor.md. SIRADAKI: H8 (N347 sonra N346), sonra H2.
