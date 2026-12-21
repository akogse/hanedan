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
module.exports = { oku, kullanici };
