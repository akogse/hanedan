# T20 mağaza uyumu kontrol listesi (Kol C)

Durum: TAMAM = depoda görüldü; EKSİK = depoda yok; DOĞRULA = derleme çıktısı/hesap gerekir, burada ölçülmedi. Mağaza kuralları bilgiden yazıldı; gönderimden önce güncel metinle karşılaştırılmalı.

## iOS
| madde | durum | not |
|---|---|---|
| PrivacyInfo.xcprivacy derlemeye eklenir | TAMAM / DOĞRULA | `codemagic.yaml` adımı hata olursa derlemeyi durdurmaz: kayıtta "PrivacyInfo eklendi" görülmeli. `onay_bekleyen.md`deki "eklenmedi" notu eski. |
| `NSPrivacyTracking=true` ama `NSPrivacyTrackingDomains` boş | DOĞRULA (risk) | Apple bunu yükleme sonrası uyarı/ret (ITMS-91064) sayabiliyor. Ya AdMob'un izleme alan adları yazılır ya da izleme beyanı SDK manifestine bırakılır. |
| SKAdNetworkItems (Info.plist) | EKSİK | AdMob'un yayımladığı liste `codemagic.yaml` Info.plist adımına eklenmeli (hat değişikliği, ayrı onay). Testi engellemez, reklam gelirini/ölçümünü etkiler. |
| ATT metni | TAMAM, yalnız İngilizce | Türkçe `InfoPlist.strings` yok. |
| ATT + UMP sırası, reddedilince kişiselleştirmesiz | TAMAM | `reklamBaslat`; gerileme `reklam_izin_sirasi`. |
| AB onayını sonradan değiştirme ("Gizlilik seçenekleri") | EKSİK | `showPrivacyOptionsForm` çağrısı yok; GDPR/UMP, gerekli olduğunda ayarlarda giriş ister. |
| Satın alımları geri yükle, koşullar, gizlilik bağlantısı | TAMAM | gerileme `magaza_sartlari`. |
| Rastgele ödül olasılıkları (3.1.1) | TAMAM | `gan.olasilik`. `magaza/yas_derecelendirme.md`deki "yapılacak" notu eski. |
| Şifreleme beyanı, UIScene, en düşük iOS 15 | TAMAM | gerileme `ios_*`. |
| Gerçek AdMob kimlikleri | EKSİK (yayın öncesi) | `ca-app-pub-3940256099942544...` deneme kimlikleri. |
| App Privacy formu, yaş derecesi | DOĞRULA | `magaza/veri_beyani.md`, `yas_derecelendirme.md`. Sentry raporundaki rastgele kurulum kimliği için "Identifiers, ilişkisiz" de işaretlenmeli mi, forma girerken karar verilmeli. |
| Hesap silme | Gerekmez | Hesap yok. |

## Android (android klasörü depoda yok; CI üretiyor)
| madde | durum | not |
|---|---|---|
| Hedef API | DOĞRULA | Capacitor 7 şablonu 35; Play'in 2026 şartının 36 olduğu biliniyor. AAB'de bakılmalı, gerekirse `targetSdkVersion` yükseltilir. |
| 16 KB sayfa boyutu | DOĞRULA | AAB içindeki `.so` dosyaları (AdMob ve eklentiler) `zipalign -c -P 16` ile denetlenmeli. |
| Edge-to-edge (Android 15+), geri tuşu | Geri tuşu TAMAM; edge-to-edge DOĞRULA | Cihaz/benzetici gerekir. |
| `com.google.android.gms.permission.AD_ID` ve Play beyanı | DOĞRULA | Birleşik manifestte bakılmalı. |
| Play Veri Güvenliği, içerik derecelendirme | DOĞRULA | Hesap gerekir. |

## Ortak
- Gizlilik metni beyanlarla aynı: TAMAM (analitik yalnız cihazda, metin değişmedi; bkz. `kapali_test.md`).
- Gizlilik ve destek adresi yayında mı: DOĞRULA.
- Çocuklara yönelik değil (13+): beyan formlarda da böyle seçilmeli.
