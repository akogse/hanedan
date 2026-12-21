# Kapalı test hazırlığı (N134-5 / N136 Kol C)

Bu belge yalnız hazırlıktır: App Store Connect, Codemagic ayarı ve `codemagic.yaml` dağıtım hedefi DEĞİŞTİRİLMEDİ, derleme başlatılmadı.

## 1. Oyun içi isimsiz sayaçlar (`kaynak/analitik.js`)
- Yer: cihazda `localStorage["hk-analitik"]`. Hiçbir adrese gönderilmez; yeni hizmet/hesap yok; kimlik ve saat tutulmaz (yalnız gün numarası). Gelir ölçümleri (N138): `notlar/olcum.md`.
- Tutulan: oturum sayısı, toplam etkin süre, son 50 oturumun süresi; bölüm (ve zorluk) başına başlangıç / devam / zafer / yenilgi / bırakma, süre, bırakma dalgası; ilk 10 dakika hunisi (acilis, intro, harita, b1–b3 basla/zafer/yenilgi, dk5, dk10; saniye).
- Arka plandaki süre sayılmaz; 5 dk üstü aradan dönüş yeni oturumdur. Uygulama savaş ortasında kapatılırsa sonraki açılışta "bırakma" sayılır.
- Ölçüm eklenmeden önce kaydı olan oyuncuda huni tutulmaz (`eski: true`).
- Test: `node --test araclar/analitik_testi.js`.
- "İlerlemeyi sıfırla" bu sayaçları silmez (kişisel veri değil); uygulama kaldırılınca silinir.

**Sınır: harici testçilerin sayaçları bize ULAŞMAZ.** Okumak için seçenekler (karar gerekli):
1. "Destek ve geri bildirim" e-postasına kısa özet eklemek (`Analitik.ozet()`): testçi görür, silebilir, kendisi gönderir. Metne "bölüm istatistiği" de yazılmalı.
2. Var olan Sentry'ye anonim özet göndermek (yalnız DSN doluysa; `hk-kurulum-id` KULLANILMADAN). Önce aşağıdaki beyanlar değişmeli.

### Gizlilik etiketi / metni
- **Şimdiki hal (yalnız cihazda):** Apple tanımında veri cihazdan çıkmadığı için "toplanan veri" değildir. App Privacy, `PrivacyInfo.xcprivacy`, Play Veri Güvenliği değişmez. `gizlilik.html`deki "Oyun istatistiği toplanmaz" doğru kalır. İsteğe bağlı netleştirme: "Cihazınızda saklananlar" bölümüne "bölüm ve oturum sayaçları (gönderilmez)" / "level and session counters (never sent)".
- **Gönderim açılırsa (yayından ÖNCE):**
  - App Store Connect: Usage Data → Product Interaction; amaç Analytics; kimlikle ilişkili değil; izleme yok.
  - `magaza/PrivacyInfo.xcprivacy`: `NSPrivacyCollectedDataTypeProductInteraction` (Linked=false, Tracking=false, Purpose=Analytics).
  - Play Veri Güvenliği: Uygulama etkinliği → Uygulama etkileşimleri; amaç Analiz.
  - `gizlilik.html` TR/EN: "Oyun istatistiği toplanmaz" / "No gameplay statistics are collected" cümlesi kalkar; yerine: "Oyunu iyileştirmek için hangi bölümün başlatıldığı, bitirildiği ya da bırakıldığı ve oturum süresi, kimliğinizle ilişkilendirilmeden hata izleme hizmetimize gönderilir." / "To improve the game, which stages are started, finished or abandoned and how long sessions last are sent to our error-tracking service, not linked to your identity."
  - `magaza/veri_beyani.md` aynı şekilde güncellenir.

## 2. TestFlight harici test grubu (App Store Connect'te, kullanıcı yapar)
Mevcut hat: `codemagic.yaml` IPA'yı App Store Connect'e yükler, `submit_to_testflight: false`. Harici grup için hattı değiştirmek gerekmez; derleme elle gruba eklenir.

1. TestFlight → Test Information: Beta App Description, geri bildirim e-postası (dynastysiege.support@gmail.com), gizlilik adresi (https://akogse.github.io/hanedan/gizlilik.html; yayında olduğu açılarak doğrulanmalı).
2. Beta App Review Information: ad, telefon, e-posta (kullanıcının kendisi girer); "Sign-in required" kapalı.
3. External Testing → grup oluştur (örn. "Kapalı Test"), derlemeyi ekle, "What to Test" yaz, Beta App Review'a gönder. İlk derleme incelemeden geçmeden dış testçi kuramaz.
4. Davet: e-posta ile ya da herkese açık bağlantı (sayı sınırı konabilir). Dış testçi üst sınırı 10.000; derleme 90 gün geçerli.
5. Şifreleme beyanı: `ITSAppUsesNonExemptEncryption=false` derlemede var; ayrıca soru beklenmez.

**What to Test taslağı (TR):** İlk 10 dakikayı hiç yardım almadan oynayın. Nerede takıldığınızı, nerede bıraktığınızı ve okuyamadığınız yazıları yazın. Satın almalar test ortamındadır, para çekilmez; reklamlar deneme reklamıdır.
**(EN):** Play the first 10 minutes without any help. Tell us where you got stuck, where you stopped and any text you could not read. Purchases are in the test environment and are not charged; ads are test ads.

**Beta Description (EN):** Dynasty Siege is a landscape tower defense with heroes, built around a three-age campaign.

### Göndermeden önce (doğrulanmadı; hesapta bakılmalı)
- Ücretli Uygulamalar sözleşmesi ve IAP ürünleri tanımlı mı (yoksa mağaza ekranı testçide boş/hatalı görünür).
- Codemagic `sentry` grubunda `SENTRY_DSN` dolu mu (boşsa testçi hataları gelmez).
- AdMob kimlikleri deneme kimliği: kapalı testte kalabilir, mağaza yayınından önce değişir.
- İsteğe bağlı otomasyon (ayrı onayla): `submit_to_testflight: true` + `beta_groups: [Kapalı Test]`.

## 3. Google Play kapalı test
Geliştirici hesabı açılınca. Yeni kişisel hesaplarda üretime geçmeden önce belirli sayıda testçiyle 14 gün kesintisiz kapalı test şartı var (güncel sayı Play Console'dan doğrulanmalı).
