# N315 kok neden ve duzeltme
1. Kale F=avlu.ankraj+dx,dy elle secilmisti (h10t F=(2010,453), kapi (1904,571): kopru ucu kapidan ~160 br yukarida). n277 taban kurali "ayak izi >=%97 avlu poligonu VEYA on sur kutusu" idi; kutu saga tasmayi da iceride saydi (katı zemin poligonuyla h10t %75, h10d %80). Kilit boyali zemine degil gevsek kutuya/cerceve JSON'una bakiyordu.
2. Ayak izi (sprite alt %38) F'den yukari-saga uzanir; F zemin sinirinin yukarisinda kalinca kale arka sura/cimin ustune biniyor, onde bos oval kaliyor. Oyun kodu (origin KF, G=kaleG) hayaletle ayni; fark yerlesim sayilarinda.
3. Cift sur/kaide: ayak izi arka sura bindigi icin.
Duzeltme: araclar/n315_yerles.py (F zemin sinirina <=20 br, ayak izi >=%90 zemin ici, en buyuk G); kilit araclar/n315_kilit.py (n303 madde 3b).
Sonuc (kaleG=min(G_sabit,G_max); kaleGSabit DEGISMEDI; G kuculmesi nedeni avluda %90 sarti): h10t 815->780 F(1957,545) dolu %69; h10d 940->920 F(1928,579) dolu %73; h11t 1030->1100 F(1961,661) dolu %89; h15t 960->1040 F(2184,641) dolu %84 (kaleGSabit h11t/h15t de ayni sayiya cekildi: kaleGSabit alani yeni resim icin G hedefi; asagida not).
SAHNE OKUMASI (844x390 dolu kule, sonra karesi; bu turda yalniz 844x390 tam boy baktim, 667/1050 kareleri alindi ama gozle bakilmadi):
- h10t: kale avlu zemininde, boyali on sur kalenin onunde, kalenin kopru/merdiveni avlu kapisina iniyor (yesil can cubugu kapi esiginde), bos oval YOK (ust sag arka surun uzerinde kule ucu hafifce disari tasiyor); gargoyle kaidesi kalenin disinda ama sol kuleye yakin (girmiyor). 11 kule dolu, HUD cakismasi yok.
- h10d: kale zeminde, kapida kopru ucu, on kisimda sag altta dar bir zemin seridi acik (kabul), cift sur yok; 12 kule dolu.
- h11t: kale mezarlik avlusunda, buyuk (G1100), kopru kapida; zemin dolu; kapi sol altta demir kapi gorunuyor; 10 kule dolu. Dalga on izleme kartinin altinda sur kosesi gorunuyor (N310 konusu).
- h15t: kale G1040 avluda, patika kapi kemerine kesintisiz ulasiyor; zemin dolu; 12 kule dolu.
- Madde 4/5/6: n303 yeniden kosuldu (asagida); madde 4 F icin kol A yeniden olcum yapacak.

## h04d (N314+N315)
SAHNE OKUMASI (844x390): kale G880 (844x390'da calisma-ani olcegi 849) avlunun sol yarisinda kapi/yol girisinde, on sur kalenin onunde; sag uc ekran kenarinda kalenin kuleleri tam gorunuyor, harita disi yok; eski karede kale G600 kucuk ve avlunun %28'i. Boş zemin sagda kaliyor (zemin %74 dolu). Yuva (1868,187) G_max 1259'da sinirliyor, G_max kisitlari: avlu zemini sag kenara dayali + ust duvar; ekran: 667x375'te G880, 1050x450'de 804.
## Iki zemin poligonu (kol A / kol C)
Kol A zemin poligonu daha dar (duvar tabani ile alcak sur ustu arasi). Kol C TABLO poli'siyle IoU 0.74-0.85. Mevcut yerlesim (kol C poli) kol A zemininde: h10t ic %82 dolu %73; h10d %79/%71; h04d %86/%70; h11t %92/%86; h15t %84/%75 (>=%90 sarti saglanmiyor h10t/h10d/h04d/h15t). Kol A zemini + F zemin sinirinda yeni oneriler: h10t G660 F(1985,544); h10d G800 F(2009,624); h04d G980 F(2130,504); h11t G1120 F(1965,671); h15t G1000 F(2224,568): F kapi esiginden ~100-216 br uzakta. KARAR inceleyende: (a) mevcut (kol C poli, kale buyuk, kopru kapiya yakin, gozle sahne dogru), (b) kol A zemini (daha kucuk G, F kapidan uzak).
KOPRU AYAGI: kol A olcumu yolun boyali ucu: F'ler kapi esiginden h10t 40 px, h10d 26, h11t 52, h15t 65 (E tuval) uzakta; N298 tol 15 px asiliyor. Kale F=yol ucu imkansiz (F zemin disinda: ayak izi >=%90 icin G<300 bile bulunamadi h10t/h10d/h11t/h15t; h04d R30 ile G900 F(2245,499)).
