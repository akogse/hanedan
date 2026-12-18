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
- **CİHAZDA DOĞRULANACAK:** (1) iPhone: iCloud yedeği al → uygulamayı sil → yedekten geri yükle → ilerleme geliyor mu. (2) Android: `adb shell bmgr backupnow com.dynastysiege` + kaldır + kur + `bmgr restore` (Android SDK/benzetici kurulumu onaylı, henüz kurulmadı; kurulunca ekran kaydıyla bu belgeye eklenecek).
