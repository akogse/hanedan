# Veri beyanı taslağı (App Store gizlilik etiketleri + Google Play Veri Güvenliği)

Kaynak: koddaki gerçek davranış (kaynak/oyun.js: `Rapor`, `Yedek`, AdMob/UMP/ATT). DSN ve gerçek AdMob kimlikleri gelince son kez doğrulanacak.
Gizlilik politikası sayfası (gizlilik.html) bu beyanla aynı metni söyler.

## Toplanan / gönderilen veri
| veri | nerede | ne zaman | kime | kullanım |
|---|---|---|---|---|
| Hata metni, yığın izi, oyun sürümü, dil, platform, rastgele kurulum kimliği | JS hata raporu (Sentry) | hata olursa; çevrimdışıysa kuyrukta bekler | Sentry (hata izleme hizmeti) | yalnız hata ayıklama |
| Yerel çökme (iOS/Android) | Apple/Google çökme raporları | kullanıcı paylaşımı açıksa | Apple / Google | yalnız hata ayıklama |
| Reklam kimliği, yaklaşık konum (IP'den) | AdMob SDK | reklam gösterilirken; ATT/UMP izni ile | Google AdMob | reklam gösterimi/ölçümü |
| Satın alma bilgisi | App Store / Play Billing | satın alınca | Apple / Google | satın alma doğrulama |

ToplanMAYAN: ad, e-posta, telefon, konum (GPS), kişi listesi, fotoğraf, ses kaydı, ekran kaydı/oturum tekrarı, kullanıcı hesabı, sağlık/finans verisi. Rapor olayında IP çıkarımı kapalıdır (`infer_ip: never`); hizmet tarafında "IP adreslerini saklama" ayarı da açılacaktır.

## Apple App Privacy (App Store Connect)
- **Data Used to Track You:** Identifiers → Device ID (reklam kimliği; yalnız kullanıcı ATT izni verirse). Amaç: Third-Party Advertising.
- **Data Not Linked to You:** Diagnostics → Crash Data (hata raporu). Amaç: App Functionality. İzleme yok.
- AdMob'un kendi beyanı (Product Interaction, Advertising Data, Coarse Location vb.) Google'ın AdMob/Apple gizlilik rehberine göre ayrıca işaretlenecek (kimlikler gelince).
- Uygulama düzeyi manifest: `magaza/PrivacyInfo.xcprivacy` (izleme + Device ID + Crash Data; UserDefaults erişimi CA92.1). Derleme hattına eklenmesi onay bekliyor (onay_bekleyen.md).

## Google Play Veri Güvenliği
- **Veri toplanıyor mu:** Evet. **Veri paylaşılıyor mu:** Evet (reklam kimliği Google AdMob ile).
- Toplanan türler: *Uygulama bilgileri ve performans → Çökme günlükleri, Teşhis* (Sentry; hizmet sağlayıcı olarak işler, paylaşım sayılmaz); *Cihaz veya diğer kimlikler → Reklam kimliği* (AdMob; reklam).
- Aktarım sırasında şifreleme: Evet (HTTPS). Veri silme isteği: hesap yok; ilerleme uygulamayı kaldırınca silinir, hata raporları anonim kurulum kimliğiyle tutulur (silme talebi e-posta ile).
- Çocuklara yönelik değil (13+).
