# N212 SONUC: s1t + s12d GENIS resim (DENEME, canliya DEGIL) | dal kol-metin
## Hizalama (araclar/resim_genislet_hizala.py, gercek resim)
Gelen genis resimler 1920x1280 ama ZOOM-OUT DEGIL: merkez 1536x1024 AYNI olcekte (olcek 1,000; donme 0,0 derece), yani "outpaint". Merkez orijinal piksel birebir, cozunurluk kaybi %0, dikis farki 0.0.
- s1t: eslesme 4946, inlier 4930 (%99,7); tuval 1918x1278; ofset (191,127) -> ex=191, ey=127 (ust=alt).
- s12d: eslesme 5141, inlier 5134 (%99,9); tuval 1916x1277; ofset (190,126) -> ex=190, ey=126 ust, eyb=127 alt.
Oyuna: assets/tablo_stage1_tam_genis.webp (3836x2556), assets/tablo_stage12_donus_genis.webp (3832x2554): iki boyut da 4096 altinda (2x doku, eskiyle ayni 2x olcek). TABLO.harita_stage1_tam / harita_stage12_donus DENEME: img *_genis, ex/ey/(eyb). Eski assets/tablo_stage1_tam.webp ve tablo_stage12_donus.webp dokunulmadi.
Kod (oyun.js drawMap + tabloCanlandir Y): G.y=-(y0+ey)*k, G.h=(sh+ey+(eyb??ey))*k, Y()=G.y+(y+ey)*k, video/maske G.y+ey*k ve yukseklik sh*k. ey yoksa eskisiyle AYNI.
## Yan bant (araclar/yan_bant_olc.py: HUD disi satirlarda kenardan itibaren yerel std<5 ardisik sutun)
| kare | s1t sol/sag | s12d sol/sag |
|---|---|---|
| 844x390 (19,5:9) | 52 / 49 px (%3,1 / %2,9) SERIT VAR | 0 / 0 yok |
| 934x400 | 121 / 118 px (%6,5/%6,3) SERIT VAR | 0 / 0 yok |
| 1024x439 (21:9) | 132 / 131 px (%6,4) SERIT VAR | 0 / 0 yok |
| 1024x768 (4:3) | 0 / 0 yok | 0 / 0 yok |
Eski (N208) s1t 844x390: 168 / 22 px. Sebep s1t: kamera bandi alan [-140,935] (1075 birim) menulere sigsin diye zoom, resim genisligi 1918 px'in asiyor (kesik>%5 -> z0<zc -> duz kenar rengi). Cozum secenekleri: (a) alan[0] -140 -> ~-60 (yuva 11 ihlali buyur), (b) ChatGPT'den ~2072 px (2:1) genisletme. s12d icin sorun yok.
## Ust guvenli (ust_guvenli_olc.py)
s1t: ihlal 1 yuva (yuva 11, marj -34 @21:9 ve 19,5:9; eskisi -65), 16:9 ve 4:3 ihlal yok (marj +22). s12d: ihlal yok (marj 18..28), G8 verisi degismedi (yuva/yol ayni). Yol basi (giris) tum oranlarda ekranda GORUNUR (s1t 19,5:9: (221,906); s12d 3 kol).
Kareler (pageerror 0, HATA kutusu bos): notlar/inceleme/paket11/genis/ekran/genis_s1t_*, genis_s12d_*.
## Video ZIP (teslim/)
video_s1t.zip, video_s12d.zip: baslangic karesi = hizali genis resim (1918x1278 / 1916x1277), maske = N207 maskesi ofsete tasindi + 32 px siyah cerceve + yan seritler/ust-alt siyah (durağan). Eski Video_Paketi_1 IPTAL (3:2 karelere dayaniyordu).
video_s2t/s3t/s10t/s13t.zip: maskeler resimden (s2t reçete; s3t/s10t/s13t plaka merkezleri elle okundu + yol renk/cizgi, kaplama kontrolu video_kaplama/*.jpg): yaklasik, kenar siyah.
## N214/N218 olcu
giris_kenar_px (harita_baglama.giris_kenar_px, resim_olc_hepsi 1b): s2 v2 172 px RED, s2 v3 0, s3 v3 0, s10 v1 190 RED, s10 v2 0, s13 v1 8,3 (sinir), s13 v2 0. Sinir: kilavuz yola ~45 px'ten uzaksa renk referansi sasabilir.
bos_zemin_oran (%, tum/merkez/yan): s2v3 9,3/8,7/11,4; s3v3 0,2/0,2/0,4; s10v2 6,6/5,2/12,1; s13v2 4,3/3,6/7,1; s1t eski 12,3/12,0/13,6; s12d yeni4 10,3/9,2/14,8 (hicbiri %15 ustu degil). Bolgesel: s1t alt orman (y>%75) %41,5, s12d sag avlu %31,4 (duz).
