// Cloud Functions, Auth + Firestore + Functions emülatörlerinde. Çağrılar gerçek HTTP + gerçek kimlik belirteciyle.
// npm run islevler   (APP_CHECK=1 ile ayrıca: belirteçsiz çağrı reddedilmeli)
// Zamanlayıcı emülatörde tetiklenmez: ligKapat / ayKapat / bildirimGonder işleyicileri bu süreçte emülatör db'sine
// karşı .run() ile koşulur. FCM emülatörü yoktur: gönderim burada sahtedir (gerçek FCM'ye bağlanılmaz).
const assert = require("node:assert");
const path = require("node:path");

const PROJE = "demo-hanedan";
for (const x of ["FIRESTORE_EMULATOR_HOST", "FIREBASE_AUTH_EMULATOR_HOST"])
  if (!process.env[x]) throw new Error(x + " yok (emulators:exec ile çalıştırın)");
process.env.GCLOUD_PROJECT = PROJE;
const coz = (m) => require.resolve(m, { paths: [path.join(__dirname, "../functions")] });
const gonderilen = [];
let gonderHatasi = null;
const msj = coz("firebase-admin/messaging");
require.cache[msj] = {
  id: msj, filename: msj, loaded: true,
  exports: { getMessaging: () => ({ sendEach: async (ms) => ({ responses: ms.map((m) => { if (gonderHatasi) return { success: false, error: gonderHatasi }; gonderilen.push(m); return { success: true }; }) }) }) },
};
const f = require("../functions/index.js"); // initializeApp() burada
const { getFirestore } = require(coz("firebase-admin/firestore"));
const { getAuth } = require(coz("firebase-admin/auth"));
const Z = require("../functions/cekirdek/zaman");
const { durustOzet } = require("./yardimci");
const db = getFirestore();

const AUTH = "http://" + process.env.FIREBASE_AUTH_EMULATOR_HOST + "/identitytoolkit.googleapis.com/v1/accounts:";
const FN = "http://127.0.0.1:5001/" + PROJE + "/europe-west1/";
const post = async (url, govde, baslik = {}) => {
  const r = await fetch(url, { method: "POST", headers: { "content-type": "application/json", ...baslik }, body: JSON.stringify(govde) });
  return { durum: r.status, veri: await r.json() };
};
const hesapAc = async () => (await post(AUTH + "signUp?key=demo", { returnSecureToken: true })).veri;
const ham = (ad, data, kisi) => post(FN + ad, { data }, kisi ? { authorization: "Bearer " + kisi.idToken } : {});
async function cagir(ad, data, kisi) {
  const r = await ham(ad, data, kisi);
  assert.strictEqual(r.durum, 200, ad + " " + r.durum + " " + JSON.stringify(r.veri));
  return r.veri.result;
}
async function reddedilir(ad, data, kisi, durum, ileti) {
  const r = await ham(ad, data, kisi);
  assert.strictEqual(r.veri.error?.status, durum, ad + " " + JSON.stringify(r.veri));
  if (ileti) assert.strictEqual(r.veri.error.message, ileti, ad);
}
const sinanan = new Set();
const ad = (x) => (sinanan.add(x), x);

async function appCheck() {
  const a = await hesapAc();
  await reddedilir("profil", { kosulKabul: true }, a, "UNAUTHENTICATED");
  assert.strictEqual((await db.doc("kullanicilar/" + a.localId).get()).exists, false);
  console.log("SONUÇ: APP_CHECK=1 iken App Check belirteci olmayan girişli çağrı reddedildi");
}

async function hepsi() {
  const [a, b, c] = [await hesapAc(), await hesapAc(), await hesapAc()];
  await reddedilir(ad("profil"), {}, null, "UNAUTHENTICATED", "giris");
  // uydurma belirteç burada sınanamaz: emülatör belirteç imzasını doğrulamaz
  assert.strictEqual((await cagir("profil", { uid: "baskasi", ad: "Aybek", kosulKabul: true }, a)).uid, a.localId);
  for (const k of [b, c]) await cagir("profil", { kosulKabul: true }, k);

  // yedek
  assert.strictEqual((await cagir(ad("yedekle"), { rev: 0, kayit: { bolum: 3 } }, a)).rev, 1);

  // davet: kod, kullanım; davet edenin ödülü ilk savaştan sonra
  const { kod } = await cagir(ad("davetKodum"), {}, a);
  await cagir(ad("davetKullan"), { kod }, b);
  await db.doc("yayinci_kodlari/YAYIN1").set({ yayinciId: "y", aktif: true, sayi: 0 });
  await cagir(ad("yayinciKullan"), { kod: "YAYIN1" }, b);
  const elmas = await cagir(ad("odulAl"), { odulId: "davet", istekId: "o1" }, b);
  assert.strictEqual(elmas.alindi, true);
  await reddedilir("odulAl", { odulId: "davet", istekId: "o2" }, b, "FAILED_PRECONDITION", "alinmis");

  // deneme (sunucu saati gerçek: açılış anı geriye alınır)
  const d = await cagir(ad("denemeAc"), { istekId: "g1" }, b);
  const { ozet, gecenMs } = durustOzet(d);
  await db.doc("denemeler/" + d.denemeId).update({ acildi: Date.now() - gecenMs });
  const sonuc = await cagir(ad("denemeBitir"), { denemeId: d.denemeId, ozet }, b);
  assert.strictEqual(sonuc.kabul, true, JSON.stringify(sonuc));
  await reddedilir("denemeAc", { istekId: "g2" }, b, "RESOURCE_EXHAUSTED", "hak_bitti");
  assert.ok((await db.doc("kullanicilar/" + a.localId + "/oduller/davet_1").get()).exists, "davet eden ödülü");
  assert.strictEqual((await db.doc("yayinci_kodlari/YAYIN1").get()).data().etkin, 1);
  assert.ok((await cagir(ad("ligTablosu"), {}, b)).satirlar.length >= 1);
  const acilis = (await db.doc("denemeler/" + d.denemeId).get()).data().acildi;
  const tablo = await cagir(ad("siralamaTablosu"), { donem: Z.donemler(acilis).gunluk }, b);
  assert.ok(tablo.satirlar.some((x) => x.ben));
  const m = await cagir(ad("meclis"), {}, b);
  assert.ok(m.meclis.gorevler.length);
  await reddedilir(ad("meclisOdulu"), { gorevId: "yok" }, b, "INVALID_ARGUMENT", "gorev");

  // ittifak
  const { id } = await cagir(ad("ittifakKur"), { ad: "Hanedan Bir", istekId: "k" }, a);
  await cagir(ad("ittifakKatil"), { id }, b);
  await cagir("ittifakKatil", { id }, c);
  await cagir(ad("ittifakRol"), { hedef: b.localId, rol: "yardimci" }, a);
  await cagir(ad("ittifakAt"), { hedef: c.localId }, b);

  // boss
  const v = await cagir(ad("bossVurusAc"), { istekId: "v" }, b);
  await db.doc("kullanicilar/" + b.localId + "/denemeler/" + v.vurusId).update({ acildi: Date.now() - 150e3 });
  assert.strictEqual((await cagir(ad("bossVurusBitir"), { vurusId: v.vurusId, hasar: 1000 }, b)).kabul, true);
  const hafta = Z.haftaNo(Date.now());
  const bossRef = db.doc("ittifaklar/" + id + "/boss/" + hafta);
  await bossRef.update({ kalan: 0, bitti: true });
  assert.ok((await cagir(ad("bossOdulu"), { hafta }, b)).t);

  // sohbet, şikâyet, moderatör, engel
  const { mesajId } = await cagir(ad("mesajGonder"), { metin: "selam", istekId: "m" }, a);
  const sayfa = await cagir(ad("mesajlar"), { adet: 30 }, a);
  assert.ok(sayfa.some((m) => m.id === mesajId), "sohbet sayfası mesajı getirmedi");
  assert.strictEqual((await cagir("mesajlar", { sonra: Date.now() + 1e5 }, a)).length, 0);
  await cagir(ad("sikayet"), { mesajId, neden: "spam" }, b);
  await cagir(ad("engelle"), { hedef: a.localId }, b);
  const raporId = mesajId + "_" + b.localId;
  await reddedilir(ad("raporIncele"), { raporId, eylem: "sil" }, b, "PERMISSION_DENIED", "moderator");
  await getAuth().setCustomUserClaims(c.localId, { moderator: true });
  const mod = await yenile(c);
  assert.strictEqual((await cagir("raporIncele", { raporId, eylem: "sil" }, mod)).durum, "sil");
  await cagir("ittifakAyril", {}, b);
  sinanan.add("ittifakAyril");

  // zamanlanmış işler (işleyici emülatör db'sine karşı)
  const gecenHafta = Z.haftaNo(Date.now()) - 1;
  await db.doc("lig_gruplari/eski").set({ hafta: gecenHafta, kademe: 0, kapandi: false });
  await db.doc("lig_gruplari/eski/lig_uyeleri/" + a.localId).set({ gercek: true, uid: a.localId, ad: "Aybek", puan: 50, t: 1 });
  await f.ligKapat.run({});
  await f.ligKapat.run({});
  assert.strictEqual((await db.doc("lig_gruplari/eski").get()).data().kapandi, true);
  assert.ok((await db.doc("kullanicilar/" + a.localId + "/oduller/lig_" + gecenHafta).get()).exists);
  ad("ligKapat");
  await f.ayKapat.run({});
  assert.ok((await db.doc("kullanicilar/" + b.localId + "/oduller/unvan_" + Z.ayAnahtar(Date.now() - 864e5)).get()).exists || new Date().getDate() === 1, "ay unvanı");
  ad("ayKapat");
  // bildirim: seçim kuralı saate bağlı; hazine dolu + uzun süredir oynanmamış
  const cihaz = db.doc("cihaz/" + a.localId);
  await cihaz.set({ token: "sahte", izin: true, dil: "tr", utcFarkDk: (12 - new Date().getUTCHours()) * 60, hazineDolum: Date.now() - 3600e3, sonOynama: Date.now() - 3 * 864e5 });
  await f.bildirimGonder.run({});
  assert.ok(gonderilen.length >= 1, "bildirim seçilmedi");
  assert.ok(Object.keys((await cihaz.get()).data().gonderilen).length >= 1);
  const n = gonderilen.length;
  await f.bildirimGonder.run({});
  await f.bildirimGonder.run({});
  assert.ok(gonderilen.length <= n + 1, "aynı bildirim gün içinde yinelendi");
  await cihaz.update({ gonderilen: {} });
  gonderHatasi = Object.assign(new Error("x"), { code: "messaging/registration-token-not-registered" });
  await f.bildirimGonder.run({});
  assert.strictEqual((await cihaz.get()).exists, false, "geçersiz belirteç silinmedi");
  ad("bildirimGonder");

  // hesap silme: veri + Auth kullanıcısı
  await cagir(ad("hesapSil"), {}, b);
  await assert.rejects(getAuth().getUser(b.localId), { code: "auth/user-not-found" });
  assert.strictEqual((await db.doc("kullanicilar/" + b.localId).get()).exists, false);
  assert.strictEqual((await db.collectionGroup("oyuncular").where("uid", "==", b.localId).get()).size, 0);

  const tanimli = Object.keys(f).sort();
  assert.deepStrictEqual(tanimli.filter((x) => !sinanan.has(x)), [], "sınanmayan işlev var");
  console.log("SONUÇ: " + tanimli.length + " işlevin hepsi emülatörde sınandı, hata 0");
}

// özel yetki yeni belirteçte görünür
async function yenile(kisi) {
  const r = await fetch("http://" + process.env.FIREBASE_AUTH_EMULATOR_HOST + "/securetoken.googleapis.com/v1/token?key=demo", {
    method: "POST",
    headers: { "content-type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "refresh_token", refresh_token: kisi.refreshToken }),
  });
  return { idToken: (await r.json()).id_token };
}

(process.env.APP_CHECK === "1" ? appCheck() : hepsi())
  .then(() => db.terminate())
  .catch((e) => { console.error("BAŞARISIZ:", e); process.exit(1); });
