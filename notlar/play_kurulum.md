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
