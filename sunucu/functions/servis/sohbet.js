// İttifak sohbeti: süzgeç, hız sınırı, şikâyet, engel, rapor kuyruğu, moderatör eylemi (Apple 1.2).
const { oku, kullanici } = require("./ortak");
const { gecersiz, olmaz, yok, yetkisiz, sinir, kimlik } = require("../cekirdek/hata");
const C = require("../cekirdek/sohbet");
const G = require("../cekirdek/gorunum");

const NEDENLER = ["kufur", "taciz", "spam", "diger"];
const mesajKimlik = (x) => {
  if (typeof x !== "string" || !/^[A-Za-z0-9_-]{1,129}$/.test(x)) throw gecersiz("mesaj");
  return x;
};

async function gonder(db, uid, { metin, istekId } = {}, simdi) {
  kimlik(istekId, "istek");
  const d = C.mesajDenetle(metin);
  if (d.neden) throw gecersiz(d.neden);
  const mesajId = uid + "_" + istekId, hizRef = db.doc("kullanicilar/" + uid + "/sayaclar/sohbet");
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid);
    if (!k.ittifakId) throw olmaz("uye_degil");
    if (!k.kosulKabul) throw olmaz("kosul");
    if (k.susturma > simdi) throw yetkisiz("susturuldu");
    const mRef = db.doc("ittifaklar/" + k.ittifakId + "/mesajlar/" + mesajId);
    const var_ = await oku(tx, mRef), h = await oku(tx, hizRef);
    if (var_) return { mesajId };
    const son = C.hizSinifi(h?.son, simdi);
    if (!son) throw sinir("yavas");
    tx.set(hizRef, { son });
    tx.set(mRef, { gercek: true, uid, ad: k.ad, ...G.alanlar(k), metin: d.metin, t: simdi, gizli: false, sikayet: 0 });
    return { mesajId };
  });
}

// Bir kişi bir mesajı bir kez şikâyet edebilir; eşik aşılınca mesaj inceleme beklemeden gizlenir.
async function sikayet(db, uid, { mesajId, neden } = {}, simdi) {
  mesajKimlik(mesajId);
  if (!NEDENLER.includes(neden)) throw gecersiz("neden");
  const rRef = db.doc("raporlar/" + mesajId + "_" + uid);
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid);
    if (!k.ittifakId) throw olmaz("uye_degil");
    const mRef = db.doc("ittifaklar/" + k.ittifakId + "/mesajlar/" + mesajId);
    const m = await oku(tx, mRef), r = await oku(tx, rRef);
    if (!m) throw yok("mesaj");
    if (m.uid === uid) throw gecersiz("kendi_mesaji");
    if (r) return { alindi: true };
    const n = m.sikayet + 1;
    tx.update(mRef, { sikayet: n, gizli: m.gizli || n >= C.GIZLEME_ESIGI });
    tx.set(rRef, { bildiren: uid, hedef: m.uid, mesajId, ittifakId: k.ittifakId, metin: m.metin, neden, t: simdi, durum: "bekliyor" });
    return { alindi: true };
  });
}

async function engelle(db, uid, { hedef, kaldir } = {}, simdi) {
  kimlik(hedef, "hedef");
  if (hedef === uid) throw gecersiz("hedef");
  const ref = db.doc("kullanicilar/" + uid + "/engelli/" + hedef);
  if (kaldir) await ref.delete();
  else await ref.set({ t: simdi });
  return { engelli: !kaldir };
}

// Sohbet geçmişi sayfası (N139 maliyet). Canlı dinleyici her mesajı her üyeye ayrı okuma olarak faturalar; istemci sözleşmesi:
// açılışta bu işlevle son SAYFA mesaj; sohbet ekranı açıkken `sonra` (son görülen t) ile yalnız yenileri; ekran kapanınca dinleme biter.
// Gizli (şikâyetle gizlenmiş) mesaj sorguya hiç girmez: boşa okuma yok. Dizin: mesajlar (gizli, t desc).
const SAYFA = 30, SAYFA_TAVAN = 50;
async function mesajlar(db, uid, { adet = SAYFA, sonra } = {}) {
  const k = (await db.doc("kullanicilar/" + uid).get()).data();
  if (!k?.ittifakId) throw olmaz("uye_degil");
  if (sonra !== undefined && !Number.isFinite(sonra)) throw gecersiz("sonra");
  const n = Number.isInteger(adet) && adet > 0 ? Math.min(SAYFA_TAVAN, adet) : SAYFA;
  let q = db.collection("ittifaklar/" + k.ittifakId + "/mesajlar").where("gizli", "==", false);
  if (sonra !== undefined) q = q.where("t", ">", sonra);
  const [m, e] = await Promise.all([q.orderBy("t", "desc").limit(n).get(), db.collection("kullanicilar/" + uid + "/engelli").get()]);
  return C.gorunur(m.docs.map((d) => ({ id: d.id, ...d.data() })), e.docs.map((d) => d.id)).reverse();
}

// eylem: "sil" (mesaj silinir, yazan susturulur) | "reddet" (mesaj yeniden görünür). Yalnız moderatör yetkisiyle.
async function incele(db, moderator, { raporId, eylem, susturSaat = 24 } = {}, simdi) {
  if (!moderator) throw yetkisiz("moderator");
  if (!["sil", "reddet"].includes(eylem)) throw gecersiz("eylem");
  if (typeof raporId !== "string" || !/^[A-Za-z0-9_-]{1,220}$/.test(raporId)) throw gecersiz("rapor");
  const rRef = db.doc("raporlar/" + raporId);
  return db.runTransaction(async (tx) => {
    const r = await oku(tx, rRef);
    if (!r) throw yok("rapor");
    const mRef = db.doc("ittifaklar/" + r.ittifakId + "/mesajlar/" + r.mesajId);
    const m = await oku(tx, mRef), k = await oku(tx, db.doc("kullanicilar/" + r.hedef));
    if (eylem === "sil") {
      tx.delete(mRef);
      if (k) tx.update(db.doc("kullanicilar/" + r.hedef), { susturma: simdi + susturSaat * 36e5 });
    } else if (m) tx.update(mRef, { gizli: false });
    tx.update(rRef, { durum: eylem, kapanis: simdi });
    return { durum: eylem };
  });
}
module.exports = { SAYFA, SAYFA_TAVAN, NEDENLER, gonder, sikayet, engelle, mesajlar, incele };
