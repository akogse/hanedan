# Sunucu (N139, Kol E) — oyuncuya KAPALI

- `functions/cekirdek/` saf kurallar · `functions/servis/` transaction'lı işlemler (db parametre) · `functions/index.js` Cloud Functions sarmalayıcıları
- `firestore.rules`, `firestore.indexes.json`, `firebase.json`, `remoteconfig.template.json`
- `test/`: `npm test` (Java gerekmez; sahte bellek içi db), `npm run yuk`, `npm run kurallar` (Java ister, ÇALIŞTIRILMADI)
- `araclar/dalga_cikar.js`: `kaynak/oyun.js` dalga tablosu değişince çalıştırılır (test unutulursa kırılır)

Kurulum: `notlar/firebase_kurulum.md`. Sonuçlar ve sınırlar: `notlar/inceleme/N139/`.
