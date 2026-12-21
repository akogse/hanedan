// İttifak (kur/katıl/ayrıl/rol/at) ve haftalık ortak boss.
const { oku, kullanici, sirayla } = require("./ortak");
const { gecersiz, olmaz, yok, yetkisiz, sinir, kimlik } = require("../cekirdek/hata");
const { adDenetle, duzle } = require("../cekirdek/sohbet");
const B = require("../cekirdek/boss");
const { ayrilmisAd } = require("../cekirdek/dunya");
const Z = require("../cekirdek/zaman");
const G = require("../cekirdek/gorunum");

const KAPASITE = 30, ROLLER = ["uye", "yardimci", "lider"];
const yol = (db, id) => db.doc("ittifaklar/" + id);
const uyeYol = (db, id, uid) => db.doc("ittifaklar/" + id + "/uyeler/" + uid);

async function kur(db, uid, { ad, istekId } = {}, simdi) {
  const d = adDenetle(ad);
  if (d.neden) throw gecersiz(d.neden);
  if (ayrilmisAd(d.ad)) throw gecersiz("uygunsuz");
  kimlik(istekId, "istek");
  const id = uid + "_" + istekId, anahtar = duzle(d.ad).replace(/[^\p{L}\p{N}]/gu, "");
  const adRef = db.doc("ittifak_adlari/" + anahtar);
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid), alinmis = await oku(tx, adRef);
    if (k.ittifakId === id) return { id };
    if (k.ittifakId) throw olmaz("zaten_uye");
    if (alinmis) throw olmaz("ad_alinmis");
    tx.set(adRef, { id });
    tx.set(yol(db, id), { ad: d.ad, anahtar, uyeSayisi: 1, lider: uid, olusturma: simdi });
    tx.set(uyeYol(db, id, uid), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), rol: "lider", katilma: simdi });
    tx.update(db.doc("kullanicilar/" + uid), { ittifakId: id });
    return { id };
  });
}

async function katil(db, uid, { id } = {}, simdi) {
  if (typeof id !== "string" || !/^[A-Za-z0-9_-]{1,129}$/.test(id)) throw gecersiz("ittifak");
  return sirayla("ittifak/" + id, () => db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid), i = await oku(tx, yol(db, id));
    if (k.ittifakId === id) return { id };
    if (k.ittifakId) throw olmaz("zaten_uye");
    if (!i) throw yok("ittifak");
    if (i.uyeSayisi >= KAPASITE) throw sinir("dolu");
    tx.update(yol(db, id), { uyeSayisi: i.uyeSayisi + 1 });
    tx.set(uyeYol(db, id, uid), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), rol: "uye", katilma: simdi });
    tx.update(db.doc("kullanicilar/" + uid), { ittifakId: id });
    return { id };
  }, { maxAttempts: 25 }));
}

// cikan == eden: ayrılma; değilse atma. Lider ayrılırsa en kıdemli yardımcı (yoksa üye) lider olur; son üye ittifakı kapatır.
async function cikar(db, eden, cikan) {
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, cikan);
    const id = k.ittifakId;
    if (!id) throw olmaz("uye_degil");
    const i = await oku(tx, yol(db, id));
    const uyeler = (await tx.get(db.collection("ittifaklar/" + id + "/uyeler"))).docs.map((d) => d.data());
    const u = uyeler.find((x) => x.uid === cikan);
    if (eden !== cikan) {
      const e = uyeler.find((x) => x.uid === eden);
      if (!e || !u || ROLLER.indexOf(e.rol) <= ROLLER.indexOf(u.rol)) throw yetkisiz("rol");
    }
    const kalan = uyeler.filter((x) => x.uid !== cikan);
    tx.delete(uyeYol(db, id, cikan));
    tx.update(db.doc("kullanicilar/" + cikan), { ittifakId: null });
    if (!kalan.length) {
      tx.delete(yol(db, id));
      tx.delete(db.doc("ittifak_adlari/" + i.anahtar));
      return { kapandi: true };
    }
    const yama = { uyeSayisi: kalan.length };
    if (i.lider === cikan) {
      const yeni = kalan.sort((a, b) => ROLLER.indexOf(b.rol) - ROLLER.indexOf(a.rol) || a.katilma - b.katilma)[0];
      yama.lider = yeni.uid;
      tx.update(uyeYol(db, id, yeni.uid), { rol: "lider" });
    }
    tx.update(yol(db, id), yama);
    return { kapandi: false };
  });
}
const ayril = (db, uid) => cikar(db, uid, uid);
const at = (db, uid, { hedef } = {}) => cikar(db, uid, kimlik(hedef, "hedef"));

async function rolVer(db, uid, { hedef, rol } = {}) {
  kimlik(hedef, "hedef");
  if (!ROLLER.includes(rol) || hedef === uid) throw gecersiz("rol");
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid), id = k.ittifakId;
    if (!id) throw olmaz("uye_degil");
    const i = await oku(tx, yol(db, id)), h = await oku(tx, uyeYol(db, id, hedef));
    if (i.lider !== uid) throw yetkisiz("rol");
    if (!h) throw yok("uye");
    tx.update(uyeYol(db, id, hedef), { rol });
    if (rol === "lider") {
      tx.update(uyeYol(db, id, uid), { rol: "yardimci" });
      tx.update(yol(db, id), { lider: hedef });
    }
    return { rol };
  });
}

// --- Boss ---
const bossYol = (db, id, hafta) => db.doc("ittifaklar/" + id + "/boss/" + hafta);
// Vuruş başlat: sunucu anını kaydeder. Aynı istekId aynı vuruşu döndürür.
async function vurusAc(db, uid, { istekId } = {}, simdi) {
  kimlik(istekId, "istek");
  const vurusId = uid + "_" + istekId, ref = db.doc("kullanicilar/" + uid + "/denemeler/" + vurusId);
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid);
    if (!k.ittifakId) throw olmaz("uye_degil");
    const v = await oku(tx, ref);
    if (!v) tx.set(ref, { uid, ittifakId: k.ittifakId, hafta: Z.haftaNo(simdi), acildi: simdi, sonuc: null });
    return { vurusId };
  });
}
// Bütün vuruşlar aynı belgeyi (tek can barı) transaction ile günceller.
async function vurusBitir(db, uid, { vurusId, hasar } = {}, simdi) {
  if (typeof vurusId !== "string" || !/^[A-Za-z0-9_-]{1,129}$/.test(vurusId)) throw gecersiz("vurus");
  if (!Number.isInteger(hasar) || hasar < 0) throw gecersiz("hasar");
  const ref = db.doc("kullanicilar/" + uid + "/denemeler/" + vurusId);
  // boss belgesi ittifak başınadır: sıra anahtarı için vuruş kaydı önce okunur
  const on = (await ref.get()).data();
  if (!on) throw yok("vurus");
  return sirayla("boss/" + on.ittifakId, () => db.runTransaction(async (tx) => {
    const v = await oku(tx, ref);
    if (!v) throw yok("vurus");
    if (v.sonuc) return v.sonuc;
    const k = await kullanici(tx, db, uid);
    if (k.ittifakId !== v.ittifakId) throw olmaz("uye_degil");
    const i = await oku(tx, yol(db, v.ittifakId)), bRef = bossYol(db, v.ittifakId, v.hafta);
    const boss = (await oku(tx, bRef)) || B.yeniBoss(i.uyeSayisi);
    let sonuc;
    if (hasar > B.hasarTavani(simdi - v.acildi)) sonuc = { kabul: false, neden: "hasar_siniri" };
    else {
      const r = B.vur(boss, uid, hasar, Z.gunNo(simdi));
      if (r.neden) sonuc = { kabul: false, neden: r.neden };
      else {
        tx.set(bRef, r.boss);
        sonuc = { kabul: true, hasar: r.hasar, kalan: r.boss.kalan, can: r.boss.can };
      }
    }
    tx.set(ref, { ...v, sonuc });
    return sonuc;
  }, { maxAttempts: 25 }));
}
async function bossOdulu(db, uid, { hafta } = {}, simdi) {
  if (!Number.isInteger(hafta)) throw gecersiz("hafta");
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid);
    if (!k.ittifakId) throw olmaz("uye_degil");
    const b = await oku(tx, bossYol(db, k.ittifakId, hafta));
    const oRef = db.doc("kullanicilar/" + uid + "/oduller/boss_" + hafta), o = await oku(tx, oRef);
    if (o) return o;
    const odul = b && B.odul(b, uid);
    if (!odul) throw olmaz("odul_yok");
    const yeni = { ...odul, t: simdi, alindi: false };
    tx.set(oRef, yeni);
    return yeni;
  });
}
module.exports = { KAPASITE, kur, katil, ayril, at, rolVer, vurusAc, vurusBitir, bossOdulu };
