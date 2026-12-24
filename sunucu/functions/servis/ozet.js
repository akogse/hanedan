// N139 maliyet: okuma azaltan ince özet belgeleri. Hepsi istemciye KAPALIDIR (firestore.rules: varsayılan ret) ve yalnız
// sunucuda üretilir; gerçek kaynak (lig_uyeleri, siralama/*/oyuncular, golgeler) değişmez. Satırlarda kimlik yoktur:
// satır anahtarı sha256(uid:bağlam) özetidir (hesap silmede özetten satır çıkarılır, bkz. servis/hesap.js).
const { createHash } = require("node:crypto");
const G = require("../cekirdek/gorunum");
const D = require("../cekirdek/dunya");
const { oku, sirayla } = require("./ortak");

const GUN_MS = 864e5;
const ozAnahtar = (uid, baglam) => createHash("sha256").update(uid + ":" + baglam).digest("hex").slice(0, 32);

// ---- lig grubu özeti: lig_ozetleri/{grupId} = {satirlar: {anahtar: satır}, expireAt} ----
const ligOzetYolu = (grupId) => "lig_ozetleri/" + grupId;
const ligSatiri = (uid, grupId, k, puan, t) => ({ k: ozAnahtar(uid, grupId), gercek: true, ad: k.ad, ...G.alanlar(k), puan, t });
const golgeAnahtar = (i) => "golge_" + i;
const ligOzetiYeni = (satirlar, simdi) => ({ satirlar, expireAt: new Date(simdi + 35 * GUN_MS) });

// Özeti olmayan (bu düzeltmeden önce açılmış) grup: üyelerden bir kez kurulur. Transaction: aradaki yazma ezilmez.
async function ligOzetiKur(db, grupId, simdi) {
  const ref = db.doc(ligOzetYolu(grupId));
  return db.runTransaction(async (tx) => {
    const var_ = await oku(tx, ref);
    if (var_) return var_;
    const uyeler = (await tx.get(db.collection("lig_gruplari/" + grupId + "/lig_uyeleri"))).docs;
    const satirlar = {};
    for (const d of uyeler) {
      const u = d.data();
      if (u.gercek === false) satirlar[d.id] = { ...u, k: d.id };
      else { const k = ozAnahtar(u.uid, grupId); satirlar[k] = { ...u, k }; delete satirlar[k].uid; }
    }
    const ozet = ligOzetiYeni(satirlar, simdi);
    tx.set(ref, ozet);
    return ozet;
  });
}

// Özet belgesindeki tek satırı yazar (özet yoksa dokunmaz: ligTablosu kurar). Grup başına bu süreçte sıralıdır.
const ligSatiriYaz = (db, grupId, satir, simdi) => sirayla("ligozet/" + grupId, () => db.runTransaction(async (tx) => {
  const ref = db.doc(ligOzetYolu(grupId)), o = await oku(tx, ref);
  if (o) tx.set(ref, { ...o, ...ligOzetiYeni({ ...o.satirlar, [satir.k]: satir }, simdi) });
}, { maxAttempts: 25 }));

// Yerleşim sonrası özet değişikliği: {grupId, satir, yeni?: {golge satırları} (grup açılışı), golgeSil?: anahtar}. Özet yoksa ve grup yeni
// açılmıyorsa dokunmaz (ligTablosu üyelerden kurar). Grup başına bu süreçte sıralı.
const ligOzetiIsle = (db, is, simdi) => sirayla("ligozet/" + is.grupId, () => db.runTransaction(async (tx) => {
  const ref = db.doc(ligOzetYolu(is.grupId)), o = await oku(tx, ref);
  if (!o && !is.yeni) return;
  const satirlar = { ...(is.yeni || o.satirlar) };
  if (is.golgeSil) delete satirlar[is.golgeSil];
  satirlar[is.satir.k] = is.satir;
  tx.set(ref, ligOzetiYeni(satirlar, simdi));
}, { maxAttempts: 25 }));

// ---- sıralama özeti: siralama_ozetleri/{donem} = {t, satirlar:[...ilk 50], expireAt}; yalnız süreli önbellek ----
const SIRALAMA_OMUR_MS = { g: 300e3, h: 900e3, a: 3600e3 }; // günlük/haftalık/aylık tablo en çok bu kadar eski olabilir
const SIRALAMA_ADET = 50;
const siraSatiri = (u, donem) => ({ k: ozAnahtar(u.uid, donem), gercek: true, ad: u.ad, puan: u.puan, t: u.t });

// ---- gölge havuzu: golge_havuzu/{hafta}_{kademe} = {adaylar, expireAt}; geçmiş haftaların gölgeleri değişmez ----
const havuzAnonim = (uid) => createHash("sha256").update("havuz:" + uid).digest("hex").slice(0, 16);
const bellekler = new WeakMap(); // db -> Map (süreç içi; örnekler arası paylaşım yok)
async function golgeHavuzu(db, hafta, kademe, simdi) {
  if (!bellekler.has(db)) bellekler.set(db, new Map());
  const bellek = bellekler.get(db), anahtar = hafta + "_" + kademe;
  if (bellek.has(anahtar)) return bellek.get(anahtar).adaylar;
  const ref = db.doc("golge_havuzu/" + anahtar);
  let ham = (await ref.get()).data();
  if (!ham) {
    const haftalar = [1, 2, 3, 4].map((n) => hafta - n);
    const adaylar = (await db.collection("golgeler").where("kademe", "==", kademe).where("hafta", "in", haftalar).limit(60).get()).docs
      .map((d) => d.data()).map((g) => ({ kaynakUid: havuzAnonim(g.kaynakUid), hafta: g.hafta, puan: g.puan, t: g.t, tarih: g.tarih }));
    ham = { adaylar, expireAt: new Date(simdi + 35 * GUN_MS) };
    await ref.set(ham).catch(() => {}); // yazılamazsa bu çağrı yine çalışır
  }
  if (bellek.size >= 16) bellek.delete(bellek.keys().next().value);
  bellek.set(anahtar, ham);
  return ham.adaylar;
}
const golgeSec = (adaylar, adet, uid, tuz) => D.golgeSec(adaylar, adet, havuzAnonim(uid), tuz);

module.exports = { GUN_MS, ozAnahtar, ligOzetYolu, ligSatiri, golgeAnahtar, ligOzetiYeni, ligOzetiKur, ligOzetiIsle, ligSatiriYaz, SIRALAMA_OMUR_MS, SIRALAMA_ADET, siraSatiri, golgeHavuzu, golgeSec };
