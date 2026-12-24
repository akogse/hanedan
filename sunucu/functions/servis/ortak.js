// Servisler db'yi parametre alır: firebase-admin Firestore ya da testte test/sahte_db.js. Saat de parametredir (sunucu saati).
const { yok } = require("../cekirdek/hata");
// Transaction içinde: önce bütün okumalar, sonra yazmalar (Firestore şartı).
async function oku(tx, ref) {
  const s = await tx.get(ref);
  return s.exists ? s.data() : null;
}
async function kullanici(tx, db, uid) {
  const k = await oku(tx, db.doc("kullanicilar/" + uid));
  if (!k) throw yok("kullanici");
  return k;
}
// Aynı ortak belgeye giden işlemler bu süreçte tek sıraya girer. Admin SDK okurken belgeyi kilitler: aynı belgeyi
// okuyup yazan onlarca transaction birbirini bekler ve "lock timeout" ile düşer (emülatörde görüldü). Doğruluk yine
// transaction'dadır; sıra yalnız çakışmayı azaltır (süreçler arası sıra yoktur, en çok örnek sayısı kadar yarışır).
const siralar = new Map();
function sirayla(anahtar, is) {
  const sonuc = (siralar.get(anahtar) || Promise.resolve()).then(is);
  const kuyruk = sonuc.catch(() => {}).then(() => {
    if (siralar.get(anahtar) === kuyruk) siralar.delete(anahtar);
  });
  siralar.set(anahtar, kuyruk);
  return sonuc;
}
module.exports = { oku, kullanici, sirayla };
