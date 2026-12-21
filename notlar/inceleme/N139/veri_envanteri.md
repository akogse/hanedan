# Veri envanteri (çevrimiçi özellikler açılınca) — TASLAK, hukukçu görmeli
Bugünkü yayında bunların hiçbiri toplanmaz. Sunucu: Google Firebase; Firestore ve Functions europe-west1 (Belçika).
Authentication, FCM ve Remote Config Google tarafından bölge dışında da işlenebilir.

| Veri | Yer | Amaç | Kim görür | Saklama (öneri) | Silmede |
|---|---|---|---|---|---|
| Hesap kimliği (uid), giriş sağlayıcı; Apple/Google bağlanırsa e-posta | Auth | hesap | yalnız biz | hesap boyunca | silinir |
| IP, cihaz bilgisi (hizmet günlükleri) | Google | güvenlik | yalnız biz | sağlayıcı süresi | süreyle |
| Takma ad, lig, ittifak, davet/yayıncı kodu, sayaçlar, ödüller | `kullanicilar/` | oyun | sahibi (ad listelerde herkese) | hesap boyunca | silinir |
| Bulut kayıt yedeği (ilerleme, satın alınan içerik durumu) | `yedek/` | kurtarma | sahibi | hesap boyunca | silinir |
| Sıralama ve lig puanları (uid + takma ad) | `siralama/`, `lig_gruplari/` | rekabet | giriş yapan herkes | 13 ay | silinir |
| Savaş özeti | `denemeler/` | hile denetimi | yalnız biz | 30 gün | silinir |
| İttifak sohbeti | `ittifaklar/*/mesajlar` | iletişim | ittifak üyeleri | 90 gün | silinir |
| Şikâyet (mesaj metni kopyası, bildiren, hedef) | `raporlar/` | moderasyon | moderatör | 1 yıl | bildiren kimliksizleşir; hakkındakiler silinir |
| Engel listesi | `kullanicilar/*/engelli` | güvenlik | sahibi | hesap boyunca | silinir |
| Bildirim belirteci, izin, dil, saat farkı, hazine dolum anı, son oynama günü | `cihaz/` | bildirim | yalnız biz | 12 ay etkin değilse | silinir |

Saklama süreleri **henüz kodda uygulanmıyor** (TTL/temizlik işi yazılacak).

Silmeden sonra kalabilen takma kimlik izleri: ittifakı kuranın uid'i ittifak kimliğinde; başkasının engel listesinde silinen uid.
Bu izler tek başına kişiyi tanımlamaz (Auth kaydı silinir); hukukçu yeterli bulmazsa
rastgele ittifak kimliği ve engel listesi temizliği eklenir.
