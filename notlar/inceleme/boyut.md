# Boyut raporu (N173-H / N174, 22 Ara 2026)

Ölçüm: GitHub Actions `android.yml` (ilk 50959668031; PAD'li 50971567099; kontrol 50969183116 (k) ve 50971567431 (w)), imzasız release AAB; sayılar AAB içi sıkıştırılmış MB. Ayrıntı ve yöntem: `notlar/play_kurulum.md` "Boyut".

## Önce / sonra

| ölçü | önce (run 50959668031) | sonra (PAD + webm) |
|---|---|---|
| AAB toplamı | 775 MB | 745 MB |
| temel modül (Play temel modül sınırı 200 MB) | 775 MB | **69 MB** |
| `gorsel_paket` (install-time asset pack, sınır 1,5 GB) | yok | 676 MB |
| mağaza paketindeki www | 779 MB | 750 MB (webm -29 MB) |
| iOS IPA | ölçülmedi (bu turda iOS derlemesi yok) | aynı `www_hazirla.js` besler; www 750 MB, IPA ~aynı. App Store sınırı 4 GB |

Dağılım (www, MB): KTX2 466,1, webp 207,1, mp4 32,2, mp3 29,8, png 4,3, html 3,0.

## İlke karşılaştırması (N174)

- (a) KTX2'si olanın webp'ini paketten çıkarmak: **denendi, uygulanamadı.** KTXT/KTX tablosunda karşılığı olan 660 webp (69,3 MB) çıkarılınca oyun bazılarını (`brf_zemin`, `rakamlar_altin`, `efx_*`, `vurus_*`, `mermi_*dongu`... en az 20 dosya) doğrudan webp adresiyle de istedi: 1250 adet 404, yeniden deneme döngüsü, ilk savaş açılmadı (headless Chrome, `ilk10dk_olc` akışı). Önce oyunun hangi yolla webp istediği bulunmalı (tablo anahtarı `?v=` uyuşmazlığı ya da WebGL öncesi yükleme); o yol düzelince `www_hazirla.js` ayıklaması 69 MB düşürür. Yapılmadı, çünkü oyun kodu/yükleme yolu değişikliği ayrı ve riskli bir iş.
- (b) doku boyutu <= ekrandaki en büyük gösterim: bu turda DOKUNULMADI (görsel kalite ölçüsü gerektirir; yeniden kodlama turu).
- (c) video: mp4 H.264 kaldı, webm (26 dosya, 29,3 MB) mağaza paketinden çıktı. Ses mp3 29,8 MB değişmedi.
- (d) TOPLAM <= 150 MB (kullanıcı şartı): 745 MB tutmuyor, plan aşağıda; temel modül 69 MB (PAD ile). Play sınırları: temel modül 200 MB / asset pack 1,5 GB / toplam 4 GB; install-time paket kurulumda indirilir (kullanıcı 745 MB indirir). Kurulum boyutunu gerçekten düşürmek için (a)+(b)+KTX2 yeniden kodlama gerekir; ETC1S tek sayfada UASTC'nin ~1/3'ü (N34), kalite eşiği (PSNR >= 32, SSIM >= 0,975) turu yapılmadı.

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

## Güncel durum (N174 devamı) ve 745 -> 150 MB bütçesi (N175)

Ölçülü sonuç (run, commit ddcc12b, emülatör API 34): AAB 703 MB (temel modül 69,2 + gorsel_paket 633,7), ilk savaş çizildi, HATA paneli yok.

Yapılanlar (ölçülü): kanıtlı webp ayıklama 416 dosya -42,5 MB (32 bölümlük doğrusal koşuda 404 sayısı 0, HATA paneli 0), webm -29,3 MB. Mağaza www: 779 -> 707 MB. Video yarışı (`HATA #1 ... reading 'key'`) kök nedeni bulundu ve düzeltildi: açılış videosu ilk kareyi vermeden sahne bırakılınca nesnenin dokusu Phaser'ın ortak `__MISSING` dokusuydu, `kaynak/oyun.js` bırakma kodu onu siliyordu; sonra her `textures.get` undefined döndü. Süzgeç artık `__` ön ekli sistem dokularını dışlar; gerileme: `t_video_yikim_yaris` (statik + her adımda `__MISSING` var mı), `www_webp_ayikla`.

Bileşen dökümü (www, MB): KTX2 466,1; webp 164,6 (harita/tablo/dünya 3840 px: 121,0 [187 dosya]; diğer tekil 24,1; anim_* zafer vb. 16,6; kozmetik 1,8; k/ kl/ 1,1); mp4 32; mp3 30; png 4; html 3.

| adım | durum | kazanç (MB) | kümülatif toplam |
|---|---|---|---|
| 0. bugün (webp+webm ayıklandı) | ölçüldü: AAB 703 | | 703 |
| 1. harita/tablo/dünya webp 3840x2160 -> 1920x1080 (oyun mantıksal çözünürlüğü 1080 yüksek; 4 kat piksel fazlası) | TAHMİN (yeniden kodlama yok): piksel 1/4, boyut ~0,28 | -87 | 616 |
| 2. kalan webp (tekil 24, anim 17) kalite 80 -> 70 | ÖLÇÜLDÜ (12 en büyük dosya, Pillow): boyut 0,57 (q70, PSNR 35,0-37,1 dB), 0,74 (q80), 0,53 (q60); PSNR >= 32 sağlanır, SSIM ve 1:1 gözle kontrol YAPILMADI | -18 | 598 |
| 3. KTX2 UASTC -> ETC1S | TEK ÖRNEK (N34: 271 KB / 885 KB = 0,31); PSNR/SSIM ölçülmedi, eşik tutmayabilir | -322 | 276 |
| 4. KTX2 doku boyutunu ekrandaki en büyük gösterime indirme (kule/düşman sayfaları) | ölçülmedi: araç gerek (oyunda doku başına en büyük dünya ölçeği kaydı, sonra KIRP tablosu yeniden üretimi) | ~-60 | ~216 |
| 5. mp3 -> opus/aac (30 MB), mp4 bit hızı (32 MB) | ölçülmedi (yerelde ffmpeg yok; Actions gerekir) | ~-30 | ~186 |

Sonuç: dar tutulmuş en iyi senaryoda bile ~190 MB; kalite şartıyla (adım 3 ve 4 eşiği tutarsa) TOPLAM 150 MB'a inmez. Bu yüzden plan B (tabloya konan seçenek): çekirdek + isteğe bağlı paket.

Plan B bütçesi: install-time çekirdek <= 150 MB = index/kod 3 + ses ~13 (opus) + arayüz/kahraman/ilk 3 bölüm dokuları (~60) + ilk bölüm videoları; kalan bölümler `fast-follow` (kurulum bittikten hemen sonra indirilir; Play mağaza boyutuna SAYILMAZ, ama diske yine iner) ya da `on-demand` (bölüm başına, oyuncu ilerledikçe; cihazda yer açar). Maliyet: Capacitor'da fast-follow/on-demand paketler APK bölmesi değil dosya olarak açılır; WebView bunlara asset olarak erişemez, bu yüzden küçük bir Android eklentisi (AssetPackManager + dosya sunumu) ve oyunda "indiriliyor" durumu gerekir (kod işi, ayrı iş). install-time çekirdek+geri kalan tek pakette kalırsa (bugünkü yapı) toplam = adım 5 sonrası ~190 MB.

Bir sonraki ölçümler (öncelik): (a) harita 1920 yeniden boyutlandırma + 1:1 kırpık; (b) ETC1S koşusu (`ktx_uret.yml` + `ktx_olcum.py`, PSNR >= 32 / SSIM >= 0,975) en büyük 30 KTX2 üzerinde; (c) Actions'ta ffmpeg ile ses/video örnek turu.
