# Sunucu (N139, Kol E) — oyuncuya KAPALI

- `functions/cekirdek/` saf kurallar · `functions/servis/` transaction'lı işlemler (db parametre) · `functions/index.js` Cloud Functions sarmalayıcıları
- `firestore.rules`, `firestore.indexes.json`, `firebase.json`, `remoteconfig.template.json`
- `test/`: `npm test` (Java gerekmez; sahte bellek içi db), `npm run yuk`, `npm run kurallar`, `npm run yuk:emulator`, `npm run islevler` (emülatör; Java 25 ister)
- `araclar/dalga_cikar.js`: `kaynak/oyun.js` dalga tablosu değişince çalıştırılır (test unutulursa kırılır)

Kurulum: `notlar/firebase_kurulum.md`. Sonuçlar ve sınırlar: `notlar/inceleme/N139/`.

N144: her sıralama/lig/ittifak/sohbet kaydı `gercek` bayrağı taşır (kural: `cekirdek/dunya.js` `denetle`, test: `test/dunya.test.js`, geçitte `sahte_profil_yasagi`). Gölge kayıtları `golgeler/` (istemciye kapalı); efsane hanedanlar ve Hanedan Meclisi veritabanına yazılmaz, okurken eklenir.
