# Google Play kurulumu — Android hattı denetimi ve kullanıcı adımları (N165, 22 Ara 2026)

Yerelde Android derlemesi yapılmadı (SDK/lisans kullanıcıya ait). Aşağıdakiler yapılandırma okumasına ve resmî belgelere dayanır; ilk Codemagic derlemesinde doğrulanacak.

## 1. Denetim sonucu (yapılandırma)

| konu | bulgu | durum |
|---|---|---|
| İmzalı AAB | `android-aab` akışı `android_signing: hanedan_keystore` okuyor; `bundleRelease` sonrası `jarsigner` (CM_KEYSTORE_*) ile imzalıyor. İmza anahtarı depoda yok. | Doğru. `-sigalg SHA256withRSA -digestalg SHA-256` ve `jarsigner -verify` eklendi. |
| Hedef API | Capacitor 7 şablonu `compileSdk/targetSdk 35`. Play, **31 Ağu 2026'dan beri** yeni uygulama ve güncellemelerde **API 36** ister. Uygulama henüz yok = "yeni uygulama": 35 ile yükleme REDDEDİLİRDİ. | DÜZELTİLDİ: `codemagic.yaml` yalnız Android derlemesinde değerleri 36'ya, AGP'yi 8.13.0'a, Gradle'ı 8.14.3'e çekiyor (Capacitor 8 şablonunun değerleri); her adım `grep` ile doğrulanıyor, şablon değişirse derleme durur. iOS hattı Capacitor 7'de kaldı. |
| 16 KB sayfa | Projede kendi NDK kodu yok. AGP ≥ 8.5.1 olduğu için `.so` dosyaları 16 KB hizalı paketlenir (8.13.0 bunu sağlar). Eklentiler: AdMob 7.2.0 (play-services-ads 24.7.+, UMP 3.1.0), cordova-plugin-purchase 13.20.1 (Play Billing 9.0.0), Capacitor çekirdeği: hepsi Java/Kotlin. WebView sistemden gelir. Play kuralı: 1 Şub 2027'den beri 16 KB desteklemeyen güncellemeler yayımlanamaz. | Uyumlu görünüyor. Derleme sonunda AAB'deki `.so` dosyaları kayda yazılıyor (liste boşsa sorun yok). |
| Kenardan kenara (Android 15+) | Hedef 36'da kenardan kenara zorunlu, vazgeçilemez. Capacitor 7.6 `android.adjustMarginsForEdgeToEdge` seçeneğini taşıyor. | `capacitor.config.json` → `"force"`: WebView çubukların dışında kalır, oyun eskisi gibi siyah çerçeve içinde çizilir; oyun kodu `env(safe-area-*)` kullandığından çentikte de sorun beklenmez. |
| Büyük ekran (Android 16) | Hedef 36'da tablet/katlanır cihazlarda yön kilidi (`sensorLandscape`) yok sayılır. Oyunlar `appCategory=game` ile muaf. | Eklendi: `android:appCategory="game"` + geçici muafiyet `PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY`. (Muafiyet hedef 37'de geçersiz olacak.) |
| Geri tuşu | Hedef 36'da Android 16'da `onBackPressed` çağrılmaz (öngörülü geri). Oyun geri tuşunu `@capacitor/app` ile yakalıyor (rün seçimi, demo reklam katmanı kapatma). | **Telefonda denenecek** (aşağıda adım 12). Bozulursa manifestte `android:enableOnBackInvokedCallback="false"` geçici çözümü. |
| AdMob kimliği | Android `ADMOB_APP_ID` Google'ın deneme kimliği; `REKLAM_KIMLIK.deneme = true`. | Kapalı test için sorun değil; gerçek yayından önce gerçek AdMob kimlikleri şart (karar listesinde). |
| Play Billing | 9.0.0 (güncel). | Uygun. |

Kaynaklar (okuma 22 Ara 2026): developer.android.com/google/play/requirements/target-sdk ; developer.android.com/guide/practices/page-sizes ; developer.android.com/about/versions/16/behavior-changes-16 ; capacitorjs.com/docs/updating/8-0 (Capacitor 8: compileSdk/targetSdk 36, AGP 8.13.0, Gradle 8.14.3, minSdk 24) ; capacitorjs.com/docs/apis/system-bars.

**Risk (dürüst not):** Capacitor 7 çekirdeği + hedef 36 + AGP 8.13 birlikte ilk kez derleniyor; kütüphane tarafında nadir uyumsuzluk çıkabilir. Çıkarsa B planı: `package.json`'ı Capacitor 8'e (ve AdMob 9.x, in-app-review 9.x) çıkarmak. Bu iOS hattını da etkiler (Capacitor 8 iOS'ta Swift Package Manager varsayılan, Xcode 26+, `codemagic.yaml` iOS adımlarındaki Podfile düzeltmeleri yeniden yazılmalı) — ayrı iş, ancak ilk derleme düşerse.

## 2. Kullanıcının yapacağı adımlar (sırayla)

1. **Kimlik ve cihaz doğrulaması** (Play Console, hesap ayarları): ödünç Android'de Play Console uygulamasından cihaz doğrulaması. Bitmeden uygulama yayımlanmaz.
2. **Anahtar üret ve Codemagic'e yükle** (sır kimseye verilmez, depoya girmez): bilgisayarda `keytool -genkey -v -keystore hanedan.jks -keyalg RSA -keysize 2048 -validity 10000 -alias hanedan` (şifreleri not et, dosyayı yedekle: kaybolursa güncelleme imzalanamaz). Codemagic > Teams > Code signing identities > Android keystores > Upload; **Reference name = `hanedan_keystore`**, alias ve iki şifreyi gir.
3. **Play Console > Uygulama oluştur**: ad "Dynasty Siege: Kale Savunması", varsayılan dil Türkçe, **Oyun**, **Ücretsiz**, bildirimleri kabul et.
4. **Uygulama içeriği formları**: Gizlilik politikası URL'si (yer tutucu, site deposu yarın), Reklamlar = Evet, Hedef kitle = 13+ (çocuklara yönelik değil), Veri güvenliği ve Derecelendirme yanıtları `magaza/play_giris.md`'den.
5. **Kapalı test izi**: Test et > Kapalı test > Oluştur; tester listesi = Gmail adresleri (≥12; 14-15 topla); Play'in istediği 12 kişi 14 gün kuralı yalnız kişisel hesap içindir.
6. **Play uygulama imzalama**: ilk AAB yüklenirken "Play Uygulama İmzalama"yı seç (Google'ın yönetmesi); adım 2'deki anahtar **yükleme anahtarı** olur.
7. **Codemagic'te `android-aab` derlemesini başlat**; çıkan `app-release.aab`'yi (Artifacts) indir. Derleme kaydında "AAB'de yerel .so" satırına ve hata olmadığına bak; düşerse kaydı bana ver.
8. **AAB'yi kapalı test sürümüne yükle**, sürüm notu yaz (`magaza/play_testci_daveti.md` yanında kısa not), incelemeye gönder.
9. **Ürünler**: Para kazanma > Ürünler: `com.dynastysiege.p1..p4` (tüketilebilir), `.baslangic`, `.reklamsiz` (tek seferlik), `.muhur` (aylık abonelik, grup "muhur"). Kimlikler oyundaki ile birebir aynı olmalı.
10. **Test bağlantısını testçilere gönder** (`magaza/play_testci_daveti.md`).
11. 14 gün boyunca güncellemeler **aynı izden** gider; testçilerin ≥12'si 14 gün boyunca yüklü kalmalı.
12. İlk kurulumdan sonra telefonda: açılış, geri tuşu (rün seçimi ve reklam penceresini kapatıyor mu), ödüllü reklam (deneme reklamı gelir), yatay ekran, kenar boşlukları. Sorunu yaz, düzeltilir.

Not: kapalı test izinde yüklenen sürüm sonra üretim izine "yükseltilebilir"; 14 günlük sayaç bu yüzden oyunun son hâlini beklemeden başlatılır (N165).

## Android derleme doğrulaması (22 Ara)

İmzasız release AAB, GitHub Actions'ta (`android.yml`, `android-tetik-n173` dalına push ile tetiklenir; anahtar/secret yok). Rapor ve Gradle logunun sonu geçmişsiz `android-cikti-n173` dalındadır (`rapor.md`, `gradle_son.log`; AAB dışarı çıkmaz). Yamalar `codemagic.yaml` `android-aab` ile aynıdır.

**Koşular.** Run 50959668031 (ilk): derleme geçti (`BUILD SUCCESSFUL in 2m 29s`, 259 görev, uyumsuzluk/manifest birleşme hatası YOK); doğrulama adımı yalnız bilinçli boyut kapısında ve bir `sort|head` SIGPIPE hatasında düştü, workflow düzeltildi. Run 50960402853 (ikinci): tamamı yeşil, toplam ~4 dk 6 sn (derleme+doğrulama ~3 dk).

**Sonuç (ikinci koşu):**

| denetim | sonuç |
|---|---|
| package / sürüm | `com.dynastysiege`, versionName 1.0, versionCode = run numarası (Codemagic'te PROJECT_BUILD_NUMBER) |
| Hedef API | compileSdk 36, targetSdk 36, minSdk 23; AGP 8.13.0, Gradle 8.14.3 (Capacitor 7 + hedef 36 sorunsuz derlendi; B planı gerekmedi) |
| Eklentiler | Play Billing 9.0.0, play-services-ads 24.7.0, UMP 3.2.0, androidx.core 1.15.0: çakışma yok |
| 16 KB | AAB'de ve evrensel APK'da `.so` YOK (hepsi Java/Kotlin); `zipalign -c -P 16 -v 4` "Verification successful" |
| Kenardan kenara | `assets/capacitor.config.json` içinde `adjustMarginsForEdgeToEdge: force` pakete girdi |
| Android 16 | manifestte `appCategory=game` (aapt değeri 0), `PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY`, `sensorLandscape` (6) görüldü. Reklam etkinliğinde `enableOnBackInvokedCallback=false` SDK'dan geliyor; uygulama etkinliği için geri tuşu telefonda denenecek (adım 12) |
| İzinler | İlk koşuda 10 izin vardı; `FOREGROUND_SERVICE`, `ACCESS_ADSERVICES_ATTRIBUTION`, `ACCESS_ADSERVICES_TOPICS` manifestte `tools:node="remove"` ile atıldı (hem `android.yml` hem `codemagic.yaml`). Kalan 7: INTERNET, ACCESS_NETWORK_STATE, BILLING, AD_ID, ACCESS_ADSERVICES_AD_ID, WAKE_LOCK (WorkManager/reklam), uygulamaya özel DYNAMIC_RECEIVER izni. Kaldırılan izinlerin reklam SDK'sını bozmadığı telefonda doğrulanacak |
| Kaynak taraması | `aapt2 dump resources` hatasız; www 2444 dosya, APK'da 2447 varlık (3 fazlası Capacitor/Cordova), sıfır boyutlu dosya yok |

**BULGU: ilk AAB 775 MB (812 705 167 bayt) idi; çözüldü, aşağıdaki "Boyut" bölümüne bak.**

### Boyut (N173-H ikinci tur)

KARAR (çalışan): `public/assets` (KTX2 + webp görseller, 676 MB) Play Asset Delivery install-time paketine (`gorsel_paket`) alınır; temel modülde yalnız index.html, ses, video, kod kalır (69 MB, N174 hedefi <=150 MB tutuyor). Görsel kalite ve oyun kodu DEĞİŞMEZ. Gerekçe: Play'in güncel sınırları (support.google.com/googleplay/android-developer/answer/9859372, 22 Ara okuma): temel (base) modül 200 MB sıkıştırılmış indirme (N175 kararı; destek sayfası 500 MB'ı yalnız "tek feature modülü" için verir), asset pack 1,5 GB, modüller + install-time paketlerin toplamı 4 GB. Temel modül 69 MB ile sınırın çok altındayız. Play sınırı sorun değil; ASIL hedef kullanıcının koyduğu TOPLAM <= 150 MB (dar depolu cihazlar) ve o tutmuyor (toplam 745 MB, kurulumda tamamı iner).

| ölçü (MB, sıkıştırılmış, AAB içi) | önce | sonra |
|---|---|---|
| toplam AAB | 775 | 745 |
| temel modül | 775 | **69** (Play sınırı 200) |
| `gorsel_paket` (install-time) | yok | 676 (sınır 1500) |
| webm (mp4 kardeşi olan 26 dosya) | 29,3 | 0 (mağaza paketinde yalnız mp4) |

Nasıl: `araclar/android_pad.sh` (cap sync sonrası; `public/assets` klasörünü `android/gorsel_paket/src/main/assets/public/assets`e taşır, `com.android.asset-pack` modülü, `settings.gradle` + `assetPacks`), hem `android.yml` hem `codemagic.yaml` çağırır. Install-time paket uygulamayla kurulur, AssetManager'dan normal asset gibi okunur: Capacitor yerel sunucusu ve oyun kodu aynen çalışır. Doğrulama (run 50962876729, Pixel 5 / API 34 emülatörü, bundletool `--connected-device`): `pm path` çıktısında `split_gorsel_paket.apk` kurulu, uygulama açıldı, açılış ekranı ve ilk savaş (KTX2/webp arayüz, kahraman, harita) tam çizildi (run 50971567099 ve kontrol koşuları; `android-cikti-n173*` dalındaki `emu_*.png`), logcatte "Unable to open asset" yok. Kurulumda ~2 kat boş alan gerekir (install-time paket kuralı).

KTX2 / WebP kararı (ölçüm): oyun WebGL varken tablolardaki (`KTX`, `KTXT`) görselleri KTX2 olarak ister; webp yalnız WebGL'siz yedek yolda. Disk: tabloda 1105 giriş, KTX2 463,5 MB; diskte durup tabloda karşılığı olan webp 660 dosya / 69,3 MB. DENENDİ VE VAZGEÇİLDİ: bu 69 MB webp'yi mağaza paketinden atmak. Aynı görselleri oyun doğrudan webp yoluyla da ister (brf_zemin, efx_*, vurus_*, mermi_*, rakamlar_altin ... 20 dosya): ilk savaş koşusunda 1250 adet 404 + yeniden deneme döngüsü, savaş açılmadı (`araclar/www_hazirla.js` notuna yazıldı). Geri alındı; mp4 kardeşi olan webm'ler (29 MB) atılıyor, oyun mp4'ü önce dener; kalan www koşusunda (ilk10dk_olc benzeri, 200 sn) webm/webp 404 yok, savaş + HUD açıldı.

Yeniden sıkıştırma (ölçülmedi, gerek kalmadı): KTX2 şu an UASTC seviye 4, RDO 0 (N42 eşik kararı); ETC1S tek sayfada ~3,3 kat küçük (271 KB, UASTC 885 KB; N34) ama kalite düşer ve 1109 dosyalık yeniden kodlama + PSNR/SSIM turu yarım günlük Actions işidir. Boyut sınırı sorun olmadığından yapılmadı; yalnız mağaza indirme boyutu istenirse (745 MB, Wi-Fi uyarısı çıkar) açılır: `ktx_uret.yml` + `araclar/ktx_olcum.py` (PSNR >= 32, SSIM >= 0,975) ile ETC1S denemesi.

iOS: aynı `www_hazirla.js` besler (iOS hattı da `npm run www` kullanır), yani KTX2 ve WebP ikisi birden gider; webp atılamadığı için aynı israf kalır. www klasörü webm ayıklamadan sonra 750 MB, IPA da yaklaşık o boyutta olur (ses/video/KTX2 zaten sıkışık). App Store sınırı 4 GB; hücresel indirmede onay penceresi çıkar, başka kısıt yok. iOS'ta PAD karşılığı (On-Demand Resources) gerekmediği için yapılmadı; IPA boyutu Codemagic derlemesinde ölçülüp buraya yazılacak (bu turda iOS derlemesi yok).

Ek bulgu (emülatör ekran görüntüsünden): Capacitor `adjustMarginsForEdgeToEdge: force` ile WebView çubukların dışında kalır, şablon pencere zemini BEYAZ olduğundan sol kenarda (delik/çentik bölgesi) beyaz bant görüldü. `araclar/android_tema.sh`: `AppTheme.NoActionBar` pencere zemini, durum ve gezinme çubuğu siyah.

**Açık bulgu (oyun kodu, PAD ile ilgisiz): emülatörde ilk savaşta aralıklı "HATA #1: Cannot read properties of undefined (reading 'key')"** (`index.html` ~12407, N99 `TextureManager.get` denetim kancası: `r.key`, `r` undefined; çağıran Phaser `Video.loadURL → loadHandler`). Dört emülatör koşusu: kontrol (PAD yok, webm var) temiz; PAD + webm var HATALI; PAD + webm yok iki koşuda biri hatalı biri temiz (50971567099 temiz). Yani PAD'den ya da webm kaldırmadan bağımsız, zamanlamaya bağlı yarış (video dokusu sahne kapanırken). Önerilen düzeltme: kancada `r?.key` (belirtiyi örter; kök neden: video nesnesinin dokusu yok edilmişken `loadHandler` çağrılıyor, `Video` kaldırılırken `loadURL` iptal edilmeli). Gerçek cihazda sık görülürse mağaza öncesi kapatılmalı; bu turda dokunulmadı.

Yan dallar: `android-tetik-n173`, `-k` (kontrol: PAD ve webm ayıklama yok), `-w` (PAD var, webm ayıklama yok) tetikleri ve `android-cikti-n173`, `-k`, `-w` rapor dalları depoda bırakıldı; yeniden koşu için tetik dalına push yeterli, işi bitince `git push origin --delete android-tetik-n173 android-tetik-n173k android-tetik-n173w android-cikti-n173 android-cikti-n173k android-cikti-n173w`.
