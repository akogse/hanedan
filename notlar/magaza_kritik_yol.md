# Mağaza kritik yolu (TASLAK) — Hanedan Kuşatması / Dynasty Siege

Hazırlayan: salt-okur analiz, 24 Ara 2026. Kopyalanacak yer: `notlar/magaza_kritik_yol.md`.
Kural: yalnız dosyalarda GÖRÜLEN yazıldı; çıkarım/tahmin `TAHMİN` ile etiketli. Anahtar, parola, kişisel veri yok.

Okunan kaynaklar: `origin/n270-avlu` (kod ve magaza/ notları burada; `origin/main` yalnız GOREVLER/nabız commit'leri taşıyor, `kaynak/gelir.js`, `sunucu/`, `magaza/uyum_listesi.md`, `araclar/ara_zemin_durumu.json` main'de YOK), `origin/main:GOREVLER.md` (N280-N317), `ANAYASA.md` §1/§7-§15, `PROJE_DURUMU.md`, `magaza/*`, `notlar/play_kurulum.md`, `notlar/play_kapali_test_esigi.md`, `codemagic.yaml`, `package.json`, `araclar/www_hazirla.js`, `kaynak/oyun.js` (TABLO, SEFER, Odeme, reklamBaslat).

Kullanıcı kararı N318 (bu taslağa işlendi): "çıkış sonrası" listesi YOK; oyuncunun görebileceği/hissedebileceği her kusur engelleyicidir; 9 haritayı kilitli bırakma seçeneği iptal, 32 bölümün hepsi resmiyle çıkacak.

---

## 0. Tek bakışta: asıl darboğazlar

1. 9 harita resmi (ChatGPT, harita başına TEK istem, sıralı): iş yalnız kullanıcının elinde ve günlük kotaya bağlı. Bunlar çıkmadan mağaza paketi DERLENEMEZ (bkz. 1.1, `www_hazirla.js` kapısı).
2. Mevcut 24 haritanın oyuncu gözüyle kapanışı (N315/N316 kusurları: kale avlu zemininde mi, düğme/HUD çakışması, küçük kale, çift sur).
3. Android: Play kişisel hesapta 12 testçi x 14 gün sayacı. Sayaç ilk AAB yüklenince başlar; en erken Android çıkışı = AAB yüklendiği gün + 14 gün + inceleme. Bu sayaç harita resimlerini beklemeden başlatılabilir ama kullanıcı kararı gerekir (bkz. 4.6).
4. Para kazanma zinciri kullanıcıda: Apple ücretli uygulama sözleşmesi/banka/vergi, App Store Connect ürünleri (IAP), gerçek AdMob birimleri ve UMP mesajı. Hiçbiri kodla çözülmez.
5. Boyut: kaynak ağaçta `assets/` 705 MB (ktx2 466 MB + webp 233 MB), `canli/` 70 MB, `ses/` 30 MB. 22 Ara notu: www 586 MB, AAB 775 MB "ENGELLEYİCİ" (N174), hedef <=250 MB ilk indirme (N185). Güncel ölçüm dosyada YOK (`notlar/inceleme/boyut.md` bulunamadı).

---

## 1. HARİTA / RESİM

### 1.1 Mağaza paketi kapısı (kanıt)
`araclar/www_hazirla.js` 6-13: `araclar/ara_zemin_durumu.json` içinde "düz ara zemin kullanan" tablo varsa www hazırlanmaz, `process.exit(1)` (yalnız `HK_ARA_ZEMIN_IZIN=1` ile aşılır). n270-avlu'daki liste 38 satır (kizilay, stage4_donus, 6, 7, 8, 10, 12, 13, 14, 15, 16, 99 ...); liste eski olabilir (TAHMİN: `harita_genislet.py --durum --yaz` ile güncellenmeli). Sonuç: ara zemin kalkmadan IPA/AAB çıkmaz; bu kapı doğru kapıdır, kapatılmamalı.

### 1.2 Madde listesi (sahip: inceleyen = istem/onay, çalışan = kod/bot/kontrol, kullanıcı = ChatGPT üretimi)

| # | Madde | Sahip | Süre | Kullanıcıdan gereken | Kanıt |
|---|---|---|---|---|---|
| H1 | 9 bekleyen harita: istemleri N303 boru hattına göre yeniden hazırla (aşağıda §3) | çalışan + inceleyen | 9 harita x 2-4 sa çalışan (TAHMİN), paralel 3 kolda 1-1,5 gün | yok | GOREVLER N303, N288 |
| H2 | 9 haritanın ChatGPT üretimi (harita başına 1 istem) | KULLANICI | harita başına ~10-15 dk (TAHMİN) + kota bekleme | 9 üretim, 9 teslim | N288, N284, ANAYASA 14b |
| H3 | 9 resmin bağlanması: yuva/yol/avlu maskesi, kale G, kapı geçidi, 3 ekran dolu kule karesi, bot 3 tohum | çalışan | harita başına 3-5 sa (TAHMİN) | yok | N303 (8 madde), N311 |
| H4 | Bağlanan her harita için bağımsız "göz" TEMİZ kararı | göz ajanı + inceleyen | harita başına 20-30 dk | kullanıcıya yalnız kararlar | N317 (1) |
| H5 | N316 taraması: BUGÜNKÜ kodla 33 haritanın 844x390 ve 1050x450 kareleri; (a) h06t/h06d/h14t kale dalga düğmesinin altında, (b) h05t/h09d kale HUD kenarında kesik, (c) h09t kale büyü düğmelerine yakın, (d) küçük kale/boş avlu: h03d h07t h07d h04d h02t h15t h16t | çalışan | 1 gün | kamera/kale çözümü yetmezse o haritanın resim istemine madde (üretim istemeden önce inceleyene) | N316 |
| H6 | N315: kale ayak izi boyalı avlu zemininin ortasına otursun (>=%90 içinde, avlu >=%60 dolu, köprü ucu-kapı <=20 br); h10t/h10d BAĞLANDI geri alındı; h04d, h11t, h15t'de de var mı bak | çalışan | 1-2 gün | yok | N315 |
| H7 | N310: "Dalgayı Başlat" sabit konumda; kale/avlu düğmeyle çakışmasın (h14t, h03d) | çalışan | 0,5 gün | yok | N310, N313 |
| H8 | h03d ve kızılay: n270-avlu TABLO'da `plakaBoyali` yok (h03d resmi eski kar resmine bağlı olabilir, N282) ; kızılay "Kızıl Ay" tanıtım bölümü, mağaza metinlerinde "34 harita" geçiyor | inceleyen | 0,5 gün karar | KARAR: kızılay mağaza paketinde mi? | `oyun.js` TABLO (stage3_donus, kizilay_tam), `magaza/metinler.md` ("34 ayrı savaş haritası") |
| H9 | Hava/gece/kış/fırtına varyantları ve canlı video (h99 dahil) bağlanan her yeni resimle tutarlı mı | çalışan | harita başına 1 sa | video üretimi gerekirse KULLANICI (ayrı istem, TAHMİN) | N311 (4); `canli/*_canli.mp4` yalnız 5-6 haritada |
| H10 | Kullanıcıya teslim biçimi: tek harita tek ZIP (`teslim/tek/<harita>.zip`), ZIP içinde `kontrol_raporu.md` (kol C aracı 8/8 yeşil) | çalışan | süreç | yok | N303, N306(a), N309 |

---

## 2. KOD / HATA / İLK 10 DAKİKA

| # | Madde | Sahip | Süre | Kullanıcıdan gereken | Kanıt |
|---|---|---|---|---|---|
| K1 | Demo reklam penceresi mağaza paketinde asla görünmesin (N165 raporu: `reklamIzle` `HanedanReklam` yoksa "(Demo...)" açar) | çalışan | 0,5 gün | yok | `notlar/play_kapali_test_esigi.md` #3; uyum_listesi "K" yazıyor (`reklam_demo_magazada_yok`) ama kontrol: iki belge çelişiyor, kodla doğrulanmalı |
| K2 | TR düğme-çerçeve taşması (son geçit TR 38 ihlal, EN 0) ve 39 punto altı satırlar; 667x375, 844x390, 1000x430'da yazı dökümü yeniden ölç | çalışan | 1-2 gün | yok | play_kapali_test_esigi #4, onay_bekleyen N105 |
| K3 | "Yeniden zar olasılıkları" ekranı: elmasla ganimet yeniden zarlama + parayla elmas = Apple 3.1.1/Play için olasılık gösterimi zorunlu | çalışan | kod: 0,5 gün | yok | `magaza/yas_derecelendirme.md`, uyum_listesi "K: m(gan.olasilik)" (doğrulanmalı: iki belge farklı diyor) |
| K4 | Sürüm tutarsızlığı: `package.json` 0.9.0 / oyun `SURUM` 0.9.0 / mağaza 1.0 (`codemagic.yaml` MARKETING_VERSION) | çalışan | 1 sa | yok | uyum_listesi, ortak 9 |
| K5 | Ayarlar'a "Gizlilik seçenekleri" girişi (UMP `showPrivacyOptionsForm`) — AB/UK onayını geri alma | çalışan | 0,5 gün | yok | uyum_listesi (E), `reklamBaslat` (oyun.js ~14673) çağrı yok |
| K6 | EULA/Koşullar bağlantısı: oyun Apple standart EULA'ya gidiyor; kosullar.html yok | çalışan + KULLANICI karar | 0,5 gün + metin onayı | yer tutucular (yayıncı adı/adres, hukuk, mahkeme) | oyun.js ~19245; `magaza/kosullar.md` `<YER TUTUCU>` |
| K7 | Gerçek AdMob kimlikleri: `REKLAM_KIMLIK.deneme=true`, Google deneme kimlikleri; `ADMOB_APP_ID` iki akışta deneme | çalışan (değiştirir) + KULLANICI (hesap) | 1 sa kod | AdMob hesabı + iOS/Android uygulama + ödüllü birim kimlikleri | oyun.js 14662-14666; `codemagic.yaml` vars |
| K8 | `DEMO_ODEME` yalnız web; mağaza paketinde `HK_ORTAM.dagitim` ile kapalı. IAP gerçek cihazda hiç denenmedi | çalışan + KULLANICI test | 1 sa + TestFlight turu | TestFlight'ta sandbox satın alma | oyun.js 14572-14574; play_kapali_test_esigi #9 |
| K9 | Sentry: DSN Codemagic `sentry` grubunda; panoda test olayı doğrulaması | KULLANICI/çalışan | 0,5 sa | pano kontrolü | onay_bekleyen N114 |
| K10 | Android'de HİÇ denenmedi: açılış, geri tuşu (hedef 36 öngörülü geri), kenardan kenara, ktx2 doku yolu, ses kilidi, ödüllü reklam | KULLANICI (cihaz) | 2-3 sa | Android telefon (TAHMİN: kullanıcının iPhone'u var; Android cihaz/benzetici belirsiz; "Android benzeticisi SDK kurulumu" bekliyor) | play_kapali_test_esigi #1,#2,#9,#10; onay_bekleyen |
| K11 | TestFlight geri bildirimleri: son kayıtlı olanlar N177 (zoom hissi), N84 (duraklat penceresi arka plan), N72/N69; hepsinin "kapandı" kanıtı derlemede aranmalı | inceleyen | 0,5 gün tarama | yeni TestFlight turunda iPhone denemesi | GOREVLER N177, N84, N72, N69 |
| K12 | 11 maddelik "utandırmayan eşik" ve `notlar/inceleme/acik_maddeler.md` (35+ madde, çoğu "iPhone/Android'de denenmedi") ANAYASA N318 ile engelleyici sayılır | çalışan + göz | 2-4 gün (TAHMİN) | telefon turları | play_kapali_test_esigi sonu |

---

## 3. ÖZEL BÖLÜM: 9 yeni resim bekleyen harita — ChatGPT üretim planı

### 3.1 Önce: bu 9 harita oyunun neresinde (SEFER tablosundan; seçim bölümlerinde yalnız seçilen yol oynanır ama hepsi hazır olmalı)

| harita | oyundaki yeri (kanıt: `oyun.js` `SEFER`) | not |
|---|---|---|
| h08t | 14. bölüm (ilk ziyaret) | ilk çağın son tanıtım haritası |
| h08d | 16. bölüm (`v:8`, "gerial") = 1. çağ finali | duvar bölümü; brifing 16 yerleşim kararı var (N112b) |
| h16d | 32. bölüm (`v:16`) = OYUN FİNALİ | en görünür; brifing 32 |
| h12t | 22. bölüm | |
| h05d | 11./12. bölüm (seçimli: h5 ya da h6) | |
| h09d | 19./20. bölüm (seçimli: h9 ya da h10) | N316(b): kale üst çubuğun altında kesik |
| h11d | 23./24. bölüm (seçimli: h11 ya da h12) | |
| h14d | 27./28. bölüm (seçimli: h13 ya da h14) | N316: h14t'de de düğme sorunu bilinen |
| h99 | `SONSUZ` (id 99, Sonsuz Kuşatma) | mağaza metni "Sonsuz Kuşatma"yı öne çıkarıyor (`magaza/metinler.md`); N283 "oyunda kullanılıyor mu?" sorusunun cevabı: evet |

TABLO durumu (n270-avlu `oyun.js` TABLO, betikle okundu): bu 9 haritada `plakaBoyali` YOK; h05d, h08d, h09d, h11d, h14d, h16d, h12t, h08t ve h99 ara zemin listesinde. Hepsinde `genis_resim` (3:2 genişletme) YOK; yalnız h01t-h04t'de var. Yani sorun yalnız "resim yeniden üretilmeli": plaka boyası, avlu, 3:2 genişleme birlikte eksik.

### 3.2 Neden mevcut istemler (11c2 / e_paketi) doğrudan gönderilemez
- `notlar/inceleme/paket11/11c2/gun*/s*/istem.md` (s8d, s9d, s11d, s14d, s16d) N186-N187 öncesi: avlu/kale hayaleti (N299), köprü ayağı rampası (N298), kale G sabit (N277), bant/HUD, G8h boşluk ve yuva yararlılığı (N189) YOK. Klasördeki `BEKLET.md`: "yuva yararlılık ... bitene kadar bu paketler ChatGPT'ye VERİLMEZ".
- `notlar/inceleme/e_paketi/{h08t_v1,h12t_v1,h14d_v2,stage5_donus,stage8_donus,stage8_tam,stage9_donus,stage11_donus,stage12_tam,stage14_donus,stage16_donus,stage99_tam}/istem.txt` yalnız kenar genişletme (E) istemleri; yuva/avlu düzeltmesi içermiyor. Kural N284: düzeltme ve genişletme AYRI üretim = 2 hak yanar; BİRLEŞİK tek istem şart.
- N288 (kalıcı kullanıcı kuralı): aynı harita iki kez üretilmez; üretim istenmeden önce o haritanın BÜTÜN ihtiyaçları kesin olmalı: yuva (N280), avlu/kale boyu (N277 G_max), bant ve HUD, G8h boşluk, kenar genişletme.
- N306(a): ZIP yalnız `n303_kontrol.py` 8/8 yeşilse çıkar, elle doldurulan rapor geçersiz.

### 3.3 Harita başına teslim paketi (tek ZIP içeriği; kaynak: N303, N309, 11c2 BENIOKU)
1. işaretli resim (kırmızı: kaldırılacak plaka; yeşil: doğru yer; mavi hayalet: sabit kale/avlu; turuncu: köprü rampası/F; sarı: avlu çizgisi — N306(b) turuncu yalnız F)
2. tek İngilizce istem (düzelt + 3:2 genişlet + avlu + plaka sayısı tam + "işaretler görünmesin" + kenar %8 şeridinde önemli detay olmasın)
3. şimdiki sahne, temiz düzen, ortak stil kesiti (taş halkalı plaka referansı: `ortak/s8t_stil_plaka_yol`)
4. `kontrol_raporu.md` (8 madde)
Kullanıcının harita başına adımı: (1) ZIP'i aç, (2) ChatGPT'ye dosyaları sırayla yükle + istemi yapıştır, (3) çıkan PNG'yi kontrol et (plaka sayısı, işaret görünmüyor), (4) PNG'yi teslim klasörüne koy/ilet. = 4 adım, ~10-15 dk (TAHMİN). Toplam 9 harita = 36 adım, ~2-2,5 saat çıplak işlem; kota yüzünden birkaç güne yayılır.
Kota: günlük sınırın sayısı dosyalarda YOK ("günlük kota", N284/ANAYASA §1 A2, "parça parça"). TAHMİN: günde 3-4 harita; 9 harita = 3 gün. Kullanıcıdan gerçek günlük sayıyı sormak gerekir.

### 3.4 Sıra (en geç kesinleşen ve en uzun aval zinciri olanlar önce)
Zincir: istem -> üretim -> bağlama -> avlu kilidi -> göz -> bot 3 tohum -> (varsa canlı video ZIP) -> varyant kontrolü. Üretim sonucu reddedilirse (ikinci hak) zincir baştan.

| sıra | harita | gerekçe | ön koşul (istemden ÖNCE kapanmalı) |
|---|---|---|---|
| 1 | h16d | oyun finali; en çok kusurun görüleceği yer; brifing 32 yerleşimi bağlı | yuva (N280), kale G_max (N277), brifing 32 alan bandı |
| 2 | h08d | 1. çağ finali (16. bölüm) | aynı + brifing 16 |
| 3 | h08t | 14. bölüm; h08d ile aynı çağ/ışık dili: iki harita birlikte tutarlı olsun diye ardışık istenmeli (TAHMİN) | yuva, G_max |
| 4 | h12t | 22. bölüm; yalnız yan şerit/plaka değil, 2. çağ girişi | yuva, G_max |
| 5 | h09d | N316(b): kale üst çubuk altında kesik. Bu YÜZDEN F/avlu konumu istemde baştan düzeltilmeli, sonradan 2. hak olmasın | bant/HUD kuralı, G8h |
| 6 | h14d | h14t'deki dalga düğmesi çakışması (N310) tekrarlanmasın | N310 sabit düğme konumu kodu |
| 7 | h11d | | yuva, G_max |
| 8 | h05d | | yuva, G_max |
| 9 | h99 | Sonsuz mod; bölüm değil, yine de oyuncu görür; `stage99_tam` istemi `teslim/e_paketi_v2/kullanici/18_harita99_tam/istem.txt` | N280 sonucu |

"Erken istenmesi gerekenler": 1) h16d/h08d/h08t/h12t (hepsinde 2. çağ geçişi ve finaller; bağlama + göz + varyant en uzun). 2) h09d (bilinen HUD kesiği, ön koşulu kodla çözülmeli: N316(a)(b) kamera/kale çözümü H5 ile BİRLİKTE yapılmalı). Resim istenen her harita için önce N316/N315 kod çözümü kapanmış olmalı; kapanmazsa resim yeniden istenir (2. hak).

### 3.5 Üç seçenek (karar kullanıcıya; N318 sonrası A iptal)
- (A) Kilitli/"yakında": İPTAL (kullanıcı kararı N318). Not (bilgi): teknik olarak da zordu; `SEFER` zincirinde h08d (16. bölüm) ve h16d (32. bölüm) final kapılar olduğundan bu bölümler kilitlenince kampanya 13. bölümden sonra biterdi (`oyun.js` SEFER 14, 16, 22, 32 bu haritalarda). `playable:!1` ve `comingSoon` mekanizması var (oyun.js 13060, 15051) ama yalnız 3. çağ için.
- (B) Resim şart: ÖNERİLEN ve tek yol. 9 üretim (harita başına 1) + gerekirse videolar (ayrı). Süre: kota/gün bilinmiyor; TAHMİN 3-4 gün üretim + paralel bağlama; ilk resimden son bağlanmaya +1 gün. Risk: bir üretim reddedilirse +1 hak (N288 yasaklıyor; bu yüzden §3.2 ön koşulları şart).
- (C) Eski resimle çıkış: kullanıcı kabul etmiyor (yan şerit, soluk plaka); ayrıca `www_hazirla.js` kapısı derlemeyi durdurur. Önerilmez.
- (D) Kısmi (ör. önce 5 harita çıksın): N318 ile çelişiyor; yalnız TestFlight iç testi için geçici kullanım (mağaza gönderimi değil) mantıklı olabilir: kullanıcı kararı.

Net öneri (karar vermeden): (B), sıra §3.4, harita başına istem ancak §3.2 ön koşulları yeşilken; üretim sırasında bağlama kolu aynı gün çalışsın.

### 3.6 Paralel çalışma düzeni (hızlanma = tekrar işi yok, kontrol atlama yok)
- Kol A (inceleyen/resim): §3.3 paketlerini sırayla çıkarır; her ZIP için önce bağımsız göz "istem+işaretli resim" doğrulaması (işaret çakışması, plaka sayısı, kenar %8). 
- Kol B (kroki/bot): yuva N280, G8h, bot 3 tohum; resim gelince yeniden ölçüm.
- Kol C (kod/kontrol): n303_kontrol.py 8/8, avlu_kilit (N315 kuralı), H5-H7 kamera/düğme çözümü, K1-K6.
- Göz ajanı (N317): işi yapan koldan bağımsız yeni oturum; 844x390 + 1050x450, kale 3x kırpma; "TEMİZ" demeden BAĞLANDI yok. Kontrol listesi N317'de.
- Bellek: N304/N305 ölçülmüş sınır; ağır tarayıcı işleri sırayla (kullanıcı RAM sıkışık).

---

## 4. MAĞAZA HAZIRLIĞI, HESAP, ÖDEME (çoğu kullanıcı)

### 4.1 Apple (hesap hazır; App ID, uygulama kaydı var — `PROJE_DURUMU.md` "Mağaza (16 Ara)")
| # | Madde | Sahip | Süre | Kullanıcıdan gereken | Kanıt |
|---|---|---|---|---|---|
| A1 | Ücretli uygulama sözleşmesi + banka + vergi (IAP ve ücretli satış için) | KULLANICI | 1 sa form + onay süresi (TAHMİN 1-3 gün) | banka (IBAN), vergi bilgisi; Claude YAZMAZ | PROJE_DURUMU 87; GOREVLER N54: "Apple banka/vergi adımlarında" (güncel durum dosyada YOK, sorulmalı) |
| A2 | AB trader status (DSA; yayıncı adres/telefon/e-posta herkese açık görünür) | KULLANICI | 0,5 sa | kararlar: ticari adres | PROJE_DURUMU 87 |
| A3 | IAP ürünleri App Store Connect'te: `com.dynastysiege.p1..p4` (tüketilebilir), `.baslangic`, `.reklamsiz` (tek seferlik), `.muhur` (aylık abonelik) + abonelik grubu + yerelleştirme + fiyat basamakları (`magaza/fiyatlar.md`, öneri: baslangic 2,99; p1 4,99; p2 9,99; p3 19,99; p4 39,99; reklamsiz 6,99; muhur 4,99 USD) | KULLANICI (çalışan metin/çizelge hazırlar) | 2-3 sa | fiyat onayı (fiyatlar.md "ÖNERİ, doğrulanmadı") | oyun.js 14582 kimlikler; play_kurulum §2 madde 9 |
| A4 | Ürünler için inceleme ekran görüntüsü ve notu (TAHMİN: Apple her IAP için ister; repoda kanıt yok) | çalışan hazırlar, KULLANICI yükler | 1 sa | - | TAHMİN |
| A5 | Ekran görüntüleri: 6,5" ve 6,9" TR+EN 8'er adet VAR (`notlar/magaza_goruntuleri/`) ama A3 kilidi sonrası yeniden çekilecek; iPad desteği açıksa (Info.plist `~ipad` yönleri yazılı) 13" iPad görüntüleri YOK (TAHMİN: cihaz ailesi 1,2 Capacitor varsayılanı) | çalışan | 0,5 gün + 9 harita sonrası | yok | uyum_listesi (Ortak); codemagic.yaml |
| A6 | Metinler TR/EN (ad, alt başlık, anahtar kelime, açıklama) HAZIR; Türkçe yerelleştirme girişi ve açıklamanın yalnız "oyunda olan"ı söylemesi (kozmetik/ferman yok) | KULLANICI girer | 1 sa | - | `magaza/metinler.md`, play_giris §3-4 |
| A7 | Yaş derecelendirme anketi (beklenen 9+, "rastgele ödül: evet") | KULLANICI | 0,5 sa | - | `magaza/yas_derecelendirme.md` |
| A8 | App Privacy etiketleri: kodla uyumlu cevaplar; xcprivacy eksikleri (Sentry kurulum kimliği, AdMob Coarse Location/Product Interaction, `NSPrivacyTrackingDomains` boş) | çalışan düzeltir, KULLANICI formu girer | 2 sa | - | uyum_listesi "Veri beyanı tutarsızlıkları" 4 |
| A9 | PrivacyInfo.xcprivacy derlemeye girdi mi (adım hata olursa derleme DURMAZ, yalnız uyarı) — derleme kaydında "PrivacyInfo eklendi" görülmeli | çalışan | 1 derleme | Codemagic kaydı | codemagic.yaml "Gizlilik bildirimi" adımı; ITMS-91064 riski |
| A10 | ATT: `NSUserTrackingUsageDescription` yalnız İngilizce; Türkçe `InfoPlist.strings` yok | çalışan | 1 sa | - | uyum_listesi ATT satırı |
| A11 | SKAdNetworkItems `Info.plist`'e yok | çalışan | 1 sa | - | uyum_listesi (test engellemez, gelir ölçümünü etkiler) |
| A12 | Yeni TestFlight derlemesi (Codemagic, `submit_to_testflight: false` => manuel dağıt) + son kullanıcı telefon turu | KULLANICI tetikler/dener | derleme ~30-60 dk (TAHMİN; `max_build_duration 60`) | iPhone | codemagic.yaml; GOREVLER N66 |
| A13 | İnceleme gönderimi; Apple inceleme süresi TAHMİN 1-3 gün, ret riski: demo yazısı, yarım özellik, abonelik ekranı, hesap silme (hesap yok: gerekmez) | KULLANICI gönderir | 1-3 gün (TAHMİN) | - | ANAYASA §9 |

### 4.2 Google Play (hesap durumu dosyada: "Google Play hesabı henüz yok" — GOREVLER N54, PROJE_DURUMU 68; güncel durum doğrulanamadı)
| # | Madde | Sahip | Süre | Kullanıcıdan gereken | Kanıt |
|---|---|---|---|---|---|
| G1 | Play Console hesabı (kişisel, 25 USD) + kimlik ve Android cihaz doğrulaması | KULLANICI | 1 sa + onay (TAHMİN 1-3 gün) | 25 USD, kimlik, Android telefon | play_kurulum §2.1; PROJE_DURUMU 68 |
| G2 | Android imza (yükleme) anahtarı: kullanıcı üretir (`keytool`), Codemagic'e `hanedan_keystore` adıyla yükler; yedek şart (kaybolursa güncelleme imzalanamaz). Claude/çalışan ÜRETMEZ | KULLANICI | 0,5 sa | anahtar + şifre notu | play_kurulum §2.2; codemagic.yaml android_signing |
| G3 | AAB derlemesi ilk kez: Capacitor 7 + targetSdk 36 + AGP 8.13 birlikte hiç derlenmedi (risk notu "B planı: Capacitor 8") | çalışan | 1-2 derleme + olası düzeltme 0,5-1 gün | Codemagic tetikleme | play_kurulum §1 risk; K11 |
| G4 | AAB'de doğrulama: `aapt dump permissions`, targetSdk 36, `zipalign -c -P 16` | çalışan | 1 sa | - | uyum_listesi Play |
| G5 | Boyut: base module sınırı 200 MB (N175: resmi); güncel AAB boyutu ölçülmedi | çalışan | bkz. §5 | - | N174, N175, N185 |
| G6 | Uygulama içeriği formları: gizlilik URL, reklam=evet, hedef kitle 13+, Data Safety (play_giris §5), IARC (§6) | KULLANICI girer | 2 sa | gizlilik sayfası URL'si | play_giris §5-§7 |
| G7 | Ürünler: aynı kimlikler (`p1..p4`, `baslangic`, `reklamsiz`, `muhur`) | KULLANICI | 1-2 sa | fiyat onayı | play_kurulum §2.9 |
| G8 | Kapalı test: >=12 testçi (14-15 davet), 14 gün kesintisiz yüklü; testçi daveti metni hazır | KULLANICI (testçi bulma) | 14 gün SAYAÇ + toplama süresi (TAHMİN 1-5 gün) | 14-15 Android kullanıcısı Gmail adresi | `magaza/play_testci_daveti.md`, play_kapali_test_esigi |
| G9 | Üretim erişimi başvurusu + inceleme | KULLANICI | TAHMİN 1-7 gün | - | ANAYASA §12 aşamalı yayın %10->50->100 |
| G10 | Gerçek cihazda ödüllü reklam + faturalama (lisans testçisi) | KULLANICI | 1-2 sa | Android cihaz | play_kapali_test_esigi #9 |

Android toplam (kritik yol): hesap onayı + AAB + 14 gün + üretim başvurusu + inceleme ≈ en erken 3 hafta, TAHMİN.

### 4.3 Gizlilik, destek, şartlar sitesi (iki mağaza için URL zorunlu)
| # | Madde | Sahip | Süre | Kanıt |
|---|---|---|---|---|
| S1 | Küçük açık site deposu `dynastysiege` (GitHub Pages): `gizlilik.html` (TR/EN), `kosullar.html`, destek sayfası/e-posta, ana sayfa | çalışan hazırlar, KULLANICI depoyu açıp Pages'i açar | 0,5 gün | ANAYASA §15-1; play_giris §1 (yer tutucu) |
| S2 | Sıra: önce site -> mağaza formlarındaki URL ve oyun içi URL (oyun.js ~19246) güncellenir -> SONRA `hanedan` gizliye alınır (yoksa gizlilik URL'si kırılır); gizliye almadan önce geçmişte sır taraması | KULLANICI karar + çalışan tarama | 0,5 gün | ANAYASA §15-1, §8 |
| S3 | `gizlilik.html` yayındaki eski hâli kodla uyumsuz (UMP/Türkiye ifadesi, cihaz sayaçları, Sentry etiketleri, saklama, yasal dayanak, haklar, yurt dışı aktarım, veri sorumlusu) -> `magaza/gizlilik.md` yeni metin yayınlanmalı | çalışan | 0,5 gün | uyum_listesi tutarsızlık 5 |
| S4 | Kullanım koşulları metni: kullanıcı onaylar (yayıncı adı/adres, hukuk, mahkeme) | KULLANICI | 0,5 sa | ANAYASA §15-3; kosullar.md |
| S5 | Veri beyanı tutarsızlık 1-9 kapatılması (Data Safety, App Privacy, xcprivacy, gizlilik.md aynı anda) | çalışan | 0,5 gün | uyum_listesi |
| S6 | Marka araması (Dynasty Siege / Hanedan Kuşatması) resmî sorgu yapılmadı | KULLANICI/inceleyen | 1-2 sa | `magaza/marka.md`, uyum_listesi (CI) |
| S7 | Lisanslar: yazı tipleri, ElevenLabs ticari koşul, ChatGPT görsel ticari kullanım doğrulamaları | KULLANICI doğrular | 1 sa | `lisanslar.md` (kullanıcı doğrulamaları orada) |

### 4.4 Reklam / gelir (para kazanmanın kendisi)
| # | Madde | Sahip | Süre | Kullanıcıdan gereken | Kanıt |
|---|---|---|---|---|---|
| R1 | AdMob hesabı + iOS ve Android uygulaması + ödüllü birimler -> `REKLAM_KIMLIK` ve `ADMOB_APP_ID` (iki akış) | KULLANICI hesap, çalışan koda yazar | 1 sa + onay (TAHMİN) | hesap, ödeme/PIN doğrulaması (TAHMİN: AdMob ödeme için adres PIN doğrulaması ister, günler sürebilir) | oyun.js 14662; codemagic vars |
| R2 | AdMob Gizlilik ve mesajlaşma: UMP (AB/UK) onay mesajı oluşturulup yayınlanmalı; yoksa form çıkmaz | KULLANICI | 0,5 sa | AdMob panosu | `reklamBaslat` `requestConsentInfo` |
| R3 | `app-ads.txt` (TAHMİN: geliştirici web sitesi gerekir, S1 sitesi karşılar) | çalışan/KULLANICI | 0,5 sa | - | TAHMİN |
| R4 | IAP gerçek akış doğrulaması (restore dahil): "Satın alımları geri yükle" var (`Odeme.geriYukle`) | KULLANICI | TestFlight turunda | iPhone sandbox hesabı | oyun.js 14611 |
| R5 | Sunucu doğrulamasız IAP (kayıtlar cihazda doğrulanır): sahte alım riski; mağaza gerekliliği değil. Karar: kabul mü, sunucu doğrulaması mı | KULLANICI karar | - | oyun.js 14576 yorumu "sunucu yok" |
| R6 | Analitik yalnız cihazda (gönderilmez): ödeme oranı/D1/D7 ölçümü olmayacak; mağaza panolarına (App Store Connect/Play) güvenilir | KULLANICI karar | - | `kaynak/analitik.js` başlığı, play_giris §5 |

### 4.5 Hesap/ödeme özeti (kullanıcıdan gereken, para)
Apple 99 USD (yapılmış), Google 25 USD (yapılacak), Codemagic dakika limiti (TAHMİN: ücretsiz katmanda aylık dakika sınırı var; iOS mac_mini_m2 derlemesi pahalı, derleme sayısını azalt), Sentry (ücretsiz, hesap açıldı), AdMob (ücretsiz). Yeni ücretli servis ÖNERİLMİYOR (ANAYASA 14b).

### 4.6 Karar: Play sayacını resimleri beklemeden başlatmak
`play_kurulum.md` son not: kapalı test sürümü sonra üretime yükseltilebilir; 14 günlük sayaç oyunun son hâlini beklemeden başlatılır. Engel: `www_hazirla.js` ara zemin kapısı (`HK_ARA_ZEMIN_IZIN=1` gerekir) ve eski resimli bölümler testçilere görünür. Seçenek: arkadaş/tanıdık testçilerle erken sayaç (kayıp: onların ilk izlenimi; kazanç: ~2 hafta); ya da resimler bitince başlat (kayıp: Android çıkışı 14 gün geç). Karar kullanıcıda; N318 "ilk izlenim" kuralıyla çelişmesin diye testçilere "geliştirme sürümü" notu yazılır.

---

## 5. BOYUT / PERFORMANS
| # | Madde | Sahip | Süre | Kanıt |
|---|---|---|---|---|
| B1 | Güncel www boyutu ölçümü ve kategori dökümü (`notlar/inceleme/boyut.md` yok): hedef ilk indirme <=250 MB, toplam <=350 MB | çalışan | 0,5 gün | N185 |
| B2 | Aynı doku iki biçimde (ktx2+webp) gemiye binmesin; KTX2'si olanın webp'i paketten çıksın; webp yalnız KTX2'si olmayanlara | çalışan | 1-2 gün (TAHMİN) | N174 (a). Ağaçta 1109 ktx2 + 1045 webp var (`git ls-tree`) |
| B3 | 9 yeni harita eklenince boyut yeniden: yeni 3:2 resimlerin (3072x2048) saklama ölçüsü ekranda gereken kadar | çalışan | harita başına 0,5 sa | N185 |
| B4 | Play: temel modül 200 MB sınırı; aşarsa Play Asset Delivery (N185: oyuncuya indirme/hata ekranı olmasın kuralı) -> install-time asset pack | çalışan | 1-3 gün (TAHMİN) | N175, N185 |
| B5 | iOS: IPA boyutu ve hücresel indirme sınırı (TAHMİN: 200 MB üstü uyarı çıkar) | çalışan | ölçüm 1 derleme | TAHMİN |
| B6 | Bellek: açılış <=200 MB, savaş bütçesi cihaz sınıfına göre; 9 yeni büyük harita sonrası yeniden ölçüm (iPhone 14 savaş 323 MB, Galaxy J 242 MB benzetim) | çalışan | 0,5 gün | play_kapali_test_esigi #2; KALITE_STANDARDI |
| B7 | FPS: kasma kuralı "ölçmeden düzeldi denmez"; yeni resimlerle 16/32/99'da p99 kareler | çalışan | 0,5 gün | GOREVLER G27 (4x CPU p99 10-12 FPS) |

---

## 6. EN HIZLI SIRA (paralel şerit)

Gün 0 (hemen, birbirine bağlı değil):
- KULLANICI: Play Console hesabı + cihaz doğrulama (G1) | Apple banka/vergi durumu (A1) | AdMob hesabı (R1, R2) | imza anahtarı üretimi (G2) | site deposu `dynastysiege` açma (S1) | Android testçi listesi toplama (G8).
- Çalışan kol C: K1 demo reklam, K4 sürüm, K5/K6, S1/S3/S5 site+metin, B1 ölçüm, A9/A10/A11 plist düzeltmeleri, H5-H7 kamera/düğme/avlu kilidi.
- Çalışan kol A+B: §3.2 ön koşulları (yuva N280, G_max, G8h, bant/HUD) h16d, h08d, h08t, h12t için; ZIP'ler.
Gün 1-4: kullanıcı harita üretimleri (kota kadar), her biri geldikçe bağlama + göz + bot (aynı gün).
Gün 3-5: 9 harita bağlı; N316 33 harita taraması tekrar; ara zemin listesi güncellenir -> www kapısı yeşil.
Gün 5-6: AAB + IPA derlemeleri (G3, A12), boyut (B2-B5), ekran görüntüleri yeniden (A5), TestFlight turu + Android turu (K10).
Gün 6-7: App Store gönderimi (A13). Play: AAB yükle, 14 gün sayacı (G8), sonra üretim.
(Süreler TAHMİN; kısıt: ChatGPT günlük kotası ve Android 14 gün.)

Hızlandıran, tekrar işi çıkarmayan kurallar (dosyada var): bir harita bir istem (N288); 8 madde yeşil olmadan ZIP yok (N303/N306); ara kontrol 1:1 kırpma ve sahne okuması (ANAYASA 0); bağımsız göz TEMİZ demeden BAĞLANDI yok (N317).

---

## 7. Kullanıcıdan gereken, tek liste (eylem sırası)
1. Karar: Play sayacı erken mi başlasın (4.6).
2. Gerçek günlük ChatGPT üretim sayısını söylemek (kota planı için).
3. 9 harita üretimi (sıra 3.4), her biri 4 adım.
4. Google Play hesabı + 25 USD + cihaz doğrulama; imza anahtarı (kendi üretmeli, yedekli).
5. Apple banka/vergi/trader formları; IAP ürün girişi; fiyat onayı.
6. AdMob hesabı + UMP mesajı.
7. Site deposu + Pages; kosullar metni onayı; sonra depoyu gizliye alma kararı.
8. 14-15 Android testçi Gmail'i; Android cihazda tur.
9. TestFlight turları (iPhone) ve "kızılay mağaza paketinde mi" kararı (H8).

---

## 8. Doğrulanamayanlar / dürüstlük notu
- `origin/main` dalı eski dosya ağacı: kod ve mağaza belgeleri `origin/n270-avlu`'dan okundu; n270-avlu'nun 784 commit'i main'de yok (git sayımı); güncel 3 bağlı harita (h10t/h10d/h04d) geri alındı (N315).
- TABLO tablosu n270-avlu'dan; 24 Ara 02:30-03:20 arası main commit'leri (N311-N317) sonrası bağlamalar farklı olabilir.
- Play/Apple kural ve süre bilgileri dosyadaki notlardan; resmî metinler yeniden okunmadı (uyum_listesi "gönderimden önce güncel metinle karşılaştırılmalı").
- Apple banka/vergi, Play hesabı, AdMob hesabı güncel durumları dosyada eski tarihli (16-18 Ara); kullanıcıya sorulmalı.
- Kullanıcının günlük ChatGPT kotası ve video üretim gereksinimi dosyada sayısal YOK.
