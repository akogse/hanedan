# KALDIGIM YER (kol D, dal n323-kold)
- h10t takim: goz v2 zorunlu 0. H1 (kapida havada dusman) kodla duzeltildi, H3/H4/H6 ve H5 (sag-alt cim kenari) duruyor. H2 yeniden degerlendirilmedi.
- h10d takim: son derleme kareleri n326v2/, kilit 3/3 TEMIZ. GOZE HAZIR.
- h04d, h04t, h03t, h02t: takimla olmuyor, eski boyali avlu acikta (yeni resim, sabah karari).
- Isik duzeltmesi: 8 haritada bakildi/olculdu; teslim edilmis 4 haritada kapali (isikEski).
- Avlu KTX2 bagli (KTXT, 12 dosya). Tarayicida KTX2'nin mi webp yedeginin mi yuklendigi OLCULMEDI.
- gerileme --statik: 41/300, tabanla ayni bulgular.
- Yapilmadi: 3 tohumlu bot, bayragin varsayilan acilmasi (h10d gozu bekleniyor), H5 (doku degisir, KTX2 yeniden uretilir).

## N333 (24 Aralik 05:20)
- h10t BAGLANDI (inceleyen onayli, kullanici tamam bekler): bayrak harita basina (TABLO.takim.acik); ?avlutakim=1 hepsi, =0 hicbiri. n333_bagli.py 0 bulgu (6 kosu), statik gerileme tabanla ayni 41.
- h10d: takim resminde dikis giderildi (n333_h10d_dikis.py), karli hasar gecici cozumu; kareler n334/h10d_*. Takim h10d'de KAPALI, goz bekler.
- Bot bitti (n334/bot_*.json): h10t bulgu yok; h10d'de takim acikken ucan kacak hasari 2,0 -> 5,3.
- Avlu KTX2 yeni kenarla baglandi (7532a91e), karede temiz (H5 kapandi). H3 (cubuk) cozulmedi: -8 kapiya, +8 direge degiyor; bugunku yer kaliyor.
- Yeni harita eklemek: TABLO satirina takim: {x, y, g, eski, tablo: {img}} (onayda acik: 1), yeni resmin (ve onde parcasinin) zt kaydi, n325_takim_test.js'te onayli liste, sonra kaynak/derle.py. Haritaya ozel kod yok; yeni haritayla DENENMEDI.
- Bekleyen: h10d dikis bandi karari, h10d goz, tablo_stage10_donus_e dikisi (talimat bekler), A grubu yeni resimleri, sis_koseleri.md (henuz yok).

## N335 (24 Aralik)
- h14t/h03d takim: ikisi de yeni resim (n335_takim_tara.py + kare). Kamera taslagi: TABLO.kamera + ?kamera, varsayilan kapali; n335_kamera_test.js, n334_kamera_olc.py. GOZ bekler.
- Not: TABLO'da kamera satiri y0'dan SONRA durmali; img..y0 arasina girerse harita_genislet.tablolar() haritayi gormez ve gerileme sahte azalir.
- Ogle: isik (667 dahil), h12t kaide ince ayari + KTX2, bassiz kahraman/dusman, h15t+h04d zikzaksiz yol, h10d takim ACIK: GOZE HAZIR. Notlar: n335/{isik667,kaide_ince,onsur,dusman,hareket}/.
- h11t zikzak KALDI (sabah karari). h12t kaide yalniz ?avlutakim=1&kaide=1; yuva yerleri kol A'da, acilmadan once h12t botu gerekir.
- Ayni sahiple iki kos_cok.sh ust uste baslatilmaz: kilit ayni sahibe hemen verilir, ilk biten kilidi birakir.

## N338 (24 Aralik 12:50)
- Kosu: scratchpad/n328/zincir2.sh = kisa bloklar (n328/blok/1..10.sh), her blok oncesi 300 sn kol B'ye birakilir. Sonra blok 11-13 (N336 boru/olum/adim kareleri) elle baslatilir.
- h12t: goz v3 GECER; orta 10 tohum blok 7/8. h05d: yeniden GOZE HAZIR (hasar tonu HASAR_TON, darbe tonu, %33 gercek dalga karesi).
- h08t 13 yuva: orta 6/10 -> 5/10 (kale %42 -> %30), tutuldu; usta blok 1. h99t 13 kule + 2 maden: blok 2-5 (10 tohum). Yeni kareler blok 6; ikisi icin de kisa goz bakisi gerekir.
- Durum rozetleri (kalkan vb.) dusmanin ustunde ortali; karesi blok 6'da.
- t_kapi_yol: bulgularin hepsi avlusuz eski haritalarda; gorunur kusur mu diye kirpiklar blok 10'da (n328/kapi_kirp).
