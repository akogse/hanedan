# Firebase maliyeti: Spark'ta kalınır mı? (N161, değerlendirme; kod ve sunucu DEĞİŞMEDİ)

Hazırlanış: 22 Aralık 2026. Gerçek projeye bağlanılmadı, hesap/giriş yok. ANAYASA §14b gereği bu belge "ücretsiz katman yetmezse önce kullanıcıya maliyetle sorulur" adımıdır.

## 0. Özet (5 satır)
1. **Spark'ta Cloud Functions dağıtılamaz** (fiyat sayfasında Spark sütunu "uygulanmaz"). Mevcut 28 işlev + 3 zamanlanmış iş Blaze ister (kart).
2. **Spark'ın asıl sınırı işlev değil Firestore kotasıdır:** günde 50.000 okuma / 20.000 yazma. Kodun bugünkü hâliyle oyuncu başına günde ~360 okuma + ~26 yazma ⇒ okuma kotası **~140 günlük aktif oyuncuda** (yazma ~770'te) biter. Spark'ta kota aşılınca istekler hata alır (para yok, çevrimiçi özellik durur).
3. **Blaze'in ücretsiz kotaları Spark'la aynıdır**: ~150 oyuncuya kadar Blaze da 0 USD. Tahmini aylık: 1.000 DAU ≈ 3 USD, 10.000 DAU ≈ 60 USD, 50.000 DAU ≈ 330 USD (aralıklar §3'te). 10 USD uyarı eşiği ~2.000-3.000 DAU'da aşılır.
4. **Fonksiyonsuz tasarım ANAYASA §8'i (sunucu otoritesi) bozar** (puan, ödül, boss istemci yazımına açılır); yalnız sohbet/engel/şikâyet/bildirim-kaydı güvenle fonksiyonsuz olur. Zamanlanmış işler Spark'ta bile ücretsiz bir koşucudan (GitHub Actions cron + Admin SDK) çalıştırılabilir, ama Firestore kotası yine bağlar.
5. **Öneri:** çevrimiçi özellikler kapalı (`cevrimici_acik=false`) çıkılsın; Blaze'e yalnız çevrimiçi açılırken geçilsin; önce §4'teki 5 maliyet düzeltmesi yapılsın.

## 1. Kaynaklar (okuma tarihi 22 Aralık 2026)
- Firebase fiyatlandırma: https://firebase.google.com/pricing
- Firestore kotaları: https://firebase.google.com/docs/firestore/pricing
- Firestore birim fiyat: https://cloud.google.com/firestore/pricing ("Default" USD sütunu)
- Functions = Cloud Run fiyatı: https://cloud.google.com/functions/pricing
- Cloud Scheduler: https://cloud.google.com/scheduler/pricing

Okunan sayılar:
| Ürün | Spark | Blaze |
|---|---|---|
| Firestore | 1 GiB, 50K okuma/gün, 20K yazma/gün, 20K silme/gün, 10 GiB/ay çıkış | aynı ücretsiz kota (günlük, gece yarısı Pasifik), sonra 0,03 USD/100K okuma, 0,09 USD/100K yazma, 0,01 USD/100K silme, TTL silme 0,01 USD/100K (ücretsiz payı yok), depolama ~0,18 USD/GiB-ay (0,000205479/GiB-gün) |
| Cloud Functions | YOK | 2M çağrı/ay ücretsiz, sonra 0,40 USD/M; CPU 180K vCPU-sn ve bellek 360K GiB-sn/ay ücretsiz, sonra 0,000024 USD/vCPU-sn ve 0,0000025 USD/GiB-sn (istek tabanlı, Cloud Run Tier 1); dışa trafik 5 GB ücretsiz, sonra 0,12 USD/GB; Cloud Build 120 dk/gün, Artifact Registry 500 MB ücretsiz |
| Cloud Scheduler | - | işlev başına iş: 3 iş/fatura hesabı ücretsiz, sonra 0,10 USD/iş/ay |
| Auth | 50K MAU | 50K MAU ücretsiz; üstü "Google Cloud fiyatı" |
| FCM | ücretsiz | ücretsiz |
| Remote Config | 100K getirme/gün | 100K/gün ücretsiz; 100K-10M arası 0,06 USD/10K (sayfa "1 Eylül 2026'dan itibaren" diyor) |

**Doğrulanamadı:** (a) Firestore sayfası europe-west1 için ayrı fiyat vermedi, "Default" sütunu kullanıldı (konuma göre fark olabilir); (b) 50K MAU üstü Auth birim fiyatı ve anonim kullanıcıların MAU sayılıp sayılmadığı; (c) Functions'ın varsayılan bellek/CPU boyutu ve çağrı başına gerçek süre (aşağıda varsayım); (d) App Check (Play Integrity günlük kota/ücret) ayrıntıları; (e) Cloudflare Workers gibi dış seçeneklerin kotaları okunmadı (§2).

## 2. (a) Özellik -> ürün -> günlük yük

Çağrı sıklıkları istemciden DEĞİL koddan çıkarıldı: istemci bağlı değil (`kaynak/sunucu/istemci.js` oyuna konmuyor, arayüz yok), bu yüzden "oyuncu başına/gün" kullanım varsayımdır. Okuma/yazma sayıları servis kodundaki transaction'lardan sayıldı.

| Özellik | Ürün / işlev | Oyuncu başına günlük varsayım | Okuma | Yazma |
|---|---|---|---|---|
| Giriş, profil | Auth (anonim) + `profil` | 1 | 1 | 1 |
| Günün Kuşatması açma | `denemeAc` (kullanıcı, deneme, sayaç) | 1 | 3 | 2 |
| Skor + sıralama + lig + gölge + meclis sayacı + davet | `denemeBitir`: ön okuma, tx'te kullanıcı, 3 sıralama, lig üyesi, gölge, meclis sayacı; yazma: 4 puan, gölge, sayaç, deneme | 1 | ~10 | ~7 |
| Haftalık lig yerleştirme | `ligeYerlestir`: gölge adayı sorgusu **60 belge** + tx 4 okuma, ~3-12 yazma; haftada bir kez (günlük ortalama ~5 oynama günü) | | ~13 | ~1 |
| Bulut yedeği | `yedekle` | 3 | 3 | 3 |
| Lig tablosu | `ligTablosu` (üyelik + 30 üye) | 2 | 62 | 0 |
| Sıralama | `siralamaTablosu` (50 satır; günlük/haftalık/aylık) | 3 | 150 | 0 |
| Meclis + ödül | `meclis`, `meclisOdulu`, `odulAl` | ~3 | ~12 | ~4 |
| Bildirim | `cihaz` belgesi yazma (açılışta) + saatlik tarama (aşağıda) | | | ~2 |
| **Temel toplam (ittifaksız)** | | ~19 çağrı | ~255 | ~21 |
| İttifak üyesi (varsayım: DAU'nun %30'u) ek yük | `mesajGonder` 3x (3R+2W); sohbet okuma: kurallar doğrudan okumaya izin verir, 30 üyeli ittifakta 90 mesaj/gün x 30 dinleyici ≈ 90 okuma/üye + 2 açılışta 50 mesaj; boss `vurusAc`+`vurusBitir` 2x | ~+10 çağrı | +220 | +12 |
| Saatlik bildirim taraması | `bildirimGonder`: `cihaz` belgelerini **her saat tümden** okur (24 x kayıtlı izinli cihaz); kayıtlı cihaz ≈ 3 x DAU, %50 izin ⇒ 1,5 cihaz/DAU | | ~36 | gönderimde 1-2 |
| Zamanlanmış: `ligKapat` (haftalık, grup başına ~61R/61W ⇒ oyuncu başına ~0,3/gün), `ayKapat` (ay sonu tüm aylık sıralama + %1 yazma) | | | ~0,5 | ~0,5 |
| **Ağırlıklı ortalama** | | **~20 çağrı** | **~360 okuma** | **~26 yazma** |

Ürün eşlemesi: Auth (anonim, sonra Apple/Google), Firestore (tüm veri), Cloud Functions v2 europe-west1 (28 işlev `onCall` + 3 `onSchedule`), Cloud Scheduler (3 iş), FCM (saatlik `send`), Remote Config (`cevrimici_acik`, `icerik`, `gelir`; oyuncu başına ~2 getirme/gün varsayım), Cloud Build + Artifact Registry (dağıtımda).

### Günlük yük tahmini (360 R, 26 W, 20 çağrı/DAU)
| Günlük aktif oyuncu | Okuma/gün | Yazma/gün | İşlev çağrısı/ay | Spark Firestore kotası |
|---|---|---|---|---|
| 100 | 36.000 | 2.600 | 60 bin | sığar (okumanın %72'si) |
| 1.000 | 360.000 | 26.000 | 0,6 M | **okuma 7x aşılır, yazma aşılır** |
| 10.000 | 3,6 M | 260 bin | 6 M | 72x / 13x |
| 50.000 | 18 M | 1,3 M | 30 M | 360x / 65x |

Yük betiği (`sunucu/test/yuk.js`, 240 oyuncu, ~4.100 istek ⇒ oyuncu başına ~17 istek, hileli ve yinelemeli istekler dâhil) bu 20 çağrı/gün varsayımıyla uyumlu; ama betik gecikme ya da kota ölçmez (sahte bellek içi db ve emülatör, test_sonuclari.md), yalnızca çağrı sayısı ölçeğini doğrular.

### Aylık maliyet hesabı (USD; Firestore varsayılan fiyat)
Çağrı başına varsayım: 0,5 sn, 0,25 vCPU, 0,25 GiB (doğrulanamadı; ±2x). Çıkış ~80 KB/DAU/gün (sıralama 50 satır x3, lig, sohbet).
| DAU | Firestore okuma | Firestore yazma | Functions (çağrı+CPU+bellek) | Çıkış 0,12/GB | Remote Config | **Toplam (orta)** | Aralık |
|---|---|---|---|---|---|---|---|
| 100 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| 1.000 | ~2,8 | ~0,2 | 0 | 0 | 0 | **~3** | 1-6 |
| 10.000 | ~32 | ~6,5 | ~16 | ~2 | 0 | **~57** | 30-100 |
| 50.000 | ~162 | ~35 | ~105 | ~14 | ~9 | **~325 + Auth** | 200-600 |
Auth: 50.000 DAU ≈ 150.000 MAU olabilir; 50K üstü fiyat doğrulanamadı, bu satıra ekle. Scheduler 3 iş ücretsiz (fatura hesabında başka iş yoksa). Depolama ihmal edilebilir: `denemeler` TTL'siz birikir (50K DAU'da yılda ~9 GB ≈ 1,6 USD/ay, ikinci yıl artar). Artifact Registry'de 28 işlev imajı 500 MB'ı aşabilir (cent düzeyi; temizlik ilkesi koy) - doğrulanamadı.

## 3. (c) Kademeli plan
| Aşama | DAU | Katman | Aylık USD | Not |
|---|---|---|---|---|
| 0 | oyun çevrimdışı, `cevrimici_acik=false` | Firebase kullanılmaz | 0 | ANAYASA §8: çevrimdışı tam oynanır |
| 1 | kapalı test, <=100 | Blaze (işlev dağıtımı için), kotalar içinde | ~0 | kart gerekir; harcama yok |
| 2 | 100-~1.000 | Blaze | 0-6 | Spark'ın okuma kotası ~140 DAU'da bitecekti: bu aralıkta Blaze zorunlu |
| 3 | 1.000-~3.000 | Blaze | 3-15 | 10 USD uyarısı burada çalar; §4 düzeltmeleri bitmiş olmalı |
| 4 | 3.000-10.000 | Blaze | 15-100 | önbellek + toplulaştırma ile ~yarı |
| 5 | 10.000-50.000 | Blaze | 60-600 | gelir/DAU (ARPDAU) ile karşılaştır; maliyet/DAU ≈ 0,006 USD/gün |

Bütçe önerisi (kullanıcının 10 USD isteğinin devamı): aylık 10 USD bütçe, uyarılar %50/%90/%100; ek olarak 25 ve 50 USD'lik ikinci bütçe. **Bütçe uyarısı harcamayı durdurmaz.** Gerçek üst sınır araçları: (1) işlev `maxInstances` (şimdi 10; düşürülebilir), (2) Remote Config `cevrimici_acik=false` ile istemciyi susturma (anahtar var; istemci bağlandığında çağrıları durdurur), (3) Firestore kurallarıyla okuma kısıtı, (4) faturayı bütçe bildirimiyle otomatik kapatma (Google'ın belgelediği desen; kendisi bir işlev ister ve gecikmeli; doğrulanamadı, uygulanmadı). Önerilen: elle takip + haftada bir maliyet raporuna bak.

## 4. (d) Neyi bozabilir / maliyet düzeltmeleri (koda DOKUNULMADI; öneri)
1. **`bildirimGonder` ölçeklenmez**: her saat tüm `cihaz` belgelerini okur ve gönderimleri tek tek `await` eder; `onSchedule` için `timeoutSeconds` verilmemiş (diğer ikisi 540). Varsayılan zaman aşımı ve sıralı gönderim birkaç yüz cihazdan sonra işi yarıda keser (zaman aşımı değeri doğrulanamadı). Çare: cihaza yerel saat kovası alanı + `where` ile yalnız o saatte uygun olanları oku, `sendEach` ile 500'lü toplu gönder, `timeoutSeconds: 540`. Kazanç: ~36 okuma/DAU ⇒ ~3.
2. **`ligeYerlestir` her oyuncu her hafta 60 gölge belgesi okur** (ilk puanda). Çare: haftalık tek "gölge havuzu" belgesi (kademe başına bir belge, ligKapat yazar) ⇒ 60 okuma yerine 1. Kazanç ~13 okuma/DAU. Ayrıca bileşik dizin sınanamadı (test_sonuclari.md).
3. **`siralamaTablosu` 50 satır x 3 sekme, `ligTablosu` 31 okuma**: her açılışta. Çare: istemci önbelleği (5-10 dk), sekme başına 25 satır, tabloyu `ligKapat`/skor yazarken güncellenen tek özet belgesinde tut ⇒ ~210 okuma/DAU ⇒ ~40.
4. **Sohbet dinleyici çarpanı**: kurallar `mesajlar` okumasına doğrudan izin veriyor; canlı dinleme 30 üyede her mesajı 30 kez okutur. Çare: dinleyici yerine açılışta sayfalama (son 30) ve elle yenile; ya da işlev üzerinden. Maliyet ittifak üyesi başına ~190 okuma/gün.
5. **`denemeler`, vuruş kayıtları, kapanmış raporlar silinmiyor** (firebase_kurulum.md B-12: TTL yok). TTL silme 0,01 USD/100K ücretlidir; ucuz ama depolama sınırsız büyür.
6. Sıcak belgeler: `lig_sayaclari` (hepsi tek belge, ~1 yazma/sn önerisi) ve boss belgesi; 10.000 DAU'da pazartesi yoğunluğu `ABORTED` ve gecikme üretir (shard gerekir; test_sonuclari.md zaten uyarıyor).
7. Maliyet olayı: botlar/App Check kapalıysa herkes anonim hesapla işlev çağırıp fatura şişirebilir. `APP_CHECK=1` yayından önce açılmalı (Play Integrity kotası doğrulanamadı).
Bu düzeltmelerle okuma ~360 ⇒ ~120/DAU: 10.000 DAU Firestore ~12 USD, toplam ~35 USD; 50.000 DAU toplam ~200-250 USD (işlev CPU'su baskın kalır).

## 5. (b) Fonksiyonsuz mimari önerisi

Önce olgu: **Spark'a geçmek işlev dışında Firestore kotasını çözmez** (§2). Fonksiyonsuz da olsa >~150-400 DAU için Blaze gerekir; "işlevsiz" kazancı yalnız işlev bedeli (10.000 DAU'da ~16 USD, 50.000'de ~105 USD) ve Cloud Run'ın saldırı yüzeyidir.

| İş | Fonksiyonsuz yapılır mı | Nasıl / risk |
|---|---|---|
| Sohbet gönder | Evet (kurallarla) | `create` kuralı: üye mi (`exists` ittifak üyesi), `uid==auth.uid`, metin uzunluğu, `request.time` ile kişi başı hız sınırı belgesi. **Küfür filtresi (TR/EN) kurallarda yapılamaz** (döngü/regex sınırlı) ⇒ Apple 1.2/Play UGC zorunluluğu zayıflar; istemci filtresi atlatılır. Orta-yüksek risk. |
| Şikâyet, engel | Evet | `raporlar` create kuralı (kendi şikâyet kimliği), eşik gizlemesi kurallarla sayaç artırarak kısmen; moderatör işlemi bir yönetim betiği ile |
| Bildirim kaydı | Zaten istemci yazımı (`cihaz`) | Gönderim zamanlı iş ister (aşağıda) |
| Skor, sıralama, lig puanı | **Hayır, ANAYASA §8'e aykırı** | Kural yalnız aralık/artış tavanı ve yazma sıklığı doğrular; oyun doğrulaması yoktur. Mevcut sunucu da yeniden oynatamıyor (test_sonuclari.md "skor doğrulamanın sınırı") ama sürenin ve özetin denetimi + tek yazar kuralı vardı; fonksiyonsuzda herkes `puan` yazar. Tabloyu hileciler ele geçirir. |
| Ödül (elmas, sandık) | **Hayır** | Ödül belgesi istemciyle açılırsa sınırsız elmas ⇒ bu ödüller kozmetik/elmas olduğundan mağaza gelirini (IAP bağlantılı) etkiler |
| İttifak boss canı | **Hayır** | Ortak can barı istemci yazar ⇒ tek kötü üye boss'u bitirir; kural üye başı tavan koyabilir ama toplamı doğrulayamaz |
| Davet kodu ödülü, yayıncı sayacı | **Hayır** | Çift hesap ve sayaç şişirme (yayıncı payı parayla ilişkili) |
| Lig kapanışı, ay unvanı, bildirim gönderme (zamanlanmış) | **Evet, ama Cloud Scheduler yerine dış koşucu** | GitHub Actions cron (ücretsiz katman, depo gizliye alınınca dakikaları sınırlı; doğrulanamadı) + Admin SDK; servis hesabı anahtarı Actions gizlisidir (kullanıcı kurar). Spark'ta da çalışır; yine Firestore kotası bağlar |
| Hesap silme | Kısmen | İstemci kendi belgelerini siler (kural izin verirse) ama `collectionGroup` temizliği (sıralama, lig, mesaj) ve Auth kullanıcısı için Admin gerekir; Apple/Play şartı için güvenilir değil |

Sonuç: **fonksiyonsuz = "güvenmeyen sunucu"**. Yalnız sohbet/şikâyet/engel/bildirim-kaydı + zamanlı işler fonksiyonsuz taşınabilir; puan, ödül, boss, davet taşınamaz. Bunların sunucuda kalması için ya Blaze ya da Firebase dışı ücretsiz bir HTTP koşucusu (ör. Cloudflare Workers gibi) gerekir; ikincisi yeni servis olduğundan §14b'ye göre ayrıca kullanıcıya sorulur ve kotaları doğrulanamadı. Anayasa değişmeden fonksiyonsuz seçenek **yok**.

## 6. (d) Öneri ve karşı ölçü
**Öneri:** (1) Mağazaya çevrimiçi kapalı çık; (2) çevrimiçi açılacağında Blaze + 10 USD (ve 25/50 USD) bütçe uyarısı; (3) açmadan önce §4'ün 1-3. maddeleri; (4) `APP_CHECK=1`; (5) 1.000 DAU'ya kadar maliyet ~0-6 USD olduğundan fonksiyonsuz mimariye geçilmez.
**Karşı ölçü / bozabilecek:** (a) Blaze'de tavan yok: viral bir artış veya saldırı bütçeyi uyarıdan önce aşar (çare: App Check, maxInstances, `cevrimici_acik`); (b) tahminler istemci bağlı olmadan yapıldı: gerçek sıklık 2x farklıysa maliyet de 2x oynar, ilk 2 haftada gerçek kullanım Firebase konsolundan okunup §2 tablosu güncellenmeli; (c) Firestore konum fiyatı ve Auth MAU fiyatı doğrulanamadı; (d) optimizasyonlar (gölge havuzu, özet belge) sunucu kodunu değiştirir ve yeniden emülatör sınaması ister.

## KARAR GEREKLİ (kullanıcı)
- Blaze'e geçiş (kart, Firebase/Google Cloud hesabı) ve bütçe uyarıları: çevrimiçi özellikler açılacağı zaman. Öneri: şimdi geçme; çevrimiçiyi kapalı yayınla.
- Fonksiyonsuz mimari ANAYASA §8'i gevşetmeyi gerektirir; öneri: gevşetme.

## 7. Maliyet düzeltmeleri UYGULANDI (22 Aralık 2026, dal `kol-sunucu-maliyet`; yalnız `sunucu/` + `kaynak/sunucu/istemci.js` sabiti + notlar)
Ölçüm: `cd sunucu && npm run okuma -- 200 120` (200 oyuncu, 24 saatlik tipik gün, sahte db'nin faturalanan-okuma sayacı; `test/okuma_olc.js`). İkinci sütun etkinliğin 24 saate yayıldığı seyrek durum (önbellek isabeti en düşük): `npm run okuma -- 200 1440`. Aynı betik düzeltmeden önceki kodla koşuldu ("önce").
| Bileşen (oyuncu başına günlük okuma) | Önce | Sonra (yoğun, 2 sa pencere) | Sonra (seyrek, 24 sa) | Ne yapıldı |
|---|---|---|---|---|
| `profil` + `denemeAc` + `yedekle` x3 + `meclis` | 11,5 | 11,5 | 11,5 | değişmedi |
| `denemeBitir` (+ `ligeYerlestir`) | 74 | 16,3 | 16,3 | 60 gölge belgesi yerine `golge_havuzu/{hafta}_{kademe}` tek belge (+ süreç belleği); havuzda ham uid yok |
| `ligTablosu` x2 | 62 | 4 | 4 | `lig_ozetleri/{grup}` özeti (üyelik + özet = 2 okuma); özet yerleşim ve skor sonrası ayrı, grup başına sıralı işlemle güncellenir; özet yoksa üyelerden bir kez kurulur |
| `siralamaTablosu` x3 | 137,8 | 10,1 | 62,6 | `siralama_ozetleri/{dönem}` süreli önbellek (günlük 5 dk, haftalık 15 dk, aylık 1 sa); özel `adet` önbelleği atlar. Yoğunlukla artan kazanç: 10.000 DAU'da ~1 |
| `bildirimGonder` (24 tarama, cihaz = 1,5 x oyuncu) | 36 | 19,6 | 19,6 | yalnız yerel saati 09-22 olan `utcFarkDk` dilimleri okunur (`in`, sayfalı); gönderim `sendEach` 500'lük parça + eşzamanlı yazma; `timeoutSeconds: 540` + 480 sn süre bütçesi |
| Sohbet, yalnız ittifak üyesi (%30), canlı dinleme (model) | 60 | 12 + açılış 35 (ölçüldü) | aynı | kural değişmedi; istemci sözleşmesi: açılışta `mesajlar` (son 30), sonra yalnız `sonra`; dinleme yalnız ekran açıkken (%20 varsayım) |
| **Ağırlıklı günlük okuma / oyuncu** | **~339** | **~76** | **~128** | hedef <=150 sağlandı (seyrekte de) |
Yazma: 21,3 -> 27,1 (seyrek 28,4)/oyuncu/gün: özet satırı + havuz/önbellek yazımları (+~6 yazma = +~0,5 USD/10.000 DAU/gün; okuma tasarrufu bunun çok üstünde). Düzeltilmiş tahmin: okuma ~340 -> ~76-130; 10.000 DAU'da Firestore okuma ~32 USD/ay -> ~8-14 USD/ay (§2 fiyatlarıyla; ölçüm sahte db, gerçek Firestore kotası ölçülmedi).
Kod ayrıntıları ve sınırlar:
- `denemeAc` `denemeler/{id}.expireAt` (30 gün) yazar; `lig_ozetleri`, `siralama_ozetleri`, `golge_havuzu` da `expireAt` taşır. TTL politikaları `firestore.indexes.json` `fieldOverrides` içinde (`"ttl": true`) bildirilidir; açılış adımı `notlar/firebase_kurulum.md` B-12. Mevcut (düzeltme öncesi) `denemeler` belgeleri `expireAt` taşımaz. Sohbet mesajı ve kapanmış rapor saklama süresi hâlâ kullanıcı kararı.
- Özet belgeleri istemciye KAPALI (kural testi eklendi), satırlarda ham uid yok (anahtar `sha256(uid:bağlam)`); `hesapSil` özetlerden satırı ve ilgili önbellek belgelerini siler (testli). Gölge havuzunda kimliksiz gölge kayıtları 35 güne kadar kalır.
- Sıralama önbelleği bayatlığı: oyuncunun kendi yeni puanı sıralamada en çok 5 dk (günlük) geç görünür; skor yanıtı puanı zaten verir. Bunu istemci ekranı belirtmeli.
- Lig özeti, grup başına süreç içi sıralı ayrı işlemle güncellenir: skor transaction'ına eklenince 200 oyunculu emülatör yükünde `denemeBitir` 175 sn'ye çıktı (ortak belge kilidi); ayrılınca en uzun çağrı 6,5 sn, toplam süre 45 sn (önceki ölçüm 46,8 sn). Çok örnekli üretimde nadiren eski satır kalabilir, bir sonraki skorda düzelir.
- `bildirimGonder` yalnız `utcFarkDk` alanı olan cihazları tarar (istemci her kayıtta yazmalı); gece dilimleri ve geçersiz belirteç silme sınandı (sahte db). Gerçek FCM `sendEach` sınanmadı. Sorgu için yeni bileşik dizin gerekmez (eşitlik + `in` + belge adı; emülatör dizin aramaz, `firebase deploy` sırasında konsol uyarırsa eklenecek).
- Sınamalar (22 Aralık 2026): `npm test` 47/47 (sahte db; 9 yeni sınama `test/maliyet.test.js`), `npm run kurallar` 6/6 (yeni: özet koleksiyonları kapalı), `npm run yuk` ve `npm run yuk:emulator` (200 oyuncu) değişmezler sağlandı, `npm run islevler` emülatörde; 29 işlev (yeni: `mesajlar`).
