// N144: lig tablosu, efsaneli sıralama, Hanedan Meclisi. Kurallar cekirdek/dunya.js içindedir.
const { oku, kullanici } = require("./ortak");
const { gecersiz, olmaz, yok } = require("../cekirdek/hata");
const D = require("../cekirdek/dunya");
const Z = require("../cekirdek/zaman");
const skor = require("./skor");

const oyuncu = (u, uid) => ({ gercek: true, tur: "oyuncu", ad: u.ad, puan: u.puan, t: u.t, ben: u.uid === uid });
const sirala = (a, b) => b.puan - a.puan || a.t - b.t;

// Oyuncunun bu haftaki grubu: gerçek üyeler + açık işaretli gölgeler. Kimlik döndürülmez.
async function ligTablosu(db, uid, _, simdi) {
  const hafta = Z.haftaNo(simdi);
  const uyelik = (await db.doc("kullanicilar/" + uid + "/lig_uyelikleri/" + hafta).get()).data();
  if (!uyelik) return { grupId: null, satirlar: [] };
  const docs = (await db.collection("lig_gruplari/" + uyelik.grupId + "/lig_uyeleri").get()).docs.map((d) => d.data());
  const satirlar = docs.sort(sirala).map((u, i) => ({ ...(u.gercek === false ? u : oyuncu(u, uid)), sira: i + 1 }));
  return { grupId: uyelik.grupId, satirlar };
}

// Sıralama + hikâye hanedanları. Efsaneler sıra numarası almaz: yenilecek hedeflerdir.
async function siralamaTablosu(db, uid, { donem, adet } = {}) {
  const gercek = await skor.siralama(db, String(donem), { adet: Number.isInteger(adet) && adet > 0 ? adet : 50 });
  const satirlar = [...gercek.map((u, i) => ({ ...oyuncu(u, uid), sira: i + 1 })), ...D.efsaneler(donem)].sort((a, b) => b.puan - a.puan);
  return { donem, satirlar };
}

const sayacYolu = (uid) => "kullanicilar/" + uid + "/sayaclar/meclis";

// Gerçek ittifaka katılınca meclis görünmez olur.
async function meclis(db, uid, _, simdi) {
  const k = (await db.doc("kullanicilar/" + uid).get()).data();
  if (!k) throw yok("kullanici");
  if (k.ittifakId) return { meclis: null };
  const hafta = Z.haftaNo(simdi), s = (await db.doc(sayacYolu(uid)).get()).data();
  const sayac = s?.hafta === hafta ? s : D.bosSayac(hafta);
  const gorevler = [];
  for (const g of D.GOREVLER) {
    const alindi = (await db.doc("kullanicilar/" + uid + "/oduller/meclis_" + hafta + "_" + g.id).get()).exists;
    const n = Math.min(g.hedef, D.ilerleme(sayac, g));
    gorevler.push({ id: g.id, veren: g.veren, tr: g.tr, en: g.en, hedef: g.hedef, ilerleme: n, tamam: n >= g.hedef, odul: g.odul, alindi });
  }
  return { meclis: { ...D.MECLIS, gorevler } };
}

// Ödül belgesi bir kez açılır; elmas davet.odulAl ile alınır.
async function meclisOdulu(db, uid, { gorevId } = {}, simdi) {
  const g = D.GOREVLER.find((x) => x.id === gorevId);
  if (!g) throw gecersiz("gorev");
  const hafta = Z.haftaNo(simdi), odulId = "meclis_" + hafta + "_" + g.id;
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid);
    const ref = db.doc("kullanicilar/" + uid + "/oduller/" + odulId), o = await oku(tx, ref), s = await oku(tx, db.doc(sayacYolu(uid)));
    if (o) return { odulId };
    if (k.ittifakId) throw olmaz("ittifakta");
    if (s?.hafta !== hafta || D.ilerleme(s, g) < g.hedef) throw olmaz("gorev_bitmedi");
    tx.set(ref, { ...g.odul, t: simdi, alindi: false });
    return { odulId };
  });
}
module.exports = { ligTablosu, siralamaTablosu, meclis, meclisOdulu };
