// N144: sahte profil yasağı, gölge kuşatmalar, efsane hanedanlar, esnek lig, Hanedan Meclisi, davet/yayıncı sınırları.
// Bellek içi SAHTE db (emülatör değil). node --test
const test = require("node:test"), assert = require("node:assert");
const SahteDb = require("./sahte_db");
const { durustOzet } = require("./yardimci");
const sv = (x) => require("../functions/servis/" + x);
const hesap = sv("hesap"), skor = sv("skor"), lig = sv("lig"), ittifak = sv("ittifak"), sohbet = sv("sohbet"), davet = sv("davet"), dunya = sv("dunya");
const D = require("../functions/cekirdek/dunya"), L = require("../functions/cekirdek/lig"), Z = require("../functions/cekirdek/zaman");
const AN = Date.parse("2026-12-21T09:00:00Z"), HAFTA = 7 * 864e5;

async function kur(n, db = new SahteDb(), on = "u") {
  for (let i = 0; i < n; i++) await hesap.profil(db, on + i, { kosulKabul: true }, AN);
  return db;
}
async function oyna(db, uid, an = AN, kaleCan = 1) {
  const d = await skor.denemeAc(db, uid, { istekId: "i" + an }, an);
  const { ozet, gecenMs } = durustOzet(d, { kaleCan });
  const r = await skor.denemeBitir(db, uid, { denemeId: d.denemeId, ozet }, an + gecenMs);
  assert.ok(r.kabul, r.neden);
  return r;
}
const veri = async (db, yol) => (await db.doc(yol).get()).data();
// GEÇİT: veritabanındaki her sıralama / lig / ittifak / sohbet kaydı
function gecit(db) {
  const uidler = new Set([...db.belgeler.keys()].filter((p) => /^kullanicilar\/[^/]+$/.test(p)).map((p) => p.split("/")[1]));
  const kayitlar = [...db.belgeler].filter(([p]) => /\/(oyuncular|lig_uyeleri|uyeler|mesajlar)\/[^/]+$/.test(p));
  return { adet: kayitlar.length, bulgu: kayitlar.map(([p, v]) => [p, D.denetle(v, uidler)]).filter(([, h]) => h) };
}
const gorunumTemiz = (satirlar) => satirlar.forEach((s) => assert.strictEqual(D.denetle(s, new Set()), null, JSON.stringify(s)));

test("geçit: bayraksız ya da gerçek gibi görünen kurgu kayıt yakalanır", () => {
  const u = new Set(["u0"]);
  assert.strictEqual(D.denetle({ gercek: true, uid: "u0", ad: "x", puan: 1 }, u), null);
  for (const x of [
    { uid: "u0", ad: "x", puan: 1 }, // bayrak yok
    { gercek: true, uid: "bot7", ad: "KralMehmet", puan: 1 }, // kullanıcısı olmayan "gerçek"
    { gercek: false, ad: "KralMehmet", puan: 1 }, // türsüz
    { gercek: false, tur: "golge", ad: "KralMehmet", puan: 1, isaret: "gölge", tarih: "2026-12-14" }, // gölgeye oyuncu adı
    { gercek: false, tur: "golge", ad: D.GOLGE_AD, puan: 1 }, // işaretsiz / tarihsiz
    { gercek: false, tur: "npc", uid: "u0", etiket: "hikâye" },
    { gercek: false, tur: "efsane", ad: "Varhol", puan: 1 },
  ]) assert.ok(D.denetle(x, u), JSON.stringify(x));
});

test("esnek grup boyu ve gölgeler: az oyuncuda 10'luk dolu grup, açık işaretli, gerçek oyuncu gölgenin yerini alır", async () => {
  assert.deepStrictEqual([0, 29, 30, 59, 60, 500].map(L.grupBoyu), [10, 10, 20, 20, 30, 30]);
  const db = await kur(14);
  for (let i = 0; i < 14; i++) await oyna(db, "u" + i);
  assert.strictEqual((await db.collection("golgeler").get()).size, 14);
  // ertesi hafta: az oyuncu geliyor, grup geçen haftanın kayıtlarıyla 10'a dolu
  const an = AN + HAFTA;
  await kur(12, db, "y");
  await oyna(db, "y0", an);
  let t = (await dunya.ligTablosu(db, "y0", {}, an + 3600e3)).satirlar;
  assert.strictEqual(t.length, 10);
  const golgeler = t.filter((s) => s.tur === "golge");
  assert.strictEqual(golgeler.length, 9);
  for (const g of golgeler) assert.ok(g.gercek === false && g.isaret === "gölge" && g.tarih === Z.gunTarih(AN) && !("uid" in g) && g.puan > 0);
  gorunumTemiz(t);
  for (let i = 1; i < 12; i++) await oyna(db, "y" + i, an);
  t = (await dunya.ligTablosu(db, "y0", {}, an + 3600e3)).satirlar;
  assert.strictEqual(t.length, 10);
  assert.ok(t.every((s) => s.tur === "oyuncu"));
  const t2 = (await dunya.ligTablosu(db, "y11", {}, an + 3600e3)).satirlar; // ikinci grup: 2 gerçek + 8 gölge
  assert.deepStrictEqual([t2.length, t2.filter((s) => s.gercek).length], [10, 2]);
  assert.deepStrictEqual(gecit(db).bulgu, []);
  // kapanış: gölgeler ödül / kademe almaz
  await lig.haftayiKapat(db, Z.haftaNo(an), an);
  const oduller = [...db.belgeler.keys()].filter((p) => p.includes("/oduller/lig_" + Z.haftaNo(an)));
  assert.strictEqual(oduller.length, 12);
  assert.ok(oduller.every((p) => p.startsWith("kullanicilar/y")));
});

test("gölge kuralları: düşme yalnız gerçekler arasından; aynı kaynaktan bir gölge", () => {
  const u = [
    ...Array.from({ length: 4 }, (_, i) => ({ uid: "g" + i, puan: 10 - i, t: i })),
    ...Array.from({ length: 26 }, (_, i) => ({ gercek: false, puan: 1000 + i, t: 0 })),
  ];
  assert.ok(L.kapat(u, 1).every((s) => s.sonuc === "kaldi")); // 4 gerçek: düşen yok, gölgeler yüzünden ilk 5'e de giremedi
  const s = D.golgeSec([{ kaynakUid: "a", hafta: 1, puan: 5 }, { kaynakUid: "a", hafta: 2, puan: 7 }, { kaynakUid: "ben", hafta: 2, puan: 9 }, { kaynakUid: "b", hafta: 2, puan: 0 }], 9, "ben", "x");
  assert.deepStrictEqual(s.map((g) => g.puan), [7]);
});

test("hesap silinince gölge kaydı da silinir", async () => {
  const db = await kur(2);
  await oyna(db, "u0");
  await hesap.hesapSil(db, "u0", AN);
  assert.strictEqual((await db.collection("golgeler").get()).size, 0);
});

test("efsane hanedanlar: açıkça kurgu, sıra almaz, erişilebilir hedef; kurgu adlar oyunculara kapalı", async () => {
  const db = await kur(2);
  await oyna(db, "u0", AN, 5);
  for (const donem of Object.values(Z.donemler(AN))) {
    const { satirlar } = await dunya.siralamaTablosu(db, "u0", { donem });
    const e = satirlar.filter((s) => s.tur === "efsane");
    assert.strictEqual(e.length, 4);
    assert.ok(e.every((s) => s.kurgu && s.etiket === "efsane" && s.arma && s.sira === undefined));
    assert.deepStrictEqual(satirlar.filter((s) => s.gercek).map((s) => s.sira), [1]);
    gorunumTemiz(satirlar);
  }
  const sen = require("../functions/cekirdek/skor").gununSenaryosu(AN);
  assert.ok(Math.max(...D.efsaneler(Z.donemler(AN).gunluk).map((e) => e.puan)) <= D.zaferPuani(sen.bolum, sen.kural));
  for (const ad of ["Varhol Hanedanı", "HANEDAN MECLİSİ", "Gölge Kuşatma"]) {
    await assert.rejects(ittifak.kur(db, "u1", { ad, istekId: "a" }, AN), { ayrinti: "uygunsuz" });
    await assert.rejects(hesap.profil(db, "u1", { ad }, AN), { ayrinti: "uygunsuz" });
  }
});

test("Hanedan Meclisi: NPC, sohbetsiz; görev ödülü bir kez; gerçek ittifaka katılınca çıkar", async () => {
  const db = await kur(2);
  let m = (await dunya.meclis(db, "u0", {}, AN)).meclis;
  assert.ok(m.gercek === false && m.tur === "npc" && m.uyeler.length === 4);
  gorunumTemiz([m, ...m.uyeler]);
  await assert.rejects(dunya.meclisOdulu(db, "u0", { gorevId: "sur" }, AN), { ayrinti: "gorev_bitmedi" });
  await oyna(db, "u0");
  const { odulId } = await dunya.meclisOdulu(db, "u0", { gorevId: "sur" }, AN + 3600e3);
  await dunya.meclisOdulu(db, "u0", { gorevId: "sur" }, AN + 3600e3);
  assert.strictEqual((await davet.odulAl(db, "u0", { odulId, istekId: "a" })).elmas, 30);
  m = (await dunya.meclis(db, "u0", {}, AN + 3600e3)).meclis;
  assert.ok(m.gorevler.find((g) => g.id === "sur").alindi);
  assert.strictEqual(m.gorevler.find((g) => g.id === "nobet").ilerleme, 1);
  assert.strictEqual((await dunya.meclis(db, "u0", {}, AN + HAFTA)).meclis.gorevler[0].ilerleme, 0); // haftalık
  assert.ok(![...db.belgeler.keys()].some((p) => /ittifak|mesaj/.test(p))); // meclis veritabanına üye / mesaj yazmaz
  const { id } = await ittifak.kur(db, "u1", { ad: "Demir Ocak", istekId: "a" }, AN);
  await ittifak.katil(db, "u0", { id }, AN);
  await sohbet.gonder(db, "u0", { metin: "selam", istekId: "a" }, AN);
  assert.strictEqual((await dunya.meclis(db, "u0", {}, AN)).meclis, null);
  const g = gecit(db);
  assert.ok(g.adet >= 6);
  assert.deepStrictEqual(g.bulgu, []);
});

test("davet ödülü: davet eden ancak gelen oynayınca, bir kez alır", async () => {
  const db = await kur(2);
  const { kod } = await davet.kodum(db, "u0", {}, AN);
  await davet.davetKullan(db, "u1", { kod }, AN);
  assert.ok((await veri(db, "kullanicilar/u1/oduller/davet")).elmas);
  assert.strictEqual(await veri(db, "kullanicilar/u0/oduller/davet_1"), undefined);
  await oyna(db, "u1");
  await davet.odulAl(db, "u0", { odulId: "davet_1", istekId: "a" });
  await oyna(db, "u1", AN + 864e5);
  assert.ok((await veri(db, "kullanicilar/u0/oduller/davet_1")).alindi); // yeniden yazılmadı
});

test("kod sınırları: günlük deneme, yayıncı tavanı ve son günü, etkin sayacı", async () => {
  const db = await kur(4);
  for (let i = 0; i < 10; i++) await assert.rejects(davet.davetKullan(db, "u0", { kod: "YANLIS" + i }, AN), { ayrinti: "kod" });
  await assert.rejects(davet.yayinciKullan(db, "u0", { kod: "YAYIN" }, AN), { ayrinti: "kod_deneme" });
  await db.doc("yayinci_kodlari/YAYIN").set({ yayinciId: "y", aktif: true, sayi: 0, tavan: 2, son: "2026-12-31" });
  await assert.rejects(davet.yayinciKullan(db, "u1", { kod: "YAYIN" }, Date.parse("2027-01-02T09:00:00Z")), { ayrinti: "kod" });
  await davet.yayinciKullan(db, "u0", { kod: "YAYIN" }, AN + 864e5); // ertesi gün deneme sayacı sıfır
  await davet.yayinciKullan(db, "u1", { kod: "YAYIN" }, AN);
  await assert.rejects(davet.yayinciKullan(db, "u2", { kod: "YAYIN" }, AN), { ayrinti: "tavan" });
  assert.strictEqual((await veri(db, "yayinci_kodlari/YAYIN")).etkin, undefined);
  await oyna(db, "u1");
  await oyna(db, "u1", AN + 864e5);
  assert.strictEqual((await veri(db, "yayinci_kodlari/YAYIN")).etkin, 1);
});
