# Boyut dökümü ve kategori bütçesi (N185, 22 Ara 2026)

Çapraz bağ: ayrıntılı ölçüm geçmişi, ETC1S/ses/video denemeleri ve Plan B iş paketi için `notlar/inceleme/boyut.md`. Bu dosya kategori dökümü + bütçe kararıdır.

Karar (N185): Plan B (fast-follow/on-demand + 'indiriliyor') şimdi başlamaz. Hedef: ilk indirme <= 250 MB, toplam <= 350 MB, kategori bütçesiyle. Ölçüt: cihazda en büyük yakınlaştırmada 1 doku pikseli >= 1 ekran pikseli; fazlası gereksiz çözünürlüktür.

Döküm kaynağı: `araclar/www_hazirla.js` çıktısı (`www`, N176 ayıklaması sonrası) = 642,0 MB (586 MB değeri ETC1S/ses/video kazançlarının tahminli toplamıydı; ölçülü ama uygulanmamış kazanç aşağıda). Yazı tipi: www içinde yazı tipi dosyası YOK (sistem/Phaser metni), kategori 0 MB. Yöntem: dosya sayımı, tarayıcısız.

| kategori | dosya | MB |
|---|---|---|
| kule-dusman-kahraman sayfalari | 774 | 438.2 |
| haritalar/tablolar | 187 | 71.1 |
| arayuz/diger gorsel | 733 | 66.4 |
| video | 39 | 32.2 |
| ses | 226 | 30.0 |
| kod/diger | 8 | 4.0 |

### kule-dusman-kahraman sayfalari - ilk 20 büyük dosya

| MB | dosya |
|---|---|
| 4.40 | assets/ktx/anim_kh_zafer_velmora.ktx2 |
| 4.22 | assets/ktx/anim_kh_zafer_thorgar.ktx2 |
| 3.71 | assets/ktx/anim_kh_zafer_aldric.ktx2 |
| 3.63 | assets/ktx/anim_kh_zafer_sarya.ktx2 |
| 2.75 | assets/ktx/anim_kule_maden_dal_darphane_bekle.ktx2 |
| 2.69 | assets/ktx/anim_kule_simyaci_dal_veba_saldiri.ktx2 |
| 2.66 | assets/ktx/anim_kule_ayaz_2_bekle.ktx2 |
| 2.59 | assets/ktx/anim_kule_ayaz_3_bekle.ktx2 |
| 2.49 | assets/ktx/anim_kule_balista_dal_kanca_bekle.ktx2 |
| 2.48 | assets/ktx/anim_kule_balista_dal_mizrak_bekle.ktx2 |
| 2.32 | assets/ktx/anim_kule_maden_dal_muhafiz_bekle.ktx2 |
| 2.27 | assets/ktx/anim_kule_maden_3_bekle.ktx2 |
| 2.26 | assets/ktx/anim_kule_kisla_dal_berserk_bekle.ktx2 |
| 2.24 | assets/ktx/anim_kule_balista_2_bekle.ktx2 |
| 2.18 | assets/ktx/anim_kule_balista_3_bekle.ktx2 |
| 2.17 | assets/anim_kh_zafer_velmora.webp |
| 2.16 | assets/ktx/anim_kule_maden_2_bekle.ktx2 |
| 2.16 | assets/ktx/anim_kule_balista_1_bekle.ktx2 |
| 2.15 | assets/ktx/anim_kule_kisla_dal_muhafiz_bekle.ktx2 |
| 2.12 | assets/ktx/anim_kule_balista_3_saldiri_sag.ktx2 |

### haritalar/tablolar - ilk 20 büyük dosya

| MB | dosya |
|---|---|
| 2.12 | assets/ktx/mini_mahzen_arka.ktx2 |
| 1.88 | assets/ktx/mini_ors_arka.ktx2 |
| 1.68 | assets/tablo_stage4_tam.webp |
| 1.63 | assets/harita_cag1.webp |
| 1.55 | assets/harita_cag2.webp |
| 1.48 | assets/tablo_stage1_tam.webp |
| 1.44 | assets/tablo_stage2_tam.webp |
| 1.43 | assets/tablo_stage10_tam.webp |
| 1.32 | assets/tablo_stage15_tam.webp |
| 1.27 | assets/tablo_stage3_tam.webp |
| 1.27 | assets/tablo_stage15_donus.webp |
| 1.24 | assets/tablo_stage14_tam.webp |
| 1.21 | assets/tablo_stage8_tam.webp |
| 1.20 | assets/tablo_stage3_donus.webp |
| 1.16 | assets/k/harita_cag1.webp |
| 1.14 | assets/tablo_stage12_donus.webp |
| 1.12 | assets/tablo_stage10_donus.webp |
| 1.12 | assets/tablo_stage99_tam.webp |
| 1.10 | assets/tablo_stage11_donus.webp |
| 1.08 | assets/tablo_stage2_donus.webp |

### arayuz/diger gorsel - ilk 20 büyük dosya

| MB | dosya |
|---|---|
| 1.71 | assets/ktx/perde_1.ktx2 |
| 1.65 | assets/ktx/perde_5.ktx2 |
| 1.63 | assets/ktx/perde_8.ktx2 |
| 1.59 | assets/ktx/perde_4.ktx2 |
| 1.54 | assets/ktx/perde_6.ktx2 |
| 1.53 | assets/ktx/perde_7.ktx2 |
| 1.52 | assets/ktx/perde_3.ktx2 |
| 1.45 | simge_1024.png |
| 1.44 | assets/ktx/sayfa_iskar_gunluk.ktx2 |
| 1.37 | assets/ktx/baslangic_paketi_afisi.ktx2 |
| 1.35 | assets/ktx/sayfa_garrik_mektup.ktx2 |
| 0.77 | assets/ktx/kare_yuva.ktx2 |
| 0.75 | assets/ktx/sandik_odulu.ktx2 |
| 0.55 | assets/tac_agaci_arka.webp |
| 0.55 | assets/ktx/panel_buyuk.ktx2 |
| 0.54 | assets/ktx/stage_madalyonu.ktx2 |
| 0.53 | assets/ktx/zafer_afisi.ktx2 |
| 0.52 | assets/ktx/stage_madalyonu_boss.ktx2 |
| 0.49 | assets/ktx/hud_buyu_cercevesi.ktx2 |
| 0.47 | assets/kimlik_commander.webp |

### video - ilk 20 büyük dosya

| MB | dosya |
|---|---|
| 4.89 | assets/kozmetik/kizilay_tac_giyme.mp4 |
| 4.01 | canli/harita_stage1_canli.mp4 |
| 3.67 | canli/tablo_stage4_tam.mp4 |
| 3.04 | canli/harita_stage3_canli.mp4 |
| 2.02 | acilis/giris.mp4 |
| 0.87 | canli/tablo_stage2_tam.mp4 |
| 0.75 | canli/dunya_cag1_genis.mp4 |
| 0.70 | canli/tablo_stage3_tam.mp4 |
| 0.68 | canli/harita_stage16_canli.mp4 |
| 0.67 | acilis/gecis.mp4 |
| 0.66 | canli/harita_stage4_genis.mp4 |
| 0.60 | canli/harita_stage1_genis.mp4 |
| 0.59 | canli/tablo_stage1_tam.mp4 |
| 0.59 | canli/harita_stage14_canli.mp4 |
| 0.57 | canli/harita_stage2_canli.mp4 |
| 0.57 | canli/tablo_stage8_tam.mp4 |
| 0.57 | canli/dunya_cag2_genis.mp4 |
| 0.56 | canli/harita_stage4_canli.mp4 |
| 0.51 | canli/tablo_stage5_tam.mp4 |
| 0.51 | canli/harita_stage2_genis.mp4 |

### ses - ilk 20 büyük dosya

| MB | dosya |
|---|---|
| 2.18 | ses/muzik_savas_3.mp3 |
| 2.09 | ses/muzik_savas.mp3 |
| 2.09 | ses/muzik_kesif.mp3 |
| 2.00 | ses/muzik_savas_2.mp3 |
| 1.94 | ses/muzik_boss.mp3 |
| 1.92 | ses/muzik_menu.mp3 |
| 1.92 | ses/muzik_harita.mp3 |
| 1.88 | ses/muzik_final.mp3 |
| 1.77 | ses/muzik_sampiyon.mp3 |
| 1.77 | ses/muzik_kizilay.mp3 |
| 1.77 | ses/muzik_kis.mp3 |
| 1.77 | ses/muzik_gece.mp3 |
| 1.77 | ses/muzik_firtina.mp3 |
| 0.30 | ses/ortam_orman.mp3 |
| 0.30 | ses/ortam_bataklik.mp3 |
| 0.29 | ses/ortam_kiyi.mp3 |
| 0.25 | ses/ortam_kis.mp3 |
| 0.25 | ses/ortam_gece.mp3 |
| 0.25 | ses/ortam_firtina.mp3 |
| 0.05 | ses/ses_kahraman_thorgar_zafer_en.mp3 |

## Gereksiz çözünürlük taraması

`araclar/doku_olcek.py` (32 bölümlük doğrusal oyun akışı, 407 doku) her doku için ekranda görülen en büyük dünya ölçeğini (r = ekran pikseli / doku pikseli, kamera yakınlaştırması dahil) kaydeder; `notlar/inceleme/doku_olcek.json`. DİKKAT: tarama oyun akışının normal kamerasında yapıldı; oyuncu en yakın yakınlaştırmaya (kol-zoom: doku 1:1 ölçeği 1,333, maxZoom kısıtlı) çıkınca r 1,333 kat artar. Bu yüzden iki sütun var: r (normal) ve r x 1,333 (en yakın yakınlaştırma = saklama ölçüsünü belirleyen güvenli ölçü).

| kategori | doku sayısı (ölçülen) | MB | piksel-orantılı tavan kazanç, r | güvenli kazanç, r x 1,333 |
|---|---|---|---|---|
| sayfalar (kule/düşman/kahraman/efx) | 210 | 129,7 | 61,8 | 41,4 |
| haritalar/tablolar | 32 | 33,5 | 10,2 | 0,2 |
| arayüz/diğer | 132 | 19,3 | 3,2 | 2,2 |

Yorum: (1) haritalar zaten küçüldü (71 MB; ölü 3840 px haritalar ayıklandı); en yakın yakınlaştırmada tablo_* 3072 px'te kalır (güvenli kazanç ~0): saklama ölçüsü kuralı = `ekranda en büyük gösterim x 1,333`; 11c haritaları bu kuralla saklanır (3072x2048 üstü saklanmaz, `araclar/harita_genislet.py` çıktısı bu ölçüye bağlanmalı). (2) asıl yük kule-düşman-kahraman sayfaları (KTX2 438 MB, dosya sayısı 774): ölçülen güvenli kazanç ~41 MB (tavan 62 MB); gerçek kazanç için kaynak sayfa küçültme + KIRP yeniden üretimi şart (Actions, 18:00 sonrası) ve her dosyada 1:1 kırpık kontrolü; kayıp görünen geri alınır. (3) Ayrıca ölçülmüş ama uygulanmamış kazançlar: UASTC rdo1 ~-30 MB (eşik içi), tablo q88 -5,8, ses Opus 64k -16, video crf26 -5 (H.265/AV1 denenmedi: Android için ayrı Actions ölçümü gerekir; iOS H.264 kalır).

## Bütçe sonucu

| adım | MB (kümülatif) |
|---|---|
| bugün www | 642 |
| sayfa küçültme (güvenli) | ~601 |
| UASTC rdo1 | ~571 |
| ses + video + tablo | ~545 |
| video H.265/AV1 (tahmin, ölçülmedi) | ~535 |

Sonuç: bu seçeneklerle ~535-545 MB; İLK İNDİRME <= 250 / TOPLAM <= 350 MB'a ULAŞILAMIYOR (yaklaşık 190 MB fark). Seçenekler: (A) animasyon sayfalarında kare sayısı/FPS düşürme ve kullanılmayan yön/durum karelerini ayıklama (kare başına ölçüm; oynatma kalitesine dokunur, görsel onay gerekir); (B) kule/düşman sayfalarında UASTC yerine eşiği geçen dosyalara ETC1S (-~10 MB, küçük); (C) bölüm paketleme (Plan B, N185 kararıyla ertelendi) ile ilk indirme ~250'ye iner, toplam değişmez; (D) hedefi toplam <= 550 MB'a gevşetmek (Play 200 MB temel modül + 1,5 GB asset pack sınırı içinde). Kararınızı bekliyor.

## Kullanılmayan kareler (N186, statik çözümleme, 22 Ara)

Yöntem: `kaynak/oyun.js` içindeki tüm kare tüketicileri (`generateFrameNumbers`, `setFrame`, `Se`, `tickOneShot`, `harmanla`, `p9Efx`, tween `onUpdate` döngüleri), sayfa tanımları (`frames`, `frameWidth`) ve KTX/KTXT tabloları okundu; 32 bölümlük tarama (`istek.json`, 4263 istek) yalnız KANIT olarak kullanıldı (oyuncu seçimine bağlı içerik "istenmedi" diye silinmez).

1. KARE ARALIĞI: kullanılmayan kare aralığı YOK. Bütün oynatmalar sayfanın tüm karelerini kullanıyor: savaş animasyonu `generateFrameNumbers(t, {})` (tüm kareler, `vurus_*`), tek seferlik oynatma `tickOneShot` (0..N-1), bekleme `harmanla` (kare = idleT*5 mod N, çapraz geçişle (i+1) mod N), efx `p9Efx` 0..frames-1, tween döngüleri `Math.floor(c.f) % d.frames`. Tek ayrıntı: `kanat` (satır 21672) 1..N-1 oynatır, kare 0 yalnız statik görüntü olarak kullanılır (yine kullanılıyor). Yani "kare çıkarma" ile kazanç yok; kare/FPS düşürme tek yol (yalnız 1:1 karşılaştırmada fark yoksa).
2. KULLANILMAYAN SAYFALAR (statik kanıtlı, tablolarda ve sayfa tanımlarında karşılığı olmayan KTX2): 4 dosya, 2,58 MB: `assets/ktx/anim_dusman_gargoyle_saldiri.ktx2` (1,14), `assets/ktx/anim_dusman_kuzgun_saldiri.ktx2` (1,03), ve `ktx/kl/` kopyaları (~0,4). Çıkarma planı: `araclar/www_hazirla.js` KTX/KTXT tablolarında adı geçmeyen `.ktx2` dosyalarını mağaza paketinden atar (gerileme kontrolü: "ktx2 yetimi yok"); kaynak sayfa yeniden üretimi gerekmez.
3. KULLANILAN AMA 32 bölüm akışında istenmeyen sayfalar (SİLİNMEZ; oyuncu seçimine bağlı): 509 KTX2, 232,2 MB: kule dalları/füzyon/3. seviye (138,5 MB, 116 dosya: örn. balista dal kanca 8,4; balista dal mızrak 7,8; ayaz dal fırtına 5,8), kahraman sayfaları (16,0; seçilmeyen 3 kahraman), düşman/boss (32,0), `kh_zafer_*` (12,2), efx/diğer (31,0). Çıkarılamaz; yalnız yeniden boyutlandırma/sıkıştırma (akşam Actions) ve Seçenek C (paketleme) işi.
4. KATMAN KOPYASI (önemli bulgu, karar gerektirir): `ktx/kl/` (190 dosya, 79 MB) düşük ekran katmanı (`EKRAN_KATMAN === "dusuk"`, `araclar/kucult.py KLASOR=kl ORAN=1.2`) için küçültülmüş kopyalar; aynı 190 sayfanın tam çözünürlüklü sürümü (170,3 MB) de pakette. Bir cihaz tek katmanı kullanır, yani her cihazda 79 MB (düşük katman) veya 170 MB (tam katman) kullanılmaz. Seçenekler: (i) iki katmanı da gönder (bugün, 249 MB); (ii) katmana göre ayrı mağaza paketi: Android'de `device-tier targeting` ile asset pack/modul seçimi (Play cihaz katmanı hedefleme; kod değişikliği küçük, kalite kaybı yok) -> her cihaz ~79 veya ~170 MB indirir, Plan B DEĞİL (indirme sonradan olmaz, kurulum zamanı); (iii) düşük katmanı tüm cihazlara ver (kalite düşer, REDDEDİLDİ). Öneri: (ii) araştırılsın (Play Console cihaz katmanı + `texture compression format` hedefleme ile benzer çalışır); beklenen ilk indirme düşüşü yüksek katman cihazlarda ~-79, düşük katman cihazlarda ~-170 MB.
5. Kare/FPS düşürme için 3 örnek (akşam, tek başsız tarayıcı BelowNormal, oyun içi önce/sonra 1:1 kırpık + kare kare hareket farkı): adaylar kare sayısı yüksek, hareketi yavaş sayfalar: `kule_gozcu_1_bekle` (36 kare, bekleme 5 fps zaten), `kule_ejder_3_saldiri` (30 kare, 558x314), bir efx sayfası (`efx_meteor` 18 kare). Ölçüt: ardışık kare farkı (PSNR) yüksek olan çiftler 2'de 1 atılır; oyun içi süre korunur (frameRate ayarı). Kaynak sayfalar `kaynak-gorseller` dalında, yerelde yok; kare farkı analizi Actions'ta yapılacak.
