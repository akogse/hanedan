# 11c-2 girdi paketleri (N186; prototip 11c-1 kabul edilirse kullanıcıya verilir)
- `gun1/` s14d, s10d, s4d  |  `gun2/` s16d, s8d, s7d, s15d, s1d, s9d, s11d, s13d  |  `ortak/` stil kesiti (s8 tam: boyalı yol + taş halkalı plaka).
- Her harita klasörü: `istem.md` (TR+EN, yükleme sırası, çıktı adı `tablo_stage<N>_donus_yeni.png` -> `notlar/inceleme/paket11/11c2/gelen/`), `*_simdiki.jpg`, `*_duzen_temiz_1536.jpg`, `*_ref_duzen_1536.jpg`, `*_oyun_alani_1536.jpg`, maskeler, `*_duzen.json` (3072x2048 koordinatlar).
- Yeniden üret: `python -E araclar/harita_paket.py gun1|gun2|14,10`. s14d tuvali onay bekleyen alan bandına (A: [60,1110]) göre; onay gelmezse `araclar/harita_paket.py` ALAN sözlüğünden silinir. Alan kararı: `notlar/inceleme/onay_bekleyen.md` "Tasarım kararı".
- Şimdiki yol ekseni sapması (taban): `taban_yol_sapmasi.md`.
