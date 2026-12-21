// Deneme aç -> savaş -> özet gönder. Puan sunucuda hesaplanır; aynı denemenin tekrar gönderimi aynı sonucu döndürür.
const { oku, kullanici, sirayla } = require("./ortak");
const { gecersiz, yok, yetkisiz, sinir, kimlik } = require("../cekirdek/hata");
const S = require("../cekirdek/skor");
const L = require("../cekirdek/lig");
const D = require("../cekirdek/dunya");
const davet = require("./davet");
const Z = require("../cekirdek/zaman");
const G = require("../cekirdek/gorunum");

const { createHash } = require("node:crypto");
// Gölge kaydının belge adı oyuncu kimliğini açığa vurmaz.
const golgeKimlik = (uid, hafta) => createHash("sha256").update(uid + ":" + hafta).digest("hex").slice(0, 32);

const GUNLUK_DENEME = 1; // "tek deneme + sıralama" (onay_bekleyen 11)

// istekId istemcide üretilir: bağlantı koparsa aynı istek aynı denemeyi döndürür, hak yanmaz.
async function denemeAc(db, uid, { istekId } = {}, simdi) {
  kimlik(istekId, "istek");
  const gun = Z.gunNo(simdi), sen = S.gununSenaryosu(simdi);
  const id = uid + "_" + gun + "_" + istekId;
  const ref = db.doc("denemeler/" + id), sayac = db.doc("kullanicilar/" + uid + "/sayaclar/deneme");
  return db.runTransaction(async (tx) => {
    await kullanici(tx, db, uid);
    const d = await oku(tx, ref), s = await oku(tx, sayac);
    if (d) return { denemeId: id, ...d.senaryo };
    const n = s?.gun === gun ? s.n : 0;
    if (n >= GUNLUK_DENEME) throw sinir("hak_bitti");
    tx.set(sayac, { gun, n: n + 1 });
    tx.set(ref, { uid, senaryo: sen, acildi: simdi, sonuc: null });
    return { denemeId: id, ...sen };
  });
}

async function denemeBitir(db, uid, { denemeId, ozet } = {}, simdi) {
  if (typeof denemeId !== "string" || !/^[A-Za-z0-9_-]{1,160}$/.test(denemeId)) throw gecersiz("deneme");
  const ref = db.doc("denemeler/" + denemeId);
  // 1) doğrula (yalnız okuma). 2) lig grubu: ayrı ve kısa transaction (sayaç herkesin ortak belgesi).
  // 3) puanı yaz: sonuç denemede saklıysa aynen döner; ortak belge yoktur.
  const on = (await ref.get()).data();
  if (!on) throw yok("deneme");
  if (on.uid !== uid) throw yetkisiz("deneme");
  if (on.sonuc) return on.sonuc;
  const r = S.dogrula(on.senaryo, ozet, simdi - on.acildi);
  // puan denemenin AÇILDIĞI döneme yazılır (gece yarısı sınırı)
  const donem = Z.donemler(on.acildi), hafta = Z.haftaNo(on.acildi);
  const grupId = r.gecerli ? await ligeYerlestir(db, uid, hafta) : null;
  return db.runTransaction(async (tx) => {
    const d = await oku(tx, ref);
    if (!d) throw yok("deneme");
    if (d.sonuc) return d.sonuc;
    if (!r.gecerli) {
      const sonuc = { kabul: false, neden: r.neden };
      tx.set(ref, { ...d, sonuc });
      return sonuc;
    }
    const k = await kullanici(tx, db, uid);
    const yol = (x) => db.doc("siralama/" + x + "/oyuncular/" + uid);
    const g = await oku(tx, yol(donem.gunluk)), h = await oku(tx, yol(donem.haftalik)), a = await oku(tx, yol(donem.aylik));
    const ligRef = db.doc("lig_gruplari/" + grupId + "/lig_uyeleri/" + uid);
    const ligUye = await oku(tx, ligRef);
    const artis = Math.max(0, r.puan - (g?.puan || 0));
    const golgeRef = db.doc("golgeler/" + golgeKimlik(uid, hafta)), golge = await oku(tx, golgeRef);
    const meclisRef = db.doc("kullanicilar/" + uid + "/sayaclar/meclis"), sayac = await oku(tx, meclisRef);
    const davetYaz = await davet.ilkSavas(tx, db, uid, k, ozet, simdi); // okumalarını yapar, yazan işlevi döndürür
    // --- yazmalar ---
    davetYaz();
    tx.set(meclisRef, D.sayacEkle(sayac, Z.haftaNo(simdi), Z.gunNo(simdi), ozet));
    // N144 gölge kuşatma kaydı: tohum + skor. Şüpheli (kusursuz ve en hızlıya yakın) sonuç gölge olmaz.
    if (!r.supheli && r.puan > 0) {
      const { tohum, bolum, kural } = d.senaryo, tarih = Z.gunTarih(d.acildi);
      const kayitlar = [...(golge?.kayitlar || []), { tohum, bolum, kural, puan: r.puan, tarih }].slice(-7);
      tx.set(golgeRef, { kaynakUid: uid, hafta, kademe: k.lig, puan: kayitlar.reduce((s, x) => s + x.puan, 0), t: simdi, tarih, kayitlar });
    }
    if (artis > 0 || !g) {
      tx.set(yol(donem.gunluk), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), puan: Math.max(r.puan, g?.puan || 0), t: simdi });
      tx.set(yol(donem.haftalik), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), puan: (h?.puan || 0) + artis, t: simdi });
      tx.set(yol(donem.aylik), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), puan: (a?.puan || 0) + artis, t: simdi });
      tx.set(ligRef, { gercek: true, uid, ad: k.ad, ...G.alanlar(k), puan: (ligUye?.puan || 0) + artis, t: simdi });
    }
    const sonuc = { kabul: true, puan: r.puan, grupId };
    tx.set(ref, { ...d, sonuc, supheli: r.supheli });
    return sonuc;
  });
}

// Haftanın ilk puanında aynı kademede açık bir gruba yerleşir; tekrar çağrılması güvenlidir.
async function ligeYerlestir(db, uid, hafta) {
  const uyelikRef = db.doc("kullanicilar/" + uid + "/lig_uyelikleri/" + hafta);
  const onceki = (await uyelikRef.get()).data();
  if (onceki) return onceki.grupId;
  // gölge adayları transaction dışında okunur (yalnız geçmiş haftalar)
  const kademe = (await db.doc("kullanicilar/" + uid).get()).data()?.lig ?? 0;
  const haftalar = [1, 2, 3, 4].map((n) => hafta - n);
  const adaylar = (await db.collection("golgeler").where("kademe", "==", kademe).where("hafta", "in", haftalar).limit(60).get()).docs.map((d) => d.data());
  return sirayla("lig/" + hafta + "_" + kademe, () => db.runTransaction(async (tx) => {
    const k = await kullanici(tx, db, uid), uyelik = await oku(tx, uyelikRef);
    if (uyelik) return uyelik.grupId;
    const sayacRef = db.doc("lig_sayaclari/" + hafta + "_" + k.lig);
    let sayac = await oku(tx, sayacRef);
    if (!sayac) {
      // haftanın grup boyu, geçen haftanın bu kademedeki gerçek oyuncu sayısından bir kez belirlenir
      const gecen = await oku(tx, db.doc("lig_sayaclari/" + (hafta - 1) + "_" + k.lig));
      sayac = { grup: 0, sayi: 0, toplam: 0, golge: 0, boy: L.grupBoyu(gecen?.toplam || 0) };
    }
    if (sayac.sayi >= sayac.boy) sayac = { ...sayac, grup: sayac.grup + 1, sayi: 0, golge: 0 };
    const grupId = hafta + "_" + k.lig + "_" + sayac.grup;
    const satir = (i) => db.doc("lig_gruplari/" + grupId + "/lig_uyeleri/golge_" + i);
    let golge = sayac.golge;
    if (sayac.sayi === 0) {
      const secilen = D.golgeSec(adaylar, sayac.boy - 1, uid, grupId);
      tx.set(db.doc("lig_gruplari/" + grupId), { hafta, kademe: k.lig, kapandi: false });
      secilen.forEach((g, i) => tx.set(satir(i), D.golgeSatiri(g)));
      golge = secilen.length;
    } else if (golge > 0 && sayac.sayi + 1 + golge > sayac.boy) tx.delete(satir(--golge)); // gerçek oyuncu gölgenin yerini alır
    tx.set(sayacRef, { ...sayac, sayi: sayac.sayi + 1, toplam: sayac.toplam + 1, golge });
    tx.set(uyelikRef, { uid, grupId, hafta });
    // üye belgesi hemen yazılır: hiç puanlanmadan yarıda kalsa da grupta yeri bellidir
    tx.set(db.doc("lig_gruplari/" + grupId + "/lig_uyeleri/" + uid), { gercek: true, uid, ad: k.ad, ...G.alanlar(k), puan: 0, t: 0 });
    return grupId;
  }, { maxAttempts: 25 }));
}

// uids verilirse arkadaş sekmesi (en çok 30).
async function siralama(db, donem, { adet = 50, uids } = {}) {
  if (!/^[gha]-[0-9-]{1,10}$/.test(donem)) throw gecersiz("donem");
  const c = db.collection("siralama/" + donem + "/oyuncular");
  const q = uids ? c.where("uid", "in", uids.slice(0, 30).map((u) => kimlik(u))) : c.orderBy("puan", "desc").limit(Math.min(100, adet));
  return (await q.get()).docs.map((d) => d.data()).sort((a, b) => b.puan - a.puan || a.t - b.t);
}
module.exports = { GUNLUK_DENEME, denemeAc, denemeBitir, siralama };
