# N241 SONUC (kol-metin, DENEME; canliya DEGIL)
## (1) h09 (harita_stage9_tam, sid 17) BAGLANDI
Girdi: gelen/harita09_tam.png (paket11c1-gelen). Plaka resimden (kilavuz sapmasi medyan 3,2 / azami 4,1 px; 11/11), yol resimden (--koridor 120; kontrol karesi s9_tam/yol_kontrol.png: yol boyali yolu izliyor, sol kenardan ust giris, sagdan dolanip mezar siralari arasindan sol ortadaki avluya alttan). Baglama: tablo_deneme_bagla (assets/tablo_stage9_tam_boyali.webp, ex 192/ey 128, kale 440, kaleTint 0xe2e9ff), TABLO.ortamYok true, eyUst 100, alan [-294, 1040] (formul: en ust yuva -275, en alt +100; yol alt kolu y~1100 alan disinda kalir).
Kod: ortamYok artik YALNIZ ortam tablosunu degil, eski resmin sabit konumlu meşale ateşlerini de (ortamKur altindaki 9/13/16 tablosu; 9: 4 ates) kapatir -> kare ilk halinde eski ates parlamalari vardi, giderildi (13/16 tablolari ortamYok ISARETLI DEGIL, oldugu gibi).
| olcu | sonuc |
|---|---|
| yuva | 11 (kural >= 12: IHLAL; resimde 11 plaka) |
| G8 | 6 ihlal (giris 1, kavis 1, yuva 4) |
| yuva-yol min/max | 87 / 390 (40-260: IHLAL; en uzak yuva ust sag) |
| kenar payi 4:3/16:9/19,5:9/21:9 | 7,1 / 7,1 / 9,3 / 9,3 % (yan serit 0 px) |
| ust guvenli (marj px 21:9/19,5:9/16:9/4:3) | +3 / +3 / +2 / +2, ihlal 0 |
| alt HUD (21:9) | yuva 5..10: -90/-218/-254/-218/-242/-231 (19,5:9: -24/-142/-176/-142/-165/-155; 16:9 ve 4:3 ihlal yok) |
| yol girisi acilista | 21:9/19,5:9/16:9/4:3 GORUNUR |
| G8g (kale 440; K = kopru) | K=150: 48 px (IHLAL, 60 kurali), K=300: 134 px |
| yuva-yol/kale kutusu cakisma | kale kutusu x 64..504 y 373..813, cakisan yuva yok; ankraj-yol 31,4 / 26,3 birim |
| plaka-zemin karsitligi | WCAG 1,13-1,27 (<3:1 hepsi; boyali plaka) |
| bot (bagli, bot32 dengeli) | ZAFER, kale 28/28, kule 11/11, dalga 9/9, 1066 sn |
Savas kareleri (pageerror [] / HATA paneli bos): olc_s9_tam/ekran/olc_s9_tam_savas_dalga3_{844x390,1050x450,1024x768}.jpg + kale_yakin_844x390.jpg. Yan serit: zoom/ex degismedi (yan_bant_olc ile OLCULMEDI).
Video: teslim/video_s9t.zip (1_baslangic_karesi.png, 2_maske.png, OKU_video_s9t.txt; dosya adi harita09_tam.mp4). Hareket: orta yariktan kul sutunu, yarik isigi, kul/kar tanesi yagisi, orta sancak kumasi (kenardaki 5 sancak maskede duragan: maske ust/alt/yan kenari sabit tutar). Maske kontrol: s9_tam/video_maske_kaplama.jpg (duragan %64). Not: kul yagisi yol/plaka uzerinde maskeyle durur (N228 kurali), yalniz mezarlik zemininde gorunur.
Sinir: kale avlusu poligonu elle (1300 px onizlemeden), ZIP maskesi gozle kontrol edildi, ChatGPT'de video uretilmedi.
## (2) G8g donus haritalari (g8g_olc, kale 440; kol-donus resimden_*.json ile; 1536 olcegi)
| harita | K=150 (kapi kopru) | K=300 |
|---|---|---|
| s2d | 51 (IHLAL) | 129 |
| s3d | 58 (IHLAL) | 139 |
| s10d | 49 (IHLAL) | 128 |
| s13d | 56 (IHLAL) | 130 |
| s4d (v2) | 57 | - |
| s9 (yeni) | 48 | 134 |
Iki kol ayni deger (cift yol kaydi ayni ankraja iner). Kural 60 px; K degerine karar inceleyende (N237 ile ayni). Bu dalda s2d/s3d/s10d/s13d dosyasi yok: kol-donus (63481298) resimden_*.json'dan olculdu, depoya konmadi.
## (3) Alt HUD / eyAlt: KOD COZUMU YOK (olculdu, uygulanmadi)
Neden (kod, acilis kamerasi sinirKur/cy): 21:9'da z0 = max(zc*0.8, sigZ, W/G.w) ve yan serit 0 kurali icin W/G.w (=0,875 h09/s7) kazaniyor; oyun alani bandi (ornek h09 1334 birim) bu zoomda (H-MENU_UST-MENU_ALT)/z0 = ~937 birime sigmiyor (kesik ~%30). Acilis ust hizali (cy = y0 + (H/2-MENU_UST)/z0): ust marj +3, tum tasma (397 birim) alta gidiyor. eyUst eski sinirdan kilitlenmis kamerayi serbest birakti -> tasma yer degistirdi, toplami ayni. Kamera ALT sinirini (eyAlt) acmak yalniz oyuncu asagi kaydirirken ise yarar; ACILIS gorunumunu degistirmez (acilis zaten ust hizali ve sinira dayanmiyor). alan[1] da etkisiz: deney h09 alan [-294, 700] -> 21:9 alt ihlal AYNI (-90..-254), 19,5:9 biraz KOTU (-31..-182, ust marj +10). Zoom kucultmek (tek gercek kod yolu) yan serit uretir (yasak). Zoom/ex/yan serit degismedi.
Resimde alt yuvalari YUKARI cekme (1536 px, 21:9 / 19,5:9 en kotu yuva; birim: ihlal px / zoom x 0,5333): h09 155 / 116 px (alt 5 yuva 108-155); s7 167 / 128; s16 84 / 45; s6 40 / ~30; s14 23 / -; s15 23 / -. Ayrica bunu yapinca ust yuva marji korunmali (ust hizali). Kalici cozum: yuva bandi (en ust-en alt yuva) kisaltilmali (h09 ~ 150 px, s7 ~ 170 px 1536); h09'da alt sira plakalar yolun hemen altinda, yukari cekmek yola degeceginden yuva sayisi/yerlesimi resimde yeniden kurulmali. Yoksa 21:9/19,5:9'da alt yuvalar icin oyuncu kaydirmali.
