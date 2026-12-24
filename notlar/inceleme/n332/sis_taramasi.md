# N332(7) sis/video/isik katmani kenar taramasi (E bagli 16 harita, 844x390 + 1050x450, ESKI = ?isik_fix=0 / mevcut n270-avlu kodu)
Yontem: Actions '@sis' (araclar/n316_kare_ci.py SIS=1): savas acilisinda video/sis katmani GORUNUR ve GIZLI iki ekran goruntusunun farki (ust/alt HUD bandi haric) + fark gradyani (kenar_maks, kenar_yer). Ciktilar: actions-kare dali notlar/inceleme/n326/ci_{51484035607,51485571295,<parca3>}/eski/*_videofark.jpg; ozet kontakt: n332/sis/videofark_parca{1,2,3}.jpg (parlaklik x3; sira soldan sag, yukaridan asagi).
Sayisal kenar_maks parlak yildiz/isik noktalarini da yakalar: GUVENILMEZ; karar fark goruntusunu gozle okumaya dayanir. Tam boy bos/dolu kareleri bu turda GOZLE incelemedim (yalniz fark goruntuleri, kontakt kucuk).
SAHNE OKUMASI (fark goruntuleri, 844x390): video bolgesi eski orta alan dikdortgeni (yaklasik x170..676, y45..320); tum 16 haritada katman bu dikdortgenin ICINDE, disinda siyah = E bandinda katman YOK. Sol ustte x~121,y~45-75'te baslayan isik huzmesi katmani (kol D: isik_huzmesi/isik) ayri bir sert kose uretiyor.
| harita | video var | sol-ust huzme koseyi (x~121,y~45) | video dikdortgeni kenari | not |
|---|---|---|---|---|
| stage1_donus | evet | yok | sert kenar sol/ust (fark ort 1.3) | zayif fark |
| stage1_tam | evet | yok | sert sag/ust kenar (1.9) | |
| stage2_tam | evet | yok | sol-ust parlak, ust kenar sert (3.7) | olasi gorunur |
| stage3_tam | evet | yok | yumusak (1.1) | temiz |
| stage4_tam | evet | VAR (huzme, belirgin) | var | |
| stage5_tam | evet | VAR (huzme, belirgin) | var, sag kenar sert | |
| stage6_tam | evet | VAR (huzme) | ust yatay cizgi | |
| stage2_donus | evet | yok | sert (3.0) | |
| stage6_donus | HAYIR (video yok; huzme/isik) | VAR | tum bolge parlak dikdortgen | |
| stage10_tam | evet | zayif | sol kenar x~121 sert zayif (2.4) | N326 ilk bildirilen (121,55) bu |
| stage11_tam | HAYIR | zayif huzme | yok | |
| stage15_tam | evet | zayif | sag-ust sert (1.3) | |
| stage16_tam | evet | yok | zayif, koseli halkalar (1.1) | |
| stage10_donus | evet | yok | ust kenar sert, sag kenar x~676 sert (2.6) | |
| stage12_donus | evet | yok | cok parlak dikdortgen, sert kenarlar (13.3) | EN SERT |
| stage4_donus | evet | yok | ust kenar sert (1.5) | |
Yatay kenar (y~372 tipi): ayri olculmedi (fark goruntusunde alt bandin yatay ciziginden okunamadi): bu turda bakmadim. Kol D'nin isik_fix (ba0f9829) kodu bu dalda yok; sonra '?isik_fix=0' vs varsayilan YENI gecis (workflow hazir: kaynak/oyun.js'de isik_fix varsa otomatik kosar).
KOK NEDEN (kol D): maske degil isik_huzmesi/isik katmanlarinin eski dar alana gore yerlesimi; sis_bulanik varsayilan kapali.
