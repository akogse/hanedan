# 11c-1c RESİM BAĞLAMA SONUCU (N195 + N198 + N199/1) — s12 dönüş, `tablo_stage12_donus_yeni3.png`

Araç: `araclar/harita_baglama.py --resimden notlar/inceleme/paket11/11c1c/resimden_s12.json` (yeni 'resimden çıkar' kipi: kılavuz + kenar izleyerek rafine yol ekseni [yarı elle başlangıç], halka-şablon eşleme plakalar [12/12 bulundu, skor 0,35-0,51, kaplama 1:1 doğrulandı], 1,5 birim/px, kol birleştirme + yumuşatma, G8 ölçümü = `harita_g8.olc` tek harita). Veri: `resimden_s12.json` (px), paths/spots dünya birimi bu araçtan.
Oyun içi kareler: `ekran/24_844x390_deneme.jpg` (19,5:9), `ekran/24_4x3_1024x768_deneme.jpg` (sınıf tablosundaki 4x3_1024x768 adı; kare 16:9 oranında çıktı, bkz. not), `ekran/kale_yerlesim_kis.jpg` / `_normal.jpg` (kale gerçek ölçekte resmin üstünde, G=440). NOT: kareler dalga 0 (savaş başlamadan; kahraman görünür), dalga 3 karesi alınmadı.

## 1. Yuvalar (resimden, 12) ve yol
| # | plaka merkezi (1536 px) | spot (dünya) | eşleme |
|---|---|---|---|
| 1 | (510,296) | (765,180) | 0.37 |
| 2 | (586,412) | (879,353) | 0.41 |
| 3 | (340,448) | (510,408) | 0.51 |
| 4 | (853,455) | (1280,418) | 0.36 |
| 5 | (999,419) | (1498,364) | 0.41 |
| 6 | (741,514) | (1112,507) | 0.35 |
| 7 | (1144,520) | (1716,517) | 0.36 |
| 8 | (338,615) | (507,658) | 0.41 |
| 9 | (619,591) | (928,622) | 0.42 |
| 10 | (955,582) | (1432,609) | 0.44 |
| 11 | (777,702) | (1166,790) | 0.5 |
| 12 | (1013,706) | (1520,796) | 0.43 |
Yol: 3 kol tek parça. Üst kol (köprüden, resimde ~(128,128) arkası kayalık), sol kol (kenardan (0,492)), alt kol (orman aralığı, ~(40,868)); A birleşme (470,470)/1536 = dünya (705,465); B (740,605)/1536 = (1110,667); S dönüşü, barikat altından kale köprü ayağına (ankraj (1255,697)/1536 = dünya (1882,806)) ve kapı (1963,742). Kollar 2262-2268 birim.

## 2. G8 (resimden)
| Madde | Ölçüm | Hedef | Sonuç |
|---|---|---|---|
| G8a giriş koşusu (ilk menzile) | üst 3,0 sn / sol 2,7 sn / alt 4,4 sn | >= 3,8 sn (%15 kol) | **İHLAL 2 (üst, sol)** — sebep: plaka 3 (340,455) üst+sol kolu, plaka 8 (340,620) sol kolu menzile alıyor |
| G8b yol uzunluğu | en uzun 2268 birim = 1,18 W | >= 1,4 W | **İHLAL** (S dönüşü kısa; yolun kale tarafı ~yarı yoğun) |
| G8b kavis | min yarıçap 89 birim (S tepe noktası (1010-1060,465-500)/1536) | >= 120 | **İHLAL** (resmin kendi sıkı dönüşü) |
| G8b kesişme/düğüm | 0 enine kesişme, 0 düğüm (araç B kavuşmasında 30 derece 'kesişme' sayıyor: kuyruk ortak, KAVUŞMA, ihlal değil) | yok | tamam |
| G8b alan | %85 (sınırda) | >= %85 | tamam (sınır) |
| G8b avlu | kale G=440: %4,4 (G=540 olsaydı %6,6) | <= %6 | tamam (G=440) |
| G8c yuva | 1 yuva <%8: #1 (765,180) = resimde (510,296) plakası (hendek yamacı, yoldan uzak) | 0 | **İHLAL 1** |
Toplam ihlal 5 (kesişme sayılmadan): giriş 2, uzunluk 1, kavis 1, yuva 1.

## 3. (a) SOL KOL GİRİŞİ: G8a İHLALİ KESİN
Plaka (340,455)/1536 = üst + sol kolu, (340,620)/1536 = yalnız sol kolu (alt kolda ihlal YOK; alt kol 4,4 sn: giriş (507,658) plakası, alt kolda 'kaldır' 8,2 sn). Kombinasyon (giriş sn üst/sol/alt):
| Kaldırılan | üst | sol | alt | yuva |
|---|---|---|---|---|
| hiçbiri | 3,0 | 2,7 | 4,4 | 12 |
| yalnız 3 (340,455) | 4,4 | 2,9 | 4,4 | 11 |
| yalnız 8 (340,620) | 3,0 | 2,7 | 8,2 | 11 |
| **3 ve 8** | **4,4** | **7,1** | **8,2** | **10** |
Yani TEK plaka yetmez, ikisi gerekir. Yuva verisinden düşerse BOYALI plaka 'gereksiz yuva' kalır. **BOT (zırh stratejisi, d3) 10 yuvada geçmiyor** (aşağıda), bu yüzden öneri: **TAŞIMA** (`duzeltme_istemi_1b_plaka_tasi.md`, 12 yuva korunur: (610,345) ve (470,760) konumlarına; ölçüm: G8a ihlali 0 (4,4/7,1/4,4), ama 2 yeni yuva <%8 görüyor: konum ince ayarı resim gelince yuva_yarar ile). İkinci seçenek kaldırma (`duzeltme_istemi_1_plaka.md`).

## 4. (b) YOL SONU / KALE (N179 + N198 + N199)
- Boyalı yol barikatın altından ~(1255,697)/1536'ya kadar iner, sonra karda söner: bu uç köprü ayağı ankrajı olarak alındı (n179: kale ayağı-boyalı yol mesafesi 0 birim; <= 12 tamam). Kale sprite 1:1 (G=440, ayna yok): kutu x 1237-1517, y 437-707 (px/1536). Sağ kenara payı 19 px (sınır: 1523): **G=440 zorunlu** (G=540 sığmaz; oyun kodu G'yi otomatik küçültür).
- ODAK sancağı (kutu 1150,250-1280,460): kale ile kesişim **0 px2** — örtmüyor. BARİKAT (1105,560-1340,672): kale ~%30 örtüyor (yalnız sağ ucu/oklar; aslan kalkanı görünür). Kare: `ekran/kale_yerlesim_kis.jpg`.
- Köprü ayağı yönü: kale_buyuk köprüsü kapıdan sola-aşağı iner (eksen ~(-1,+0,43)); yol ucu ~yatay soldan geliyor, sapma ~20-25 derece (köprüye hafif yukarı-sağ yükselerek gelmeli). Gözle: ayak yol ucuna oturuyor (oyun içi kare), 'yatay' hissi kabul edilebilir; kusurlu görürseniz istem 2 (kaleyi/yolu bağlar).
- **N199(1) KALE-GEDİK BÜTÜNLÜĞÜ: KALE AYRI İKİNCİ KALE GİBİ DURUYOR.** Resimdeki yıkık sur/kayalık sağ üstte (y<~560), kale ise onun önünde, düz kar avlusunda; arkasında bağlayan sur yok, 'gediğin içinde' değil (kare: `ekran/24_844x390_deneme.jpg`). Düzeltme: `duzeltme_istemi_2_kale_gedik.md` (G10 cümlesi + 'sur kalenin dış suru, gediğin ağzı kale önü'; yol ucu köprü ayağına sol-alttan).
- Kale ayak/köprü ölçümü TÜM görünümlerde (sprite alfa sol-alt ucu, 1200x1200 kesir): kale_buyuk (0,040;0,904), _kis (0,033;0,904), _gece (0,039;0,904), _firtina (0,038;0,909), _hasar (0,035;0,908), _hasar_hafif (0,034;0,905), kızılay (0,042;0,910); köprü alt kenar eğimi 0,14-0,18. Görünümler arası en fazla 0,009 x 540 = **4,9 birim** (x), 2,7 (y) <= 12: **ankraj farkı veriye yazılmaz**, hepsi aynı ankrajda oturur (n186_kale_varyant.json ile tutarlı). 'Kapı' = köprü ayağı tanımı n179'da zaten ankraj (oyun.js 23562): değişiklik gerekmedi. (kozmetik kale setlerinin kendi sprite'ları ayrıca ölçülmedi; yalnız `kozmetik/kale_kizilay`.)

## 5. (c) Plaka okunurluğu ve 'düz disk'
Resimde plaka iç/halka/zemin luminansı (lineer): iç 0,10-0,12, halka 0,19-0,28, çevre zemin 0,11-0,19. İç/zemin karşıtlığı (L+0,05 oranı) 1,0-1,5; halka/zemin 1,3-2,0: **plaka-zemin >= 3:1 YOK** (ANAYASA N192/6). Oyun içi karede plaka halkası net okunuyor (taş sınırı), iç düz koyu gri. Kule sprite'ı henüz oturtulmadı (savaş kuleli kare alınmadı): kule yerleşince 'disk' hissi ayrıca bakılmalı; plaka iç boyası koyu olduğundan kule (açık) üstünde okunur beklenir (doğrulanmadı).

## 6. (d) Alt %25 ve yan kenar / HUD
Alt ~%25 boş kar + orman: 19,5:9 karesinde HUD portresi ve iki düğme bu bölgeye biniyor, sorun değil. AMA: **alt kolun girişi (bottom-left, resimde (40,868)) HUD düğmelerinin altında kalıyor** (kare: yol (330,1040)'dan çıkıyor, düğmeler x 330-660, y 990-1150) = güvenli alan ihlali (N192/3): alt kolun ilk ~150 birimi görünmez; giriş koşusu ölçüsü bundan etkilenmez ama oyuncu girişi görmez. **19,5:9'da yan şeritler koyu düz (ex genişletme yok, N183)**: sol 0-195 px, sağ 2335-2532 px, kare: 24_844x390. Üst kol girişi üst çubuğun altında.

## 7. Yapılabilirlik 8 madde (N192)
| # | Madde | Sonuç |
|---|---|---|
| 1 | Yol hiçbir şeyin altından/arkasından geçmez | Köprü yolun ÜSTÜNDE, yalnız üst kol dereyi köprüyle geçer: tamam. Alt kol çam sıralarının arasından (ağaç tepeleri yola taşıyor olabilir, 1:1 bakılmalı) |
| 2 | Yol/plaka üstüne uzun nesne taşmaz | Plakaların üstünde nesne yok; barikat/sancak yoldan uzak: tamam. Kale barikatı ~%30 örter (bilinçli, ucu) |
| 3 | Güvenli alan | Plaka ve odak güvenli alanda; **alt kol girişi HUD altında (ihlal)**; 19,5:9 yan şerit düz ara zemin (ihlal, N183) |
| 4 | Işık yönü | Resim ışığı üst-sağdan (bulut aralığı huzmesi); kale sprite'ı üst-sol yumuşak ışık: hafif ters, kale _kis olunca ve kaleTint 0xD8E8F0 ile kabul edilebilir, karede çatışma görünmüyor |
| 5 | Ölçek | Araba (kervan) plaka genişliğinin ~0,9 katı, insan boyuna göre makul; barikat/sancak birim boyuyla uyumlu: tamam (kahramanın yanında kare) |
| 6 | Okunurluk | Yol orta ton (L~0,2) üzerinde koyu birimler okunur; plaka-zemin 3:1 yok (bkz. 5) |
| 7 | Tint | Resim kışı KENDİ taşıyor, harita tint'i yok, `plakaBoyali: true` plaka sprite'ını kapatıyor: çift renk yok |
| 8 | Uçan rotası | Aynı yol, 70 birim yukarı; odak/sancak yola >= 117 birim: örtme yok |

## 8. Bot (bölüm 24, strateji d1 dengeli/d3 zırh/d5 alan/d7 kışla; yol resimden, yuva 12 veya 10; kale verisi eski, yalnız yürüyüş/yuva ölçümü)
| Koşu | d1 | d3 | d5 | d7 |
|---|---|---|---|---|
| 12 yuva normal | geçti 30/30 | geçti 30/30 | geçti 30/30 | geçti 22/30 |
| 12 yuva zorK=1,5 | geçti 30/30 | KAYBETTİ 10/12 | geçti 30/30 | KAYBETTİ 10/12 |
| 10 yuva (3 ve 8 kaldırılmış) normal | geçti 30/30 | **KAYBETTİ 10/12** | geçti 30/30 | geçti 30/30 |
| 10 yuva zorK=1,5 | geçti 30/30 | KAYBETTİ 10/12 | geçti 30/30 | KAYBETTİ 10/12 |
Yorum: 12 yuva normalde dört stratejiyle geçer (eski düzen kıyası: kısa kollar+13 yuva d3 20/30, d7 24/30). 10 yuvada normalde zırh stratejisi düşüyor: **yuva sayısı 12'de kalmalı → plakalar kaldırılmamalı, TAŞINMALI (istem 1b)**. zorK=1,5: 12 ve 10 yuva ikisi de d3+d7'de kaybediyor (eski düzenle benzer). zorK=2,0 AKŞAM.

## 9. Önerilen düzeltme istemleri (hepsi dosyada; harita başı en fazla 1 tutar kuralı: inceleyen seçer)
- `duzeltme_istemi_1b_plaka_tasi.md` (ÖNERİLEN, bot'a göre): iki sol plakayı taşı.
- `duzeltme_istemi_1_plaka.md`: iki plakayı kaldır (bot: d3 kaybeder).
- `duzeltme_istemi_2_kale_gedik.md`: kale gediğe otursun, yol köprü ayağına sol-alttan bağlansın (girdi: resim + `ekran/kale_yerlesim_kis.jpg`).
Kalan G8b ihlalleri (1,18 W ve yarıçap 89) resmin kendisinde: düzeltme için ayrı istem gerekmez (kısa kabul önerilir) ya da S dönüşünün yayı genişletilir; karar inceleyenin.

## 10. DENEME bağlaması
Dal `paket11c1-n184`, ayrı commit 'DENEME': `kaynak/oyun.js` bölüm 24 (harita_stage12_donus) girdisi (paths/spots resimden, `plakaBoyali: true`, `kale: 440`, ankraj/castle), `assets/tablo_stage12_donus.webp` (yeni resim 3072x2048, 889 KB). Canlıya DEĞİL (onay gerekir; main'e alınmayacak). `canli` ateş/vadi efektleri eski resme göre olduğu için DENEME girdisinde kaldırıldı.
