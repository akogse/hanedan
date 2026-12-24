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

## GUNCELLEME (parca 1, kol D isik_fix kodu, Actions ci_51490424199; eski=?isik_fix=0, yeni=varsayilan)
Haritalar: stage1_donus stage1_tam stage2_tam stage3_tam stage4_tam stage5_tam stage6_tam stage2_donus (844x390 ve 1050x450). Kontakt: n332/sis/eski_yeni_stage456.jpg (sol eski, sag yeni; stage4_tam, 5_tam, 6_tam; fark x3).
SAHNE OKUMASI: yeni stage4_tam 844x390 bos kare (n332/sis/yeni_stage4_tam_844x390_bos.jpg) tam boy bakildi: orman/nehir tuvali sol ustte kadrajin kenarina kadar surer, (121,55) civarinda dikdortgen kose/aydinlik ya da koyu leke YOK; HUD seritleri sorunsuz. Fark goruntuleri: eski'de sol ust bolgede parlak huzme/isik parcasi (stage4_tam x~215,y~95-150 ve alt x~290,y~290) ve stage5_tam/6_tam sol ust huzmeleri; yeni'de bu parlak parcalar YOK (isik katmani resme yayilmis); video dikdortgeni fark goruntusunde hala secilir ama genlik dusuk (fark ort 0,4-2), bos karede gozle gorunmuyor.
Yatay kenar (y~372 tipi; ayrica satir gradyani): kare_yatay_oran (en guclu satir geciti / medyan) 1,3-2,0 tum haritalarda, kenar satiri tutarli degil (eski ile yeni ayni aralik): belirgin yatay cizgi YOK (parca 1). Not: 1050x450 fark_yatay_y=368 tekrarliyor (alt HUD bandina bitisik, HUD kaynakli olabilir).
Sonuc parca 1 (gozle yalniz stage4_tam bos karesi tam boy; digerleri fark goruntusu + sayisal): kose VAR->YOK: stage4_tam, stage5_tam, stage6_tam (huzme koseleri); diger 5 harita eski de yeni de kose yok/zayif; yatay kenar 8/8 YOK. Parca 2 (h10t h11t h15t h16t h10d h12d h04d h06d) kosuyor.

## GUNCELLEME 2 (parca 2, Actions ci_51495993595; eski=?isik_fix=0, yeni=varsayilan; kontakt n332/sis/eski_yeni_parca2.jpg: satirlar stage10_tam 11_tam 15_tam 16_tam 10_donus 12_donus 4_donus 6_donus; sol eski sag yeni; fark x3)
SAHNE OKUMASI (fark goruntuleri, 844x390): stage10_tam: kare yalniz kale/halka noktasi; video yok, huzme yok (h10t isik_fix acik): temiz. stage11_tam: sol-ust x~80,y~305 huzme eskide ve yeni'de AYNI (kol D isik_fix h11t'de KAPALI): zayif huzme kosesi duruyor. stage15_tam ve stage16_tam: eski=yeni, huzme zayif/yok, video dikdortgen kenari dusuk genlik. stage10_donus, stage12_donus (fark ort 13, en sert dikdortgen), stage4_donus: eski=yeni, video dikdortgeni sert kenarli ama BOS karede gorunurlugu bu turda tam boy bakilmadi. stage6_donus: eskide sol-ustte huzme (x~80,y~1850 kontaktta) yeni'de YOK: duzeldi.
Yatay kenar: kare_yatay_oran 1,3-1,7 hepsinde; tek aykiri stage10_tam y=298 oran 14,7 (eski) / 14,4 (yeni): takim sahnesinde kale/sur tabani satiri (kale gorseli, takim acik), sis/isik cizgisi degil (eski=yeni).
## TABLO 16 E HARITASI x (kose, yatay) - ESKI (isik_fix=0) -> YENI
| harita | kose eski | kose yeni | yatay eski | yatay yeni | not |
|---|---|---|---|---|---|
| stage1_donus | yok | yok | YOK | YOK | |
| stage1_tam | yok | yok | YOK | YOK | |
| stage2_tam | yok | yok | YOK | YOK | video dikdortgen kenari yumusak degil (sol-ust parlak), bos kare bakilmadi |
| stage3_tam | yok | yok | YOK | YOK | |
| stage4_tam | VAR (huzme + sol parlak parca) | YOK | YOK | YOK | bos kare tam boy bakildi (yeni temiz) |
| stage5_tam | VAR (huzme) | YOK | YOK | YOK | fark goruntusu |
| stage6_tam | VAR (huzme) | YOK | YOK | YOK | fark goruntusu |
| stage2_donus | yok | yok | YOK | YOK | |
| stage6_donus | VAR (huzme) | YOK | YOK | YOK | fark goruntusu |
| stage10_tam | zayif | YOK | YOK (y=298 sur tabani) | YOK | h10t takim; tam boy bos kare bakilmadi |
| stage11_tam | VAR | VAR (DEGISMEDI) | YOK | YOK | TAM BOY GOZLE: yeni bos karede sol ustte (x~121-210, y~60-95 @844x390) acik gri-yesil KESKIN DIKDORTGEN leke gorunuyor = N326 hatasi h11t'de SURUYOR; isik_fix h11t'de kapali (kol D) |
| stage15_tam | zayif | zayif (DEGISMEDI) | YOK | YOK | isik_fix h15t'de kapali |
| stage16_tam | yok | yok | YOK | YOK | |
| stage10_donus | yok | yok | YOK | YOK | |
| stage12_donus | yok | yok | YOK | YOK | TAM BOY GOZLE temiz: kose yok; sag ustte dar dikey isik huzmesi + duman kenarda (hata degil); fark ort 13 ama bos karede dikdortgen gorunmuyor |
| stage4_donus | yok | yok | YOK | YOK | |
Gozle TAM BOY bakilan bos kareler: stage4_tam, stage11_tam, stage12_donus (yeni). Digerlerinde fark goruntusu + sayisal; 'bu turda bakmadim' (tam boy bos kare): stage1_*, 2_*, 3_*, 5_tam, 6_*, 10_*, 11_tam, 12_donus, 15_tam, 16_tam, 4_donus. Kose=huzme kosesi (x~121,y~45), N326 ilk bildirilen h10t (121,55) bu cinsten.
