# ANAYASA G8 istisna onerisi: onayli resimden izlenen yol (N246 karari 2)

ANAYASA main'dedir; bu dosya yan dalda ONERIDIR (main'e push yok). Inceleyen/ANAYASA sahibi asagidaki satirlari main'e tasir.

## Eklenecek madde (G8b'nin altina)
- **G8b istisna (onayli resimden yol):** yol, kullanicinin ONAYLADIGI bir resimden izleniyorsa (ilk ziyaret resmi yeniden cizilemez, N227) G8b'nin iki esigi o harita icin gevser: **kavis (en kucuk egrilik yaricapi) >= 65** (varsayilan 120) ve **alan >= %80** (varsayilan %85). Diger G8 kurallari (giris kosusu, uzunluk 1,4W, kesisme, dugum, avlu, yuva) DEGISMEZ. Yeni (donus) kollari bu istisnaya girmez: yalniz resimden izlenen kol/yol. Araci kosul: harita spec'inde `resimden_yol: true` + `g8b_esik_gerekce` (gerekce metni) + `kavis_esik` / `g8b_alan_esik`; `harita_paket.py` bunlar olmadan ya da taban altinda (kavis < 65, alan < %80) ihlal/assert verir.
- Bugune dek kullanan haritalar: s14_donus (kavis 75, alan %80), s15_donus (kavis 85, alan %80), s9_donus (kavis 65, alan %80), s16_donus (kavis 100).

## Degisiklik kaydi satiri (DEGISIKLIK KAYDI tablosuna)
| 23.12 | G8b | Onayli resimden izlenen yol icin kavis >= 65 ve alan >= %80 istisnasi (spec resimden_yol + gerekce) | N246 (inceleyen): onayli resim yeniden cizilemez; resimdeki donus yaricaplari 74-97 birim | Sert virajda birimler kavisi kesebilir, yol okunurlugu duser -> yalniz resimden izlenen yolda, bot kanitiyla (3 tohum) | harita_paket.py dd_yap assert'i, bot32 |
