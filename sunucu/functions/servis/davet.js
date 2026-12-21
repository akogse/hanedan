// Davet kodu (iki tarafa ödül) ve yayıncı kodu (oyuncuya küçük ödül; yayıncı sayacı).
const { oku, kullanici } = require("./ortak");
const { olmaz, yok, gecersiz } = require("../cekirdek/hata");
const D = require("../cekirdek/davet");

async function kodum(db, uid, _, simdi, rastgele = Math.random) {
  for (let deneme = 0; deneme < 5; deneme++) {
    const aday = D.kodUret(rastgele);
    const sonuc = await db.runTransaction(async (tx) => {
      const k = await kullanici(tx, db, uid), ref = db.doc("davet_kodlari/" + aday), x = await oku(tx, ref);
      if (k.davetKodu) return k.davetKodu;
      if (x) return null;
      tx.set(ref, { uid, t: simdi });
      tx.update(db.doc("kullanicilar/" + uid), { davetKodu: aday });
      return aday;
    });
    if (sonuc) return { kod: sonuc };
  }
  throw olmaz("kod");
}

async function davetKullan(db, uid, { kod } = {}, simdi) {
  const k_ = D.kodDuzle(kod);
  if (!k_) throw gecersiz("kod");
  return db.runTransaction(async (tx) => {
    const kullanan = await kullanici(tx, db, uid), x = await oku(tx, db.doc("davet_kodlari/" + k_));
    if (!x) throw yok("kod");
    if (kullanan.davetEden === x.uid) return { odul: D.ODUL_GELEN };
    const davetci = await kullanici(tx, db, x.uid);
    const neden = D.davetUygun({ kullanan, kodSahibi: x.uid, davetci, simdi });
    if (neden) throw olmaz(neden);
    tx.update(db.doc("kullanicilar/" + uid), { davetEden: x.uid });
    tx.update(db.doc("kullanicilar/" + x.uid), { davetSayisi: (davetci.davetSayisi || 0) + 1 });
    tx.set(db.doc("kullanicilar/" + uid + "/oduller/davet"), { ...D.ODUL_GELEN, t: simdi, alindi: false });
    tx.set(db.doc("kullanicilar/" + x.uid + "/oduller/davet_" + ((davetci.davetSayisi || 0) + 1)), { ...D.ODUL_DAVET_EDEN, t: simdi, alindi: false });
    return { odul: D.ODUL_GELEN };
  });
}

// yayinci_kodlari/{KOD} konsoldan/yönetim betiğinden açılır: {yayinciId, aktif, sayi}
async function yayinciKullan(db, uid, { kod } = {}, simdi) {
  const k_ = D.kodDuzle(kod);
  if (!k_) throw gecersiz("kod");
  const ref = db.doc("yayinci_kodlari/" + k_);
  return db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid), y = await oku(tx, ref);
    if (k.yayinciKodu === k_) return { odul: D.ODUL_YAYINCI };
    if (!y?.aktif) throw yok("kod");
    if (k.yayinciKodu) throw olmaz("zaten_kullandi");
    tx.update(db.doc("kullanicilar/" + uid), { yayinciKodu: k_ });
    tx.update(ref, { sayi: (y.sayi || 0) + 1 });
    tx.set(db.doc("kullanicilar/" + uid + "/oduller/yayinci"), { ...D.ODUL_YAYINCI, t: simdi, alindi: false });
    return { odul: D.ODUL_YAYINCI };
  });
}

// Ödül bir kez alınır; istemci yanıtı alamazsa aynı istekId ile aynı ödülü yeniden görür.
async function odulAl(db, uid, { odulId, istekId } = {}) {
  if (typeof odulId !== "string" || !/^[A-Za-z0-9_-]{1,129}$/.test(odulId)) throw gecersiz("odul");
  const ref = db.doc("kullanicilar/" + uid + "/oduller/" + odulId);
  return db.runTransaction(async (tx) => {
    const o = await oku(tx, ref);
    if (!o) throw yok("odul");
    if (o.alindi && o.istek !== istekId) throw olmaz("alinmis");
    if (!o.alindi) tx.update(ref, { alindi: true, istek: String(istekId || "").slice(0, 64) });
    return { ...o, alindi: true };
  });
}
module.exports = { kodum, davetKullan, yayinciKullan, odulAl };
