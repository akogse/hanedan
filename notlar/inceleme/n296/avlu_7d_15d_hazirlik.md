# stage7_donus / stage15_donus avlu baglama HAZIRLIGI (kol C)
`python araclar/n270_tablo_bagla.py stage7_donus,stage15_donus --yenile` ciktisi `avlu_7d_15d_hazirlik.patch` (oyun.js'e `git apply`; BAGLANMADI, dallara islenmedi).
Uretilen: stage7_donus avlu dx 26 dy -51 ankraj (236.2,142.8) kale 440 kapi (237.0,194.2); stage15_donus dx 42 dy 1 ankraj (2224.2,279.8) kale 400 kapi (2125.1,321.8). kaleMin/kaleMax YOK (G karari: g_hedef: 7d 490 ust; 15d henuz yok).
Uygulayinca (denemede) araclar/avlu_kilit.py: 2 BULGU: stage7_donus kapi agzi on sur parcasi tarafindan ortuluyor (gecit seridinde %61 opak, <%15 olmali); stage15_donus %66. Yani on sur maskesi kapi gecidini kapatiyor: resim kolu avlu.json/onsur maskesi (onsur_kontrol.jpg) duzelmeden baglama ratchet'i gecmez; ratchet gevsetilmedi.
Siradaki adim: resim kolu kapi gecidi maskesini acsin (kapi agzi onsur disinda), sonra patch + kaleMax (G_hedef) + e kare olcumu.
stage6_donus koridoru: acik maddenin tanimi notlarda bulunamadi (harita_denetim: 'yol kale onune boyali baglanmiyor', n270/liste: onsur kaba); hangi koridor kastedildi, tanim isteniyor.

## ON SUR MASKESI KOK NEDEN VE COZUM (N296b)
Kaynak: `assets/tablo_<harita>_onsur.webp` = araclar/n270_avlu.py resimden kestigi on sur piksellerinin alfa maskesi (avlu.json on_sur_maske; TABLO.avlu.onsur kutusu). Kapi merkezi/dis nokta avlu.json'dan; sur parcalari kapi gecidi seridini %61/%66 tutuyordu (kapi 78/66 birim kaymis bir yerde, sur ucunda).
Cozum (VERI, bayraksiz): `python -X utf8 -E araclar/n296_kapi_gecit.py stage7_donus,stage15_donus` gecit kapsulunu (dis nokta -> kapi merkezi + 30 birim, yaricap 0,35 x kapi genisligi = 28,7 / 26,2) maskenin alfa'sindan siler (RGB ayni; arka plan ayni pikseli gosterir, yalniz derinlik: dusman surun arkasinda kalmaz). Dosya 22/38 KB -> 33/20 KB (webp q90, alfa kayipsiz).
Sonuc: yama (avlu_7d_15d_hazirlik.patch) gecici uygulaninca `avlu_kilit.py`: 7 harita, 0 bulgu. Yama BAGLANMADI (bagli karar inceleyende); mask dosyalari ana mantigi degistirmiyor (bagli olmayan haritada onsur kullanilmiyor).
Kare: kapi_stage7_donus.jpg, kapi_stage15_donus.jpg (844x390 dpr2, dusmanlar yol sonunda): dusmanlar iki sur sutunu arasindaki gecitte gorunuyor, surun arkasinda gizlenmiyor.
