# stage7_donus / stage15_donus avlu baglama HAZIRLIGI (kol C)
`python araclar/n270_tablo_bagla.py stage7_donus,stage15_donus --yenile` ciktisi `avlu_7d_15d_hazirlik.patch` (oyun.js'e `git apply`; BAGLANMADI, dallara islenmedi).
Uretilen: stage7_donus avlu dx 26 dy -51 ankraj (236.2,142.8) kale 440 kapi (237.0,194.2); stage15_donus dx 42 dy 1 ankraj (2224.2,279.8) kale 400 kapi (2125.1,321.8). kaleMin/kaleMax YOK (G karari: g_hedef: 7d 490 ust; 15d henuz yok).
Uygulayinca (denemede) araclar/avlu_kilit.py: 2 BULGU: stage7_donus kapi agzi on sur parcasi tarafindan ortuluyor (gecit seridinde %61 opak, <%15 olmali); stage15_donus %66. Yani on sur maskesi kapi gecidini kapatiyor: resim kolu avlu.json/onsur maskesi (onsur_kontrol.jpg) duzelmeden baglama ratchet'i gecmez; ratchet gevsetilmedi.
Siradaki adim: resim kolu kapi gecidi maskesini acsin (kapi agzi onsur disinda), sonra patch + kaleMax (G_hedef) + e kare olcumu.
stage6_donus koridoru: acik maddenin tanimi notlarda bulunamadi (harita_denetim: 'yol kale onune boyali baglanmiyor', n270/liste: onsur kaba); hangi koridor kastedildi, tanim isteniyor.
