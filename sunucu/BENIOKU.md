# Sunucu (N139, Kol E) — oyuncuya KAPALI

- `functions/cekirdek/` saf kurallar · `functions/servis/` transaction'lı işlemler (db parametre) · `functions/index.js` Cloud Functions sarmalayıcıları
- `firestore.rules`, `firestore.indexes.json`, `firebase.json`, `remoteconfig.template.json`
- `test/`: `npm test` (Java gerekmez; sahte bellek içi db), `npm run yuk`, `npm run kurallar`, `npm run yuk:emulator`, `npm run islevler` (emülatör; Java 25 ister)
- `araclar/dalga_cikar.js`: `kaynak/oyun.js` dalga tablosu değişince çalıştırılır (test unutulursa kırılır)

Kurulum: `notlar/firebase_kurulum.md`. Sonuçlar ve sınırlar: `notlar/inceleme/N139/`.

N144: her sıralama/lig/ittifak/sohbet kaydı `gercek` bayrağı taşır (kural: `cekirdek/dunya.js` `denetle`, test: `test/dunya.test.js`, geçitte `sahte_profil_yasagi`). Gölge kayıtları `golgeler/` (istemciye kapalı); efsane hanedanlar ve Hanedan Meclisi veritabanına yazılmaz, okurken eklenir.

N139 maliyet düzeltmeleri (notlar/inceleme/N139/maliyet.md "Maliyet düzeltmeleri uygulandı"): `functions/servis/ozet.js` (lig/sıralama özetleri, gölge havuzu; istemciye kapalı, satırlarda ham kimlik yok), `servis/bildirim.js` (saatlik tarama), `test/okuma_olc.js` (`npm run okuma`: faturalanan okuma sayacı), `test/maliyet.test.js`.
Sohbet istemci sözleşmesi (kural değişmedi): canlı dinleyici her mesajı her üyeye ayrı okuma olarak faturalar. Açılışta `mesajlar` işleviyle son 30 mesaj, sohbet ekranı açıkken yalnız `sonra` (son görülen `t`) ile yeniler ya da `where(gizli==false).where(t > son).limit(30)` dinleyicisi; ekran kapanınca/arka planda dinleme kapatılır. `cihaz/{uid}.utcFarkDk` her kayıtta yazılmalıdır (bildirim taraması saat dilimine göre sorgular; alanı olmayan cihaz taranmaz).
