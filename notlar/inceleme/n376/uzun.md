# N376-3 / N381: uzun oyun çökmesi ve kasma (H10)

## Sahne okuması
2 saatlik kesintisiz koşuda (tek tarayıcı, tek sayfa, yeniden yükleme yok) oyun çökmedi; hata paneli, pageerror, konsol hatası ve WebGL bağlam kaybı yok. Savaş içinde kare 75 Hz'de tutuyor; uzun kareler neredeyse tümüyle yükleme ve haritaya dönüş anında. Bulunan tek oyun kusuru doku birikmesi: her yeni bölümün yükleme önizlemesi ve canlı video maskesi bellekte kalıyordu. Kökünden düzeltildi (`ana-aktarim-duzelt`). Tarayıcı sürecinin 73 MB'tan 1200+ MB'a çıkması oyundan değil, Playwright'ın ağ kaydından.

## Koşu
- Taban `ana-aktarim-duzelt` 15b4dfcf, 25.12 12:18-14:18, 7203 sn. Betik `araclar/n376_uzun.py`, grafik `araclar/n376_grafik.py`, log `uzun_kosu.log`.
- Sıra: bölüm 1-32 + Sonsuz (99) + Kızıl Ay (199); 99<->199 geçişi 50 kez (tek turlarda haritadan, çift turlarda 99'dan 199'a doğrudan); kalan sürede 32, 199, 8, 99, 16, 24, 1, 28 tekrarı.
- Oyuncu botu: kule kurar/yükseltir, 2x hız, dalga çağırır, büyü atar; altın ve kale canı tamamlanır (yük ölçümü, denge değil).
- GPU: ANGLE, AMD Radeon RX 580, Direct3D11 (yazılım çizimi değil). GPU motoru ortalama %29, en çok %57.

| Ölçü | Değer |
|---|---|
| Çökme / hata paneli / pageerror | 0 / 0 / 0 |
| Kare aralığı ortalaması | 13,6 ms |
| 50 ms üstü kare | 1238 (savaş içinde 41; 100 ms üstü savaş içinde 8, en uzunu 450 ms b19, 392 ms Sonsuz) |
| 100 ms üstü karelerin yeri | yükleme 428, dönüş 278, harita 18, savaş 8, açılış 4 |
| Bölüm yükleme | 0,95-3,3 sn, ortalama 2,2 sn |
| En çok eşzamanlı düşman | 108 |
| JS heap en yüksek | 65 MB |

Grafikler: `bellek.png`, `kare.png`. `bellek.png`deki tarayıcı süreci eğrisi ölçüm düzeneğinin payını içerir (aşağıda). En uzun iki kare (1827 ve 1367 ms) haritada; ikincisi sistem RAM'inin sıçradığı ana denk geliyor, kökü ayrılmadı.

## Kök neden 1: tarayıcı süreci belleği = Playwright ağ kaydı
Uzun koşuda 99<->199 turu başına yaklaşık +15 MB, doğrusal. Aynı geçişler Playwright ve CDP olmadan (`araclar/n376_yalin.py`: Chrome doğrudan başlatılır, oyunu sayfadaki sürücü oynatır, bellek işletim sisteminden okunur):

| Koşu (20 geçiş; kontrol 10) | Tarayıcı süreci MB (başlangıç, son) | Renderer MB |
|---|---|---|
| Oyun, Playwright altında (10 tur) | 77, 232 | 704, 718 |
| Oyun, Playwright yok, olağan profil | 64, 63 | 528, 543 |
| Oyun, Playwright yok, `--incognito` | 65, 64 | 556, 542 |
| Oyunsuz kontrol, olağan | 49, 52 | 123, 65 |
| Oyunsuz kontrol, `--incognito` | 50, 54 | 141, 124 |

Oyunsuz kontrol Playwright altında da büyüdü (tur başına ~192 MB, `n376_yokla.py` B bölümü). Canlı blob URL'si sabit 4 (haritanın videoları, bilerek önbellek, 4 MB).

## Kök neden 2: doku birikmesi (oyun kodu)
Savaş sahnesi kapanışta yalnız `yuklenen`, `kuleYuk` ve `kule_*` dokularını bırakıyor. `preload` iki aileyi bu listeye yazmadan yüklüyordu:
- `harita_*_kucuk` (yükleme ekranı önizlemesi, `geriYukle`): 32 doku, 28,1 MB
- `tablo_*_vmaske_*` (canlı video maskesi): 12 doku, 32,0 MB (`harita_*_canli_maske` aynı yoldan)

Düzeltme: üçü de `this.yuklenen`e eklenir (`kaynak/oyun.js`, `preload`). Tavan, yenileme, gizleme yok.

Aynı koşu önce/sonra (Playwright yok, bölüm 1-32 sırayla + ilk 8 tekrar, 40 geçiş, haritaya dönüş tabanı):

| Geçiş | Doku MB önce | Doku MB sonra | Tarayıcı MB önce/sonra | Renderer MB önce/sonra | GPU süreci MB önce/sonra | Heap MB önce/sonra |
|---|---|---|---|---|---|---|
| 0 | 232,8 | 232,8 | 64 / 63 | 531 / 533 | 1300 / 1294 | 85 / 82 |
| 8 | 243,0 | 227,9 | 71 / 65 | 546 / 527 | 1650 / 1603 | 92 / 92 |
| 16 | 258,1 | 228,0 | 70 / 72 | 531 / 533 | 1750 / 1639 | 90 / 93 |
| 24 | 270,4 | 228,0 | 74 / 76 | 538 / 519 | 1780 / 1710 | 93 / 93 |
| 32 | 288,1 | 228,0 | 82 / 78 | 542 / 545 | 1778 / 1608 | 93 / 93 |
| 40 | 288,1 | 228,0 | 86 / 73 | 541 / 535 | 1814 / 1694 | 91 / 94 |

Başlangıca göre kalıcı yeni doku: önce 60,4 MB, sonra 0,2 MB (`insa_noktasi_dogal`, `golge_yumusak`, `isik_yumusak`; tek seferlik ortak dokular). Heap iki koşuda da ~92 MB'ta düzleşiyor: birikme değil.

Bilerek kalan önbellek: harita video blobları (4 adet, 4 MB).

## Bakılamayanlar
- Gerçek telefon (iOS/Android WebView) ölçülmedi; bellek ve ısınma sınırı orada farklı.
- Kare süresi headless ve Playwright altında ölçüldü (75 Hz tavan); yükleme/dönüş takılmalarının ne kadarı düzenekten ayrılmadı.
- Uzun koşu düzeltmeden ÖNCEKİ kodla yapıldı; düzeltmeden sonra 2 saatlik koşu tekrarlanmadı (kanıt 40 geçişlik koşu).
- Uzun koşuda ses duyulmadı (kapalı), dokunma/menü akışları (kahraman, mağaza, vakayiname) açılıp kapanmadı.
- Makinede o sırada başka süreçler de vardı (sistem RAM %60-93).

## Düzeltmenin sınaması ve teslim
- `ana-aktarim-duzelt`: 2441466d (düzeltme), uç 5d153018 (güncel `origin/main` birleşik). main'e yazılmadı.
- Aynı bölümü yeniden açma ve bölümden bölüme doğrudan geçiş (11 giriş): hata paneli ve konsol hatası yok, adlı eksik doku yok.
- `gerileme.py`: düzeltmeli ve düzeltmesiz taban AYNI 36 kırmızı (322 kontrol), yeni yok. 14 node testi 0.
- Tabandaki 36 kırmızı bu işten bağımsız, bu makinede duruyor: t_kapi_yol 18, gerileme_listesi_tam 4, genis_resim_serit_yok 3, envanter_eksilmez 2, tablo_alan_ex_veri 2, ara_zemin_durumu_guncel, derleme_guncel, harita_denetim, t3b_boru_yeri, t_alan_ex, t_zoom_uclari, zemin_kucultme_sinirli 1'er.
