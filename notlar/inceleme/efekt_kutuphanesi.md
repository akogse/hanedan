# EFEKT KUTUPHANESI (B plani) | dal kol-efekt | TASLAK, karar bekliyor
Kapsam: yalniz tasarim + istem. Kod (kaynak/oyun.js) degismedi. Gorselleri kullanici ChatGPT'den uretir; yerlestirme verisi `efekt_noktalari.md`.

## 0. Neden / durum
Kullanicinin getirdigi 7 video ChatGPT'nin KODLA yaptigi prosedurel canlandirma (elips/dikdortgen bolgede bukme + parilti): mesale cevresinde koyu halka, yangin yerine yuvarlak turuncu leke, sis/bugday sert kenarli bolge, agaclar bukuluyor. "Kodla cizilen efekt yama gibi durur" kuralina aykiri. B plani: ~14 efekti BIR KEZ uret, her haritada konumlarini VERI olarak ver (ADD/SCREEN ile bas). Her harita icin ayri video gerekmez.
Not (dogrulama): `paket11/liste.md` "ChatGPT video uretmez" diyor; kullaniciya video var mi sorusu acik. Bu belge ucurlu: S (tek resim + kod animasyonu), F (kare sayfasi), V (gercek video varsa). Karar tablosu en altta.

## 1. Ortak kurallar (her istemin basina eklenir)
`COMMON:` pure black background (#000000), no characters, no people, no animals, no creatures, no text, no letters, no UI, no logo, no frame or border, no ground or horizon, no vignette, no hard edges. Only the effect itself, centered with at least 15 percent empty black margin on every side so nothing touches the image edge. Soft feathered edges that fade smoothly to black. Stylized painterly game art matching a dark-fantasy strategy game (warm orange fire, readable shapes, not photographic). Same lighting and colour in every frame. Seamless loop: the last frame must flow into the first.
Izgara isteminde ek: `GRID: exactly N columns by M rows of equal square cells, no gridlines, no borders, no labels, one animation frame per cell read left-to-right then top-to-bottom, the effect stays in the same position and size inside every cell.`
Tile isteminde ek: `TILE: perfectly seamless tileable texture, left edge continues into right edge and top edge into bottom edge, no visible seams, no central subject.`
Figur yok (G9b): ChatGPT istemde "no characters" dese de kus, yuz, goz benzeri sekil dusurebilir; gelen karelerde kontrol (1:1) sart.

## 2. Efekt listesi (14)
Sayfa boyutlari: tek doku <=4096 px, tercih <=2048 (eski/mobil GPU); kare px: oyunda gorunecek en buyuk boyutun ~1,2 kati. Format: ADD/SCREEN icin RGB WebP, siyah = seffaf (alfa YOK, kucuk); NORMAL koyu duman icin RGBA WebP. Kare sayisi ChatGPT'nin tutarli uretebildiginin (kendi tahminim: 4x4 = 16 kare zor, 3x2 rahat) altinda tutuldu; sayfa >16 kare ise V yolu (video -> `araclar/efekt_ayikla.py`) tercih.

| # | ad | ne zaman | gorsel tarif | tur / boyut / kare | blend | butce |
|---|---|---|---|---|---|---|
| 1 | yangin_buyuk | yanan yapi, sur, kamp atesi | dil dil yukselen buyuk alev, sari cekirdek, turuncu uc, alt kisimda kor | F 4x4=16 kare 256x320 -> 1024x1280 (V yolunda 8x4=32 kare, 2048x1280); 12-16 fps, ~1,3 sn dongu | ADD | 2 |
| 2 | mesale | meshale/fener alevi | kucuk tek alev, damla seklinde, hafif savrulan | F 4x2=8 kare 96x160 -> 384x320; 10 fps | ADD | 1 (parti) |
| 3 | duman_sutunu | baca, yangin ustu, kor | yukari dogru genisleyen kivrimli duman sutunu; iki varyant: ACIK (gri-beyaz) ve KOYU (kul-siyah) | F 4x4=16 kare 192x384 -> 768x1536 (acik, ADD); koyu RGBA ayri (NORMAL); 8 fps | ADD acik / NORMAL koyu | 1 |
| 4 | sis_bandi | orman/vadi sisi | yatay yumusak sis seridi, kenarlari tam seffaf | S: 1 tile doku 1024x512 (kod: tileSprite kayar, 40-60 sn tur), 2 varyant | SCREEN | 1 |
| 5 | su_parilti | dere, sel, buz | ince dalga cizgileri ve beyaz parilti noktalari (buzda mavi tint) | S: 1 tile 512x512 + F 4x2=8 kare 256x128 isilti; kayar | SCREEN | 1 |
| 6 | selale_kopuk | selale/akinti kopugu | dikey su cizgileri ve dipte beyaz kopuk/serpinti | F 4x4=16 kare 192x256 -> 768x1024; 12 fps | ADD | 1 |
| 7 | parcacik_seti | kivilcim, kul, yaprak | 3 grup x 8 kucuk parcacik: parlak kivilcim, soluk kul, dusen yaprak siluet (kod parcacik yayici icin) | S: 512x192 (8x3 hucre 64x64) | ADD (kivilcim/kul), NORMAL (yaprak) | 1 |
| 8 | kar | kar firtinasi/hafif kar | iri ve ince kar taneleri, hafif egik | S: 2 tile 1024x1024 (on iri, arka ince), kod kayar; kar ADD degil NORMAL (beyaz) | NORMAL/ADD | 3 |
| 9 | yagmur | yagmurlu harita | incecik egik yagmur cizgileri, rastgele uzunluk | S: 1 tile 512x1024; kod egik kayar, 2 hiz | ADD (siyah zemin) | 3 |
| 10 | isik_huzmesi | gun/ay isik huzmeleri | ust kosegenden inen yumusak 2-3 isik sutunu, kenarlari tam seffaf | S: 1 resim 1024x1024 (4 varyant ceyrek) veya 1024x512; kod nefes alfa 0.3-0.5 | ADD | 1 |
| 11 | kor_isigi | lav catlagi, buz yarigi, yanik zemin, kor | yeri izleyen parlak catlak cizgileri, yanip sonen; tint ile kirmizi/mavi/mor | F 4x2=8 kare 128x128 -> 512x256 | ADD | 0,5 |
| 12 | yildirim | firtina | tek dalli simsek ve bulutta kisa yumusak parlama (bulut sekli degil, isik) | F 2x2=4 kare 512x512 -> 1024x1024; seyrek tetik | ADD | 0,5 |
| 13 | pencere_isigi | pencere, fener | pencere/fener cevresine yumusak sicak parilti (elips dolgu degil, kenari yumusak), 3 titreme kare | F 3x1=3 kare 128x128 -> 384x128; yoksa 1 resim + kod titreme | ADD | 0,5 |
| 14 | goz_parlamasi | orman gozleri, mor tac nabzi | cift kucuk sari parlayan nokta; 4 kare kirpma. Mor tac nabzi icin ayni dokunun mor tint'i | F 4x1=4 kare 64x32 -> 256x32 | ADD | 0,25 |

Not 14: "goz" figur sayilmasin diye yalniz iki parlak nokta, yuz/hayvan siluet yok; G9b'ye ters bulunursa bu efekt cikarilir (yalniz s1t/s1d/s13d tac nabzi etkilenir).

## 3. ChatGPT istemleri (her biri: COMMON + efekte ozel; cikti ise kare sayfasi/tile)
1. yangin_buyuk: `COMMON + GRID 4x4. A large stylized fire flame seen from the side: tall tongues of flame with a bright yellow core, orange tips and a few glowing embers at the base, flickering from frame to frame like a looping animation, whole fire fits in each cell.`
2. mesale: `COMMON + GRID 4x2. A single small torch flame (no torch, no stick, no hand), teardrop shaped, flickering gently, looping, yellow core and orange edge.`
3. duman_sutunu (acik): `COMMON + GRID 4x4. A single rising column of pale grey smoke, curling and widening as it rises, soft wisps, different shape in each frame, looping.` (koyu: ayni, "dark charcoal-black smoke" yerine "dark grey smoke on a pure white background"; beyaz zeminden alfa cikarmak icin biz anahtarlariz; sonuc RGBA WebP).
4. sis_bandi: `COMMON + TILE. A horizontal band of soft pale grey-white mist, thick in the middle and fading to black above and below, 2:1 aspect, wisps only.`
5. su_parilti: `COMMON + TILE. Thin flowing water ripple lines and tiny bright white sparkle points, flowing left to right, mostly black with soft light lines.` (isilti kareleri: `GRID 4x2 of 256x128 sparkling water surface highlights`)
6. selale_kopuk: `COMMON + GRID 4x4. Vertical streaks of falling water in the upper part and white foam and spray puffing at the bottom, looping, cell shows only the effect, no rocks, no cliff.`
7. parcacik_seti: `COMMON. A sheet of small particles on black, 3 rows of 8: row 1 tiny bright yellow-orange sparks, row 2 soft grey ash flakes, row 3 small autumn leaves in orange and red (flat silhouettes). Each particle in its own equal cell with black margin.`
8. kar: `COMMON + TILE. Falling snow: large soft white snowflakes on black, plus a second sheet with fine small snowflakes, slight diagonal drift, evenly distributed with no clusters.`
9. yagmur: `COMMON + TILE, portrait. Thin light-grey rain streaks falling at a slight diagonal on pure black, random lengths and spacing, evenly distributed, no clusters, no ripples.`
10. isik_huzmesi: `COMMON. Two or three soft diagonal shafts of warm golden light coming from the top-left corner, widening downwards, very soft edges fading completely to black, no sun, no source, no ground.` (ay isigi: `cool blue-white`)
11. kor_isigi: `COMMON + GRID 4x2. A glowing crack pattern like lava or ember cracks, jagged thin lines of bright orange light with a soft glow, intensity pulsing slightly frame to frame, no ground texture.`
12. yildirim: `COMMON + GRID 2x2. A single forked lightning bolt with a soft white-blue flash glow, different bolt shape in each cell, no clouds, no ground.`
13. pencere_isigi: `COMMON + GRID 3x1. A soft warm yellow-orange glow like light spilling from a window or lantern, no window frame, no lamp, three slightly different brightness levels.`
14. goz_parlamasi: `COMMON + GRID 4x1. A pair of two small round glowing yellow dots side by side, 4 frames: open, half closed, closed, open. No face, no head, no body.`

Video yolu (V; yalniz ChatGPT/Sora video verirse): `COMMON + 5 second seamless loop, static camera, 1080p`; sonra `python -X utf8 -E araclar/efekt_ayikla.py video.mp4 cikti.webp KARE` (siyah zeminli ADD sayfasi uretir; mevcut `assets/efx_*.webp` ayni hat). Alfa gereken koyu duman icin `araclar/video_sprite.py` (yesil/magenta perde + anahtar).

## 4. Oyunda nasil cizilir
Mevcut alt yapi (kod okundu, degismedi): `kaynak/oyun.js` ~3625 `canli/*.mp4|webm + _maske.png` harita videosu (tum kare + maske ile kirpma); ~11550 `AMBIYANS` ADD videosu (`add.video().setBlendMode(ADD)`); ~10897 `efx_*.webp` siyah zeminli ADD kare sayfalari (ayiklanmis efektler); `z_isik`/`parcacik` dokusu ADD. Yani ADD + siyah=seffaf zaten kanitli.
- **Cizim yolu (onerilen):** her efekt `this.add.sprite(x,y,'efk_<ad>').play(anim)` + `setBlendMode(ADD|SCREEN)`; kare sayfasi `this.anims.create(frames,frameRate,repeat:-1)`; tile efektler (sis, kar, yagmur, su) `tileSprite` (tilePositionX/Y her kare kayar). Phaser WebGL'de ADD ve SCREEN var; Canvas yedeginde SCREEN yok, ADD'e dus. Parcacik_seti `this.add.particles` ile (yeni API; kivilcim yayici). Yildirim `time.delayedCall` rastgele tetik.
- **Derinlik:** zemin efektleri (yangin, kor, su, mesale) harita resmi ile birimlerin ALTINDA; duman/sis/huzme/kar/yagmur birimlerin USTUNDE ama HUD altinda (kule/dusman okunurlugu icin alfa dusuk). Kamera disindaki satir gizli + animasyon duraklatilir.
- **Veri:** `EFEKT_NOKTALARI[haritaId]=[{e:'yangin_buyuk',x,y,w,h,a,blend,faz}]` (`efekt_noktalari.md` tablolarindan; dunya koordinati); 1 harita ~1 KB JSON. Genisletilmis resimlerde (s1t,s12d) dunya koordinati ayni.
- **Canli sistemiyle iliski:** YANINDA baslar, kademeli YERINE gecer. Mevcut `canli/` (22 harita, ~25,9 MB mp4 + ~25,3 MB webm + maskeler) yeni 7 haritanin videosu yerine kullanilmaz; kutuphane hazir olunca ayni haritalarda `canli` kaydi kaldirilir, eskiler (ornegin dere akisi) begenilirse maskeli kalir. Video+maske sistemi su gibi "bolge secimli" iscilikte yerinde; kutuphane "nesne konumlu" iscilikte.
- **GPU maliyeti (kendi hesabim, olculmedi):** RGBA belleginde tum kutuphane ~60 MB (yangin 2048x1280 10,5; duman 9,4; selale 6,3; yildirim 8,4; kar 2x4,2 ...); haritaya ozel yuklenen 4-8 efekt ~15-30 MB. Video 1536x1024 kod cozme + her kare doku yukleme yerine sprite: dokular bir kez GPU'da, cizim sayisi = satir sayisi (ayni doku partisi tek batch). 
- **Butce:** bir haritada <=8 satir, <=10 puan (puan: yangin 2, kar/yagmur 3, digerleri 0,25-1; bkz noktalar), ekranda ayni anda <=6 satir; kar/yagmur kati 2 katman: mobil dusuk modda 1 katman, parcacik adedi yariya. Hedef mobil 60 fps / alt sinif 30 fps; surekli >16 ms cizimde otomatik: once parcacik, sonra ikinci kar katmani, sonra sis kapanir. Sayilar tasarim hedefidir, cihazda olculmedi.

## 5. Kusurlarin onlenmesi (video kusurlarina karsi)
| kusur (videolar) | onlem |
|---|---|
| mesale cevresinde koyu yuvarlak hale | ADD + siyah = seffaf; efekt dokusunda koyu piksel yok (siyah #000 tam), hicbir NORMAL koyu halka dokusu yok; kontrol: dokuyu beyaz zemine koyup %5 ustu koyu kalinti ara |
| yangin yerine yuvarlak turuncu leke | alev SEKLI ChatGPT'den (yangin_buyuk/mesale) gelir; kodla elips dolgu cizilmez; kor lekeleri yalniz `kor_isigi` catlak izli |
| sis/bugday sert kenarli elips/dikdortgen | sis dokusunda 4 kenar alfa 0'a iner; tileSprite maskesiz; kenari gorunur kutu yok; bugday icin efekt yok |
| agac bukulmesi/dalgalanmasi | harita resmi HICBIR zaman bukulmez/kaydirilmaz; efektler ust katman; `noktalar` "KACINILACAK" listesi bolge bazli |
| dikis/seam | tile dokusunu `x/2,y/2` ofsetli onizlemede 1:1 gozle bak (seam testi; istenirse kucuk arac yazarim) |
| yama gibi durmasi | alfa dusuk (0,2-0,5), harita ile ayni renk tonu (tint), 6-12 sn rastgele faz |
Kabul olcutu (benim onerim, kullanici karari): 1:1 tam boy bakmadan "oturdu" denmez (bkz memory: tam boy goruntu).

## 6. Karar notu
A) ChatGPT'de gercek video var: V yolu (5 sn dongu -> efekt_ayikla ile kare sayfasi): 14 efekt ~1 saatlik istek, kare sayisi artar (8x4=32), kalite yuksek.
B) Yalniz resim: S+F yolu: tile ve 3-16 kareli sayfalar (tutarlilik riski); eksik kareler kodla (alfa/olcek tween).
Her iki durumda kod isi: kutuphane yukleyici + `EFEKT_NOKTALARI` + derinlik katmani (~1 turluk is; kod yazilmadi).

## 7. Dogrulanmamis / sinirlar
Kare sayisi/boyut/MB tahminleri (ozet tabloda) olculmedi; ChatGPT'nin izgara/tutarli kare uretme basarisi denenmedi; fps rakamlari hedeftir. Eski "ChatGPT video uretmez" notu (liste.md) ile kullanici sorusu arasi celiski: cevap bekleniyor.

## 8. Boyut ozeti (N185 butcesi icin) — TAHMIN
N185 boyut butcesi belgesi depoda bulunamadi (aranan: N185); bu yuzden karsilastirma saf boyut uzerinden.
**Kutuphane (WebP q80, ADD sayfalari RGB):** yangin 4x4 1024x1280 ~280 KB; mesale 20; duman acik 768x1536 ~220; duman koyu RGBA ~280; sis 2 varyant 1024x512 ~150; su (tile+isilti) ~120; selale 768x1024 ~200; parcacik 512x192 ~25; kar 2x1024^2 ~200; yagmur 512x1024 ~60; huzme 1024^2 ~70; kor 512x256 ~40; yildirim 1024^2 ~90; pencere 10; goz 4. **Toplam ~1,8 MB** (V yolunda 32 karelik buyuk sayfalarla ~3-4 MB; ust sinir 6 MB). Ham ChatGPT PNG'leri ~10-20 MB olur ama oyuna WebP girer. Anchor: mevcut `assets/efx_ates.webp` 90 KB, `efx_kule_yangin.webp` 138 KB, `efx_meteor.webp` 96 KB.
**Simdiki video (olculen, `canli/`):** 8 ilgili haritanin canli mp4 + maske: s1 4,30 MB, s2 0,64, s3 3,29, s4 0,62, s10 0,43, s12 0,35, s13 0,53, s15 0,34 = **10,5 MB** (mp4+maske); ayni haritalarin webm kopyalari +11,0 MB => **~21,5 MB** (mp4+webm). Tum `canli/` mp4 25,9 MB, webm 25,3 MB, maske PNG 2,0 MB (~53 MB). Yeni 7 videonun (kullanicinin getirdigi) dosyalari depoda YOK (`teslim/video_*.zip` yalniz baslangic karesi + maske + OKU, 20 MB); boyutlari bilinmiyor, ayni cozunurlukte benzer (0,3-4 MB mp4 + webm) varsayilir.
**Karsilastirma:** kutuphane tek seferlik ~2-4 MB ve harita sayisindan bagimsiz; video yolu harita basina 0,3-4,3 MB (x2 mp4+webm) ve her harita varyanti (tam+donus ~28 varyant) icin ayri: ~28 x ~1,6 MB x2 => ~90 MB mertebesinde. Harita basina yerlestirme verisi ~1 KB. Tahmin: kutuphane %90+ kucuk; yine de dogru ancak 7 videonun gercek boyutu ve kutuphane sayfalarinin gercek WebP boyutu olculunce.
