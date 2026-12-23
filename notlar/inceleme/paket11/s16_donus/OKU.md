# Paket 16. harita (donus) - OKU
Yer: **Kemik Ormanı** (dönüş); hava/an: fırtına, son savaş. Kale sprite: `kale_buyuk_firtina.webp` (G=440, ankraj [1809, 604]).
- Hikâye (tek cümle): Son savaş: yıldırım boş tahtı vuruyor, ölüler bu kez kemik ormanından iki yönden geliyor.
- ODAK: Fırtınada Kemik Taht (ortada, yolun halkasının içinde): kaburga tacına düşen mor yıldırım, gürleyen mor mangallar, kırık kemik sütunlar ve çatlak merdiven; üstünde hiçbir figür yok.  İkincil: yolun kolları arasında parçalanmış kemik sütunlar ve çökmüş kaburga kemerleri, rüzgârda kemik tozu ve kıvılcım (yalnız mimari) / alt kenardan, dev kaburga kemerlerinin arasından yükselen çamurlu yeni patika: yanık kazıklar, düşmüş meşaleler; kaleden önceki son yürüyüşte ana yola katılır (yeni yol kolu)
- Dosyalar: `kroki_1536_arazi.png` (kılavuz), `kroki_aciklamali.png` (açıklamalı, insan için), `kale_referans.png`, `stil_plaka_yol_s8t.jpg`, `atmosfer_1536.jpg`, `istem.md` (EN istem + TR özet), `olcum.json`, `duzen.json`.
- Ölçüm: G8: uzun/W 1.47, min yaricap 111, kesisme 0, dugum 0, alan %94, avlu %4.4, giris sn [(8.4, 5.1), (7.9, 3.0)], yuva 8 (gereksiz 0, okcu payi min %8.2). İhlal: yuva_min 8 < 9 (alt sinir 9, N227; 8 yalniz N246 karariyla: spec yuva_min_gerekce + yuva_bot_kanit); yuva sayisi 8 < 12: spec yuva_bot_kanit (bot32 normal + zorK 1.5 kisa kosu sonucu) yok (N227).
- Hikâye taslağı: ONAY BEKLİYOR (metin kolu g9 taslağı `araclar/hikaye_dolgu.json` + `araclar/hikaye32.py`; inceleyen onaylar). Dönüşte yer adı = ekrandaki `donus.N` adı.
- Yapılabilirlik 8 madde: bkz. `olcum.json` (yapilabilirlik).
- Sıra: inceleyen onayı -> resim (ChatGPT, 3:2) -> `harita_baglama.py --resimden` -> G8/bot -> video (`harita_paket.py --video s16_donus`).
