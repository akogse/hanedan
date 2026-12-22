# Mağaza uyum listesi (ANAYASA §9) — 22 Ara 2026

Durum: **K** = karşılandı (depoda kanıt var) · **E** = eksik (yapılacak iş var) · **CI** = cihaz/insan (hesap, konsol, gerçek cihaz ya da kullanıcı kararı gerekir; burada doğrulanamaz).
Kanıt = dosya (ve satır/ad). "yok" = depoda kanıt bulunamadı. Mağaza kuralları bilgiden yazıldı; gönderimden önce güncel metinle karşılaştırılmalı. Ayrıntı: `notlar/inceleme/T20_magaza_uyumu.md`.

## Apple
| madde | kanıt | durum | not / eksik |
|---|---|---|---|
| 2.1 çökme yok | `araclar/uzun_oturum.py`, `kesinti_denetimi.py`, `oyun_mantigi.py` (32 bölüm benzetimi); `notlar/play_kapali_test_esigi.md` #2 | CI | Gerçek iPhone'da TestFlight turu gerekir |
| 2.1 yarım özellik yok | `kaynak/derle.py` kozmetik/ferman/sezonu derlemeye koymaz; `kozmetik.js` `ACIK=!1`; `kaynak/sunucu/istemci.js` `ACIK=!1` | K | Kızıl Ay mağaza kartında sabit "$" fiyat bulgusu açık (GOREVLER N171); düzelmeden K sayılmaz (§7) |
| 2.1 demo yazısı yok | `kaynak/oyun.js` 14170 `demoOdeme` (dagitim ise kapalı), 28449 `reklamIzle` (`HK_ORTAM?.dagitim` ise demo reklam yok); gerileme `t_magaza_demo`, `reklam_demo_magazada_yok` | K | |
| 2.3 ekran görüntüleri/metin oyunun gerçeği | `notlar/magaza_goruntuleri/` (6.5", 6.9" TR/EN); `magaza/metinler.md`; `play_giris.md` §4 "Doğrulama (kod)" | CI | Görüntüler A3 kilitlenince yeniden çekilecek (ANAYASA §9 Ortak) |
| 3.1.1 dijital ürün yalnız IAP | `Odeme` (cordova-plugin-purchase + storekit2, `package.json`); başka ödeme yöntemi yok | K | Gerçek ürünler App Store Connect'te tanımlanmadı: CI |
| 3.1.1 rastgele ödül olasılığı | `m("gan.olasilik")` (oyun.js 4868/6241), gerileme `magaza_sartlari` | K | `yas_derecelendirme.md` "yapılacak" notu eski |
| 3.1.2 abonelik bilgileri | oyun.js ~19236 abonelik sekmesi süre/yenileme metni; `magaza/kosullar.md` §4.3 | K | Ekran görüntüsü 1:1 incelenmedi (CI); deneme sunulursa sonrası fiyat |
| Koşullar (EULA) bağlantısı | oyun.js 19245 şu an Apple standart EULA'ya gider; `magaza/kosullar.md` taslak; `kosullar.html` YOK | E | Sayfa yayımlanıp bağlantı çevrilmeli ya da özel EULA App Store Connect'e girilmeli (kullanıcı kararı); `a5_kullanim_kosullari` bekleyen |
| Satın alımları geri yükle | oyun.js 14233 `restorePurchases`, `mg.geriYukle`; gerileme `magaza_sartlari` | K | |
| 4.2 yeterli işlev | 32 bölüm, 10 kule, 4 kahraman, vakayiname (`play_giris.md` §3-4) | K | İnceleme notu: CI |
| 5.1.1 hesap silme | Hesap YOK (anonim çevrimiçi kapalı); sunucuda `servis/hesap.js` silme var, istemci yok | K (bugün) / E (çevrimiçi açılırken) | `a5_hesap_silme_istemci` bekleyen; açılmadan önce şart |
| 5.1.1 gizlilik etiketi | `magaza/veri_beyani.md`, `gizlilik.md` | CI | Form girilmedi; tutarsızlıklar aşağıda |
| PrivacyInfo.xcprivacy | `magaza/PrivacyInfo.xcprivacy`; `codemagic.yaml` 102-107 (hata olursa derleme durmaz); gerileme `ios_privacy` | CI | Derleme kaydında "PrivacyInfo eklendi" görülmeli; `NSPrivacyTrackingDomains` boş (ITMS-91064 riski); Sentry kurulum kimliği (Device ID/User ID) ve AdMob türleri eksik: aşağıda |
| ATT | `codemagic.yaml` 62-63 `NSUserTrackingUsageDescription` (yalnız İngilizce); `reklamBaslat` oyun.js ~14273; gerileme `reklam_izin_sirasi` | K | Türkçe `InfoPlist.strings` yok (E, küçük) |
| İhracat şifreleme beyanı | `codemagic.yaml` 65-66 `ITSAppUsesNonExemptEncryption=false`; gerileme `ios_sifreleme` | K | |
| Yaş derecesi anketi | `magaza/yas_derecelendirme.md` (beklenen 9+) | CI | Anket App Store Connect'te doldurulmadı |
| Destek URL'si | `gizlilik.html` mailto; destek sayfası yok; `play_giris.md` §1 yer tutucu | E | Site deposu (ANAYASA §15-1) kurulunca |
| Gizlilik URL'si çalışır | oyun.js 19246 + mağaza girişleri geçici github.io adresine bakıyor | CI | Depo gizliye alınınca düşer; önce site deposu taşınmalı (§15-1) |
| SKAdNetworkItems | `codemagic.yaml`'da yok | E | AdMob listesi eklenmeli (reklam ölçümü; test engellemez) |
| AB onayını sonradan değiştirme | `showPrivacyOptionsForm` çağrısı yok (T20) | E | GDPR/UMP: Ayarlar'a "Gizlilik seçenekleri" girişi gerekebilir (oyun kodu: çalışana iş) |

## Google Play
| madde | kanıt | durum | not / eksik |
|---|---|---|---|
| Güncel hedef API | `codemagic.yaml` 160-167 targetSdk 36'ya zorlar, doğrular | K (hat) / CI | AAB'de `aapt` ile doğrulanmadı |
| Play Billing güncel sürüm | `package.json` cordova-plugin-purchase 13.20.1; `play_giris.md` "Play Billing 9.0.0" | CI | Birleşik manifest/derleme çıktısında sürüm okunmalı |
| 16 KB sayfa | `codemagic.yaml` 172, 187-188 (yerel .so yok, AGP ≥ 8.5.1) | CI | AAB içinde `zipalign -c -P 16` ile doğrulanmadı |
| Data Safety = kod | `play_giris.md` §5, `veri_beyani.md`, `gizlilik.md` | CI | Form girilmedi; tutarsızlık 1-3 aşağıda düzeltilmeli |
| Reklam politikası | Yalnız gönüllü ödüllü (`reklamIzle`); zorunlu reklam yok; yanıltıcı düğme taraması: `kural_denetimi` | K | Gerçek AdMob birimleri yok (deneme kimliği, oyun.js ~14258): yayın öncesi E |
| IARC derecesi | `play_giris.md` §6 | CI | Anket doldurulmadı; "rastgele ödül: evet" işaretlenecek |
| Hesap silme bağlantısı | Hesap yok → gerekmez (`play_giris.md` §1) | K (bugün) / E (çevrimiçi açılırken) | Anonim/bağlı hesap açılınca web silme formu şart |
| Gizlilik politikası URL'si | yukarıdaki gibi yer tutucu | CI | |
| Kapalı test 12+ kişi 14 gün | `notlar/play_kapali_test_esigi.md`, `play_testci_daveti.md` | CI | Testçi bulma ve gün sayımı insan işi |
| Cihaz doğrulaması | Gerçek Android'de ödüllü reklam + faturalama + geri tuşu + kenardan kenara denenmedi (`play_kapali_test_esigi.md` #9, #10) | CI | |
| Hedef kitle 13+, Families dışı | `play_giris.md` §1, `kosullar.md` §2, `gizlilik.md` | K | |

## Ortak
| madde | kanıt | durum | not / eksik |
|---|---|---|---|
| Mağaza metinleri TR/EN | `magaza/metinler.md`, `play_giris.md` §2-4 | K | Karakter sınırları kontrol edilmiş |
| Ekran görüntüleri gerçek oyundan | `notlar/magaza_goruntuleri/` | CI | A3 kilidi sonrası yeniden |
| Tanıtım videosu | `magaza/tanitim_senaryo.md` (senaryo); video dosyası yok | E | |
| Simge | `simge_1024.png`, `simge_512.png`, `simge_maskable_512.png`, `magaza/one_cikan_1024x500.png` | K | |
| Kullanım Koşulları + Gizlilik yayımlı ve oyundan erişilebilir | `kosullar.md`, `gizlilik.md` taslak; sayfalar yok | E | `a5_kullanim_kosullari` |
| Marka araması | `magaza/marka.md` | CI | Resmî tescil sorgusu yapılmadı |
| Lisanslar | `lisanslar.md` | CI | Kullanıcı doğrulamaları orada |

## Veri beyanı tutarsızlıkları (gizlilik ↔ kod ↔ Data Safety ↔ Apple)
1. **`yas_derecelendirme.md` "Gizlilik formları" tablosu:** "Çökme verisi: Şu an yok" — YANLIŞ; Sentry hata raporu var (DSN doluysa). Aynı belgenin §5'i ve `veri_beyani.md` doğru söylüyor. (Düzeltildi: satır `yas_derecelendirme.md` içindeydi, güncellendi.)
2. **Silme isteği:** `play_giris.md` §5 "Kullanıcılar veri silme isteyebilir mi? Hayır" ↔ `veri_beyani.md` "silme talebi e-posta ile". Karar (çalışan): e-posta ile silme/erişim isteği kabul edilir (rapor kurulum kimliğine bağlı); `gizlilik.md` bunu yazar. Play formunda "silme isteği: e-posta" seçeneği işaretlenmeli. Zorluk: kurulum kimliğini kullanıcı göremez; yazılan makul çaba + saklama süresi çözümü.
3. **Sentry "paylaşım":** `veri_beyani.md` "paylaşım sayılmaz" (hizmet sağlayıcı), `play_giris.md` aynı satırda hem AdMob hem Sentry için "Evet" der. Karar: Play'de Sentry "hizmet sağlayıcıya aktarım" istisnasıyla paylaşım dışı işaretlenir; AdMob paylaşım.
4. **`PrivacyInfo.xcprivacy` ↔ `veri_beyani.md` (Apple):** xcprivacy DeviceID + **AdvertisingData** + CrashData içerir; `veri_beyani.md` yalnız DeviceID + CrashData sayar. Eksikler: Sentry kurulum kimliği (Identifiers; ilişkisiz, izleme yok, amaç App Functionality) ve AdMob'un Coarse Location / Product Interaction kalemleri; `NSPrivacyTrackingDomains` boş. App Store Connect formunda AdMob/Google rehberine göre tamamlanmalı (CI).
5. **`gizlilik.html` (yayında) ↔ kod:** (a) "Türkiye'de ... izniniz istenir": kodda yalnız Google UMP formu var; Türkiye'de görünüp görünmeyeceği AdMob konsolu ayarına bağlı ve doğrulanamaz → yeni metin "yasanın gerektirdiği bölgelerde" der. (b) Cihaz sayaçları (analitik) anılmıyor → yeni metin yazar. (c) Sentry etiketleri (ekran adı, derleme no), AB bölgesi, saklama süresi, yasal dayanak, haklar, yurt dışı aktarım, veri sorumlusu yazılmamış → yeni metin ekler. (d) "Verilerinizi silmek" raporları anmıyor → eklendi.
6. **`yas_derecelendirme.md` "Konum, kişisel veri: Yok (reklam kimliği hariç)":** AdMob IP'den yaklaşık konum işler; `gizlilik.md` ve Data Safety bunu söylüyor, bu satır da güncellenmeli (küçük).
7. **`kapali_test.md` seçenek 2:** analitiği Sentry'ye göndermek önerilmiş; yapılırsa gizlilik, veri_beyani, xcprivacy (Product Interaction), Data Safety AYNI ANDA değişmek zorunda. Bugün gönderilmiyor; belgeler doğru.
8. **Gizlilik URL'si:** oyun içinde (oyun.js ~19246) ve mağaza taslaklarında geçici github.io adresi; depo gizliye alınınca bozulur (ANAYASA §15-1 sırası: önce site deposu).
9. **Sürüm:** `package.json` 0.9.0, oyun `SURUM` 0.9.0, mağaza 1.0 (`codemagic.yaml` MARKETING_VERSION) — `a5_surum_tutarli` bekleyen; bu belgenin işi değil, kayıt için.
