# Firebase kurulumu (N139)

Hesap açma, giriş, şifre ve kart adımlarını **yalnız proje sahibi** yapar. Depoya anahtar, servis hesabı dosyası,
`google-services.json`, `GoogleService-Info.plist` ya da `.env` konmaz (`sunucu/.gitignore`; Codemagic'te gizli değişken olarak verilir).

## A. Hesapsız (şimdi; yalnız Java gerekir)
1. JDK 21 ve Node 22 (kurulum kararı proje sahibinde; bu iş bilgisayarına kurulmadı).
2. `cd sunucu && npm install && (cd functions && npm install)`
3. `npm test` ve `npm run yuk` (Java istemez).
4. Kural testleri: `npx firebase-tools emulators:exec --only firestore --project demo-hanedan "node --test test/kurallar.test.mjs"`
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
12. Temizlik (TTL): `denemeler`, sohbet mesajları ve kapanmış raporlar için saklama süresi belirlenip Firestore TTL açılmalı (kodda henüz yok).

## C. Açmadan önce eksikler (kodda YOK)
- İstemcide Firebase SDK / Capacitor eklentileri: anonim giriş, Apple/Google bağlama (`linkWithCredential`; kimlik başka hesaptaysa
  `cekirdek/kayit.js sec()` ile ileri kayıt seçilir), bildirim belirteci, Remote Config okuma.
- Ekranlar: lig, ittifak, boss, sohbet (koşul kabulü, şikâyet, engelle), davet kodu, hesap silme. `kaynak/sunucu/istemci.js` bağlanmadı.
- Ödüllerin (`oduller/`) oyun kaydına işlenmesi.
- Apple ile giriş kullanılırsa hesap silmede Apple belirteç iptali (revoke).
- Web'den hesap silme talep sayfası (Play şartı), güncel gizlilik metni, mağaza beyanları (`notlar/inceleme/N139/`).
- Satın alma makbuzu doğrulaması (yayıncı gelir payı için gerekir).
- Game Center / Play Games tabloları.
