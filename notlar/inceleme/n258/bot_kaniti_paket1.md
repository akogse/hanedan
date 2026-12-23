# Bot kaniti: duzeltme paketi 1 (SABLON; sonuclar RAM/18:00 sonrasi doldurulur)

Kosul: %65 siniri (kullanici N253); sira_bot.sh baslama kosulu: 18:00 (RAM <= %85) ya da (sistem <= %55 VE n258 tarayicisi kapali). Tek kosu, sirayla. Olcum: k5/bellek.py (bot ~0,8-1,5 GB). Mod: normal (z1.0) ve zorK 1.5, tohum 0/1/2, dengeli (d1) + zirh (d3). Hucre: gecti kale/dalga (ornek 28/28 10/10).

Sira: s9d (19,20), s11d (23,24), h14d_v2, h12t_v1 (zorK 1.5 dahil, kapsama 0,433), h08t_v1, h09, s7, h11, s6d, s16t.

| harita | bolum | tohum | mod z1.0 dengeli | z1.0 zirh | z1.5 dengeli | z1.5 zirh |
|---|---|---|---|---|---|---|
| s9d | 19 | 0 | GECTI 28/28 10/10 (izleyicisiz ilk kosu) | | | |
| s9d | 19 | 1,2 | | | | |
| s9d | 20 | 0,1,2 | | | | |
| s11d | 23 | 0,1,2 | | | | |
| s11d | 24 | 0,1,2 | | | | |
| h14d_v2 | ? | 0,1,2 | | | | |
| h12t_v1 | 12 | 0,1,2 | | | | |
| h08t_v1 | 8 | 0,1,2 | | | | |
| h09 | 9 | 0,1,2 | | | | |
| s7 | 7 | 0,1,2 | | | | |
| h11 | 11 | 0,1,2 | | | | |
| s6d | 12 (donus) | 0,1,2 | | | | |
| s16t | 16 | 0,1,2 | | | | |

Komutlar (hazir, calistirilmadi): `bash k5/sira_bot.sh <paket>:<bolumler> ...` (k5/n258_izin.txt gerekir). Duzeltme paketleri icin yuva dosyasi: oneri.json -> bot32 `--yuva`/`--yol` JSON'u (resim kolunun config.json yollari + kalan+yeni plakalar, dunya birimi spot = plaka-24). s16d (spec, resim degil) kalan 2 deneme (SERT mesafe + bant ile): `python -X utf8 -E k5/arm.py 16 alt '<bas>'`, `harita_paket.py s16_donus --zorla`, `bash k5/botgenel.sh s16_donus 32 s16d`.
Not: bolum numaralari harita-bolum eslesmesi (h08t->8, h12t->12 vb.) harita no = bolum; donus haritalarinda bolum = oyundaki donus bolumu (s9d: 19-20, s11d: 23-24) resim kolunun config'inden dogrulanmali.
