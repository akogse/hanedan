# N335 GERCEK IHTIYAC (kaide + avlu ayri parca olunca resimde ne kalir) - kol C, ON SONUC
Kaynak: kol A paketleri (ko10/teslim/tek/*_onhazirlik/istem.txt isleri), n325/harita_gruplari.md (eski avlu tasmasi), kol D olcumleri. Sutunlar: (a) hicbir sey (b) yalniz kenar genisletme (E) (c) yol degisikligi / kopru ayagi gecisi (d) boyali avlu/plaka silme (e) kale alanindaki engel silme (kemik/duvar/kule/direk/gemi vb.). X = resimde is gerekir; k = kodla cozulur (kaide ayri parca; plaka resimde yok => plaka isi duser).
ESAS TESPIT (9 yeni harita): her istemde ayni uc is var: (1) EXTEND THE FRAME (b), (2) PLACE BUILD PLATES/TOWER SPOTS = kaide ayri olunca DUSER (k), (3) BRIDGE FOOT TRANSITION (c) + KEEP BARE FLAT GROUND (e). (b) kodla cozulemez (E tuvali G11 anayasasi: kenar resimde); bu nedenle 9 haritanin hepsi zaten 1 uretim gerektirir; kaide ayrilmasi uretim SAYISINI azaltmaz, istemi sadelestirir (plaka isi ve RUINS/BONES UNDER PLATES gider, h11d/h16d'de ek is kalmaz).
| harita | (a) | (b) | (c) yol/kopru ayagi | (d) avlu/plaka silme | (e) kale alani engel silme | kodla cozulen | uretim |
|---|---|---|---|---|---|---|---|
| h05d | - | X | X (F gecisi) | plaka REMOVE: eski yol kolu (X 700,462 -> 1090,352) silinir (yol isi) | X (engel listesi: bos zemin) | plakalar (k) | 1 |
| h08d | - | X | X | - | X | plakalar (k) | 1 |
| h09d | - | X | X | - | X (yol kalintisi/kaya) | plakalar (k) | 1 |
| h14d | - | X | X + alt kol dogus (667'de 25 br) | - | X | plakalar (k) | 1 |
| h11d | - | X | X | - | X | plakalar (k); RUINS UNDER PLATES DUSER | 1 |
| h16d | - | X | X | - | X (kemik yaylari halka icinde) | plakalar (k); BONES UNDER PLATES DUSER | 1 |
| h12t | - | X | X | - | X | plakalar (k); kosan 2 yanan kulube silme (REMOVE) resim isi KALIR | 1 |
| h08t | - | X | X | - | X | plakalar (k) | 1 |
| h99t | - | X | X (F cayirlik: dE 17.4) | - | X | plakalar (k) | 1 |
Alt toplam: 9 uretim. (e) isinin kodla cozulup cozulmedigi: kale takiminin arka katmani (avlu_arka) halka ici zemini OPAK boyuyorsa yer seviyesi engeller (yol kalintisi, kaya, kemik, ip) kodla orter; uzun nesneler (kule, direk, agac, gemi) arka duvarin ustunden gorunur: BU DOGRULANMADI (kol D'ye soru: avlu_arka zemini halkanin tamamini opak kapliyor mu?). Dogrulanirsa (e) bircok haritada DUSER ama (b) yuzunden uretim sayisi ayni kalir.
## AVLU SILME grubu (mevcut E resimleri; eski boyali avlu takim disinda aciktadir)
| harita | (d) avlu silme | (e) | (b) | kodla/eski surumle cozulen | uretim |
|---|---|---|---|---|---|
| h11t | X (%12 / %8, 80/51 br tasma) | kripta catisi G8h istisnasi | - | avlusuz ORIJINAL yok (tablo_stage11_tam erken kompozisyon, plaka/yol farkli: kullanilamaz; avlulu _boyali/_e sadece) | 1 |
| h04d | X (~%25-33 / ~%10) | alev kulesi yuvasi duser (kaide ayri) | - | kaide ayri: alev kulesi/yuva sorunu KODLA cozulur | 1 |
| h04t | X (%22 / %10) | - | - | yok | 1 |
| h03t | X (%38 / %22) | - | - | yok | 1 (paketsiz listesindeki h03t ile AYNI uretim) |
| h02t | X (en iyi yerde %2; yola oturan %9) | - | - | G1100 / daha iyi F ile %2 tasma kodla kapanabilir (kol D kilit sinirina gore %0,5) | 1 (belki 0) |
| h15t | sinirda (%2 / %0, 25/14 br) | - | - | G1100 secilirse kodla kapanabilir | 0 (belki 1) |
Avlusuz onceki surum arandi: h11t, h15t, h10d depoda YOK (gorsel); h04t h03t h02t h04d icin bu turda ayri dosya aranmadi (git gecmisinde yalniz avlulu surumler listelendi; gelen/ klasorlerinde yalniz harita01-04_tam_genis.png var, bunlar hangi surum acilmadi). Alt toplam: 5 (+1 sinirda).
## DIGER (KESINLESTIRILDI, N335 son mesaj: h13t/h13d ve paketsiz 6 AÇILDI)
SAHNE OKUMASI (h05t, h06t: kol D once_844x390 karesi tam boy gozle; h06d: once karesi var, bu turda tam boy bakmadim; h16t, h12d, h13t, h13d: yalniz 640 px ozet resmi + TABLO/asset boyutu): h05t kale taslik plaza uzerinde, etrafinda kutu/kaya, plaza kale altinda dogal taş zemin; h06t kale sag kenarda taş zeminin alt-sol parcasina oturmus, zemin sag-uste uzaniyor ama dogal kaya zemin (duvarli/yapi gibi eski avlu DEGIL). h13t/h13d: alcak yuvarlak duvarli boyali avlu resimde var (sag ust), E degil (3072x2048 / 3072x1638, ex 192).
| harita | resim durumu | E uzatma (b) | plaka | boyali avlu | uretim | neden |
|---|---|---|---|---|---|---|
| h05t | tablo_stage5_tam_e 3924x2616 (E VAR) | gerek yok (yapildi) | boyali, kaide kodla | tas zemin plaza, yapi/duvar yok; TABLO'da avlu: SATIRI YOK | 0 | TABLO'da avlu katmani tanimli degil: takim eklenmedikce resim DEGISMEZ; eklenirse halka tas zemini orter, tasarsa dogal zemin gibi gorunur |
| h06t | tablo_stage6_tam_e (E VAR) | yok | boyali | tas zemin, duvarsiz; avlu: yok | 0 | ayni |
| h06d | tablo_stage6_donus_e (E VAR) | yok | boyali | tas zemin (kar); avlu: yok | 0 | ayni (tam boy gozle bakmadim) |
| h12d | tablo_stage12_donus_e_a/_b (E VAR, 2 parca) | yok | boyali | yalniz cıplak zemin (gozle ozet) | 0 | avlu: yok; parca resmi ozet bakildi |
| h16t | tablo_stage16_tam_e (E VAR) | yok | boyali | cıplak daire zemin, kemik kemerler (kemik) | 0 | avlu: yok; kemik yaylari halka icinde olabilir = (e) kodla duser (kol D arka zemin opak) |
| h03t | tablo_stage3_tam_e (E VAR) + TABLO avlu: VAR (eski N270 avlusu, duvarli) | yok | boyali | duvarli eski avlu VAR (%38/%22 tasma) | 1 | AVLU SILME grubunda zaten sayildi (tekrar sayilmaz) |
| h13t | tablo_stage13_tam_boyali 3072x2048, ex 192 (ESKI 3:2, E DEGIL) | GEREKLI (bant 21:9'da 54 br bos, kol A olcumu) | boyali | alcak duvarli eski avlu resimde | 1 | E yok => G11 icin yeni E uretim kacinilmaz; eski paket (pre-N329) istemde avlu buyutme+kenar+kopru ayagi icerir, avlu buyutme kod (takim) oldugundan ZIP kirmizi: SIFIRDAN yeni istem |
| h13d | tablo_stage13_donus_yeni 3072x1638, ex 192 (E DEGIL) | GEREKLI | boyali | avlu resimde | 1 | ayni |
CEVAP "h13t/h13d dusurulebilir mi?": EVET YALNIZ su kosullardan biriyle: (1) kullanici bu iki haritada B+ acilis kamerasinin kenar bandini (21:9'da 54 br bos serit) kabul eder / kamera kenara kilitlenir (ANAYASA G11 ile CELISIR: 'harita resmi disi hicbir oran gorunmesin'), ya da (2) E uzatma kodla uretilir (ayna/bulaniklastirma dolgusu: kalite G11 degil sadece bos goruntuyu gizler, boyali resim degil). Eski onayli surum KODLA tek basina cozulmez: 3:2 resim E tuvaline sigmiyor (ex 192 vs E 458). Varsayilan: DUSURME, 2 uretim kalir.
HASAR cizimi 6: degismedi (kol D hasar_eksik.md).
## GUNCELLEME (kol D engel_kapatma.md 26efa2db + N335 son mesaj)
- (e) kale alani engel silme: avlu_arka zemini halka icini %97 (kenardan 14 px iceride %100) opak kapliyor => (e) DUSER (kodla): h05d, h08t, h14d, h16d, h99t, h12t; SINIRDA h11d; KALIR (resimde engel silme): h08d (direk/flama sur altinda kesiliyor), h09d (lav yarigi surun altindan one akiyor). Uretim sayisi DEGISMEZ (9 harita zaten (b) icerir); istemlerden KEEP BARE FLAT GROUND maddesi h08d/h09d (ve belki h11d) disinda cikarilir.
- h14t ve h03d (kol D takim denemesi): eski avlu %7,9 / %25 aciktaki (sinir %0,5) => IKISI DE yeni resim ister (avlu silme + kenar). Bunlar 'paketsiz 6' listesinde DEGIL (o liste h03t h05t h06t h06d h12d h16t); h03d ve h14t ayri iki harita, SAYIYA EKLENDI. (h03d = stage3_donus, h14t = stage14_tam; h03t = stage3_tam ayri.)
## TEK SAYI (KESIN, 08:15 ozeti icin)
Harita resmi: 9 (yeni E) + 5 (avlu silme: h11t h04d h04t h03t h02t) + 2 (h14t, h03d) + 2 (h13t, h13d E yok) + 0 (paketsiz 5: h05t h06t h06d h12d h16t, E var, avlu satiri yok) = 18. + hasar cizimi 6 = 24; + LAV kaide parcasi (h09d, kol D: kaynak yok) 1 = TOPLAM 25.
Aralik: 20-25. ALT: h13t/h13d dusurulurse (kullanici G11 bandini kabul ederse) 22; h02t kodla kapanirsa 21. UST: h15t sinirda +1 => 25.
Onceki 29'dan fark: paketsiz 5 harita 0'a indi (-5): hepsinde E resim mevcut ve TABLO'da avlu katmani tanimli degil (takim istenmedikce resim degismez).
Dikkat (olcum acigi): h05t h06t h06d h12d h16t icin takim denemesi/tasma olcusu YOK; kol D takim karesi alirsa ve gozle bariz avlu tasmasi cikarsa o harita 1'e doner (her biri +1). SAHNE: bu bes haritada yapi/duvar gibi eski avlu gorunmedi (yalniz taş/cıplak zemin).

GUNCELLEME (kaide): TEK SAYI 25 = 18 harita + 6 hasar + 1 lav kaide parcasi (bkz kaide_kaynak.md). Aralik 22-26.

## OLCUM ACIGI KAPANDI (N335 son mesaj, statik: araclar/n335_halka_bindirme.py -> notlar/inceleme/n335/<h>_halka_bindirme.jpg; sol ham, sag G946 yesil + G1100 sari halka, F = TABLO ankraj, kirmizi nokta)
Yontem notu: n325_tasma.py (sayisal tasma) bu 5 haritada CALISMAZ: eski avlu poligonu (avlu_poligon_dunya) yok, avlu resimde boyali; sayisal tasma yerine halka bindirmesi GOZLE (tam boy 1000 px kirpim, ±800 br). F ankrajda sabit alindi; gercekte F ±300 br serbest.
SAHNE OKUMASI ve karar (tam boy kirpim gozle):
| harita | resimde ne var | halka bindirmesi | avlu silme | uretim |
|---|---|---|---|---|
| h05t | duz taş plaza, dusuk tas direkler + sandiklar (duvar yok), sol altta kapi direkleri | G946 halka plazayi kapsiyor; sol kapi direkleri halka disinda ama kopru ayagi/kapi olarak kalir | gerekmez | 0 |
| h06t | taş kaldirim meydan (sag uste uzaniyor), bayrakli kapi direkleri + alcak duvar parcasi, kaya | halka meydanin yarisini kapsiyor, kalan kaldirim halka disinda surer (ayni dokuda tas) | gerekmez; kenarda dikis riski: avlu_arka zemini kaldirimla uyusmali (kol D karesinde gozle) | 0 |
| h06d | AYNI meydan, ALCAK TAS DUVAR + sivri direkler (karli), meydan sag kirpimdan devam ediyor | halka duvarin on kenarini kapsiyor; duvarin sag ucu kirpim disinda: duvar halka disinda kalir mi F'ye bagli | KOSULLU: F sagda secilirse gerekmez; F ankrajda ise duvar halka disinda gorunur (duvarli eski avlu = avlu silme riski) | 0/1 (varsayilan 0, F kaydirilarak) |
| h12d | acik kar zemin, avlu YOK; ust-solda yikik sur kolu + bayrak (sahne ogesi), alev ust kenarda | halka cıplak kar uzerinde; sur kolu halka disinda | gerekmez | 0 |
| h16t | altigen kaldirim cıplak zemin, kirik sutunlar/taşlar, kemik kemerler uzakta | halka kaldirimin sag yarisini kapsiyor; kaldirimin sol yarisi disinda kalir (ayni doku), F sola alinabilir | gerekmez | 0 |
| h13t | eski 3:2 resim, ust sagda alcak yuvarlak duvarli boyali avlu (duvar+bayrak) | E yok => yeni resim zaten 1 | avlu silme yeni resimde yapilir (ayni uretim) | 1 |
| h13d | ayni, avlu resimde | ayni | ayni | 1 |
h13t/h13d icin ayrica halka bindirmesi cizilmedi: 3:2 resmin dunya eslemesi (ex 192) E tuvaline uymuyor; karar uretim kaldigi icin gereksiz.
TEK SAYI (daralmis): 25 (18 harita + 6 hasar + 1 lav kaide). h06d F kaydirmasiyla kapanmazsa 26. ARALIK 24-26 (onceki 22-26). Kullanici h13t/h13d bandini kabul ederse -2 (sabah sorusu).
