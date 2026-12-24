// N139 maliyet düzeltmeleri: bildirim taraması, lig/sıralama özetleri, gölge havuzu, sohbet sayfası, deneme TTL alanı. Sahte db (emülatör değil).
const test = require("node:test"), assert = require("node:assert");
const SahteDb = require("./sahte_db");
const { durustOzet } = require("./yardimci");
const sv = (x) => require("../functions/servis/" + x);
const hesap = sv("hesap"), skor = sv("skor"), sohbet = sv("sohbet"), ittifak = sv("ittifak"), dunya = sv("dunya"), bildirim = sv("bildirim"), ozet = sv("ozet");
const Z = require("../functions/cekirdek/zaman");
const AN = Date.parse("2026-12-21T09:00:00Z"), HAFTA = 7 * 864e5;

async function kur(n, db = new SahteDb(), on = "u") {
  for (let i = 0; i < n; i++) await hesap.profil(db, on + i, { kosulKabul: true }, AN);
  return db;
}
async function oyna(db, uid, an = AN) {
  const d = await skor.denemeAc(db, uid, { istekId: "i" + an }, an);
  const { ozet: o, gecenMs } = durustOzet(d, { kaleCan: 1 });
  const r = await skor.denemeBitir(db, uid, { denemeId: d.denemeId, ozet: o }, an + gecenMs);
  assert.ok(r.kabul, r.neden);
  return r;
}
const okuma = async (db, f) => { const o = db.sayac.okuma; const r = await f(); return [db.sayac.okuma - o, r]; };

test("bildirim: yalnız uygun saat dilimleri okunur, sayfalı, toplu ve eşzamanlı gönderilir, çift gönderilmez", async () => {
  const db = new SahteDb(), simdi = Date.parse("2026-12-21T09:00:00Z"); // UTC+3'te 12:00
  const gun = Z.gunTarih(simdi);
  for (let i = 0; i < 1300; i++) await db.doc("cihaz/c" + i).set({ token: "t" + i, izin: true, dil: "tr", utcFarkDk: i % 10 === 0 ? -300 : 180, hazineDolum: simdi - 1e3, sonOynama: gun });
  await db.doc("cihaz/izinsiz").set({ token: "x", izin: false, utcFarkDk: 180, hazineDolum: simdi - 1e3, sonOynama: gun });
  const gidenler = [], parcalar = [];
  let aktif = 0, enCok = 0;
  const mesaj = { sendEach: async (m) => { parcalar.push(m.length); enCok = Math.max(enCok, ++aktif); await new Promise((r) => setImmediate(r)); aktif--; gidenler.push(...m); return { responses: m.map((x) => (x.token === "t7" ? { success: false, error: { code: "messaging/registration-token-not-registered" } } : { success: true })) }; } };
  const [oku, r] = await okuma(db, () => bildirim.gonder(db, mesaj, simdi));
  // UTC-5'te yerel saat 04:00: gece, hiç okunmaz. UTC+3 cihazları (1170) okunur
  assert.strictEqual(r.okunan, 1170);
  assert.ok(oku <= 1170 + 4 * 3, "gece dilimi okunmamalı: " + oku); // sayfa sonu + boş sorgular
  assert.strictEqual(r.gonderilen, 1169);
  assert.strictEqual(r.silinen, 1); // geçersiz belirteç
  assert.ok(parcalar.every((n) => n <= 500) && parcalar.length >= 3, JSON.stringify(parcalar));
  assert.strictEqual((await db.doc("cihaz/t7").get()).exists, false);
  assert.strictEqual((await db.doc("cihaz/c8").get()).data().gonderilen.hazine, gun);
  const n = gidenler.length;
  await bildirim.gonder(db, mesaj, simdi); // aynı saat tekrarı: günde bir kuralı
  assert.strictEqual(gidenler.length, n);
  // gece yarısı: kimse okunmaz
  const [oku2, r2] = await okuma(db, () => bildirim.gonder(db, mesaj, Date.parse("2026-12-21T22:30:00Z")));
  assert.ok(r2.okunan <= 130 && oku2 <= 140, "UTC-5 cihazları 17:30'da uygun, UTC+3 cihazları 01:30'da değil: " + oku2);
});

test("bildirim: süre bütçesi dolunca kalan iş bırakılır (zaman aşımı önlenir)", async () => {
  const db = new SahteDb(), simdi = Date.parse("2026-12-21T09:00:00Z");
  for (let i = 0; i < 30; i++) await db.doc("cihaz/c" + i).set({ token: "t" + i, izin: true, utcFarkDk: 180, hazineDolum: simdi - 1e3, sonOynama: Z.gunTarih(simdi) });
  let t = 0;
  const r = await bildirim.gonder(db, { sendEach: async (m) => ({ responses: m.map(() => ({ success: true })) }) }, simdi, { sayfa: 10, butceMs: 1000, saat: () => (t += 600) });
  assert.strictEqual(r.yarida, true);
  assert.ok(r.okunan < 30);
});

test("lig tablosu: 2 okuma; skor ve katılım özetle tutarlı; gölge/ben/kimliksiz", async () => {
  const db = await kur(12);
  for (let i = 0; i < 12; i++) await oyna(db, "u" + i, AN);
  const an = AN + HAFTA;
  await kur(6, db, "y");
  await oyna(db, "y0", an);
  const [n, t] = await okuma(db, () => dunya.ligTablosu(db, "y0", {}, an + 3600e3));
  assert.strictEqual(n, 2);
  assert.strictEqual(t.satirlar.length, 10);
  assert.strictEqual(t.satirlar.filter((s) => s.ben).length, 1);
  assert.ok(t.satirlar.every((s) => !("k" in s) && !("uid" in s)));
  assert.ok(t.satirlar.filter((s) => s.tur === "golge").length >= 8);
  // kaynak belgelerle aynı sonuç
  const kaynak = (await db.collection("lig_gruplari/" + t.grupId + "/lig_uyeleri").get()).docs.map((d) => d.data()).sort((a, b) => b.puan - a.puan || a.t - b.t);
  assert.deepStrictEqual(t.satirlar.map((s) => s.puan), kaynak.map((s) => s.puan));
  for (let i = 1; i < 6; i++) await oyna(db, "y" + i, an);
  const t2 = (await dunya.ligTablosu(db, "y3", {}, an + 3600e3)).satirlar;
  assert.deepStrictEqual(t2.map((s) => s.puan), (await db.collection("lig_gruplari/" + t.grupId + "/lig_uyeleri").get()).docs.map((d) => d.data()).sort((a, b) => b.puan - a.puan || a.t - b.t).map((s) => s.puan));
  assert.strictEqual(t2.filter((s) => s.ben).length, 1);
  assert.strictEqual(t2.filter((s) => s.tur === "oyuncu").length, 6);
});

test("lig özeti olmayan eski grup ilk okumada bir kez kurulur", async () => {
  const db = await kur(3);
  await oyna(db, "u0");
  for (const p of [...db.belgeler.keys()].filter((p) => p.startsWith("lig_ozetleri/"))) await db.doc(p).delete();
  const t = await dunya.ligTablosu(db, "u0", {}, AN + 1e3);
  assert.strictEqual(t.satirlar.filter((s) => s.ben).length, 1);
  assert.ok([...db.belgeler.keys()].some((p) => p.startsWith("lig_ozetleri/")));
});

test("hesap silme: lig ve sıralama özetlerinde kimlik ve ad kalmaz", async () => {
  const db = await kur(4);
  await hesap.profil(db, "silinecek", { ad: "Gidecek Olan", kosulKabul: true }, AN);
  for (const u of ["u0", "silinecek"]) await oyna(db, u);
  await dunya.siralamaTablosu(db, "u0", { donem: Z.donemler(AN).gunluk }, AN + 1e4);
  await hesap.hesapSil(db, "silinecek", AN + 2e4);
  const kalan = [...db.belgeler].filter(([y, v]) => (y + JSON.stringify(v)).includes("silinecek") || JSON.stringify(v).includes("Gidecek")).map(([y]) => y);
  assert.deepStrictEqual(kalan, []);
  const t = (await dunya.ligTablosu(db, "u0", {}, AN + 3e4)).satirlar;
  assert.strictEqual(t.filter((s) => s.tur === "oyuncu").length, 1);
});

test("sıralama tablosu: süreli önbellek (ikinci istek 1 okuma), süre dolunca yenilenir, özel adet atlar", async () => {
  const db = await kur(5);
  for (let i = 0; i < 5; i++) await oyna(db, "u" + i);
  const donem = Z.donemler(AN).gunluk, t0 = AN + 1e5;
  const [n1, a] = await okuma(db, () => dunya.siralamaTablosu(db, "u2", { donem }, t0));
  assert.ok(n1 >= 5);
  const [n2, b] = await okuma(db, () => dunya.siralamaTablosu(db, "u3", { donem }, t0 + 60e3));
  assert.strictEqual(n2, 1);
  assert.deepStrictEqual(b.satirlar.map((s) => [s.puan, s.tur]), a.satirlar.map((s) => [s.puan, s.tur]));
  assert.strictEqual(b.satirlar.filter((s) => s.ben).length, 1);
  const [n3] = await okuma(db, () => dunya.siralamaTablosu(db, "u0", { donem }, t0 + 301e3));
  assert.ok(n3 >= 5, "5 dk sonra yenilenmeli");
  const [n4, c] = await okuma(db, () => dunya.siralamaTablosu(db, "u0", { donem, adet: 3 }, t0 + 302e3));
  assert.ok(n4 >= 3 && c.satirlar.filter((s) => s.gercek).length === 3);
  await assert.rejects(dunya.siralamaTablosu(db, "u0", { donem: "x/y" }, t0), { ayrinti: "donem" });
});

test("gölge havuzu: ilk yerleşim havuzu kurar, sonraki yerleşimler havuzu bir okumayla alır", async () => {
  const db = await kur(20);
  for (let i = 0; i < 20; i++) await oyna(db, "u" + i);
  const an = AN + HAFTA;
  await kur(3, db, "y");
  await oyna(db, "y0", an);
  const havuz = (await db.doc("golge_havuzu/" + Z.haftaNo(an) + "_0").get()).data();
  assert.ok(havuz.adaylar.length >= 10 && havuz.expireAt instanceof Date);
  assert.ok(!havuz.adaylar.some((g) => /^u\d/.test(g.kaynakUid)), "havuzda ham kimlik yok");
  const [n] = await okuma(db, () => oyna(db, "y1", an));
  assert.ok(n < 40, "denemeBitir okuması " + n);
});

test("sohbet geçmişi: gizli mesaj sorguya girmez, sonra ile yalnız yeniler, sayfa tavanı 50", async () => {
  const db = await kur(3);
  const { id } = await ittifak.kur(db, "u0", { ad: "Son Kale", istekId: "a" }, AN);
  await ittifak.katil(db, "u1", { id }, AN);
  for (let i = 0; i < 60; i++) await sohbet.gonder(db, "u" + (i % 2), { metin: "selam " + i, istekId: "m" + i }, AN + i * 6e4);
  const ilk = await sohbet.mesajlar(db, "u1");
  assert.strictEqual(ilk.length, 30);
  assert.strictEqual((await sohbet.mesajlar(db, "u1", { adet: 500 })).length, 50);
  const son = ilk[ilk.length - 1].t;
  assert.strictEqual((await sohbet.mesajlar(db, "u1", { sonra: son })).length, 0);
  await sohbet.gonder(db, "u0", { metin: "yeni mesaj", istekId: "z" }, AN + 99 * 6e4);
  const yeni = await sohbet.mesajlar(db, "u1", { sonra: son });
  assert.deepStrictEqual(yeni.map((m) => m.metin), ["yeni mesaj"]);
  await assert.rejects(sohbet.mesajlar(db, "u1", { sonra: "x" }), { ayrinti: "sonra" });
  const [n] = await okuma(db, () => sohbet.mesajlar(db, "u1", { sonra: son }));
  assert.ok(n <= 3, "yeni yoksa az okuma: " + n);
});

test("denemeler: expireAt (Firestore TTL alanı) açılışta yazılır ve sonuç yazılınca korunur", async () => {
  const db = await kur(1);
  const d = await skor.denemeAc(db, "u0", { istekId: "a" }, AN);
  let kayit = (await db.doc("denemeler/" + d.denemeId).get()).data();
  assert.ok(kayit.expireAt instanceof Date);
  assert.strictEqual(kayit.expireAt.getTime() - AN, 30 * 864e5);
  const { ozet: o, gecenMs } = durustOzet(d, { kaleCan: 1 });
  await skor.denemeBitir(db, "u0", { denemeId: d.denemeId, ozet: o }, AN + gecenMs);
  kayit = (await db.doc("denemeler/" + d.denemeId).get()).data();
  assert.ok(kayit.sonuc.kabul && kayit.expireAt instanceof Date);
  assert.ok(ozet.GUN_MS === 864e5);
});
