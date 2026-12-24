# E paketi v2 OZET (3:2 tuval, birlestirme yontemi)

Eski `e-paketi` dali ZIP'leri GECERSIZ (goz testi RED). Bu dal: `e-paketi-v2`.

## Yontem
- ChatGPT yalniz 1536x1024 (3:2) uretir. Sablon yeni 3:2 tuvaldir, 1536x1024'e KUCULTULMUS verilir; onayli resim ortada kucuk durur, 4 yan bos.
- Orta pikseli-ozdes sarti YOK. Donus `araclar/e_birlestir.py` ile hizalanir (olcek+kayma, SIFT+RANSAC), ONAYLI ORIJINAL tam cozunurlukte ortaya geri konur, ChatGPT'den yalniz kenarlar alinir; dikis 32 px yumusak gecis.
- Kontroller: (a) hizalama hatasi <=1 px, (b) dikis renk/parlaklik farki (kanal max <=6), (c) dikis surekliligi + goz karesi (`*_dikis.jpg`). Kendi sinamasi: `e_birlestir.py --sentetik` (sahte donus: hiza 0.15 px, renk 0.03, hepsi_ok).
- Istem INGILIZCE ve tam (yon, isik, ufuk, kenara dayanan yapilar, YASAK listesi); Turkce ozet ayri dosya (`ozet_tr.txt`, ZIP'te `README_tr.txt`).
- Video ve maske yerinde; plaka/yol (dunya koordinati) DEGISMEZ. Yeni G = eski G + 2*pad; `vx = G.x + yan_dunya`, `vy = G.y + dikey_dunya`, `vw/vh = eski G`. TABLO onerisi (ex, ey) genislesme.json > TABLO_oneri.
- px-dunya: dunya = px * G.w_eski / onayli_genislik. Taban: B+ zoom 0.8, en genis ekranlar (844x390, 667x375, 1050x450, 1000x430, 2520x1080).

## Kapsam
Haric (yeni resim geliyor): stage8_tam (h08t), stage12_tam (h12t), stage14_donus (h14d_v2), stage5_donus, stage8_donus, stage9_donus, stage11_donus, stage16_donus.
`kizilay_tam` ve `stage99_tam` OYUNDA: TABLO'da harita_kizilay_tam / harita_stage99_tam var, tablo resimleri yuklu; stage 99 'Sonsuz Kusatma' bolumu ve Kizil Ay (id 199, `getHaritaAnahtari` -> harita_kizilay_tam) kullanimda. Ikisi de E alir.
Birlesik (duzeltme + E) ZIP: stage9_tam (h09), stage7_tam (s7), stage7_donus (s7d), stage14_tam (h14t); isaretli duzeltme resmi ayri dosya (`5_correction_marked.png`). stage5_tam: duzeltme YOK, standart E (kale alt HUD'u kodla cozuluyor).

## Tablo
| harita | onayli px | yeni tuval px | yan px | ust/alt px | eski G | yeni G | ex/ey oneri | ZIP |
|---|---|---|---|---|---|---|---|---|
| stage1_tam | 1918x1278 | 2448x1632 | 265 | 177 | 2877x1917 | 3672x2448 | 456.0/304.0 | (eski zip, kaldirildi) stage1_tam_e.zip |
| stage2_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage2_tam_e.zip |
| stage3_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage3_tam_e.zip |
| stage4_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage4_tam_e.zip |
| kizilay_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | (eski zip, kaldirildi) kizilay_tam_e.zip |
| stage10_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | (eski zip, kaldirildi) stage10_donus_e.zip |
| stage10_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage10_tam_e.zip |
| stage11_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage11_tam_e.zip |
| stage12_donus | 1916x1277 | 2448x1633 | 266 | 178 | 2874x1916 | 3672x2450 | 456.0/304.5 | (eski zip, kaldirildi) stage12_donus_e.zip |
| stage13_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | (eski zip, kaldirildi) stage13_donus_e.zip |
| stage13_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage13_tam_e.zip |
| stage14_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage14_tam_e_duzeltme.zip |
| stage15_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage15_donus_e.zip |
| stage15_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage15_tam_e.zip |
| stage16_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage16_tam_e.zip |
| stage1_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | (eski zip, kaldirildi) stage1_donus_e.zip |
| stage2_donus | 1536x819 | 1962x1309 | 213 | 245 | 2880x1536 | 3679x2455 | 458.25/306.25 | (eski zip, kaldirildi) stage2_donus_e.zip |
| stage3_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | (eski zip, kaldirildi) stage3_donus_e.zip |
| stage4_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage4_donus_e.zip |
| stage5_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage5_tam_e.zip |
| stage6_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage6_donus_e.zip |
| stage6_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage6_tam_e.zip |
| stage7_donus | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage7_donus_e_duzeltme.zip |
| stage7_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage7_tam_e_duzeltme.zip |
| stage99_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2304x1536 | 2943x1962 | 213.0/142.0 | (eski zip, kaldirildi) stage99_tam_e.zip |
| stage9_tam | 1536x1024 | 1962x1308 | 213 | 142 | 2880x1920 | 3679x2452 | 458.25/305.5 | (eski zip, kaldirildi) stage9_tam_e_duzeltme.zip |

## Kullanici paketi (N266)
Klasor: `teslim/e_paketi_v2/kullanici/<sira>_<haritaNN_tam|donus>/{1_sablon.png, 2_kenar_referansi.png, istem.txt}`; ZIP yok. Donus adi: `haritaNN_tam_genis.png` / `haritaNN_donus_genis.png` (kizilay: `harita_kizilay_tam_genis.png`); `e_birlestir.py haritaNN_tam_genis.png` adi genislesme.json'a esler. Uretim: `python -X utf8 -E araclar/e_paketi_v2.py --kullanici [grup...]`.

Kenar notlari 22 harita icin sol/sag kenar kirpmalarina BAKILARAK dogrulandi; duzeltilenler (`e_kenar_notlari_en.json`): stage5_tam (sag: firtina bulutu/kaya, yuva yok), stage6_tam (sag tas meydan kenara degiyor), stage2_donus (sol yollar ~%50 ve ~%74; sag duvar+kaldirim), stage6_donus (sag tas meydan kenara degiyor), stage11_tam (sag meydan kenara degiyor), stage15_tam (sol cit labirenti+duvar kenara degiyor, sag meydan), stage10_donus (sag kenarda duvar YOK; tas halka iceride), stage15_donus (sag meydan kenara degiyor), stage99_tam (sol yollar ~%40 ve ~%72; sag genis toprak alan kenara degiyor), kizilay_tam (sol yol kenara degiyor, sag genis kirmizi toprak alan kenara degiyor), stage4_donus (sol yol ~%34, sag duvar+meydan). Digerleri dogru.

### Gruplar (4'er)
- ZIP HAZIR grup 1: 01 stage1_tam, 02 stage2_tam, 03 stage3_tam, 04 stage4_tam (verildi)
- ZIP HAZIR grup 2: 05 harita01_donus, 06 harita05_tam, 07 harita06_tam, 08 harita02_donus
- ZIP HAZIR grup 3: 09 harita03_donus, 10 harita06_donus, 11 harita10_tam, 12 harita11_tam
- ZIP HAZIR grup 4: 13 harita15_tam, 14 harita16_tam, 15 harita10_donus, 16 harita12_donus
- ZIP HAZIR grup 5: 17 harita15_donus, 18 harita99_tam, 19 harita_kizilay_tam, 20 harita04_donus
- ZIP HAZIR grup 6: 21 harita13_tam, 22 harita13_donus
- Duzeltme paketleri (E'den ONCE): 23 harita09_tam_duzeltme, 24 harita07_tam_duzeltme, 25 harita07_donus_duzeltme, 26 harita14_tam_duzeltme: `{1_resim.png, 2_isaretli.png, istem.txt}` (isaret: kirmizi X sil, yesil halka yeni plaka). Donus adi `<harita>_duzeltilmis.png`.

### Birlesik duzeltme+E: IKI ADIM (karar)
Tek istemde hem duzeltme hem genisletme istenirse ChatGPT ortayi yeniden cizer; ONAYLI ORIJINAL ortaya konamaz. Bu yuzden h09, s7, s7d, h14t: (1) once duzeltme (1536x1024), kullanici ciktisi onaylanir = yeni onayli resim (videolular h09/s7/h14t icin video de bu resimden yeniden); (2) sonra E, yeni onayli ortayla `e_birlestir`. E sablonu ONAYDAN SONRA uretilir (simdi uretilmedi). Hazir komut: `python -X utf8 -E araclar/e_paketi_v2.py --duzeltilmis <anahtar> <onayli_duzeltilmis_1536x1024.png> <sira>` (e_birlestir girdisi icin onayli resim assets'e konup genislesme.json yeniden uretilmeli). E video etkilemez (pad). stage5_tam: duzeltmesiz standart E (06).

## ZIP HAZIR grup 1
stage1_tam, stage2_tam, stage3_tam, stage4_tam (onizleme: `notlar/inceleme/e_paketi_v2/<harita>/sablon_onizleme.jpg`).

## ZIP HAZIR video 4 (N267)
`teslim/video_paketi_4.zip` (12,6 MB): klasorler `01_harita11_tam`, `02_harita06_donus`, `03_harita07_donus`, `04_harita15_donus`; her birinde `1_baslangic_karesi.png` (onayli boyali 1536x1024 ORIJINAL, genisletilmemis; video orta alanda kalir), `2_maske.png`, `OKU.txt` (adimlar, kurallar, kontrol listesi, EN istem, "Videoyu su adla kaydet: haritaNN_..._video" satiri; donus adlari harita11_tam.mp4, harita06_donus.mp4, harita07_donus.mp4, harita15_donus.mp4) + `BENI_OKU.txt`. Eski `teslim/video_s11t|s6d|s7d|s15d.zip` iceriklerinden (N228/N231 kurallari, video_zip_yap.py ile uretilmis) yeniden paketlendi.
UYARI: h07d (stage7_donus) duzeltme (paket 25) ile resmi degisecek: duzeltme onaylaninca bu videonun baslangic karesi yenilenip video yeniden alinmali; videoyu duzeltmeden ONCE uretmek bosa gidebilir (o zaman 03 klasorunu atla).

## Duzeltme istemleri (paket 23-26) guncellendi
`istem.txt`: Ingilizce, tam: sahne, girdiler, gorev, plaka tasima/kaldirma ayrintisi, kaldirilacak nesne (`kaldirilacak_nesne`), yeni plaka halkasi, ayni isik/perspektif, "geri kalan her sey ayni kalsin" listesi, YASAK listesi (yol/kale degisimi, isaret kalintisi, yeni karakter/yapi, yeniden isiklandirma vb.), cikti adi `<harita>_duzeltilmis.png`. Uretim: `araclar/e_paketi_v2.py --kullanici 6`.

## N268: grup 1 gercek donus + baglama
- Gercek ChatGPT donusleri (paket11c1-gelen/gelen/genis/harita01..04_tam_genis.png) `e_birlestir.py` ile birlestirildi: `notlar/inceleme/e_paketi_v2/birlestirme/harita0N/` (birlesik PNG, kontrol JSON, dikis karesi). Hepsi hepsi_ok: hiza 0,10-0,33 px, kanal farki <=0,03, dikis mutlak ort. 0,9-1,9, sureklilik <=0,59 (esik 1,8), orta birebir. h04 ust yol ufukta ormana giriyor (dogal).
- Baglama dali `genis-baglama` (e-paketi-v2 + origin/n260-secenek kapi kodu): `araclar/genis_bagla.py 1 2 3 4`. Doku `assets/tablo_stageN_tam_e.webp` = birlesik tuval 2x, ORTA ALAN onayli orijinalin GERCEK (3072 px) pikselleri (`e_birlestir.tam_cozunurluk`, dikis 64 px). stage2-4: 3924x2616; stage1: 4096x2731 (GPU doku siniri 4096 icin 0,837 olcek; orta alan stage1'de %16 kucuk).
- TABLO: img -> *_tam_e, ex/ey = genislesme.json TABLO_oneri (stage1 456/304; digerleri 458,25/305,5), `genis_resim` (her yana) ve `genis_resim_y` (ust/alt) dunya birimi (stage1 397,5/265,5; digerleri 399,4/266,2). Plaka/yol dunya koordinati DEGISMEDI. Video: TABLO_VIDEO'ya stageN_tam_e anahtarlari (stage1: tablo_stage1_tam_genis.mp4; 2-4: *_boyali.mp4 ve maskeleri); kod vx/vy'yi pad kadar iceri alir.
- h01d/h02d kenar referansi 468x819 DOGRU: onayli resim 1536x819 mantiksal (doku 3072x1638, G 2880x1536; 1536/819 = 2880/1536), referans = 2 x %15 (230 px) + 8 px bosluk; yukseklik resim yuksekligi. Not: donus resmi 819 px oldugundan 3:2 tuvalde ust/alt 245 px (tam haritalarda 142); sablonda orta 1203x641, ust/alt bosluk buyuk (ChatGPT daha fazla ust/alt uretir). Grup 2 icin degisiklik gerekmiyor.
- Grup 3 (09-12) hazir: kullanici/09_harita03_donus .. 12_harita11_tam.

## N269: parcali doku (>4096)
`genis_bagla.py` genel kural: tuval genisligi >4096 ise soldan saga esit bolumlu parcalara boler (sinirlar 32 px hizali, her parca <=4096). stage1_tam: 4896x3264 -> `tablo_stage1_tam_e_a.webp` (w=1216 mantiksal) + `_b.webp` (w=1232), orta alan TAM cozunurluk (kucultme yok). TABLO: `genis_parcalar: [{img, w}]` (toplam w 2448), `img` yalniz mantiksal ad/video anahtari. genislesme.json: `parcalar`, `genis_parcalar_test`. Test: parcalar birlestirilince kaynaga gore ort 1,36 / maks 27 (kayipli webp gurultusu; tek parcalilarda 1,6-1,9), sinir sutunu 1,71. Parcalar ortusmesiz tam bolum; 1 dunya px ortusmeyi oyun kodu ekler.
