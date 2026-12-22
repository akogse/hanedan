# Boyut raporu (N173-H / N174, 22 Ara 2026)

Çapraz bağ: kategori dökümü ve N185 bütçe kararı `notlar/boyut.md` dosyasında.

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

## N176 ölçümleri (22 Ara) - kümülatif tablo güncellemesi

Ölçülü (yerel + Actions): 

| adım | durum | kazanç (MB) | kümülatif www |
|---|---|---|---|
| 0. N175 sonu | ölçüldü: www 707, AAB 703 | | 707 |
| 1a. ölü harita webp (3840 px `harita_stageN_{tam,donus,gece,kis,firtina}`, 49 dosya) ayıklandı | ÖLÇÜLDÜ: tüm 32 bölümde istenmiyor (TABLO her bölüm için `_tam` ve `_donus` tablosu veriyor, hava sürümleri `donusSahnesi` yüzünden erişilemez); ayıklanmış www ile 32 bölüm taraması: 404 = 0, eksik doku 0, HATA paneli 0 (`araclar/webp_ayikla.json` 416 -> 465) | -59,2 | 648 |
| 1b. tablo_* (3072x2048) ekranda gösterilen en büyük boyuta + webp yeniden kodlama | ÖLÇÜLDÜ (`araclar/harita_kucult_olcum.py`, 32 dosya, ekran boyutuna indirgenmiş referansa karşı): q88 33,5 -> 27,7 MB, 32/32 dosya PSNR >= 32 ve SSIM >= 0,975; q85 -> 23,7 (2 dosya eşik altı); q80 -> 19,0 (27 dosya SSIM 0,965-0,975, PSNR 35-38). 1:1 kırpık (q80) gözle temiz. Not: harita 1920'ye inmez, ölçülen en büyük gösterim ölçeği 0,73-0,95 (kamera yakınlaştırması dahil) | -5,8 (q88, eşiği tutan) | 642 |
| 2. ses | ÖLÇÜLDÜ (Actions ffmpeg, 226 mp3, 30,0 MB; süre farkı <= 7 ms): AAC 96k 21,6 MB (LUFS fark <= 0,6 dB); Opus 64k 14,0 MB (LUFS <= 0,5 dB, tepe <= 1,3 dB); Opus 48k 10,4 MB (LUFS 2,1 dB, kabul edilmez); AAC 64k 14,6 (LUFS 0,9). Seçim: Opus 64k (ogg). WebView/iOS: opus iOS WKWebView'da güvenilmez, iOS için AAC 96k | -16 (Android) | 626 |
| 3. video (39 mp4, 32,2 MB) | ÖLÇÜLDÜ: crf22 37,9 MB (kaynak zaten düşük bit hızı, büyür); crf26 26,9 MB, SSIM >= 0,981, PSNR >= 38,8 dB; crf30 17,7 MB, SSIM 0,961 (kalite eşiğinin altı) | -5 (crf26) | 621 |
| 4. KTX2 UASTC -> ETC1S | ÖLÇÜLDÜ (Actions, en büyük 7 dosya, aşağıda): ETC1S boyutu 0,23-0,25 ama eşik tutmuyor; UASTC+RDO yalnız -%7..-%12 | ETC1S uygulanamaz; RDO ~-8 (KTX2 433 MB x ~%9 ~ -35, eşik sınırda) | ~586 |
| 5. KTX2'yi ekran boyutuna indirme | ÖLÇÜLDÜ yalnız ölçek: `araclar/doku_olcek.py` (32 bölüm, 407 doku anahtarı) 140/305 animasyon sayfasında en büyük gösterim ölçeği medyan 0,50; piksel orantılı tavan kazanç 64 MB (KTX2) + 11 MB (webp). Gerçek kazanç için kaynak sayfaları yeniden boyutlandırıp KIRP tablosunu yeniden üretmek gerek (kaynak-gorseller dalı, Actions) | tavan ~-64 | ~557 |

Sonuç şimdilik: ETC1S dışındaki ölçülü adımlarla www 707 -> ~621 MB; KTX2 (378 MB anim_* + 55 diğer) hâlâ baskın. 150 MB hedefi yalnız ETC1S (orana bağlı) + ekran boyutuna indirme birlikte tutarsa mümkün olabilir; sonuçlar gelince buradaki tablo bu satırlarla tamamlanacak.

## KALAN İŞLER (18:00 sonrası; yerel PSNR/SSIM/GPU gerektirenler)

1. ETC1S/UASTC ayar koşusunun (`etc1s_olcum.yml`, dallar etc1s-tetik/etc1s2-tetik, çıktı etc1s-cikti[2]) sonucunu bu tabloya işle; eşiği geçen dosyaları `araclar/ktx_uret.py` ile (ETC1S ayarıyla) üret, `ktx_tablo.py` ile tabloyu yenile, `araclar/ktx_olcum.py` tüm dosyalarda koştur (yerel, CPU/RAM ağır).
2. tablo_* yeniden kodlaması (q88, 32 dosya) uygula: indirgenmiş webp'ler + `TABLO sw/sh` ve KIRP/koordinat ölçeklerinin (dünya birimi) korunduğunu doğrulayan oyun içi 1:1 ekran görüntüsü (GPU gerektirir).
3. KTX2 ekran boyutuna indirme: `notlar/inceleme/doku_olcek.json` listesine göre kaynak sayfaları küçült, KIRP yeniden üret, 1:1 görsel doğrulama + `ktx_olcum`.
4. Ses: Opus 64k (Android) / AAC 96k (iOS) dönüşümü ve `ses` yükleyici (uzantı tablosu) değişikliği; bölüm başına LUFS doğrulaması (örnek turu Actions'ta yapıldı).
5. Video crf26 dönüşümü (-5 MB, düşük öncelik).
6. Hepsinden sonra AAB'yi Actions'ta yeniden üret, emülatör kapısı.

## Plan B iş paketi (ayrı iş olarak GOREVLER'e önerilir)

Amaç: install-time çekirdek <= 150 MB, kalan bölümler fast-follow/on-demand. Ölçülmüş girdi: bugün KTX2 ~433 MB; ETC1S gelse bile toplamın 150'yi geçmesi muhtemeldir (karar adım 4 sonucuna bağlı).
- Kapsam: (1) bölüm -> doku/ses/video bağımlılık listesi üreten araç (dogrusal tarama çıktısı hazır: `istek.json`); (2) Gradle: `gorsel_paket` yerine `cekirdek` (install-time) + `bolum_N` (fast-follow/on-demand) paketleri (`araclar/android_pad.sh` genişletilir); (3) küçük Capacitor eklentisi: AssetPackManager durum/indirme olayları, indirilen paket dosyalarını WebView'a sunma (yerel sunucu yolu eşlemesi); (4) oyunda "indiriliyor" durumu: bölüm seçiminde paket kontrolü, ilerleme çubuğu, hata/tekrar dene, çevrimdışı mesajı; (5) iOS için karşılığı (On-Demand Resources) ayrı değerlendirme.
- Süre: 6-9 iş günü (eklenti 2-3, oyun arayüzü 2, derleme/paket 1-2, test matrisi 1-2). 
- Risk: yüksek; Play politikası ve WebView dosya erişimi, indirme yarım kalması, yer yetersizliği, mağaza incelemesi; her bölümün tüm varlıklarının listelenmesindeki kaçaklar (eksik doku = boş ekran) için zorunlu tam tarama kapısı.

### ETC1S / UASTC-RDO ölçümü (Actions, `etc1s_olcum.yml`, en büyük dosyalardan 7'si; 30 dosyalık koşu zaman aşımı/uzun sürdü, log kısmen döndü)

Hücre: KB / PSNR dB / SSIM (eşik: PSNR >= 32, SSIM >= 0,975).

| dosya | UASTC (şimdiki) | ETC1S q128 | ETC1S q192 | ETC1S q255 | UASTC rdo 1 |
|---|---|---|---|---|---|
| anim_kh_zafer_velmora | 4502 / 40,4 / 0,997 | 831 / 29,4 / 0,960 | 1010 / 31,1 / 0,970 | 1081 / 31,8 / 0,974 | 4119 / 39,0 / 0,99 |
| anim_kh_zafer_thorgar | 4320 / 40,5 / 0,997 | 798 / 29,8 / 0,961 | 970 / 31,4 / 0,971 | 1035 / 32,0 / 0,975 | 4095 / 39,1 |
| anim_kh_zafer_aldric | 3798 / 41,8 / 0,998 | 699 / 30,8 / 0,976 | 862 / 32,4 / 0,982 | 928 / 32,9 / 0,984 | 3471 / 40,6 / 0,996 |
| anim_kh_zafer_sarya | 3718 / 40,1 / 0,997 | 724 / 30,0 / 0,960 | 868 / 31,7 / 0,971 | 928 / 32,3 / 0,975 | 3397 / 38,8 / 0,993 |
| anim_kule_maden_dal_darphane_bekle | 2819 / 37,1 / 0,997 | 487 / 23,5 / 0,902 | 639 / 25,1 / 0,932 | 694 / 26,4 / 0,950 | 2810 |
| anim_kule_simyaci_dal_veba_saldiri | 2759 / 40,2 / 0,995 | 585 / 28,5 / 0,934 | 719 / 30,8 / 0,953 | 773 / 32,0 / 0,961 | 2448 |
| anim_kule_ayaz_2_bekle | 2728 / 38,1 / 0,998 | 482 / 24,6 / 0,923 | 631 / 26,8 / 0,952 | 687 / 28,3 / 0,967 | 2709 |

Sonuç: ETC1S (en yüksek q255 bile) 7 dosyanın 3'ünde eşik altında, kule sayfalarında PSNR 24-28 dB (ciddi bozulma); zafer sayfalarında ancak q255 sınırda. Boyut oranı 0,23-0,25 (hedef 0,31 tahmininden iyi) ama KALİTE ŞARTI SAĞLANMIYOR -> ETC1S toplu uygulanmaz. Dosya başına seçim (yalnız eşiği geçenlere ETC1S q255: aldric ve kısmen sarya/thorgar/velmora benzeri büyük zafer sayfaları) mümkün ama kazanç küçük (~ -10 MB). UASTC rdo 1 PSNR'yi 1-2 dB düşürüp boyutu %0-12 azaltıyor; toplam KTX2 için ~-30 MB (eşik içinde). Bu veriyle KTX2 tarafı en iyi ~-40 MB; 150 MB toplam hedefine ULAŞILMAZ -> Plan B (aşağıdaki iş paketi) gerekli. Ham veri: etc1s-cikti dalı (olc.log, kirpik/*.jpg).
