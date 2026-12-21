// Cloud Functions sarmalayıcıları GERÇEK firebase-functions paketiyle yüklenir; Firestore/Auth yerine sahte konur.
// Emülatör DEĞİL: HTTP, App Check, zamanlayıcı ve dağıtım sınanmaz. functions/node_modules yoksa atlanır.
const test = require("node:test"), assert = require("node:assert");
const path = require("path");
const SahteDb = require("./sahte_db");
const fn = path.join(__dirname, "../functions");
let coz = null;
try {
  coz = (m) => require.resolve(m, { paths: [fn] });
  coz("firebase-functions/v2/https");
} catch {
  coz = null;
}

test("sarmalayıcı: kimlik yalnız auth'tan, hatalar HttpsError", { skip: !coz && "functions/node_modules yok" }, async () => {
  const db = new SahteDb(), silinen = [];
  const sahte = (m, exports) => { const id = coz(m); require.cache[id] = { id, filename: id, loaded: true, exports }; };
  sahte("firebase-admin/app", { initializeApp() {} });
  sahte("firebase-admin/firestore", { getFirestore: () => db });
  sahte("firebase-admin/auth", { getAuth: () => ({ deleteUser: async (u) => silinen.push(u) }) });
  sahte("firebase-admin/messaging", { getMessaging: () => ({ sendEach: async (m) => ({ responses: m.map(() => ({ success: true })) }) }) });
  const f = require("../functions/index.js");
  const cagir = (ad, data, uid = "u1", token = {}) => f[ad].run({ data, auth: uid ? { uid, token } : undefined });

  await assert.rejects(cagir("profil", {}, null), { code: "unauthenticated" });
  assert.strictEqual((await cagir("profil", { uid: "baskasi", kosulKabul: true })).uid, "u1");
  await assert.rejects(cagir("mesajGonder", { metin: "selam", istekId: "a" }), { code: "failed-precondition" });
  await assert.rejects(cagir("raporIncele", { raporId: "x", eylem: "sil" }), { code: "permission-denied" });
  assert.ok((await cagir("denemeAc", { istekId: "a" })).denemeId);
  assert.ok((await cagir("davetKodum", {})).kod); // sarmalayıcının auth'u kodum'un rastgele parametresine geçmemeli
  await cagir("hesapSil", {});
  assert.deepStrictEqual(silinen, ["u1"]);
  assert.strictEqual(db.belgeler.size, 0);
  for (const z of ["ligKapat", "ayKapat", "bildirimGonder"]) await f[z].run({});
});
