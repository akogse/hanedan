// Profil, bulut yedeği, hesap + veri silme (App Store 5.1.1(v) ve Play şartı).
const { oku } = require("./ortak");
const { gecersiz, kimlik } = require("../cekirdek/hata");
const { adDenetle } = require("../cekirdek/sohbet");
const K = require("../cekirdek/kayit");
const G = require("../cekirdek/gorunum");
const ittifak = require("./ittifak");
const ozet = require("./ozet");
const { ayrilmisAd } = require("../cekirdek/dunya");

// İlk girişte ve ad / koşul değişiminde. Tekrar çağrılması güvenlidir.
async function profil(db, uid, { ad, kosulKabul, arma, kale } = {}, simdi) {
  kimlik(uid);
  let temiz;
  if (ad !== undefined) {
    const d = adDenetle(ad);
    if (d.neden) throw gecersiz(d.neden);
    if (ayrilmisAd(d.ad)) throw gecersiz("uygunsuz");
    temiz = d.ad;
  }
  const ref = db.doc("kullanicilar/" + uid);
  return db.runTransaction(async (tx) => {
    const eski = await oku(tx, ref);
    const k = eski || { uid, ad: "Hanedan " + uid.slice(-4), olusturma: simdi, lig: 0, ittifakId: null };
    if (temiz) k.ad = temiz;
    G.uygula(k, { arma, kale });
    if (kosulKabul === true) k.kosulKabul = k.kosulKabul || simdi;
    tx.set(ref, k);
    return k;
  });
}

// Bulut yedeği. rev: istemcinin en son gördüğü sürüm. Çakışmada hiçbir kayıt ezilmez.
async function yedekle(db, uid, { rev, kayit } = {}, simdi) {
  if (!kayit || typeof kayit !== "object" || Array.isArray(kayit)) throw gecersiz("kayit");
  const veri = JSON.stringify(kayit);
  if (Buffer.byteLength(veri) > K.BOYUT_TAVAN) throw gecersiz("boyut");
  const ref = db.doc("yedek/" + uid);
  return db.runTransaction(async (tx) => {
    const eski = await oku(tx, ref);
    if (eski && eski.rev !== rev) {
      const eskiKayit = JSON.parse(eski.veri);
      if (eski.veri === veri) return { rev: eski.rev }; // yanıtı kaybolan gönderimin tekrarı
      if (K.karsilastir(kayit, eskiKayit) <= 0) return { rev: eski.rev, cakisma: true, kayit: eskiKayit };
    }
    const yeni = { rev: (eski?.rev || 0) + 1, veri, onceki: eski?.veri ?? null, t: simdi };
    tx.set(ref, yeni);
    return { rev: yeni.rev };
  });
}

async function topluSil(docs) {
  for (const d of docs) await d.ref.delete();
}
// Bütün kişisel veriyi siler. Yarıda kesilirse yeniden çağrılabilir. Auth kullanıcısını sarmalayıcı siler (en son).
async function hesapSil(db, uid, simdi) {
  kimlik(uid);
  const kRef = db.doc("kullanicilar/" + uid);
  const k = (await kRef.get()).data();
  if (k?.ittifakId) await ittifak.ayril(db, uid, simdi).catch((e) => { if (e.ayrinti !== "uye_degil") throw e; });
  const benim = async (grup, alan = "uid") => (await db.collectionGroup(grup).where(alan, "==", uid).get()).docs;
  const oyuncular = await benim("oyuncular"); // sıralamalar
  for (const d of oyuncular) await db.doc("siralama_ozetleri/" + d.ref.path.split("/")[1]).delete(); // önbellek satırı (kısa ömürlü) da gider
  await topluSil(oyuncular);
  const ligUyeleri = await benim("lig_uyeleri");
  for (const d of ligUyeleri) { // lig tablosu özetinden satır çıkarılır (satır anahtarı uid özetidir)
    const grupId = d.ref.path.split("/")[1], anahtar = ozet.ozAnahtar(uid, grupId), ref = db.doc(ozet.ligOzetYolu(grupId));
    await db.runTransaction(async (tx) => {
      const o = await oku(tx, ref);
      if (!o || !(anahtar in o.satirlar)) return;
      const satirlar = { ...o.satirlar };
      delete satirlar[anahtar];
      tx.set(ref, { ...o, satirlar });
    });
  }
  await topluSil(ligUyeleri);
  await topluSil(await benim("lig_uyelikleri"));
  await topluSil((await db.collection("golgeler").where("kaynakUid", "==", uid).get()).docs); // gruplardaki gölge satırlarında kimlik yoktur
  await topluSil(await benim("mesajlar"));
  // boss belgelerinde uid anahtarı kalmasın (vuruş kayıtları hangi haftalara katıldığını söyler)
  const denemeler = await benim("denemeler");
  const bosslar = new Set(denemeler.map((d) => d.data()).filter((v) => v.ittifakId).map((v) => "ittifaklar/" + v.ittifakId + "/boss/" + v.hafta));
  for (const y of bosslar) {
    await db.runTransaction(async (tx) => {
      const ref = db.doc(y), s = await tx.get(ref);
      if (!s.exists) return;
      const b = s.data();
      delete b.katki[uid];
      delete b.hak[uid];
      tx.set(ref, b);
    });
  }
  await topluSil(denemeler);
  // Bu kişinin yaptığı şikâyetler incelenebilsin diye kimliksiz bir adrese taşınır (belge adında da uid kalmaz);
  // hakkındaki raporlar mesaj metniyle birlikte silinir.
  let sira = 0;
  for (const d of await benim("raporlar", "bildiren")) {
    await db.doc("raporlar/" + d.data().mesajId + "_silinmis" + simdi + "x" + sira++).set({ ...d.data(), bildiren: null });
    await d.ref.delete();
  }
  await topluSil(await benim("raporlar", "hedef"));
  for (const x of await benim("kullanicilar", "davetEden")) await x.ref.update({ davetEden: "silindi" });
  for (const alt of ["engelli", "oduller", "sayaclar"]) await topluSil((await kRef.collection(alt).get()).docs);
  if (k?.davetKodu) await db.doc("davet_kodlari/" + k.davetKodu).delete();
  await db.doc("yedek/" + uid).delete();
  await db.doc("cihaz/" + uid).delete();
  await kRef.delete();
  return { silindi: true };
}
module.exports = { profil, yedekle, hesapSil };
