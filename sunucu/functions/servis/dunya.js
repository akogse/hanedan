// N144: lig tablosu, efsaneli sıralama, Hanedan Meclisi. Kurallar cekirdek/dunya.js içindedir.
const { oku, kullanici } = require("./ortak");
const { gecersiz, olmaz, yok } = require("../cekirdek/hata");
const D = require("../cekirdek/dunya");
const Z = require("../cekirdek/zaman");
const skor = require("./skor");
const O = require("./ozet");

const oyuncu = (u, uid) => ({ gercek: true, tur: "oyuncu", ad: u.ad, puan: u.puan, t: u.t, ben: u.uid === uid });
const sirala = (a, b) => b.puan - a.puan || a.t - b.t;
const sozlesme = ({ k, ...r }) => r; // özet satırının iç anahtarı dışarı çıkmaz

// Oyuncunun bu haftaki grubu: gerçek üyeler + açık işaretli gölgeler. Kimlik döndürülmez.
// N139 maliyet: 31 okuma yerine 2 (üyelik + lig_ozetleri/{grup}). Özet skor yazılırken aynı transaction'da güncellenir (servis/skor.js);
// yoksa (bu düzeltmeden önce açılmış grup) üyelerden bir kez kurulur.
async function ligTablosu(db, uid, _, simdi) {
  const hafta = Z.haftaNo(simdi);
  const uyelik = (await db.doc("kullanicilar/" + uid + "/lig_uyelikleri/" + hafta).get()).data();
  if (!uyelik) return { grupId: null, satirlar: [] };
  const ozet = (await db.doc(O.ligOzetYolu(uyelik.grupId)).get()).data() || (await O.ligOzetiKur(db, uyelik.grupId, simdi));
  const ben = O.ozAnahtar(uid, uyelik.grupId);
  const satirlar = Object.values(ozet.satirlar).sort(sirala).map((u, i) => ({ ...(u.gercek === false ? sozlesme(u) : { ...oyuncu(u, uid), ben: u.k === ben }), sira: i + 1 }));
  return { grupId: uyelik.grupId, satirlar };
}

// Sıralama + hikâye hanedanları. Efsaneler sıra numarası almaz: yenilecek hedeflerdir.
// N139 maliyet: varsayılan tablo (ilk 50) siralama_ozetleri/{dönem} içinde kısa süre önbelleğe alınır (günlük 5 dk, haftalık 15 dk,
// aylık 1 saat): bu sürede N oyuncu 50 yerine 1 okuma öder. Önbellek bayatlığı: oyuncunun kendi yeni puanı en çok bu kadar geç görünür.
// Özel adet (50 dışı) önbelleği atlar.
async function siralamaTablosu(db, uid, { donem, adet } = {}, simdi = Date.now()) {
  const ozel = Number.isInteger(adet) && adet > 0 && adet !== O.SIRALAMA_ADET;
  let satirlar;
  if (ozel) satirlar = (await skor.siralama(db, String(donem), { adet })).map((u) => ({ ...oyuncu(u, uid) }));
  else {
    const gecerli = String(donem);
    const ref = /^[gha]-[0-9-]{1,10}$/.test(gecerli) ? db.doc("siralama_ozetleri/" + gecerli) : null; // geçersiz dönemi skor.siralama reddeder
    let o = ref ? (await ref.get()).data() : null;
    if (!o || o.t > simdi || simdi - o.t >= O.SIRALAMA_OMUR_MS[gecerli[0]]) {
      const gercek = await skor.siralama(db, gecerli, { adet: O.SIRALAMA_ADET });
      o = { t: simdi, satirlar: gercek.map((u) => O.siraSatiri(u, gecerli)), expireAt: new Date(simdi + 2 * O.GUN_MS) };
      await ref?.set(o).catch(() => {}); // önbellek yazılamazsa çağrı yine doğru yanıt verir
    }
    const ben = O.ozAnahtar(uid, gecerli);
    satirlar = o.satirlar.map((u) => ({ ...oyuncu(u, uid), ben: u.k === ben }));
  }
  return { donem, satirlar: [...satirlar.map((u, i) => ({ ...u, sira: i + 1 })), ...D.efsaneler(donem)].sort((a, b) => b.puan - a.puan) };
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
