# G10c yol yeniden çizimi + ankraj-sola planı (kol B, N288/N289; kale_buyutme 1.7; ZIP/bot yok)

SAHNE OKUMASI: büyük kalenin avlu dikdörtgeni sağ kenarı (tuval x 2592) aşıyor; kaleyi birkaç on birim sola almak yetiyor, yol en fazla ~300 birim değişiyor. s5 ve s7 gibi dolanık yollu haritalarda ise büyük kale yuva yeri bırakmıyor.

## 1. Ankraj-sola tablosu (avlu x1 > 2592 olan setler)
Gerekli en az kayma = x1 - 2592 (duvar payı ayrı). Taranan adım 60: ankraj 60 sola, yolun son 30 noktası yeni ankraja rampalandı, yol avlu kapısında kesildi. Ölçütler: avlu tuval içinde, G8g ayak >=60, G8 (kesişme/kavis/alan) temiz; yol kısalması/uzaması birim. YUVA ETKİSİ ÖLÇÜLMEDİ (kale 60 birim kayınca yuva bandı değişir: yeniden yerleştirme + olc gerekir).

| set | ankraj şimdi | avlu x1 @1.7 | en az kayma | taranan öneri | yol değişimi (br) | G8g ayak min |
|---|---|---|---|---|---|---|
| s1_tam | [1880, 760] | 2635 | 43 | ankraj 1820,760 (-60) | 199 | 158 |
| s1_donus | [1880, 760] | 2635 | 43 | ankraj 1820,760 (-60) | 215 | 158 |
| s2_tam | [1880, 600] | 2635 | 43 | ankraj 1820,600 (-60) | 173 | 95 |
| s2_donus | [1880, 600] | 2635 | 43 | ankraj 1820,600 (-60) | 173 | 95 |
| s3_tam | [1880, 760] | 2635 | 43 | ankraj 1820,760 (-60) | 185 | 155 |
| s3_donus | [1880, 760] | 2635 | 43 | ankraj 1820,760 (-60) | 239 | 154 |
| s4_tam | [1880, 560] | 2635 | 43 | ankraj 1820,560 (-60) | 186 | 94 |
| s4_donus | [1880, 560] | 2635 | 43 | ankraj 1820,560 (-60) | 186 | 94 |
| s6_donus | [1922, 659] | 2677 | 85 | ankraj 1802,659 (-120) | 298 | 159 |
| s10_tam | [1880, 640] | 2635 | 43 | ankraj 1820,640 (-60) | 245 | 167 |
| s10_donus | [1880, 640] | 2635 | 43 | ankraj 1820,640 (-60) | 257 | 167 |
| s11_tam | [1949, 753] | 2704 | 112 | ankraj 1829,753 (-120) | 272 | 148 |
| s11_donus | [1949, 753] | 2704 | 112 | ankraj 1829,753 (-120) | 271 | 148 |
| s13_tam | [1880, 480] | 2635 | 43 | ankraj 1820,480 (-60) | 229 | 153 |
| s13_donus | [1880, 480] | 2635 | 43 | ankraj 1820,480 (-60) | 239 | 150 |
| s15_tam | [1889, 667] | 2644 | 52 | ankraj 1829,667 (-60) | 238 | 160 |
| s15_donus | [1889, 667] | 2644 | 52 | ankraj 1829,667 (-60) | 238 | 159 |

## 2. Yolu sıfırdan çizilmesi gereken setler (eldeki yol + ankraj kaydırma denemesi)
Yöntem: kale_buyutme f in 1.7..1.1, ankraj gridi, yol son 30 nokta rampalı + avlu kesme, sonra yuva yerleştirici + olc (bellekte; dosya yazılmadı).

- s5_tam (+ s5_donus ortak ankraj): f 1.7..1.1 hiçbirinde temiz sonuç yok: yuva 5-8 (min 9), G8c gereksiz 2-4, kavis <120, BANT büyü düğmesi; yalnız f 1.1'de avlu%>6 ve kavis dışındaki ihlal kalmıyor ama yuva yetmiyor. Kısalma ölçütü ankrajı x 1800-1980, y 960-1080 gibi alt-sağ köşeye itiyor: anlamsız. SONUÇ: YOLU SIFIRDAN ÇİZ (kale için yan alan açacak yeni yol; yuva_min 9 gerekçesiyle).
- s7_donus (min 10 yuva): f 1.7: 7-8 yuva; f 1.5-1.1: 9 yuva, kavis/avlu% ihlali; hiçbirinde 10 yok. Yol alt-sağdan döngüye giriyor, kale sol üstte; yolu kısaltarak değil yeni yol çizerek yuva bandı açılmalı. SONUÇ: YOLU SIFIRDAN ÇİZ ya da yuva_min 9 için gerekçe (inceleyen kararı).
- s8_tam, s8_donus: taranmadı (kısalma 1390 br: yol avluyu boydan boya geçiyor, merkez tepe kale). SONUÇ ön-hüküm: sıfırdan yol (kale merkez tepede, yol çevresini dolanıyor).
- s5_donus: s5_tam ile ortak ankraj; ek 'guney' kolu avluyu geçiyor (kısalma 1168).
- s12 (5475 br): ayrıca bakılacak; kale 1.4 yeterliyse raporlanacak (taranmadı).

Not: s5.json ko4'te deneme durumunda (commit edilmedi); bu dosyadaki değerler kullanılmamalı.
