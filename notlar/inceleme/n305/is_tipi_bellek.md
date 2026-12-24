# N305 (1)(2): is tipi basina bellek + bosta yuk (kol C, 1 sn ornek, kendi surec agaci; arac: araclar/n305_is_olc.py)
Olcu: WS = fiziksel (WorkingSet), Private = commit'e yazilan (PagefileUsage). Ham: is_olcumleri.jsonl. Kisa isler (<5 sn) az ornekli: tepe alt sinir.

| is | tepe WS MB | ort WS MB | tepe Private MB | sure sn |
|---|---|---|---|---|
| n303_kontrol.py h10t (statik, SIFT yok) | 57 | 31 | 1002* | 2 |
| n303_kontrol.py h02t (avlu_kilit + hayalet alt surecleri) | 84 | 50 | 1028* | 3 |
| derle.py (index.html) | 28 | 23 | 20 | 5 |
| harita_denetim.py (34 harita statik tarama, cv2) | 212 | 82 | 686 | 65 |
| avlu_kilit.py | 5 | 5 | 2 | 1 |
| TARAYICI kare kosusu: n297_zafer (1 chromium, 3 ekran ardisik, python+playwright+chromium agaci) | 1688 | 1071 | 2482 | 65 |
| bot32 (kol B) | OLCULMEDI: calisan bot yok, kol B'ye sormadan baslatmadim | | | |
| e_birlestir SIFT | OLCULMEDI (ayri is; harita_denetim cv2 tabani ust sinir sayilmaz) | | | |
(*) Private ~1 GB: numpy/cv2 import'unun sanal ayirmasi; WS yalniz 57-84 MB. Commit hesabinda Private gecerli ama gercek yazilmaz: statik araclar icin WS esas alinmali.

Sonuc: statik araclar (kontrol, derle, denetim, kilit) <= 0,2 GB: bellek kapisi gerektirmez. Asil yuk TARAYICI: bir hucre ~1,1 GB ortalama / 1,7 GB tepe WS (commit ~2,5 GB). Yani "1 is" = ~1,7 GB tepe; iki tarayici isi ~3,4 GB WS / ~5 GB commit.

## (2) Bosta yuk (yalniz okuma, KAPATILMADI) — anlik, RAM %81, bos 3,4 GB, commit 23,6/28,8 GB
| surec grubu | adet | WS MB | Private MB |
|---|---|---|---|
| claude (Claude app/oturumlari) | 12 | 1765 | 2044 |
| svchost (sistem) | 88 | 833 | 511 |
| msedgewebview2 | 12 | 625 | 480 |
| chrome (benim/kol A-B tarayicilari dahil olabilir) | 9 | 699 | - |
| MsMpEng (Defender) | 1 | 442 | 517 |
| powershell | 4 | 389 | 373 |
| pythonw | 4 | 339 | 584 |
| msedge | 5 | 277 | 105 |
| explorer | 1 | 201 | 475 |
| ollama + ollama app | 2 | 78 | - |
NOT: o anda llama-server ve Opera calismiyor (listede yok); yalniz ollama (78 MB, model yuklu degil). Yani "kullanici programlari acik" senaryosu simdilik olculemedi; acilinca ayni sorgu tekrarlanmali. Sabit yuk ~ 5,5-6 GB WS (claude+svchost+webview2+Defender+powershell+pythonw+edge+explorer).

## Ek (N305 son istek): bot32 + SIFT
| is | tepe WS MB | ort WS MB | tepe Private MB | sure | not |
|---|---|---|---|---|---|
| bot32 h10t (kol B k7, tohum 1 ve 2; YALNIZ IZLENDI, PID agaci) | 2051 / 1908 | 1296 / 1342 | 2639 / 2366 | 2 sn / 15 sn gorulen (kosunun sonu) | 11 surec (python + chromium agaci). Kosu sonuna denk geldigi icin tepe alt sinir; n305_ornek.csv python_mb (400-500) YALNIZ python surecidir, chromium cocuklari ayri sayilir: bot = tarayici hucresi kadar (~1,7-2 GB WS, ~2,5 GB commit). |
| e_sablon_kok.py (SIFT, 1 resim stage6_donus) | 407 | 206 | 879 | 2 | tek kucuk koşu; buyuk resimde artar. |
| tarayici h10t once/sonra (2 ardisik chromium) | 1705 | 1076 | 2423 | 42 | n300b kareleri |
