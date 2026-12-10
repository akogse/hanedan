# Hanedan Kuşatması (Dynasty Siege) — Proje Durumu

Son güncelleme: 10 Aralık 2026. **Yeni sohbet önce bu dosyayı, sonra `araclar/BENIOKU.md`, `araclar/KALITE_STANDARDI.md`, `araclar/TESLIM_KONTROLU.md` dosyalarını okur.**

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
- Kodla verilen harita canlılığını kalitesiz buluyor → canlılık **video** ile olacak.
- Görsel istekleri tek ZIP; istem dosyasında nerede kullanılacağı, seçerken neye bakılacağı, dosya adı yazılır.

## Savaş haritaları: "tek tablo" sistemi
- Her harita tek resim (1536x1024, ChatGPT). Oyun alanı resmin y=160..1024 bandı; dünya 2304x1296; ölçek 1.5. Kod: `TABLO` nesnesi (`tabloBul`, `tabloCanlandir`, `drawMap` TB dalı, `setupCamera` tablo dalı). Resimler `assets/tablo_*.webp` (3072x2048).
- Eski "genişletilmiş dolgu" kapalı (`GENIS_ACIK = false`).
- Oyunda 28 harita: Gözcü Tepesi (stage1_donus) + 27 yeni.
- **Bekleyen 6 düzeltilmiş harita** (kullanıcı gönderdi, henüz oyunda değil): `araclar/bekleyen/harita_duzeltme/` → 12 harita04_donus (Yıkık Su Kemeri), 16 harita08_donus (Kızıl Pençe Limanı), 20 harita12_ilk (Kuzey Kalesi'nin Düşüşü), 21 harita13_ilk (Koç ve Kalkan), 29 harita13_donus (Demirciler Kasabası), 30 harita14_donus (Kristal Uçurumlar). Not: 21 ve 30 düzeltilince fazla boşaldı; oyunda bakılacak.
- Yol ve kule yeri ölçüm araçları: `araclar/bekleyen/olcum/` (`veri.py` yol noktaları ekran 1024x683 ölçeğinde ×1.5 = resim; `isle.py` yerleştirici; `yasak.py` yasak bölgeler; `eski.json` eski yol/yuva sayıları; `sonuc.json` ölçüm sonucu). Yol sayıları ve yuva sayıları eski bölümlerle aynı tutulur (dalga tasarımı buna bağlı).

## Videolar (canlı harita)
- ChatGPT'nin ilk iki seti neredeyse hareketsiz (hareketli alan %0–0.9 ve %0.1–3; eski Flow videosu %6.4). Kullanılmadı.
- V3 istemleri verildi (önce bütün sahne canlı, sonra haritanın kendi hareketi, en sonda sabit kalanlar). Kullanıcı önce **04 Taş Köprü** denemesini gönderecek → hareket alanı ve kayma ölçülecek.

## Yükleme ekranı
- Yapıldı: bölüm haritası arkada, sayan yüzde, 14 dönen ipucu (`yuk.ip.0..13`).
- Bekleyen görseller: `araclar/bekleyen/yukleme/` → ipucu paneli (nine-slice), mühür (DÖNMEZ: taç dik; nefes alır, kenarında parıltı dolaşır), çubuk çerçevesi + dolgu.

## SIRADAKİ İŞLER (bu sırayla)
### A) Savaş ekranı (kullanıcının 10 Aralık oynanış videosu, Sisli Bataklık)
1. Resmi bulanıklaştıran sis katmanlarını kaldır (tabloCanlandir vadi/zemin sisi, ambient `sis_seridi` depth -860); sadece ufukta hafif sis. Zemindeki koyu `bulut_golgesi` lekelerini kaldır.
2. Kule yerlerini yeniden kur: yolun iki yanı ve dönemeç içleri; yoldan kopukları at; taban yola binmesin (en az ~170 birim). `kule_zemin` çukur gibi görünüyor → ince, taş döşeli, zemine oturan işaret.
3. Kale yolun ucuna otursun, kapısı yolun geldiği yöne baksın (gerekirse aynala); havada durmasın.
4. Kamera: oyun alanı üst/alt menüler arasına tam sığsın; düşmanlar üst çubuğun arkasından çıkmasın.
5. Kuleler ~%35 büyüsün, kahraman biraz küçülsün.
6. Kuleler hedefe dönsün (`_sag/_sol` çizimi varsa o, yoksa aynalama); mermiler namludan çıkıp düşmanın gövdesine gitsin.
7. Kahraman: dokunma alanı büyüsün, sürükleyerek yönlendirme.
8. Dünya haritası: iki parmakla yakınlaştırma.
→ Bitince 6. bölümü telefon boyutunda oynatıp önce/sonra görüntüsü gönder.
- Daha dik kamera açısı istendi: kodla mümkün değil (açı resme çizili); referanstaki derinlik bu açıdan geliyor, önerilmedi. Kullanıcı yine isterse 34 harita yeniden çizilir.
### B) 6 düzeltilmiş haritayı yerleştir (yukarıdaki araçlarla).
### C) Yükleme ekranı görsellerini yerleştir.
### D) Zorluk dengesi: yeni yollar eskiye göre %0–38 kısa (Fırtına Tepesi -38, Sonsuz -36, Şimşek Sırtı -34, Çanlı Manastır ve Kızıl Ay -30). `araclar/bolum_simulasyonu.js` ile gerçek dalgalar oynatılıp dalga hızı/sayısı ayarlanacak. Hedef: ilk denemede kolay geçilmesin, doğru yerleşimle geçilebilsin.
### E) Mağaza hazırlığı (%70 civarı olacağız)
- Kullanıcı hesapları açacak (cüzdanı yanında olunca): Apple Developer bireysel, yıllık 99 USD (Apple Developer uygulamasından, iki adımlı doğrulama, kimlikteki ad); Google Play kişisel, 25 USD. Google kişisel hesap: mağazaya çıkmadan önce **en az 12 testçi 14 gün kesintisiz kapalı test** (15+ Gmail topla, Android kullanıcıları).
- Sonra: Capacitor + Codemagic, TestFlight, Game Center/Play oturumu, ödeme (Apple/Google), reklam (AdMob), sıralama tabloları, ücretsiz plandaki seslerin Starter planla yeniden üretilmesi, mağaza sayfası, gizlilik politikası, yaş derecelendirmesi.

## Son yapılanlar (10 Aralık)
- Telefonda çökme: açılış belleği ~1.1 GB → 514 MB, savaş 874 → 712 MB (dönüş haritaları, canlı maskeler, mini oyun arka planları, harita önizlemeleri gerektiğinde yükleniyor; savaşta menü görselleri bırakılıyor).
- Brifing penceresi çakışmaları, dünya haritası yan yazı okunurluğu.
- Zafer ekranında sürekli HATA (#277…): `yt()` ses geçişi ölü sese yazıyordu → düzeltildi.
- Savaşı yeşil kayıp-doku kaplaması: `drawMap` başında `Va(this)` ile ışık/vinyet dokuları yeniden kuruluyor.


## Canlı video durumu (10 Ara akşamı)
- Taş Köprü (04, bölüm 6) oyunda. İlk sürüm bütün haritayı dalgalandırıyordu: yapay zekâ videoları sahnenin tamamını yavaşça "yüzdürüyor".
  Çözüm araclar/tablo_maske.py: video yalnız kare-kare HIZLI değişen yerde (akan su, şelale, ateş, bulut) görünür, gerisi keskin resim.
- V3 paketindeki diğer 27 video ölçüldü: hızlı akış alanı %0–0.7 (yalnız yüzme). Oyuna KONMADI. tablo_video.py artık bunları reddediyor (<%1.5).
- Video/maske adresleri TABLO_VIDEO nesnesinde düz yazılır (derleyici ?v= parmak izi ekler).
