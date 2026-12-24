# T30-2 — kayıt yedeği: kanıtlar ve düzeltme

## Kayıt nerede tutuluyordu
Kod kanıtı (kaynak/oyun.js `Us()` / `j()`): tüm ilerleme `localStorage["hanedan-kusatmasi-save-v1"]` içinde. `@capacitor/preferences` bağımlılığı vardı ama kodda HİÇ kullanılmıyordu.
Yani kayıt yalnız WebView localStorage'ındaydı.

## Platform bilgisi (kanıt düzeyi)
| platform | localStorage nerede | yedeğe girer mi | not |
|---|---|---|---|
| iOS (WKWebView) | uygulama kapsayıcısı, `Library/WebKit/...` | kural olarak iCloud yedeğine girer (Caches/tmp girmez); AMA iOS WebKit verisini depolama baskısında silebilir (Capacitor belgesi bu yüzden Preferences önerir) | kanıt: Capacitor belgesi + Apple yedek kuralları; cihazda doğrulanmadı |
| iOS (Preferences) | `UserDefaults` (`Library/Preferences/<paket>.plist`) | iCloud yedeğine girer, WebKit boşaltmasından etkilenmez | |
| Android | WebView verisi `app_webview/` (uygulama veri dizini), Preferences = `shared_prefs/CapacitorStorage.xml` | `android:allowBackup="true"` (Capacitor 7 şablonu AndroidManifest.xml dosyasında elle okundu); `fullBackupContent` / `dataExtractionRules` YOK → varsayılan kural: önbellek ve no_backup dışındaki her şey (shared_prefs dahil) yedeklenir | Android 12+ için `dataExtractionRules` verilmemiş = varsayılan tam yedek; kasıtlı bir dışlama yok |

## Düzeltme (yapıldı)
`Yedek` aynası (kaynak/oyun.js): her kayıtta (2 sn'de bir toplanır, sayfa gizlenirken hemen) kayıt ayrıca Capacitor Preferences'a `hk-kayit-yedek` anahtarıyla yazılır.
Açılışta localStorage'da kayıt YOKSA (silinmiş/boşaltılmış) Preferences'tan geri yüklenir ve sayfa bir kez yeniden yüklenir (döngü koruması: sessionStorage). Kayıt varsa dokunulmaz. Yalnız yerel uygulamada (Capacitor native) çalışır; web sürümü aynı kalır.
Bu yolla iOS'ta kayıt UserDefaults'a (iCloud yedeği, WebKit boşaltmasından bağımsız), Android'de SharedPreferences'a (otomatik yedek) da girer.

## Doğrulama
- Otomatik (araclar/yedek_denetimi.py, sahte Preferences): kayıt yedeğe yazılıyor; localStorage silinince açılışta geri yükleniyor (hazine 424242 geri geldi); geri yükleme döngüsü yok; taze kurulum ve web sürümü etkilenmiyor. Sonuç: GEÇTİ.
- **Android benzeticisinde doğrulandı (21 Ara 2026):** Android 15 (API 35) Google API x86_64, pixel_6, ekransız; hata-duzeltme dalından debug APK.
  1. Uygulama açıldı, oyun içinden tanınır kayıt yazıldı: altın 424242, yıldız {1:3, 2:2}. `shared_prefs/CapacitorStorage.xml` içinde `hk-kayit-yedek` görüldü.
  2. `bmgr transport com.android.localtransport/.LocalTransport` + `bmgr backupnow com.dynastysiege` → `result: Success` (~4,4 MB).
  3. `adb uninstall` → `adb install` (yeniden). Uygulama açılmadan `CapacitorStorage.xml` geri gelmişti.
  4. Açılışta oyun içinden okunan: `{"gold":424242,"yildiz":{"1":3,"2":2}}`. Açılış ekranı: T30_android_geri_yukleme.jpg.
  - Not: "Zorla durdur" yapılmış uygulama için Android yedek almıyor (`Backup is not allowed`); normal kullanımda (ana ekrana dönmüş) alıyor.
  - Ekran kaydı (90 sn, 47 MB) depoya konmadı; bilgisayarda `C:\Users\User\android-test\geri.mp4`.
  - Sınır: yerel yedek taşıyıcısıyla denendi; Google hesabındaki bulut yedeği ayrıca denenmedi.
- **CİHAZDA DOĞRULANACAK (kullanıcıya bağlı):** iPhone'da iCloud yedeği al → uygulamayı sil → yedekten geri yükle → ilerleme geliyor mu.
