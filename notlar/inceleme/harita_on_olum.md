# Harita ÖN-ÖLÜM (N209): kontrol -> araçta nerede -> durum

Kural: bundan sonra kural değişikliği yalnız ön-ölümde; yeni kural çıkarsa ŞABLONA (bu liste + `harita_paket.py`) eklenir, yapılmış krokiler yalnız o kurala aykırıysa yeniden çizilir (inceleyen karar verir).
Araç: `python -X utf8 -E araclar/harita_paket.py s10_tam s10_donus` ölçüm `olcum.json` -> `on_olum` + `merkez_bant`; teslim: `--zip`, `--video-zip`.

| # | kontrol | araçta nerede | durum |
|---|---|---|---|
| a | Resim plakaları krokiden ~40 px kayabilir (s1t: ~40 px yukarı, üst plaka üst çubuğun altında kaldı): plaka, 4:3/16:9/19.5:9/21:9 güvenli alan sınırından >= 60 px (112 birim) içeride olmalı; böylece +-40 px kaymada yine güvenli | `on_olum()` -> `a_plaka_marj_px_min`; yerleştirme `yerlestir()` spec `plaka_marj` / `plaka_marj_x` (birim; 112 = 60 px); yeni haritalarda (`bant_zorunlu`) ihlal | YENİ HARİTALAR: ihlal sayılır, yuvalar marjla yerleştirilir. Mevcut s2-s5,s13 (10 paket): HEPSİ AYKIRI (min marj 1,6-56,5 px) -> yeniden yuva yerleştirme gerekebilir (yol aynı kalır), inceleyen karar |
| b | Kule sprite kutusu (150x210, plaka merkezinden yukarı) yolu/odağı örtüyor mu | `on_olum()` -> `b_kule_kutusu_odak_kesisen_plaka` (ihlal), `b_kule_kutusu_yol_ortulen_plaka` (bilgi: kule yol şeridinin üstünü örter; kare kesişimi, resimde bakılır) | Mevcut: s4 (plaka 6), s5 (4 / 4,8,12), s13 (4,8 / 6,10) kule kutusu odağa biniyor; yol örtme çoğu haritada 2-6 plaka (bilgi). Yeni haritalarda odak kesişimi ihlal |
| c | Kış/gece/alacakaranlık kale tonu: istemde "castle will be tinted by the game" | `istem_en()` CASTLE TINT cümlesi (`kale_hava`'ya göre); `on_olum()` -> `c_kale_tint` | Yapıldı (tüm paketler yeniden yazıldı) |
| d | Video döngüsü notu | `video()` istemi: 8 sn, ilk=son kare, sabit kamera; `--video-zip` OKU metni | Yapıldı |
| e | 21:9 tuval (N208): orta bant, yan şerit taraması, yol/plaka/kale bantta | `TUVAL`, `serit_tara()`, `bant_olc()` -> `merkez_bant.tasma`; `duzen.json.tuval`; istemde CANVAS cümlesi | Yapıldı; s2-s5,s13 hiçbirinde taşma yok |
| f | Dönüş-ilk ziyaret arazi tutarlılığı | `on_olum()` -> `f_ortak_arazi` (ortak katman oranı + aynı odak); dönüş hep aynı `arazi` + `yalniz` işaretsiz | Yapıldı (hepsi 100% ortak) |
| g | Şablon çeşitliliği (G8f) | `araclar/harita_sablon.py`, `olc()` G8f denetimi | Var; kale konumu 4 farklı şartı güvenli konumlarla (yalnız sağ orta/sağ üst) sağlanamıyor: inceleyen karar |
| h | Hikâye-kale adı: spec `yer_en` = oyun `stage.N`/`donus.N` adı | `uret()` -> `on_olum.h_yer_adi.tutarli` | Düzeltildi: s5 dönüş (Thunder Ridge), s13 dönüş (Smiths’ Town); tümü tutarlı |

Ek riskler (ön-ölümde izlenir): `harita_baglama.py --resimden` ve `harita_denetim.py` hâlâ eski 3:2 ölçeği (1,5 birim/px, y+240) varsayıyor; 21:9 tuvalle resim bağlanmadan önce yeni dönüşüm (`duzen.json.tuval`) bu araçlara işlenmeli. Resim plaka kayması >40 px olursa (a) marjı büyütülür.
