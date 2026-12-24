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
## DIGER
| harita | durum | uretim |
|---|---|---|
| h13t, h13d | eski teslim edilmis paketler (pre-N329), yeni kurallarda KIRMIZI; yeniden uretilecekse sifirdan; icerik bu turda acilmadi | 2 (karar bekler) |
| h03t, h05t, h06t, h06d, h12d, h16t (paketsiz 6) | kol A paketi yok; icerik bu turda analiz EDILMEDI (en az EXTEND (b) gerekir varsayimi) | 5 (h03t yukarida sayildi) |
| h10d | takim A grubu (uretim gerekmez); hasar kaleleri ayri | 0 |
| hasar kaleleri (kar/gece/firtina x hafif+agir, firtina perdesiz) | kol D hasar_eksik.md | 6 cizim (harita degil) |
## GUNCELLEME (kol D engel_kapatma.md 26efa2db + N335 son mesaj)
- (e) kale alani engel silme: avlu_arka zemini halka icini %97 (kenardan 14 px iceride %100) opak kapliyor => (e) DUSER (kodla): h05d, h08t, h14d, h16d, h99t, h12t; SINIRDA h11d; KALIR (resimde engel silme): h08d (direk/flama sur altinda kesiliyor), h09d (lav yarigi surun altindan one akiyor). Uretim sayisi DEGISMEZ (9 harita zaten (b) icerir); istemlerden KEEP BARE FLAT GROUND maddesi h08d/h09d (ve belki h11d) disinda cikarilir.
- h14t ve h03d (kol D takim denemesi): eski avlu %7,9 / %25 aciktaki (sinir %0,5) => IKISI DE yeni resim ister (avlu silme + kenar). Bunlar 'paketsiz 6' listesinde DEGIL (o liste h03t h05t h06t h06d h12d h16t); h03d ve h14t ayri iki harita, SAYIYA EKLENDI. (h03d = stage3_donus, h14t = stage14_tam; h03t = stage3_tam ayri.)
## TEK SAYI (guncel)
Harita resmi: 9 (yeni) + 5 (avlu silme h11t h04d h04t h03t h02t) + 2 (h14t, h03d) + 2 (h13t, h13d karar bekler) + 5 (paketsiz 6'dan h03t haric) = 23 (+1 sinirda h15t; h13t/h13d cikarsa 21). Hasar cizimi: 6. TOPLAM 29 (aralik 27-30).
Eski sayi 27 -> 29 (h14t, h03d eklendi).
En az uretim yollari: (1) h13t/h13d uretme (-2); (2) h15t ve h02t kodla kapat (-1..2); (3) paketsiz 6'dan gereksizleri kol A acar; (4) h14t/h03d: F/G ile %0,5'e inmiyor (kol D) -> sabit.
SINIRLAR: (a)-(e) paketlerin istemlerinden okundu; (e) kol D olcumu (arka zemin opak); h13t/h13d ve paketsiz 6 icerigi acilmadi; h11t onizleme duzeltildi (n335_onizleme.py).
