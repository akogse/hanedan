// Hafta sonu terfi/düşme (zamanlanmış). Grup başına bir transaction; iki kez çalışsa da bir kez uygular.
const { oku } = require("./ortak");
const L = require("../cekirdek/lig");
async function haftayiKapat(db, hafta, simdi) {
  const gruplar = (await db.collection("lig_gruplari").where("hafta", "==", hafta).get()).docs;
  let kapanan = 0;
  for (const g of gruplar) {
    const oldu = await db.runTransaction(async (tx) => {
      const grup = await oku(tx, g.ref);
      if (!grup || grup.kapandi) return false;
      const uyeler = (await tx.get(g.ref.collection("lig_uyeleri"))).docs.map((d) => d.data());
      const sonuc = L.kapat(uyeler, grup.kademe), kRef = sonuc.map((s) => db.doc("kullanicilar/" + s.uid));
      const kler = [];
      for (const r of kRef) kler.push(await oku(tx, r));
      sonuc.forEach((s, i) => {
        if (!kler[i]) return; // hesabını silmiş
        tx.update(kRef[i], { lig: s.yeniKademe });
        tx.set(kRef[i].collection("oduller").doc("lig_" + hafta), { ...L.sandik(grup.kademe, s.sira), sira: s.sira, sonuc: s.sonuc, t: simdi, alindi: false });
      });
      tx.update(g.ref, { kapandi: true });
      return true;
    });
    if (oldu) kapanan++;
  }
  return { grup: gruplar.length, kapanan };
}
// Aylık "Hanedan Şanı": ilk %1 (en az 1 kişi) unvan alır; satılamaz.
async function ayiKapat(db, ay, simdi) {
  const docs = (await db.collection("siralama/a-" + ay + "/oyuncular").orderBy("puan", "desc").get()).docs;
  const n = docs.length ? Math.max(1, Math.floor(docs.length / 100)) : 0;
  for (const d of docs.slice(0, n)) {
    const ref = db.doc("kullanicilar/" + d.data().uid);
    if ((await ref.get()).exists) await ref.collection("oduller").doc("unvan_" + ay).set({ unvan: "ayin_hanedani", t: simdi, alindi: false });
  }
  return { unvan: n };
}
module.exports = { haftayiKapat, ayiKapat };
