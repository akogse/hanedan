# N237 SONUC (kol-metin, DENEME; canliya DEGIL)
Araclar: tablo_deneme_bagla.py artik DONUS da biliyor (`s4_donus` | `s4d`; anahtar harita_stageN_donus, dosya tablo_stageN_donus_boyali.webp; tam tuval ex 192/ey 128; `--alan a,b` bosluklu). kol-donus duzeltmeleri alindi: zoom_olcum.BASLAT seferKur(), yeni4_kare OLC_SECIM, resim_olc_hepsi --atla=kare. Yeni: yeni4_kare `OLC_SINIF=844x390,1050x450,1024x768` (+21:9 1050x450), g8g_olc.py, video_zip_yap OKU notu kaldirildi.
## (1) s4 donus v2 baglandi (sid 8, {7:3}), alan [-161, 900]
- plaka/yol resimden (olc_s4_donus/resimden_s4_donus.json; reçete N236), kale 440, kaleTint 0xf6ffd9, zor 0.93 aynen.
- G8 4 ihlal (kavis 1 + yuva 3, N236 olcusu); yuva-yol 114/259 TAMAM; ust guvenli 4 oran ihlal 0 (marj +3/+3/+59/+59), alt ihlal 0; ust yol girisi acilista gorunmez (21:9 -127 px; alt kol gorunur).
- bot normal (bagli): ZAFER 471 sn, kale 28/28, kule 12/12. Savas karesi 844x390, 1050x450, 1024x768 (olc_s4_donus/ekran), pageerror [] / HATA paneli bos. Yan serit: zoom/ex degismedi (0 beklenir; yan_bant_olc ile OLCULMEDI).
- giris_kenar_px ust 28 px (arac RED; elle uzatma yol verisinde var).
## (2) Savas kareleri (bagli oyun; 844x390, 1050x450 (21:9), 1024x768; pageerror [] / HATA bos) -> olc_s{5,6,7,15}_tam/ekran (s5/s7 son halle, s6/s15 eyUst'ten ONCE alindi; ust marj farki yalniz ustte)
- s5 kale/avlu OLCU (dunya birimi): avlu merkezi ~(1268, 777), ankraj (860, 965): avlu merkezi ankrajdan +408/-188; kale kutusu (440) merkezi (1029, 782): avlu merkezine 239 birim solda; avlu genisligi ~675, kale 440 -> avlunun sol ~%60'ini ortuyor, sag yarisi bos (N236 bulgusu dogrulandi).
- DENEME duzeltme (TABLO s5): kale 480, ankraj/castle b(1010, 950) (+150/-15), yol ucu 6 noktayla ankraja uzatildi (yol oyunda ankraja <=60 birim olmali, yoksa kisalmaz). Kutu 480: sol 954 .. sag 1434, yuva 6/9 plakalariyla cakisma YOK (plaka sag kenari ~933); kale avlunun ortasina oturdu (kare: olc_s5_tam/ekran/*1050x450). Kale 600+ yuva 6/9'u ortuyor (denendi, RED). Bot (bagli): ZAFER 469 sn, kale 29/29, kule 9/9.
  Dikkat: yeni yol ucu boyali kapi/avlu uzerinden gecer (resimde yol cizgisi yok): kabul inceleyende; olmazsa resimde avlu ortasina kale + yol kapiya uzansin.
## (3) Ust yuvalarin menu cubuguna girmesi: KOD COZUMU CALISTI (eyUst)
Sebep: kamera ust siniri resim ust kenarinda (-432) kilitli; en ust yuva y-271 (kule tepesi) acilista menu altina (110 px) getirilirken kamera sinirda kaliyor. Cozum (oyun.js, TABLO.eyUst, DENEME): kamera ust siniri resmin ustunden eyUst birim yukari acilir (sinirKur), aradaki serit resmin ust kenarinin AYNALANMASI (menu cubugunun arkasinda; 16:9 karesinde dikis gorunmuyor). zoom/yan serit degismez (zoom ayni, ex ayni) -> yan serit 0 bozulmaz. s14, s16, s6, s7, s15: eyUst 100.
| harita | ust marj ONCE (21:9/19,5:9/16:9/4:3) | SONRA | alt HUD ihlali ONCE -> SONRA (21:9; 19,5:9) |
|---|---|---|---|
| s14 | -5/-12/-30/-30 | +5/+4/+37/+37 (ihlal 0) | y11 -27 -> -37; yok |
| s16 | -40/-45/-57/-57 | +3/+3/+10/+10 | y9,10,11 -94/-92/-56 -> -137/-135/-100; 19,5:9 -19/-18 -> -68/-66/-33 |
| s6 | -29/-35/-48/-48 | +3/+3/+18/+18 | y7,8,9 -33/-/-13 -> -65/-11/-45; 19,5:9 y7 -1 |
| s7 | -50/-54/-64/-64 | +3/+3/+1/+1 | y8,9,10 -120/-212/-219 -> -175/-267/-274; 19,5:9 -44/-129/-135 -> -103/-188/-194; 16:9/4:3 y9,10 -7/-12 (yeni) |
| s15 | 21:9/19,5:9 +3; 16:9/4:3 -13/-16/-7 | +3/+3/+51/+51 | y9,10,11 -32/-36/-37 (ayni) |
Dürüst sinir: ust duzeldi AMA ust-hizali acilista fazlalik asagi kayiyor: alt HUD (yuvalar alt cubuga giriyor) 21:9/19,5:9'da kotulesti (toplam tasma ayni). Yani bu haritalarda yuva bandi (alan) 21:9 ekrana SIGMIYOR; kalici cozum resimde. Somut oneri (harita basi, 1536 olcegi, yuvalari asagi/yukari degil BANDI DARALT): s7 yuva bandi yuksekligi (en ust-en alt) ~315 birim (~170 px 1536) fazla; ust 3 yuvayi ve alt 3 yuvayi birbirine 20-30 px (1536) yaklastir ya da en ust yuvalari 20-40 px asagi, en alt yuvalari 20-40 px yukari cek: s14 (alt y11: ~+25 px yukari), s16 (alt 9-11: ~60-70 px yukari), s6 (~30 px), s7 (~100 px). 16:9/4:3'te eyUst yeterli.
## (b) G8g yol - kale ayak izi (kutu 440, resimden yol; 1536 olcegi; kopru bolgesi = ankraja <= K birim)
Yol kaleye monoton yaklasir: mesafe kopru tanimina bagli (K=150 birim: 33-59 px; K=300: 69-135; K=500: 120-243) -> 60 px kurali K'ye gore degisiyor, KARAR INCELEYENDE. K=150 (kapi kopru ~80 px) ile ihlal: s4_tam 33 (en kotu), s10 48, s13 51, s15 53, s1t 53, s2 54, s16 56, s14 57, s4d 57, s5 58, s6 51, s7 52, s3 59; K=300 ile hepsi >= 69 (s4_tam 69, s2 89). Yol kale kutusunun yanindan PARALEL gecen bolum (kopru disinda) yok. s9, s2d/s3d/s10d/s13d (kol-donus) bu dalda yok/olculmedi. Arac: araclar/g8g_olc.py (KOPRU degiskeni).
## (a) Video OKU
'(inceleyenin dosya eslemesi gelene dek bu ad)' notu video_zip_yap.py'den ve teslim/video_s14t,s16t,s5t,s6t,s7t,s15t,s4d.zip OKU'larindan KALDIRILDI (s1t,s2t,s3t,s4t,s10t,s13t,s12d'de notu yoktu). Kol-donus donus ZIP'leri (s1d,s2d,s3d,s10d,s13d) ayri dalda: ko6 yapsin.
## N240 harita09 (kuyruga alindi, YAPILMADI): ham gorsel gelen_gecici'ye cekildi. Hazir: TABLO.ortamYok bayragi (oyun.js ortamKur: ortam tablosu kapali; h09'da harita 9 tablosu kul_tanesi 46 + kivilcim 16 kodda var; resimde boyali kul yagisi -> `ortamYok: true` yazilacak; bayrak baska harita/hava davranisini degistirmez). Kalan: plaka+yol, baglama, olcum, video ZIP.
## Sinirlar
Zaman: h09, G8g donus haritalari, alt HUD cozumu (resim), yan_bant_olc (s4d) yapilmadi. eyUst s6/s15 savas kareleri eyUst'ten once. Kareler JPG 1300 px q72.
