# Mağaza veri beyanı — TASLAK (çevrimiçi özellikler açılınca; mevcut AdMob ve Sentry beyanlarına EK)
Yayın anında gerçek SDK listesiyle yeniden kontrol edilmeli.

## App Store "App Privacy" (hepsi "kullanıcıya bağlı", izleme için DEĞİL)
| Tür | Amaç |
|---|---|
| Identifiers: User ID, Device ID (push belirteci) | App Functionality |
| Contact Info: Email Address (yalnız Apple/Google bağlanırsa) | App Functionality |
| User Content: Other User Content (sohbet, takma ad), Customer Support | App Functionality |
| User Content: Gameplay Content (kayıt, puan, savaş özeti) | App Functionality |
| Purchases: Purchase History (yedekteki içerik durumu) | App Functionality |

`PrivacyInfo.xcprivacy` aynı türlerle güncellenmeli. Yaş derecelendirmesi: kullanıcı içeriği / sohbet "var".
İnceleme notu (1.2): süzgeç, şikâyet, engelleme, 24 saatte inceleme, iletişim adresi.

## Google Play "Data safety"
| Veri | Toplanır | Paylaşılır | Zorunlu mu | Amaç |
|---|---|---|---|---|
| User IDs | evet | hayır | isteğe bağlı | app functionality, account management |
| Email address | evet (bağlanırsa) | hayır | isteğe bağlı | account management |
| Other in-app messages | evet | hayır | isteğe bağlı | app functionality |
| Other user-generated content (takma ad) | evet | hayır | isteğe bağlı | app functionality |
| App activity: other actions (puan, kayıt) | evet | hayır | isteğe bağlı | app functionality, fraud prevention |
| Purchase history | evet | hayır | isteğe bağlı | app functionality |
| Device or other IDs (push) | evet | hayır | isteğe bağlı | developer communications |

Aktarımda şifreli: evet. Silme talebi: evet (uygulama içi + web adresi, sayfa hazırlanacak). Hizmet sağlayıcıya (Google) işletme amaçlı
aktarım Play tanımında "paylaşım" sayılmaz. İçerik derecelendirmesi anketi: kullanıcılar arası iletişim "evet".
