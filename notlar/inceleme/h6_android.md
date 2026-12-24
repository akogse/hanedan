# H6 Android (yalniz belge/inceleme): codemagic.yaml `android-aab` hatti

## SAHNE OKUMASI
`android-aab` is akisi (codemagic.yaml 127-190) tek paket icin tutarli yazilmis: com.dynastysiege (capacitor.config.json), Capacitor ile `cap add android`, yatay kilit, AdMob manifest kimligi, oyun simgesi, siyah acilis, hedef API 36, AAB uretimi ve jarsigner ile imza. Eksikler cogunlukla "dogrulanmamis ve kullanici girdisi bekleyen" turden; kodda bariz hata yok. Onemli sey: bu hat bu depoda hic yerel kosulmadi, benzetici/emulator testi YAPILMADI (hicbir sey indirilmedi/kurulmadi, hesaba girilmedi, anahtar uretilmedi, SDK lisansi kabul edilmedi). Asagidakiler yalniz yaml ve ilgili dosyalarin okunmasindan.

## Hatta ne var (satir)
| Konu | Satir | Durum |
|---|---|---|
| Paket kimligi `com.dynastysiege` | capacitor.config.json:2 | dogru, iOS ile ayni |
| Imza girdisi `android_signing: hanedan_keystore` | 132-133 | Codemagic'te keystore tanimi KULLANICI islemi (1. liste) |
| Node 22, Java 21, linux_x2, 60 dk | 138-139, 128-130 | uygun |
| Android projesi her derlemede `cap add android` ile sifirdan | 147-148 | tum degisiklikler betikte (depoda `android/` yok) |
| `screenOrientation="sensorLandscape"` | 149 | calisir ama dogrulama yok (asagida B2) |
| AdMob APPLICATION_ID meta-data | 137, 151 | Google DENEME kimligi `ca-app-pub-3940256099942544~3347511713` |
| Simge, siyah acilis | 153-158 | `grep -q` korumali (154, 158) |
| versionCode = `$PROJECT_BUILD_NUMBER`, versionName "1.0" | 159 | sabit |
| targetSdk 36, AGP 8.13.0, Gradle 8.14.3, appCategory=game | 166-178 | her adim `grep ... || exit 1` ile korunmus |
| `./gradlew bundleRelease` + jarsigner SHA256withRSA | 182-186 | imza `CM_KEYSTORE_*` ortam degiskenleriyle (deger yazilmaz) |
| Artifact yalniz .aab | 189-190 | yayin (publishing) bolumu yok |

## Eksikler / riskler (dosya:satir)
B1. **`package-lock.json` yok** (depoda), `npm install` (144, iOS 29) her derlemede surumleri `^` araligindan cozer; AAB her koşuda farkli bagimlilik alabilir. Oneri: kilit dosyasi commit + `npm ci`. (Depo karari; kod D degil, kullanici onayi.)
B2. **Manifest duzenlemeleri dogrulanmiyor:** satir 149 (`<activity` icin sed) ve 151 (AdMob meta-data) sonrasi `grep -q ... || exit 1` yok; sablon degisirse sessiz gecer. Satir 149 manifestteki HER `<activity` etiketine yazar (sablonda tek, eklenti eklerse cogalir). Oneri: 154/158/167 gibi koruma ekle.
B3. **AdMob deneme kimligi** (137): gercek AdMob uygulama kimligi gelmeden yayin yapilamaz (kullanici girdisi). Reklam birimi kimlikleri kodda `REKLAM_KIMLIK.deneme` (kaynak/oyun.js ~14981-14983).
B4. **Surum sabit "1.0"** (159; iOS 114): package.json 0.9.0, mağaza surumu elle uc yerde. Oneri: tek kaynak (ornegin ortam degiskeni `HK_SURUM`).
B5. **Uyumluluk dogrulanmadi:** Capacitor 7 sablonuna AGP 8.13 / Gradle 8.14.3 / compileSdk 36 zorlaniyor (160-171); AdMob 7.2.0, in-app-review 7.1.0 ve cordova-plugin-purchase 13.20.1 eklentilerinin bu uc ile derlendigi hic kanitlanmadi (kayitta ilk Android calismasi gorulmeli). Hata cikarsa ilk bakilacak yer 165-171.
B6. **16 KB / AAB denetimi zayif:** satir 188 yalniz `.so` listeler ve yoksa "sorun yok" yazar; AdMob/Play servisleri `.so` getirebilir. Oneri: `bundletool validate` ve `zipalign -c -P 16` benzeri kontrol (kurulum gerektirir, burada yapilmadi).
B7. **Android 13+ reklam kimligi izni:** manifestte `com.google.android.gms.permission.AD_ID` acikca yok (sablon eklemiyor; Play Services reklam kutuphanesi kendisi ekleyebilir). Play Console "Reklam kimligi" beyani (magaza/play_giris.md:104 "Evet") ile birlikte derlenmis AAB manifestinden dogrulanmali.
B8. **`sentry` degisken grubu** (134-135): Codemagic'te "sentry" grubu yoksa derleme baslamaz; `SENTRY_DSN` yoksa raporlama sessizce kapali (www_hazirla.js). Kullanici: grup acilsin, DSN gizli girilsin.
B9. **Yayin hatti yok (bilincli: "yalniz derleme"):** AAB Play'e otomatik gitmiyor. Ileride `publishing.google_play` icin servis hesabi gerekir (2. liste).
B10. **Cikti artefakti:** mapping/imza ozeti yok; kucultme (R8) kapali oldugu surece gerekmez, acilirsa `mapping.txt` artifact'a eklenmeli.
B11. **Android davranis testleri YAPILMADI:** acilis, arka plana alma ve donus (WebView + ses + AdMob UMP penceresi), ekran dondurme/yon kilidi, kenardan kenara bosluklar, geri tusu, cagri/kilit sonrasi dönüs. Gerekli: Android emulatoru veya gercek cihaz; bunlarin hicbiri kurulmadi/kosulmadi. Benzetici ve cihaz testi kullanici/Codemagic tarafindan yapilacak; onerilen kontrol listesi H6-C'de.

## 1. Imza anahtari icin kullanicidan istenecekler (anahtari BEN URETMEDIM)
Hicbir gizli deger bu depoya yazilmaz.
1. **Karar:** Google **Play App Signing** kullanilacak mi (onerilen: evet). Evetse Codemagic'teki anahtar "yukleme anahtari" (upload key) olur, kaybolursa Play'den sifirlanabilir; hayirsa kayip anahtar = uygulama guncellenemez.
2. **Anahtar deposu (keystore) uretimi:** kullanici kendi makinesinde ya da Codemagic arayuzunde "Generate keystore" ile uretir (JKS/PKCS12). Alan degerleri kullanici belirler: anahtar deposu sifresi, anahtar takma adi (alias), anahtar sifresi, gecerlilik >= 25 yil, ad/organizasyon bilgisi (kisisel veri depoya yazilmaz).
3. **Codemagic'e yukleme:** Teams > Code signing identities > Android keystores > yukle, **referans adi `hanedan_keystore`** (yaml 133 ile ayni olmali).
4. **Yedek:** anahtar deposu + sifreler iki ayri guvenli yerde (parola yoneticisi + cevrimdisi kopya) saklanir; depoya/chat'e konmaz.
5. **Play Console:** uygulama olusturma, paket adi `com.dynastysiege`, Play App Signing kaydi, ilk yukleme (AAB elle ya da servis hesabi ile), kapali test (12+ kisi 14 gun, `magaza/play_testci_daveti.md`).
6. **Opsiyonel, otomatik yukleme icin:** Google Cloud servis hesabi JSON anahtari (Codemagic'e gizli degisken olarak) ve Play Console'da API erisimi; yalniz kullanici verir/ekler.
7. **AdMob:** gercek uygulama kimligi (Android) ve reklam birimi kimlikleri (yaml 137 ve oyun.js REKLAM_KIMLIK).
8. **Codemagic degiskenleri:** `sentry` grubu, `SENTRY_DSN` (gizli), istege bagli `SENTRY_ENV`.
9. **Satin alma urunleri:** Play Console'da uygulama ici urun/abonelik tanimlari (kimlikler `magaza/fiyatlar.md` ve oyun.js `MAGAZA`); lisans test hesaplari kullanici tarafinda.

## H6-C: Android el testi kontrol listesi (kullanici/CI icin, yapilmadi)
Soguk acilis siyah ekranda kalmiyor; yatay yon (sensorLandscape) iki yonde calisiyor; kenar bosluklari (kesik/notch) HUD'u kesmiyor; Ana ekrana donup 10 sn sonra donunce oyun kaldigi yerden devam (ses susmus/geri gelmis); gelen cagri/bildirim sonrasi; kilit ekrani sonrasi; geri tusu davranisi (menuye, cikis onayi); ilk acilista UMP/reklam izni penceresi (AB/TR); ilk satin alma sinamasi (lisans test hesabi); cok pencereli ve buyuk ekran (katlanabilir) davranisi.
