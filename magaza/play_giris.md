# Google Play mağaza girişi — taslak (N165, 22 Ara 2026)

Kaynak: oyunun kodu ve derlemesi. Oyunda olmayan vaat yok: kozmetik mağaza, fermanlar, sezon kartı, sohbet derlemeye GİRMİYOR (2 Oca: sıralama, ittifak, düello, Vorgath ve hesap artık VAR; mağaza metni gönderimden önce buna göre tazelenir) (`kaynak/derle.py` yalnız analitik, gelir, vakayiname, kozmetik görsel listesi ve oyunu birleştirir; `kozmetik.js` `ACIK=!1` ve derlemede yok; `index.html`'de "Ferman" geçmiyor), bu yüzden metinde yoktur. Form soruları değişebilir; gönderimden önce yeniden bak. Ad ve ekran görüntüsü kararları `magaza/metinler.md`'de.

## 1. Temel bilgiler
| alan | değer |
|---|---|
| Uygulama adı (≤30) | Dynasty Siege: Kale Savunması (TR varsayılan) / Dynasty Siege: Castle Defense (EN) |
| Paket | com.dynastysiege |
| Tür / kategori | Oyun > **Strateji** |
| Etiketler (Play etiket seçici; en çok 5) | Kule savunması, Strateji, Fantezi, Tek oyunculu, Çevrimdışı |
| Fiyat | Ücretsiz; reklam VAR; uygulama içi satın alma VAR |
| Hedef kitle | 13+ (çocuklara yönelik DEĞİL; Families programı dışı) |
| İletişim e-postası | dynastysiege.support@gmail.com |
| Gizlilik politikası URL'si | https://akogse.github.io/gizlilik.html |
| Destek / web sitesi URL'si | https://akogse.github.io/destek.html (site: https://akogse.github.io/) |
| Hesap silme URL'si | https://akogse.github.io/hesap-silme.html (yayında; hesapla giriş olduğu için ZORUNLU) |

## 2. Kısa açıklama (≤80)
- TR (54): Kuleni kur, kahramanını seç, kaleni kuşatmadan kurtar.
- EN (61): Build towers, lead heroes and break the siege of your castle.

## 3. Uzun açıklama TR (1584/4000)
Hanedan ihanete uğradı. Taht boş, kale kuşatma altında. Son varis olarak dağınık krallığı yeniden toplamak ve kaleni ayakta tutmak sana kalmış.

ELLE BOYANMIŞ BİR KARANLIK FANTASTİK DÜNYA
Sisli bataklıklardan kızıl ay gecelerine, fırtınalı limanlardan kristal uçurumlara uzanan savaş haritaları. Her birinin kendi havası, yolları ve tehlikeleri var.

KULENİ KUR, STRATEJİNİ SEÇ
10 kule türü: Gözcü Kulesi, Ejder Ocağı, Ayaz Kulesi, Kuşatma Balistası, Fırtına Kulesi, Simyacı, Kartal Yuvası, Kışla, Rün Taşı ve Krallık Madeni. Her kule üç seviye büyür, sonra iki uzmanlık dalından birini seçersin. Elementleri birleştir: yanan düşmana buz değince buhar her şeyi yavaşlatır.

KAHRAMANINI SAVAŞA SÜR
Sör Aldric, Sarya, Velmora ve Thorgar: her birinin kendi yetenekleri, büyüleri ve uzmanlığı var. Kahramanını parmağınla savaşın en sıcak yerine sürükle.

İKİ ÇAĞ, 32 BÖLÜM, DALLANAN BİR SEFER
Karanlık Orman Akını ve Kara Kuşatma. Yol ayrımlarında hangi yeri kurtaracağına sen karar verirsin. Her bölümün kendi mekaniği var: kül fırtınası, uyanan heykeller, kemik devler, elementler tapınağı. Hikâye, Vakayiname'de sayfa sayfa yazılır.

BİTMEYEN MEYDAN OKUMA
Yıldız, Kahramanca ve Demir zorlukları, günlük savaş, haftalık sefer ve Sonsuz Kuşatma. Ganimet, rün ve emanetlerle kahramanını ve kulelerini güçlendir; Taç Ağacı'nda krallığını büyüt.

Türkçe ve İngilizce, internet olmadan da oynanır.

Oyun ücretsizdir. İsteğe bağlı ödüllü reklam (izlemek senin tercihin, zorunlu reklam yok) ve uygulama içi satın alma (elmas paketleri, başlangıç paketi, reklamsız ödül, aylık abonelik) içerir.

## 4. Full description EN (1630/4000)
The dynasty was betrayed. The throne is empty and the castle is under siege. As the last heir, it is up to you to rally a broken kingdom and keep the walls standing.

A HAND-PAINTED DARK FANTASY WORLD
Battlefields from misty swamps to blood-moon nights, storm-lashed harbours and crystal cliffs, each with its own weather, roads and dangers.

BUILD YOUR TOWERS, CHOOSE YOUR STRATEGY
10 tower types: Watch Tower, Dragon Forge, Frost Tower, Siege Ballista, Storm Tower, Alchemist, Eagle Aerie, Barracks, Rune Stone and Royal Mine. Every tower grows through three levels, then takes one of two specialisations. Combine the elements: when frost strikes a burning foe, rising steam slows everything inside it.

LEAD YOUR HEROES INTO BATTLE
Sir Aldric, Sarya, Velmora and Thorgar, each with their own skills, spells and mastery. Drag your hero straight into the hottest part of the fight.

TWO AGES, 32 STAGES, A BRANCHING CAMPAIGN
The Raid of the Dark Forest and The Black Siege. At every crossroads you decide which land to save. Every stage brings its own twist: ash storms, waking statues, bone giants and the Temple of Elements. The story is written page by page in the Chronicle.

A CHALLENGE THAT NEVER ENDS
Star, Heroic and Iron difficulties, daily battles, weekly campaigns and the Endless Siege. Grow your heroes and towers with loot, runes and relics, and expand your realm in the Crown Tree.

English and Turkish. Playable offline.

Free to play. Contains optional rewarded ads (watching is your choice; no forced ads) and in-app purchases (diamond packs, a starter pack, an ad-free rewards pass and a monthly subscription).

Doğrulama (kod): 10 kule (`tower.*` 10 anahtar); 4 kahraman (ses ve portre dosyaları); iki çağ ve 32 bölüm (G16 benzetimi); zorluklar Yıldız/Kahramanca/Demir (`end.yildizKahramanca/Demir`, `mode.demir`); Günlük/Haftalık ve Sonsuz (`map.endlessK` ve günlük/haftalık dizeleri); Taç Ağacı, Vakayiname (oyunda var); IAP: elmas paketleri (`mg.paket`), Başlangıç, Habercisiz Krallık (reklamsız), Hanedan Üyeliği (`mg.muhur`, abonelik). Çevrimdışı: `cevrimdisi.json` temiz. "Zorunlu reklam yok" doğru: reklam yalnız `reklamIzle` ile oyuncu isteyince. "Elle boyanmış": görseller gerçek oyun varlıkları. Haritaların sayısı yazılmadı (34 ifadesi doğrulanamadığından kaldırıldı).

## 5. Data Safety (Veri güvenliği) yanıtları
Genel: Veri topluyor musunuz? **Evet**. Aktarım sırasında şifreli mi? **Evet** (HTTPS/TLS). Kullanıcılar veri silme isteyebilir mi? **Evet**: oyunda Ayarlar > Hesap > "Hesabımı Sil", web'de https://akogse.github.io/hesap-silme.html. Hesap oluşturma: **var, isteğe bağlı** (Android'de Google ile giriş; OAuth) → Veri silme sorularında hesap silme adresi olarak bu sayfa girilir. Play Families: hayır.

| Veri türü (Play) | Topla­nıyor | Paylaşılıyor | Amaç | Zorunlu mu | Kod / belge kanıtı |
|---|---|---|---|---|---|
| Cihaz veya diğer kimlikler: Reklam kimliği (+ uygulama seti kimliği) | Evet | Evet (Google AdMob) | Reklam veya pazarlama; analiz; sahtekârlık önleme | İsteğe bağlı değil (reklam gösterilirse); kullanıcı sınırlı reklamı seçebilir | `reklamBaslat()` (kaynak/oyun.js ~14140): AdMob `initialize`, UMP onayı; AdMob SDK veri açıklaması (aşağıda) |
| Uygulama etkinliği: Uygulama içi etkileşimler (reklam etkileşimi) | Evet | Evet (AdMob) | Reklam; analiz; sahtekârlık önleme | Reklam gösterilirse | developers.google.com/admob/android/privacy/play-data-disclosure |
| Uygulama bilgileri ve performansı: Çökme günlükleri, Tanılama | Evet | Evet — AdMob (kendi tanılaması) ve hata izleme hizmeti Sentry (hizmet sağlayıcı: Play kuralı gereği "hizmet sağlayıcıya aktarım" paylaşım sayılmaz) | Uygulama işlevselliği (hata ayıklama); analiz | Sentry yalnız derlemede `SENTRY_DSN` varsa açık | `Rapor` (kaynak/oyun.js ~3704): hata metni, yığın izi, sürüm, dil, platform, rastgele kurulum kimliği; `yolla()` POST ~3742; `infer_ip: never`; `araclar/rapor_denetimi.py` PII yok |
| IP adresi (Play'de "Konum > yaklaşık konum" olarak işaretlenir) | Evet | Evet (AdMob) | Reklam; analiz; sahtekârlık önleme | Reklam gösterilirse | AdMob SDK açıklaması (IP adresi toplanır ve paylaşılır) |
| Kişisel bilgiler: Ad, E-posta adresi | Evet (yalnız Google ile giriş yapanda) | Hayır (Firebase hizmet sağlayıcı) | Uygulama işlevselliği; hesap yönetimi | **İsteğe bağlı** | `hesap.js` Google ile giriş: e-posta, ad ve profil resmi bağlantısı Firebase Authentication kaydında durur |
| Kişisel bilgiler: Kullanıcı kimlikleri | Evet | Hayır (Firebase) | Uygulama işlevselliği; hesap yönetimi | Çevrimiçi bölümler için gerekli | `lig.js` anonim Firebase kimliği; Google/Apple kimliği |
| Uygulama etkinliği: Diğer kullanıcı üretimi içerik / diğer eylemler (oyun ilerlemesi, puanlar) | Evet | Hayır (Firebase) | Uygulama işlevselliği | Bulut kayıt isteğe bağlı | `hesap.js` `kayit/{uid}`, `lig.js`, `ittifak.js`, `duello.js` |
| Finansal bilgi: Satın alma geçmişi | Hayır (Google Play Faturalama işler; uygulama kimlik/kart almaz) | Hayır | — | — | `Odeme` (cordova-plugin-purchase, Play Billing 9.0.0) |

Toplanmayan (hayır işaretlenir): telefon, adres, GPS konumu, kişiler, mesajlar, fotoğraf/video/ses kaydı, dosyalar, takvim, sağlık, kişisel finans, web gezinme, yüklü uygulama listesi. Oyun ilerlemesi cihazda tutulur; yalnız giriş yapan oyuncuda Firebase'e (AB) yedeklenir. Oyun içi analitik sayaçları yalnız cihazda kalır, gönderilmez (`kaynak/analitik.js` başlığı). Firebase (Firestore, Authentication) lig, düello, ittifak, Vorgath ve bulut kayıt için kullanılır. Android bulut yedeği (`allowBackup`) Play beyanına girmez.

Notlar: (1) AdMob SDK sürümü değişince Google'ın tablosu değişir (sayfa SDK 25.6.0 için, okuma 22 Ara 2026; projede play-services-ads 24.7.+). (2) UMP onay SDK'sının ayrı veri tablosu okunamadı; AB'de onay formu çıkar. (3) Gizlilik sayfası (`gizlilik.html`) bu tabloyla aynı metni söylemeli: yayından önce eşleşme denetimi (T29).

## 6. IARC derecelendirme anketi yanıtları (Play Console > Uygulama içeriği > İçerik derecelendirmesi)
Kategori: **Oyun**. Beklenen sonuç: PEGI 7 / ESRB Everyone 10+ / USK 6-12 arası (anket belirler).

| soru | yanıt | gerekçe (koddan) |
|---|---|---|
| Şiddet | **Evet, fantastik/çizgi şiddet, seyrek-hafif** | Kuleler ve kahramanlar fantastik yaratıklarla savaşır; düşmanlar düşüp kaybolur |
| Kan | **Hayır** | Vuruşlarda kıvılcım/toz/taş; kan efekti yok (savaş ekranında yeniden doğrulanacak) |
| Korku temaları | Hafif (iskelet, hayalet, ölü büyücü) | |
| Cinsel içerik / çıplaklık | Hayır | |
| Küfür / kaba dil | Hayır | |
| Uyuşturucu, alkol, tütün | Hayır (iksirler büyü) | |
| Kumar / benzetimli kumar | **Hayır** | Kart, rulet, bahis yok |
| Rastgele ödül (loot box) | Ganimet özelliklerini elmasla yeniden zarlama VAR; elmas parayla alınır → **"Evet, parayla alınabilen rastgele öğe" olarak işaretle** ve olasılıkları göster | `ganimetOzYenile`; olasılık bilgisi ekrana EKLENMELİ (yas_derecelendirme.md "yapılacak"; yayından önce şart) |
| Kullanıcılar etkileşir / içerik paylaşır | **Hayır** | Sohbet, kullanıcı içeriği, mesajlaşma yok |
| Konum paylaşımı | **Hayır** (uygulama konum izni istemez) | |
| Dijital satın alma | **Evet** | Elmas paketleri, başlangıç paketi, Habercisiz Krallık, Hanedan Üyeliği aboneliği |
| Reklam içerir | **Evet** (isteğe bağlı ödüllü video) | `reklamIzle` |
| Kontrollü ürün satışı (alkol, silah...) | Hayır | |
| Sınırsız internet erişimi / web tarayıcı | Hayır | |

Diğer beyanlar: Reklam kimliği kullanımı: Evet (reklam). Hedef yaş: 13+ → AdMob çocuk işaretlemesi (TFCD/TFUA) gerekmez. Sağlık/haber/devlet/finans uygulaması: hayır. COVID/ Bluetooth/ SMS-arama izinleri: yok. Android izinleri: Capacitor şablonu INTERNET; eklentiler ağ durumu, reklam kimliği (`AD_ID`) ve faturalama ekler. İlk AAB üretilince birleşik manifest (`aapt dump permissions`) okunup bu satır doğrulanmalı; konum, kamera, depolama, mikrofon izni beklenmez.

## 7. Karar bekleyenler (kullanıcı)
Gizlilik/destek URL'si (site deposu), gerçek AdMob kimlikleri (kapalı test için gerekmez), yeniden zar olasılık ekranı (çalışana iş), gerçek fiyat basamakları (`magaza/fiyatlar.md`).
