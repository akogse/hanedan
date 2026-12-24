# N118 görsel tarama: akış ekranları (21 Ara)

Yöntem: headless Chrome, TR 932x430, DSF 3, `araclar/kalite_kayit.json` (yeni oyuncu için boş kayıt), yerel sunucu. Kod, asset ve derleme değiştirilmedi.
Betik ve görüntüler: `scratchpad/akis/` (`cek.py`, `cek2.py`, `cek3.py`, `*.png`). Satır numaraları `kaynak/oyun.js`.
`liste.md` ve `N118_gorsel_bulgular.md` içinde zaten olanlar aşağıda tekrar edilmedi.

## Ekran durumu
| ekran | durum | görüntü |
|---|---|---|
| açılış: video, yeni oyuncu, dönen oyuncu, Bilgi penceresi | bakıldı | 01–04, 13 |
| açılış: BAŞLA sonrası geçiş videosu, stüdyo videosu, yükleme çubuğu (`arkaCubuk`) | ulaşılmadı | |
| kimlik (seçimsiz, seçili) | bakıldı | 05, 06 |
| krallık adı (varsayılan, uzun ad) | bakıldı (telefon klavyesi açık hâli yok) | 07, 08 |
| kahraman seçimi (seçimsiz, iki seçim) | bakıldı | 09–11 |
| ilk konuşma, boss öncesi konuşma | bakıldı | 12, 20 |
| boss tanıtımı şeridi ve can çubuğu | bakıldı (`showBoss` elle çağrıldı, haritada boss yok) | 18, 19 |
| mektup: yolda, alındı, vakayiname sayfaları | bakıldı | 17, 21, 22 |
| haberci: demo penceresi, sandık ödülü, ikinci şans, 1. bölüm zafer balonu | bakıldı | 15, 16, 16b, 23, 24 |
| haberci: brifing takviye kartı, günün ilk hediyesi, gerçek reklam (yerel köprü) | ulaşılmadı / bakılmadı | |
| son sahne (32. bölüm zaferi, 3 söz) | bakıldı (`endSequence` elle çağrıldı) | 25_son_sahne_1–3 |

## Yeni bulgular

### Ağır (işlev)
1. **Haberci demo penceresi karartmanın altında kalıyor, düğmeleri basılmıyor.** `reklamIzle` (~28173): `p` kabı `kap` içine eklenmiyor, `perde` (derinlik 5000) pencerenin üstüne biniyor. "Ödülü Al" düğmesine tıklandı, söz (promise) çözülmedi. `kap.destroy()` de `p`'yi silmez. `157741a` (N112) ile `kap.add(p)` düşmüş (önceki sürümde 2 adet, şimdi 1). **Kod işi:** `kap.add(p)`. `N118_gorsel_bulgular.md`'deki "reklam çok karanlık (geçiş anı olabilir)" satırının nedeni budur; geçiş anı değil. Yerel köprü (`window.HanedanReklam`) varsa bu yol çalışmaz, web/demo etkilenir.

### Görsel isteği
2. **Açılış logosu kesik ve delikli** (yeni ve dönen oyuncu ekranı). `assets/logo_seffaf.webp`: slogan şeridinin altında, kılıcın solunda düz kenarlı dikdörtgen bir parça eksik (sağ tarafta taş süs var, solda yok); arma içi ve harf çevreleri de yarı saydam kalmış (mor zemine bindirince görülüyor). `acilis_logo` video karesi bunun yerine geçemez (siyah zeminli).
   - İstek: `logo_seffaf.webp`, 1920x1080, şeffaf, aynı yerleşim (video son karesiyle üst üste oturmalı). Referans: `paket10/ref_akis_logo.jpg`. Yazısız kuralının istisnası: logo yazılıdır. Asıl kaynaktan yeniden kesilebiliyorsa istek gerekmez.

### Kod işi (görsel istek değil)
| # | ekran | bulgu | yer / mevcut görsel |
|---|---|---|---|
| 3 | konuşma kutusu, HUD portresi | Portrenin şeffaf yerinde düz kahverengi daire zemin görünüyor (Aldric, Velmora'da belirgin), ince renkli halka | `Ae()` 12249–12260 (`add.circle(..., 3812642)`); zemin lacivert yapılsın ya da portre halkayı doldursun |
| 4 | konuşma kutusu | "İleri" üçgeni 24x28, seçilmiyor | `dialogue` (~27075) `ikon_oynat` büyütülsün (ok görseli gelince liste #4 `ikon_ok_sag`) |
| 5 | son sahne | Savaş HUD'u (sayaçlar, portre, büyüler, hız/duraklat) son sahne tablosunun üstünde duruyor; tablo da konuşma karartmasıyla çok sönük | 27648–27660: `son_sahne` süresince HUD öğeleri gizlensin, karartma hafiflesin |
| 6 | açılış | Dil ve Bilgi düğmeleri kodla çizili daire | `kucuk` 8107; `dugme_yuvarlak.webp` |
| 7 | açılış, Bilgi penceresi | "Tamam" alt altın çerçeveye biniyor, yazı ile düğme arasında büyük boşluk | 8129 (`980x560`), 8135 (`y=190`): boy içeriğe göre |
| 8 | açılış, dönen oyuncu | "KUZEYHAN" ve "II. Çağ · 32. bölüm..." plakanın sol iç kenarına yapışık, sağda süse değiyor | 8081–8090: yazı payı artırılsın |
| 9 | kimlik | Kart resimleri neredeyse görünmüyor (yalnız üstte ince şerit); metin plakası en uzun metne göre yükseliyor, orta kartın yarısı boş | ~12514 `yazUst`: metin kısalsın ya da boy küçülsün |
| 10 | kimlik, ad, kahraman | Adım noktaları düz daire | 12482; liste #6 `nokta_dolu/bos` kullanım yerine bu satır eklensin |
| 11 | kahraman seçimi | Seçilen kart büyüyünce alt başlığa ("İlk yoldaşını seç...") biniyor | 12707 (`y=234`), 12727: kart aşağı ya da büyüme alttan |
| 12 | kahraman seçimi | "Sir Aldric Ironshield" iki yanda çerçeveye değiyor; figürlerin başı üst çerçevenin üstüne biniyor | 12745 (`a - 70` sınırı `a - 100`); figür boyu biraz küçülsün |
| 13 | boss tanıtımı | Şeridin arkasında sert kenarlı düz koyu dikdörtgen (ekran yüksekliğinin yarısından fazlası) | 26398 `fillRect`: yumuşak geçişli gölge ya da kaldır |
| 14 | boss can çubuğu | Ad levhası kodla çizili yuvarlak kutu | 26468; `agac_ad_plakasi` / `z_fiyat_plakasi` |
| 15 | mektup yolda | Geri sayım halkası düz kırmızı/siyah çizgi, altında düz elips gölge | 25571; halka için `z_insa_halkasi` denensin |
| 16 | mektup sayfası | Metnin altındaki ayraç düz çizgi + kırmızı nokta | `ayrac.webp` (N118 B "vakayiname ayraç" satırının kapsamında; mektup sayfası da dahil edilsin) |
| 17 | 1. bölüm zaferi | Başarım bildiriminde açıklama "Kale hiç hasar almadan..." diye kesiliyor | bildirim iki satıra izin versin |

Ayrıca: ikinci şans penceresinde alt yazıların çerçeveye binmesi ve zafer ekranında Aldric kalçasındaki leke hâlâ duruyor (ikisi de önceki listelerde).

Ad ekranında yazı kutusu (liste #2) ve sancak arkasındaki daireler (bulgular B) dışında yeni bir şey görülmedi.
