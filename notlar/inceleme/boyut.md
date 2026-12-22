# Boyut raporu (N173-H / N174, 22 Ara 2026)

Ölçüm: GitHub Actions `android.yml` (ilk 50959668031; PAD'li 50971567099; kontrol 50969183116 (k) ve 50971567431 (w)), imzasız release AAB; sayılar AAB içi sıkıştırılmış MB. Ayrıntı ve yöntem: `notlar/play_kurulum.md` "Boyut".

## Önce / sonra

| ölçü | önce (run 50959668031) | sonra (PAD + webm) |
|---|---|---|
| AAB toplamı | 775 MB | 745 MB |
| temel modül (indirme sınırı: Play 500 MB; hedef 150) | 775 MB | **69 MB** |
| `gorsel_paket` (install-time asset pack, sınır 1,5 GB) | yok | 676 MB |
| mağaza paketindeki www | 779 MB | 750 MB (webm -29 MB) |
| iOS IPA | ölçülmedi (bu turda iOS derlemesi yok) | aynı `www_hazirla.js` besler; www 750 MB, IPA ~aynı. App Store sınırı 4 GB |

Dağılım (www, MB): KTX2 466,1, webp 207,1, mp4 32,2, mp3 29,8, png 4,3, html 3,0.

## İlke karşılaştırması (N174)

- (a) KTX2'si olanın webp'ini paketten çıkarmak: **denendi, uygulanamadı.** KTXT/KTX tablosunda karşılığı olan 660 webp (69,3 MB) çıkarılınca oyun bazılarını (`brf_zemin`, `rakamlar_altin`, `efx_*`, `vurus_*`, `mermi_*dongu`... en az 20 dosya) doğrudan webp adresiyle de istedi: 1250 adet 404, yeniden deneme döngüsü, ilk savaş açılmadı (headless Chrome, `ilk10dk_olc` akışı). Önce oyunun hangi yolla webp istediği bulunmalı (tablo anahtarı `?v=` uyuşmazlığı ya da WebGL öncesi yükleme); o yol düzelince `www_hazirla.js` ayıklaması 69 MB düşürür. Yapılmadı, çünkü oyun kodu/yükleme yolu değişikliği ayrı ve riskli bir iş.
- (b) doku boyutu <= ekrandaki en büyük gösterim: bu turda DOKUNULMADI (görsel kalite ölçüsü gerektirir; yeniden kodlama turu).
- (c) video: mp4 H.264 kaldı, webm (26 dosya, 29,3 MB) mağaza paketinden çıktı. Ses mp3 29,8 MB değişmedi.
- (d) AAB <= 150 MB: toplam 745 MB tutmuyor; temel modül 69 MB (PAD ile). Play'in gerçek sınırı temel modül 500 MB / asset pack 1,5 GB / toplam 4 GB; install-time paket kurulumda indirilir (kullanıcı 745 MB indirir). Kurulum boyutunu gerçekten düşürmek için (a)+(b)+KTX2 yeniden kodlama gerekir; ETC1S tek sayfada UASTC'nin ~1/3'ü (N34), kalite eşiği (PSNR >= 32, SSIM >= 0,975) turu yapılmadı.

Kalite karşı ölçü: bu turdaki değişikliklerin hiçbiri piksel içeriğine dokunmaz (paketleme yeri ve webm kaldırma); emülatörde (API 34, Pixel 5) ilk savaş ve HUD görüntüleri PAD'li ve PAD'siz koşuda aynı (bkz. `android-cikti-n173*` dalındaki `emu_*.png`).

## En büyük 30 dosya (www, mağaza paketi)

| # | MB | dosya |
|---|---|---|
| 1 | 4.89 | assets/kozmetik/kizilay_tac_giyme.mp4 |
| 2 | 4.40 | assets/ktx/anim_kh_zafer_velmora.ktx2 |
| 3 | 4.22 | assets/ktx/anim_kh_zafer_thorgar.ktx2 |
| 4 | 4.01 | canli/harita_stage1_canli.mp4 |
| 5 | 3.71 | assets/ktx/anim_kh_zafer_aldric.ktx2 |
| 6 | 3.67 | canli/tablo_stage4_tam.mp4 |
| 7 | 3.63 | assets/ktx/anim_kh_zafer_sarya.ktx2 |
| 8 | 3.04 | canli/harita_stage3_canli.mp4 |
| 9 | 2.98 | index.html |
| 10 | 2.92 | assets/harita_stage3_kis.webp |
| 11 | 2.75 | assets/ktx/anim_kule_maden_dal_darphane_bekle.ktx2 |
| 12 | 2.74 | assets/harita_stage1_tam.webp |
| 13 | 2.69 | assets/ktx/anim_kule_simyaci_dal_veba_saldiri.ktx2 |
| 14 | 2.66 | assets/ktx/anim_kule_ayaz_2_bekle.ktx2 |
| 15 | 2.59 | assets/ktx/anim_kule_ayaz_3_bekle.ktx2 |
| 16 | 2.57 | assets/harita_stage3_tam.webp |
| 17 | 2.49 | assets/ktx/anim_kule_balista_dal_kanca_bekle.ktx2 |
| 18 | 2.48 | assets/ktx/anim_kule_balista_dal_mizrak_bekle.ktx2 |
| 19 | 2.32 | assets/ktx/anim_kule_maden_dal_muhafiz_bekle.ktx2 |
| 20 | 2.27 | assets/ktx/anim_kule_maden_3_bekle.ktx2 |
| 21 | 2.26 | assets/ktx/anim_kule_kisla_dal_berserk_bekle.ktx2 |
| 22 | 2.24 | assets/ktx/anim_kule_balista_2_bekle.ktx2 |
| 23 | 2.18 | assets/ktx/anim_kule_balista_3_bekle.ktx2 |
| 24 | 2.18 | assets/harita_stage1_gece.webp |
| 25 | 2.18 | ses/muzik_savas_3.mp3 |
| 26 | 2.17 | assets/harita_stage2_tam.webp |
| 27 | 2.17 | assets/anim_kh_zafer_velmora.webp |
| 28 | 2.16 | assets/ktx/anim_kule_maden_2_bekle.ktx2 |
| 29 | 2.16 | assets/ktx/anim_kule_balista_1_bekle.ktx2 |
| 30 | 2.15 | assets/ktx/anim_kule_kisla_dal_muhafiz_bekle.ktx2 |

Emülatör HATA paneli (aralıklı, PAD'den bağımsız) için `notlar/play_kurulum.md` "Açık bulgu".
