# Firebase kurulumu (N139)

Hesap açma, giriş, şifre ve kart adımlarını **yalnız proje sahibi** yapar. Depoya anahtar, servis hesabı dosyası,
`google-services.json`, `GoogleService-Info.plist` ya da `.env` konmaz (`sunucu/.gitignore`; Codemagic'te gizli değişken olarak verilir).

## A. Hesapsız (şimdi; yalnız Java gerekir)
1. Java 25 (firebase-tools 16 şartı; taşınabilir Temurin JRE zip yeter, yalnız komutta `JAVA_HOME` + `PATH`) ve Node 22.
2. `cd sunucu && npm install && (cd functions && npm install)`
3. `npm test` ve `npm run yuk` (Java istemez).
4. Emülatör sınamaları: `npm run kurallar`, `npm run yuk:emulator`, `npm run islevler`
5. Bütün emülatörler: `npx firebase-tools emulators:start --project demo-hanedan`
   (`demo-` ile başlayan proje kimliği gerçek projeye bağlanmaz, giriş istemez.)

## B. Gerçek proje (proje sahibi)
1. console.firebase.google.com → Proje ekle (ör. `hanedan-kusatmasi`). Google Analytics: kapalı.
2. Firestore oluştur: **üretim modu**, konum **europe-west1** (sonradan değiştirilemez).
3. Authentication → Anonim, Google, Apple'ı aç. Apple için Apple Developer'da "Sign in with Apple" yetkisi ve anahtarı gerekir.
4. **Blaze** planına geç (Cloud Functions ve zamanlayıcı ister; kart gerekir). Google Cloud → Billing → Budgets: 10 USD, %50/%90/%100 uyarı.
   Bütçe uyarısı harcamayı DURDURMAZ, yalnız haber verir.
5. Uygulamaları ekle: iOS ve Android, paket kimliği `capacitor.config.json` içindeki `appId`. Yapılandırma dosyalarını depoya koyma.
6. Kendi bilgisayarında: `npx firebase-tools login`, `npx firebase-tools use --add` (`.firebaserc` depoya girmez).
7. Yayın: `npx firebase-tools deploy --only firestore,functions,remoteconfig`
8. App Check (App Attest / Play Integrity) kur; istemci hazır olunca functions ortamında `APP_CHECK=1`.
9. FCM: iOS için APNs anahtarını Cloud Messaging ayarlarına yükle.
10. Moderatör yetkisi (kendi hesabın): admin SDK ile `getAuth().setCustomUserClaims(uid, {moderator: true})`.
11. Yayıncı kodu: konsoldan `yayinci_kodlari/KOD` belgesi `{yayinciId, aktif: true, sayi: 0}` (KOD büyük harf/rakam).
12. Temizlik (TTL, N139 maliyet): kod `expireAt` (Timestamp) alanını yazar; Firestore TTL politikası `firestore.indexes.json` `fieldOverrides` içinde (`"ttl": true`) bildirilidir ve `deploy --only firestore` ile açılır (elle: `gcloud firestore fields ttls update expireAt --collection-group=<ad> --enable-ttl`). Silme gecikmeli çalışır (genelde 24 saat içinde), silme başına 0,01 USD/100K.
    | Koleksiyon | expireAt | Neden |
    |---|---|---|
    | `denemeler` | açılıştan 30 gün sonra | yinelenen isteğin sonucu ve boss/hesap silme eşlemesi yalnız aynı gün; 30 gün pay |
    | `lig_ozetleri` | yazıldıktan 35 gün sonra | hafta kapanınca tablo okunmaz; skor yazıldıkça süre yenilenir |
    | `siralama_ozetleri` | yazıldıktan 2 gün sonra | önbellek; 5-60 dk ömürlü, süre dolunca zaten yeniden kurulur |
    | `golge_havuzu` | yazıldıktan 35 gün sonra | geçmiş 4 haftanın gölge adayları |
    Sohbet mesajları ve kapanmış raporlar için saklama süresi hâlâ karar bekler (kullanıcı kararı; kodda expireAt YOK). Mevcut `denemeler` belgeleri `expireAt` taşımaz: eski kayıtlar için bir kez betikle doldurulmalı ya da elle silinmeli.

## C. Açmadan önce eksikler (kodda YOK)
- İstemcide Firebase SDK / Capacitor eklentileri: anonim giriş, Apple/Google bağlama (`linkWithCredential`; kimlik başka hesaptaysa
  `cekirdek/kayit.js sec()` ile ileri kayıt seçilir), bildirim belirteci, Remote Config okuma.
- Ekranlar: lig, ittifak, boss, sohbet (koşul kabulü, şikâyet, engelle), davet kodu, hesap silme. `kaynak/sunucu/istemci.js` bağlanmadı.
- Ödüllerin (`oduller/`) oyun kaydına işlenmesi.
- Apple ile giriş kullanılırsa hesap silmede Apple belirteç iptali (revoke).
- Web'den hesap silme talep sayfası (Play şartı), güncel gizlilik metni, mağaza beyanları (`notlar/inceleme/N139/`).
- Satın alma makbuzu doğrulaması (yayıncı gelir payı için gerekir).
- Game Center / Play Games tabloları.
