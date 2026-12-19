# Hanedan Kuşatması (Dynasty Siege) — Proje Durumu

Son güncelleme: 15 Aralık 2026. **Yeni sohbet önce bu dosyayı, sonra `araclar/BENIOKU.md`, `araclar/KALITE_STANDARDI.md`, `araclar/TESLIM_KONTROLU.md` dosyalarını okur.**

## Oyun ve teknik yapı
- Ortaçağ kale savunma oyunu, painterly dark fantasy 2D, yatay ekran. iOS + Android hedefi.
- Kod: tek dosya `kaynak/oyun.js` (Phaser 3.90). `python3 kaynak/derle.py` → `index.html` (+ `sw.js`). Yayın: GitHub Pages (akogse/hanedan, `main`).
- Mağaza yolu: Capacitor ile sarmalama + Codemagic bulut derleme (kullanıcının bilgisayarı yok, iPhone 14 Pro Max).
- Test: `python3 -m http.server 8765` + Playwright, Chrome `/usr/bin/google-chrome`, viewport 932x430 (telefon), dsf 3.

## Kullanıcının kesin kuralları (10 Aralık)
1. Hiçbir efektten vazgeçilmez; kasma çözümü efekt silmek değil, çizimi hafifletmek.
2. Aynı yere dönülmez: bir sorun bir kez, kökünden çözülür.
3. Kasma kesinlikle olmayacak; ölçmeden "düzeldi" denmez.
4. Mağazaya hazır: hataya yer yok. Her teslimden önce: (a) eskisinde olup yenisinde eksik kalan var mı, (b) telefon boyutunda gerçekten bakıldı mı, (c) istenen her şey eksiksiz mi.
5. **(16 Ara) Görsel olan kodla çözülmez.** Çerçeve, şerit, rozet, kurdele, parıltı, sayfa çevirme, süs, geçiş efekti gibi görünüşe dair her şey **görsel/animasyon dosyası** olarak istenir. Kod yalnız yerleştirir, oynatır, zamanlar. Mevcut görselin üstüne kodla çizilmiş ek "yama" gibi durur: yapılmaz. Görsel gelene kadar geçici kodla çizim de gösterilmez.
- Kodla verilen harita canlılığını kalitesiz buluyor → canlılık **video** ile olacak.
- Görsel istekleri tek ZIP; istem dosyasında nerede kullanılacağı, seçerken neye bakılacağı, dosya adı yazılır.

## Savaş haritaları: "tek tablo" sistemi
- Her harita tek resim (1536x1024, ChatGPT). Oyun alanı resmin y=160..1024 bandı; dünya 2304x1296; ölçek 1.5. Kod: `TABLO` nesnesi (`tabloBul`, `tabloCanlandir`, `drawMap` TB dalı, `setupCamera` tablo dalı). Resimler `assets/tablo_*.webp` (3072x2048).
- Eski "genişletilmiş dolgu" kapalı (`GENIS_ACIK = false`).
- Oyunda 28 harita: Gözcü Tepesi (stage1_donus) + 27 yeni.
- Oyunda 34 tek tablo harita (14 Ara: 6 düzeltilmiş harita eklendi: 4/8/13/14 dönüş, 12/13 ilk; `araclar/tablo_ekle.py NO resim.png`).
- **Kule yerleri** `araclar/tablo_yerlesim.py [--yalniz anahtar] [--yaz]` ile kurulur: yola en az 170 birim (taban elipsi), en çok 270 (kopuk yok), kuleler arası elips 240x150, telefon kamerasında menü altına düşmez, resimdeki ateş/ışık/su/lav üstüne konmaz, kapsama + iki yan dengesi. Elle yasak bölgeler `araclar/tablo_yasak.json`. Her TABLO girdisinde `alan: [y0, y1]` kameranın menüler arasına sığdırdığı bant.
- Kamera (tek tablo): `alan` üst ve alt menü arasına sığar; sığmazsa en çok %20 uzaklaşır, yanda resmin aynalı, karartılmış devamı (ince şerit). Kale: yol sağdan gelirse aynalanır.
- Yol ölçüm araçları: `araclar/bekleyen/olcum/` (`veri.py` yol noktaları ekran 1024x683 ölçeğinde ×1.5 = resim; `isle.py` yerleştirici; `yasak.py` yasak bölgeler; `eski.json` eski yol/yuva sayıları; `sonuc.json` ölçüm sonucu). Yol sayıları ve yuva sayıları eski bölümlerle aynı tutulur (dalga tasarımı buna bağlı).

## Videolar (canlı harita)
- ChatGPT'nin ilk iki seti neredeyse hareketsiz (hareketli alan %0–0.9 ve %0.1–3; eski Flow videosu %6.4). Kullanılmadı.
- V3 istemleri verildi (önce bütün sahne canlı, sonra haritanın kendi hareketi, en sonda sabit kalanlar). Kullanıcı önce **04 Taş Köprü** denemesini gönderecek → hareket alanı ve kayma ölçülecek.

## Yükleme ekranı
- Yapıldı: bölüm haritası arkada, sayan yüzde, 14 dönen ipucu (`yuk.ip.0..13`).
- 14 Ara: yükleme görselleri yerleşti (`yuk_ipucu_panel` dokuz dilim, `yuk_muhur` dönmez/nefes alır/kenarında parıltı, `yuk_cubuk` + `yuk_cubuk_dolgu` kırpılarak dolar). İpucu yazısı 34 birim.

## 15 Aralık — yeni sohbet buradan başlar
- İki hesapla ortak çalışma: **GOREVLER.md** tek kanal (görev sırası, DURUM satırı, BİTTİ/BOŞTAYIM/TAKILDIM, N notları). Çalışan hesap (Sonnet, kullanıcının Windows bilgisayarı, RX 580 GPU, WebKit) `hata-duzeltme` dalında; inceleyen (bu hesap) main'e birleştirir. Otomatik periyodik kontrol KAPALI (kota): kullanıcı "kontrol et" dedikçe bakılır.
- Bugün: kasma (yağmur/kar tek parçacık yayıcısı; 16. bölüm 4x yavaşta 24→45 FPS), kale–yol şeridi (`kaleYolu`), yuva aralığı 250x180, `KULE_OLCEK` 1,15, kahraman portreden sürükle + yola yapışma, açılış geçişi tarayıcı zamanlayıcı yedeği, görsel çift yükleme koruması (`YUKLENIYOR`), ganimet olasılık bilgisi, mağaza metinleri (`magaza/metinler.md`), yaş/gizlilik taslağı (`magaza/yas_derecelendirme.md`), paket kimliği **com.dynastysiege**, logo her dilde İngilizce.
- Apple Developer: başvuru "Enrollment Pending" (15 Ara). Steam: mobilden sonra düşünülecek (kullanıcı kararı bekliyor).
- Oyun ~%80. Kalan: GOREVLER.md sırası (G22b kalanı, D1 ikinci göz, G24 kahraman testi, G16–G21 taramalar), gerçek ödeme/AdMob, Capacitor + bulut derleme, mağaza görselleri, kullanıcı telefon denemesi.

## 14 Aralık oturumu (A, B, C, D yapıldı)
### A) Savaş ekranı — bitti (eabdb1b)
- Sis: tek tablo haritalarda vadi sisi ufka (oyun alanının üstüne, resim y < y0) çekildi; yer sisi ve oyun alanını kaplayan ortam sisi kalktı (ortam sisi artık ufukta, derinlik -1005); zemindeki koyu bulut gölgeleri (bulutGolgesi + bulut_golgesi dokusu) tek tabloda yok, dokusu da yüklenmiyor.
- Kule yerleri (yukarıdaki araç) 28 haritada yeniden; `kule_zemin` yeni: ince, taş döşeli (prosedürel; kaynak: oturum notu), kışlık sürümü.
- Kale: yol sağdan gelirse aynalanır (`kaleAyna`), alev odakları aynaya uyar.
- Kamera: `alan` menüler arasına; en çok %20 uzaklaşma; yan şerit aynalı ve karartılmış. Düşman yolun başında 0.7 sn'de sisten belirir.
- `KULE_OLCEK = 1.35` (savaşta kule boyu, zemin, dokunma alanı), kahraman `Ts = 0.86`, yuva işareti 230x106.
- Kule yönü: `_sag/_sol` sayfası yoksa `YON_SAG` listesindeki tek yönlü sayfalar (ejder 3, nefes, mancınık) aynalanır; simetrik kuleler dönmez. Mermi `namlu()` (NAMLU tablosu) noktasından çıkar, düşmanın `govde()` ortasına gider.
- Kahraman: `kahramanaDokundu` geniş alan; üstünden başlayan sürükleme kamerayı değil kahramanı yönlendirir (altın iz + hedef halkası).
- Dünya haritası: iki parmak yakınlaştırma 1x–2x (`zumAyarla`, `dikeyKur`), yakınken dikey kaydırma.
- Çizim yükü ölçümü (Sisli Bataklık, savaş başı): ekran örtüsü 8.2x → 4.9x, nesne 70 → 61. Gerçek telefonda FPS ölçülmedi (bulut ortamında GPU yok).
### B) 6 düzeltilmiş harita — bitti (2286d93)
### C) Yükleme ekranı görselleri — bitti (eabdb1b)
### D) Zorluk dengesi — bitti (1c0b45c)
- `node araclar/denge_ab.js "9,10" [eski|yeni|ikisi] [iyi|zayif] [canKatsayısı]` (yerel sunucu 8765). Tek bölüm/tarayıcı çalıştır: aynı sayfada 3+ bölüm bellek taşırıyor.
- Ölçüm: yol uzunluğu tek başına belirleyici değil (Fırtına Tepesi -36% yol ama yeni daha kolay); kule yerleri ve dönemeçler de etkiliyor.
- `TABLO.zor` (düşman canı çarpanı, spawnEnemy'de; sonsuzda yok) 18 haritada 0.70–1.25. Ayrıntı: `notlar/denge_ab_14ara.txt`.
- Açık: 15. harita (bölüm 29, 31) zor=0.7 tavanında hâlâ eskisinden zor; yuvalar gevşek yerleşimde → elle düzelt, zor'u yeniden ölç. Bot 2. çağda zayıf (her bölüm kayıp): göreli karşılaştırma için kullanıldı; "ilk denemede kolay geçilmesin" hedefi eski dengeye eşitlenerek korunuyor, insanla telefonda denenmedi.

## SIRADAKİ İŞLER
1. Kullanıcı telefonda Sisli Bataklık ve 2–3 haritayı oynayıp bakacak: kule büyüklüğü, yan şerit (kamera uzaklaşınca resmin yanında karartılmış aynalı şerit), kahraman sürükleme, harita yakınlaştırma.
2. 15. harita (Koç ve Kalkan / dönüş) yuvaları elle; `araclar/tablo_yasak.json` + `tablo_yerlesim.py --yalniz ... --yaz`, sonra `denge_ab.js 29,31`.
3. Kızıl Pençe Limanı (dönüş 8): kuleler ıslak liman zemininde duruyor; kullanıcı beğenmezse resimde kara parçaları istenecek.
4. Yeni eklenen haritalarda bölüm mekaniği yerleri (ör. Koç ve Kalkan'daki örs) eski koordinatta; tek tabloya göre taşınmalı.
### E) Mağaza hazırlığı (%70 civarı olacağız)
- Kullanıcı hesapları açacak (cüzdanı yanında olunca): Apple Developer bireysel, yıllık 99 USD (Apple Developer uygulamasından, iki adımlı doğrulama, kimlikteki ad); Google Play kişisel, 25 USD. Google kişisel hesap: mağazaya çıkmadan önce **en az 12 testçi 14 gün kesintisiz kapalı test** (15+ Gmail topla, Android kullanıcıları).
- Sonra: Capacitor + Codemagic, TestFlight, Game Center/Play oturumu, ödeme (Apple/Google), reklam (AdMob), sıralama tabloları, ücretsiz plandaki seslerin Starter planla yeniden üretilmesi, mağaza sayfası, gizlilik politikası, yaş derecelendirmesi.

## Önceki (10 Aralık)
- Telefonda çökme: açılış belleği ~1.1 GB → 514 MB, savaş 874 → 712 MB (dönüş haritaları, canlı maskeler, mini oyun arka planları, harita önizlemeleri gerektiğinde yükleniyor; savaşta menü görselleri bırakılıyor).
- Brifing penceresi çakışmaları, dünya haritası yan yazı okunurluğu.
- Zafer ekranında sürekli HATA (#277…): `yt()` ses geçişi ölü sese yazıyordu → düzeltildi.
- Savaşı yeşil kayıp-doku kaplaması: `drawMap` başında `Va(this)` ile ışık/vinyet dokuları yeniden kuruluyor.


## Canlı video durumu (10 Ara akşamı)
- Taş Köprü (04, bölüm 6) oyunda. İlk sürüm bütün haritayı dalgalandırıyordu: yapay zekâ videoları sahnenin tamamını yavaşça "yüzdürüyor".
  Çözüm araclar/tablo_maske.py: video yalnız kare-kare HIZLI değişen yerde (akan su, şelale, ateş, bulut) görünür, gerisi keskin resim.
- V3 paketindeki diğer 27 video ölçüldü: hızlı akış alanı %0–0.7 (yalnız yüzme). Oyuna KONMADI. tablo_video.py artık bunları reddediyor (<%1.5).
- Video/maske adresleri TABLO_VIDEO nesnesinde düz yazılır (derleyici ?v= parmak izi ekler).

## Mağaza (16 Ara)
- Apple Developer hesabı onaylandı (Team ID 4QCL2NN39A). App ID kaydedildi: Dynasty Siege – com.dynastysiege (In-App Purchase + Game Center).
- En düşük iOS sürümü: 15.0 (Xcode 27.2; codemagic.yaml).
- App Store Connect: "Dynasty Siege" uygulaması oluşturuldu (iOS, ana dil English (U.S.), SKU dynastysiege). Sürüm 1.0 "Prepare for Submission". Kalanlar: Türkçe yerelleştirme, ekran görüntüleri, gizlilik bilgileri, yaş derecelendirme, AB trader status (Business), ücretli uygulama sözleşmesi/banka/vergi (IAP için), Çin ülke listesinden çıkarılacak; derleme yüklenince incelemeye gönderilir.
