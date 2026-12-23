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

## N250 uygulamasi: "iki kol kaleye yakin birlesir" denemesi ve KARAR SORUSU (DUR)
- Deney 5 (yapay ust sinir): iki kol AYNI yol (3080 birim, yani tum dusmanlar tek genis kill-zone'dan gecer = kol birlesimi en uc hal), 8 yuva en yuksek kapsama: bolum 32 dengeli **14/16** dalgada dustu (kale 0/37). Yol kisaltmak bunu iyilestirmez (sure azalir). Yani plaka aralik kurali sabitken 8 kule, birlesim nasil kurulursa kurulsun, bolum 32'yi (boss) gecemiyor; ayri 3 tohum/zorK1.5 kosusu gereksiz (tek tohumda 14/16, zorK daha kotu).
- Karar sorusu (inceleyen): (1) G8h/yuva_min baglaminda bu harita icin plaka-engel katmanlarini (sag avlu plato, kemik taht platformu, kemer sutunlari) PLAKAYA ACMAK: onayli resim degismez, yalniz plaka yeri resimde bos olan kisimlara; ya da (2) bolum 32'ye kuleler icin ek yuva/ekonomi (oyun verisi, kroki degil); ya da (3) s16_donus'u ikinci kolsuz birakmak (G8e: tam yolundan farkli bir yol; yalniz 'degismis guzergah' ile). Onerilen: (1) onayli resmi gozle kontrol edip plato/sutun disinda kalan bos zeminlere 12'ye kadar plaka acmak.

## N254(3) / secenek 2 sonucu (deneme 6-8, halka ICINDEN kisa kol)
Kol alt tabandan baslayip halka ic bosluğundan tahta (1470,668) dogru girer; G8e alt %73-77, G8g/G8h/bant temiz, yuva 11-12. Bot bolum 32 NORMAL (tohum 0, dengeli/zirh): d6 (11 yuva) 13/16 + 13/16; d7 (12 yuva) 15/16 + 14/16; d8 (12 yuva) 13/16 + 15/16. Hicbiri gecmedi (kale 0/37). Alt kenar kolu: 4/16'dan iyilesti ama sart (3 tohum normal+zorK1.5 gecis) saglanmadi. 8 deneme kullanildi (2 kaldi); N256 geregi agir islem durduruldu. Spec/yuva son hali: d8 (kayitlar k5/s16_*_d6/d7). ZIP yok.

## N267: B+ + yasak alan uyumlu yeniden yerlestirme (deneme 9/10)
Kol: d8 gecisi (halka ici). Yuva B+ (0,8, gx=397) + yasak alanlar (ekran uzayi, araclar/bplus_bant.py) 3 ekranda temiz, yuva_y_max kalkti (spec bplus_anahtar:stage16_donus). 11 yuva: (523,183),(1459,819),(907,663),(835,231),(1087,207),(655,615),(1267,315),(1711,771),(727,783),(1291,579),(1195,819); G8c okcu payi min %8.8, G8e alt %77, G8g/G8h/SERT mesafe temiz (--olc IHLAL yok). Bot (bolum 32 normal+zorK1.5, 3 tohum) kuyrukta (s16_donus, sira sonunda). Onceki bot (d8 12 yuva, eski yerlesim): 13-15/16 dalga, kale 0/37.
