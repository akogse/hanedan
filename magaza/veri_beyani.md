# Veri beyanı taslağı (App Store gizlilik etiketleri + Google Play Veri Güvenliği)

Kaynak: koddaki gerçek davranış (kaynak/oyun.js: `Rapor`, `Yedek`, AdMob/UMP/ATT). DSN ve gerçek AdMob kimlikleri gelince son kez doğrulanacak.
Gizlilik politikası sayfası (gizlilik.html) bu beyanla aynı metni söyler.

## Toplanan / gönderilen veri
| veri | nerede | ne zaman | kime | kullanım |
|---|---|---|---|---|
| Hata metni, yığın izi, oyun sürümü, dil, platform, rastgele kurulum kimliği | JS hata raporu (Sentry) | hata olursa; çevrimdışıysa kuyrukta bekler | Sentry (hata izleme hizmeti) | yalnız hata ayıklama |
| Yerel çökme (iOS/Android) | Apple/Google çökme raporları | kullanıcı paylaşımı açıksa | Apple / Google | yalnız hata ayıklama |
| Reklam kimliği, yaklaşık konum (IP'den) | AdMob SDK | reklam gösterilirken; ATT/UMP izni ile | Google AdMob | reklam gösterimi/ölçümü |
| Rastgele oyuncu kimliği, hazır sözcüklerden kurulan takma ad ve arma, lig/düello/ittifak puanları, takım gücü | Lig, düello, ittifak (`lig.js`, `ittifak.js`) | çevrimiçi etkinlik açılınca | Google Firebase (Firestore, AB: europe-west1) | sıralama, eşleştirme, ödül |
| Apple'ın oyuna özel kullanıcı kimliği (e-posta ve ad İSTENMEZ) | Apple ile giriş (`hesap.js`) | yalnız oyuncu isterse | Apple, Firebase Authentication | kaydı buluta bağlama |
| Google kimliği, e-posta, ad, profil resmi bağlantısı | Google ile giriş (`hesap.js`, Android) | yalnız oyuncu isterse | Firebase Authentication | kaydı buluta bağlama |
| Oyun ilerlemesi (kayıt dosyası) | Bulut kayıt (`hesap.js`) | yalnız giriş yapan oyuncuda | Firestore | başka cihazda sürdürme |
| Satın alma bilgisi | App Store / Play Billing | satın alınca | Apple / Google | satın alma doğrulama |

ToplanMAYAN (Android'de Google ile giriş yapanların adı ve e-postası dışında): ad, e-posta, telefon, konum (GPS), kişi listesi, fotoğraf, ses kaydı, ekran kaydı/oturum tekrarı, serbest metin/sohbet, sağlık/finans verisi. Rapor olayında IP çıkarımı kapalıdır (`infer_ip: never`); hizmet tarafında "IP adreslerini saklama" ayarı da açılacaktır.

## Apple App Privacy (App Store Connect)
- **Data Used to Track You:** Identifiers → Device ID (reklam kimliği; yalnız kullanıcı ATT izni verirse). Amaç: Third-Party Advertising.
- **Data Linked to You:** Identifiers → User ID (oyuncu kimliği); User Content → Gameplay Content (lig, düello, ittifak puanları ve bulut kayıt). Amaç: App Functionality. İzleme yok.
- **Data Not Linked to You:** Diagnostics → Crash Data (hata raporu). Amaç: App Functionality. İzleme yok.
- AdMob'un kendi beyanı (Product Interaction, Advertising Data, Coarse Location vb.) Google'ın AdMob/Apple gizlilik rehberine göre ayrıca işaretlenecek (kimlikler gelince).
- Uygulama düzeyi manifest: `magaza/PrivacyInfo.xcprivacy` (izleme + Device ID + Crash Data; UserDefaults erişimi CA92.1). Derleme hattına eklenmesi onay bekliyor (onay_bekleyen.md).

## Google Play Veri Güvenliği
- **Veri toplanıyor mu:** Evet. **Veri paylaşılıyor mu:** Evet (reklam kimliği Google AdMob ile).
- Toplanan türler: *Uygulama bilgileri ve performans → Çökme günlükleri, Teşhis* (Sentry; hizmet sağlayıcı olarak işler, paylaşım sayılmaz); *Cihaz veya diğer kimlikler → Reklam kimliği* (AdMob; reklam).
- *Kişisel bilgiler → Ad, E-posta adresi*: toplanır (yalnız Google ile giriş yapanda, isteğe bağlı), uygulama işlevi ve hesap yönetimi; paylaşım sayılmaz.
- *Kişisel bilgiler → Kullanıcı kimlikleri* ve *Uygulama etkinliği → Diğer eylemler (oyun ilerlemesi, puanlar)*: toplanır, uygulama işlevi; Firebase hizmet sağlayıcıdır, paylaşım sayılmaz. Kullanıcı kimliği çevrimiçi etkinlikler için gerekli, bulut kayıt isteğe bağlı.
- Aktarım sırasında şifreleme: Evet (HTTPS). Veri silme isteği: Evet, oyun içinden "Hesabı sil" sunucudaki kaydı siler; ayrıca e-posta ile (web silme bağlantısı: https://akogse.github.io/hesap-silme.html). Hata raporları anonim kurulum kimliğiyle tutulur.
- Çocuklara yönelik değil (13+).
