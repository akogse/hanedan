# Duzeltme v3 (N276): h09, s7, s7d, h14t - B+ + E + yeni kale boyu (G10c)

SAHNE OKUMASI: kale buyuyunce oyuncu avluda ust/yan duvarlari asan, ekranin ust kenarina kadar uzanan bir kale gorur; tum haritalarda kale kutusu (mavi, isaretli resimde) yuvalarin ustune BINMIYOR, ama yer ilk bakista yukari kayar (G 620-815, arka sur ustune tasar). h14t'de kale yukari-saga kaydigi icin paket 2'nin 3 yuva tasimasi artik GEREKMIYOR.

Kale boyu: G10c hedef 815 (h02 2,0x kule); g10c_sigma G_max E sonrasi: h09 620, s7/s7d 660, h14t 880 (815 sigar). Ankraj = kapiya en yakin, ayak izi >=%60 avluda olan konum (E payli sinirlar).

| harita | G (yeni) | ankraj (dunya) | kale ile cakisan yuva (alfa) | dikdortgen kutu cakismasi | B+ 3 ekran | yuva degisikligi (paket 3) |
|---|---|---|---|---|---|---|
| h09 (stage9_tam) | 620 (815 sigmaz) | -63,603 | 0 | 0 | gecer, m3 0 | yuva 1 [612,16]->[612,56]; yuva 2 [2011,5]->[2011,65] (paket 2: 257/259 px) |
| s7 (stage7_tam) | 660 (815 sigmaz) | 208,139 | 0 | yuva 4 | gecer | iki yuva (842,194) (993,193) px KALDIR (paket 2 ile ayni), yuva sayisi 9 |
| s7d (stage7_donus) | 660 (815 sigmaz) | 208,139 | 0 | yuva 4 | gecer | yuva 2 [1304,-88]->[1184,172]; yuva 3 KALDIR (yeni yer yok, yesil havuz/cadir yasak); yuva sayisi 9; paket 2'den farki: asit havuzuna denk gelen yerlesim yasaklandi |
| h14t (stage14_tam) | 815 sigar | 1887,696 | 0 | 0 | gecer, m3 0 | YOK (paket 2'deki 3 tasima gereksiz: yeni kale ankrajinin alt kenari HUD'a girmiyor) |

ZIP'ler (1. adim, inceleyen onayi sonrasi kullaniciya): h09_duzeltme_v3.zip, s7_duzeltme_v3.zip, s7d_duzeltme_v3.zip (1_orijinal.png 1536x1024, 2_isaretli.png, istem.txt Ingilizce). h14t icin ZIP yok.
Isaretli resim: kirmizi X eski plaka, yesil elips yeni plaka, mavi = G10c kale alfa+kutu, gri elips = tum eski plaka (115x53 yari eksen).

s7/s7d kale avluya SIGMIYOR (G_max 660, 815 icin 155 eksik): (a) kale 660'ta kalir, avlu disindaki ust/sag bos alani da kullanir (taban >=%60 avluda, govde sur ustune tasar); (b) E genislemesi sirasinda avlu zemini sola/yukari genisletilsin (avlu derinligi 229 -> 340 gerekir); (c) iç kale + meydan kompozisyonu. Oneri: (a) simdi, (b) E isteminde belirtilsin.

Sinirlar: yeni yerler bot gerektirir (N249/G8c SERT kontrolleri duzeltme2_genel ile uygulandi, tarayicisiz). s7d ve h14t TABLO yuva koordinati kullanir (boyali plakadan ~24 birim ust), h09/s7 config.json boyali plaka. Video ZIP ve 2. adim E sablonu (--duzeltilmis) onaydan sonra.

## N277/N278 sonrasi (kale boyu tavana kadar: yuva cakismasi, yalniz liste)

Kale boyu calisma aninda [kaleMin,kaleMax] ve kale ankraji kaleMax'ta arama aracindan gelecek; asagidaki cakisma avlu+meydan kaleMax ankrajiyla TABLO yuvalari uzerinde (alfa maske):

| harita | kaleMin | kaleMax | kaleMax cakisan yuva (TABLO) | kaleMin cakisan |
|---|---|---|---|---|
| stage9_tam | 370 | 900 | [[612, -8]] | [] |
| stage7_tam | 360 | 960 | [[858, 120]] | [] |
| stage7_donus | 360 | 960 | [[976, -25], [818, 110]] | [] |
| stage14_tam | 390 | 1000 | [] | [] |

Sonuc: kaleMax'ta h09 1, s7 1, s7d 2 yuva kale altinda kalir (kaleMin'de 0); h14t 0. Bu yuvalar G ust sinirinda kale kutusu icinde, yeni yer onerisi: arama araci kaleMax secerse bu yuvalar yola/yuvaya >=G8g kuralindan once yer degistirilmeli (liste: h09 [612,-8]; s7 [858,120]; s7d [976,-25],[818,110]; bot gerekir). ZIPler yeniden uretilmedi.
