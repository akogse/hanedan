# s16_donus (Kemik Ormani, bolum 32) kroki onerisi: 10 deneyde yuva alt siniri (9) tutmadi

Spec: `araclar/harita_tasarim/s16.json` (yol onayli resim harita16_tam.png'den yeniden izlendi; ZIP URETILMEDI).

## Ne yapildi
- Ana yol resimden izlendi (halka, ankraj (1809,604)); yeni kol = ALT kenardan (x~1335 dunya) kaburga kemerleri arasindan kuzeydoguya yukselip son yuruyuste ana yola katilir. Olcum: G8e %69, G8g 87 px, kavis esigi 100 (gerekceli), yaklasma sapmasi 1.3 derece. Ust kenardan (sag kemer kapisi) deneme: kale kutusuna 59 px (G8g) ve katilim yaricapi 56 -> vazgecildi.
- Yuva: en iyi 8 (deney: marj 0, odak kucultme, taht govdesi/platform/kemer engelleri azaltma, yuva_cv_min 0.07/0.078/0.085, 800-1200 deneme x 12-24 tohum). 9 alt sinirina ulasmiyor; cv_min 0.07 'gereksiz yuva' uretiyor.

## Neden
Yol halkasi (x 540..1450) ve tahtin ortada olmasi: plaka alani (x 523..1781) icinde halka-ici bolge taht+odakla dolu, halka-disi bolge dar; ikinci kol yol hucre sayisini ~%40 artirip her plakanin gorecegi hucre payini dusuruyor (cv_min).

## Alternatifler (inceleyen karari)
1. yuva_min 8: N227 alt siniri 9'u 8'e indirmek (bot kanitiyla); veya
2. Yeni kolu halkanin ICINDEN (tahta yakin) kisa tutmak (tam_disi oran >=%25 yeter): ikinci kol sol yamactan degil, halkanin ic bosluguna girip ana yola katilir -> hucre sayisi az artar; veya
3. donus resmi yeniden cizilirken plaka marji/odak (taht) kucultulur (taht odagi 140x180 birim).

## N246 sonucu (kol-harita, 23 Ara): secenek 1 (yuva_min 8) denendi, bot SARTI SAGLANMADI -> ZIP YOK
- Kod: `yuva_min` 8 yalniz spec `yuva_min_gerekce` + `yuva_bot_kanit` ile kabul (harita_paket.py); bot32 `--tohum=N` eklendi (3 tohum kaniti).
- Plaka yeri: aday havuzunda (564 aday, arazi + G8c + giris kosusu filtreli) aralik kisiti ile EN FAZLA 8 plaka sigiyor (9. icin aday kalmiyor); en yuksek kapsama (cift-kol agirlikli) 8'li secim de sonucu degistirmedi.
- Bot32 bolum 32 (normal `--sadece=1,3`, tohum 0): dengeli ve zirh ikisi de **4/16 dalgada dustu** (kale 0/37); zorK 1.5 ayni (4/16). 3 tohumluk kosu anlamsiz: tek tohumda bile gecmiyor.
- Kontroller: (i) oyunun mevcut yolu + mevcut 21 yuva: dengeli 16/16 GECTI, zirh 16/16 GECTI. (ii) oyunun mevcut yolu + bu 8 yuva: 10/16 dustu. (iii) bu yol + oyunun 21 yuvasi (yeni yola uymuyor): 8/16 dustu. (iv) bu 8 yuva + iki kol da 3080 birim (yapay): 14/16 dustu.
- Sonuc: dusme yol kisaligindan degil, 8 kule ile son bolum (32) bot gucunun yetmemesinden: yuva sayisi 21'den 8'e inince yol uzunlugu iki katina da cikarilsa gecmiyor. Alt sinir 8 bu bolum icin tutmaz.
- Kalan secenekler (inceleyen): (a) bolum 32'nin kule yuvasi/ekonomisini bu harita icin ayri tanimlamak (oyun verisi, kroki degil); (b) plaka arazi yasaklarini (sag avlu plato, taht platformu, kemer sutunlari) gevsetmek (resim degisir: N227 yasak); (c) bolum 32 bot esigini 'dengeli ya da zirh' yerine mevcut yol ile birlikte yeniden olcmek.
