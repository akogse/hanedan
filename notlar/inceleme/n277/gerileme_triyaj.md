# Gerileme triyaji (t_kapi_yol, t_alan_ex)

| surum | t_kapi_yol | t_alan_ex | sayfa hatasi 'dx' |
|---|---|---|---|
| origin/hata-duzeltme | 0 (bu dalda bu kontroller yok: 0 kontrol kosuldu, karsilastirilamaz) | - | - |
| n270-avlu 1f53f996 (N275 oncesi) | 45 | 1 | 0 |
| n270-avlu 6371945c (simdi) | 168 | 1 | 2 |

Sonuc: t_alan_ex (bolum 24 acilis olcegi 0.8145 != 0.8367) iki n270-avlu surumunde de var: N275 oncesinden, bu islerden degil (kaynagi N260 B+ zoom gevsemesi; kontrol eski formul varsayiyor).
t_kapi_yol 47 -> 170: ARTIS BIZDEN. 1f53f996'dan sonra eklenenler: avlu baglari/kale boyu (N278 kale olcegi kapi-yol olcumunun kale kutusunu etkiler) + 'kale gorunumu yanlis (kale_buyuk)' (199_kizilay: hava varyanti kale_buyuk_gece beklenirken kale_buyuk) + sayfa hatasi "reading 'dx'" (yalniz simdi var). Kok: araci n179_kale_yol.py avlu/dinamik kale boyunu bilmiyor (kapi D = TABLO.avlu.kapi, yuvalar.json kapisi degil). Duzeltme ONERISI (yapilmadi, N286 duraklatti): n179 olcumunde TABLO.avlu bagli haritalar icin kapiyi avlu.kapi ile karsilastir; 'dx' hatasinin kaynagini n179_kale_yol.js icinde `path.at(..).dx` okumasi (yol kisa/yok -> undefined) olarak ara.
Tam cikti: n277_ger_t270.txt / n277_ger_tb1.txt (scratchpad).
