# N298: kopru ayagi (yol ucu F) birlesimi, 844x390 sakin kare, 2x kirpma (200x150 css px)

Kareler: `notlar/inceleme/n298/koprü_ayagi/<harita>.jpg` (400x300 px, hero gizli). Arac: `araclar/n298_koprü_ayagi.py`.
dE (CIE76): yol ucu rengi (yol ucundan 70 birim geride, 10x10 px ortalama, kale gizli kare) ile kopru ayagi rengi (F + 0,03G/-0,025G, kale gorunur kare) arasi; dE_zemin = yol ucu ile F altindaki ZEMIN (kale gizli). 
UYARI: dE kopru-yol buyuk olabilir cunku kale tas, yol toprak (renk farki dogal); belirleyici olan kenarin KESIN/YUMUSAK olmasi (gozle) ve dE_zemin dusukken sprite-yol farkinin yuksek cikmasi.

| harita | dE yol-kopru | dE yol-zemin(F) | sahne okumasi | hukum |
|---|---|---|---|---|
| stage2_tam | 45.1 | 14.3 | Tas rampa karanlik toprak yola alt solda degiyor; rampanin alt kenari duz kesilmis, toprak dokusuna 1-2 px gecis yok ama golge/dok ayni tonda | **HAFIF** |
| stage3_tam | 31.9 | 30.7 | Rampa demir kapiya acilan kaldirimli avlu icinde; yol bu karede gorunmuyor (avlu zemini kopruyle ayni dokuda) iki doku siniri yok | **TEMIZ** |
| stage4_tam | 25.0 | 14.0 | Tas kaldirim toprak yola yumusakca iniyor, rampa alt kenari cim ve cicekle ortuluyor | **TEMIZ** |
| stage10_donus | 16.3 | 12.4 | Kar kaplı kaldirim ile karli yol ayni renk ailesinde, sinir sezilmiyor (sat farki dusuk) | **TEMIZ** |
| stage4_donus | 15.8 | 13.8 | Yol kale on suruna kivrilip biter; rampa kalenin alt solunda, ayak ve yol arasinda ~1 kaldirim boslugu | **HAFIF** |
| stage1_donus | 33.0 | 2.5 | Yol kalenin solunda, kopru/rampa kaleye gomulu ve parlak mavi isik izi yolun ucunda havada; kale yola degmiyor gibi duruyor (dE yol-zemin 2,5 ama sprite alt kenari farkli parlak) | **SORUNLU** |
| stage1_tam | 15.1 | 8.0 | Kale yuksek tas kaideye oturuyor, yol kaidenin ayagina varir; kaide alt kenari kesin (kaide dokusu ayri) ama toprakla gecis var | **HAFIF** |
| stage5_tam | 15.4 | 4.1 | Taş yol parcasi (resimde) kopruyle bitisik: toprak yoldan tas kaldirima keskin gecis, sprite alt kenari net | **HAFIF** |
| stage6_tam | 38.9 | 6.8 | Ahsap iskele kopruye baglaniyor; karanlik kale ayagi bataklik zemini ile ayni tonda | **TEMIZ** |
| stage2_donus | 22.0 | 7.7 | Yol kale rampasina degiyor; rampa tabaninin sol kenari keskin, doku farki orta | **HAFIF** |
| stage6_donus | 17.4 | 4.9 | Ahsap iskele/dok kopruyle sureklilik; buzlu zemin ve kale ayni mavi gri | **TEMIZ** |
| stage10_tam | 12.6 | 10.9 | KULLANICI BULGUSU DOGRU: kale sprite tas blok kopru ayagi duz kesik kenarla toprak yola yapisik, iki ayri doku (kale parlak, yol mat toprak); ayak kenar golgesi yok | **SORUNLU** |
| stage11_tam | 25.1 | 23.5 | Yol mavi kalenin sol altina sikisir; kopru ayagi taş plakaya yaslaniyor, plaka kenari keskin | **HAFIF** |
| stage15_tam | 14.2 | 13.0 | Tas yol resimde kale ayagina kadar uzaniyor, rampa alt kenari yola oturuyor, hafif ton farki | **HAFIF** |
| stage16_tam | 36.6 | 4.7 | Yol bu karede yok; kale mor zeminde bir platform uzerinde, kopru ayagi duz zemine basiyor, golge yok | **HAFIF** |
| stage12_donus | 4.2 | 3.6 | Boyali yol kalenin ARKASINA kavisle gidiyor, kale kar uzerinde yola degmiyor (66 birim bosluk; N293 triyaji): kopru ayagi yoldan ayrik | **SORUNLU** |

Sorunlu liste (kol A kartlari): stage10_tam (kullanici bulgusu), stage1_donus, stage12_donus (yol-resim uyumsuzlugu, N293). Hafif: stage2_tam, stage4_donus, stage1_tam, stage5_tam, stage2_donus, stage11_tam, stage15_tam, stage16_tam. Temiz: stage3_tam, stage4_tam, stage10_donus, stage6_tam, stage6_donus.

SINIR: hukumler 400x300 kirpmada ve kucuk onizlemede GOZLE verildi (kullanici gozu degil, bir yorumcu gozu); 1:1 buyutmede ince farklar farkli okunabilir. Ilk bes harita (2t,3t,4t,10d,4d) N299 kaleG yerlesiminden ONCE cekildi; N299 sonrasi kale boyu buyuyecegi icin bu haritalarin kopru ayagi YENI G ile yeniden bakilmali.

KODLA COZULEBILIR MI: hayir (kod cizimi/gradyan yasak). Sprite alt-sol kopru kenarinda gorsel iz: kale_buyuk.webp alt kenar alfa gradyani/zemin gecisi RESIMLE (kale sprite alt kenari yumusak, ayak golgesi/toprak izi dahil) ya da yolun resimde kopru ayagina kadar uzatilmasiyla cozulur. Tek kod ucu: n278 golge (kaleGolge, TABLO.avlu.golge) siddeti/boyutu mevcut; yol ucu golgesi arttirmak kod cizimi sayilmaz ama kopru-yol sinirini sadece kismen gizler (denenmedi, uygulanmadi).
