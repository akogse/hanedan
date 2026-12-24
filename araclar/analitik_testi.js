// kaynak/analitik.js birim testi. Kullanim: node --test araclar/analitik_testi.js
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path"), vm = require("vm");
const KOD = fs.readFileSync(path.join(__dirname, "..", "kaynak", "analitik.js"), "utf8");
const olaylar = () => {
  const d = {};
  return {
    on: (a, f) => (d[a] ??= []).push(f),
    once: (a, f) => (d[a] ??= []).push(f),
    emit: (a, ...x) => (d[a] || []).forEach((f) => f(...x)),
  };
};
function kur(depo = new Map(), { bozukDepo = false, an = 100 * 864e5, ek = {} } = {}) {
  let tik = null;
  const dinle = {}, aktif = new Set();
  const savas = { events: olaylar(), stage: { id: 1 }, mod: "normal", waves: { index: -1 }, init0: {} };
  const game = { events: olaylar(), scene: { getScene: (k) => (k === "Battle" ? savas : null), isActive: (k) => aktif.has(k) } };
  const document = { hidden: false, addEventListener: (a, f) => (dinle[a] = f) };
  const hata = () => { throw new Error("depo yok"); };
  const localStorage = bozukDepo
    ? { getItem: hata, setItem: hata }
    : { getItem: (k) => depo.get(k) ?? null, setItem: (k, v) => depo.set(k, String(v)) };
  const c = { document, localStorage, window: { addEventListener: () => {} }, Date: class extends Date { static now() { return an; } constructor(...a) { super(...(a.length ? a : [an])); } }, setInterval: (f) => (tik = f), ...ek };
  vm.createContext(c);
  vm.runInContext(KOD, c);
  c.Analitik.bagla(game);
  return {
    c, A: c.Analitik, depo, savas, aktif, document, dinle,
    gec: (sn) => { for (let i = 0; i < sn; i++) { an += 1000; tik?.(); } },
    atla: (ms) => { an += ms; },
    veri: () => JSON.parse(JSON.stringify(c.Analitik.ozet())),
  };
}

test("zafer, yenilgi ve sure sayilir", () => {
  const t = kur();
  t.savas.events.emit("create");
  t.gec(30);
  t.savas.events.emit("end", { victory: true, stageId: 1 });
  t.savas.events.emit("shutdown");
  t.savas.events.emit("create");
  t.savas.events.emit("end", { victory: false, stageId: 1 });
  const b = t.veri().bolum["1"];
  assert.deepStrictEqual([b.basla, b.zafer, b.yenilgi, b.birak], [2, 1, 1, 0]);
  assert.strictEqual(Math.round(b.sn), 30);
  assert.strictEqual(t.veri().huni.b1_zafer, 30);
});

test("yarida cikis birakma noktasini dalgayla yazar", () => {
  const t = kur();
  t.savas.events.emit("create");
  t.savas.waves.index = 2;
  t.savas.events.emit("shutdown");
  const b = t.veri().bolum["1"];
  assert.strictEqual(b.birak, 1);
  assert.strictEqual(b.birakDalga[3], 1);
});

test("uygulama savas ortasinda kapatilirsa sonraki acilista birakma sayilir", () => {
  const t = kur();
  t.savas.events.emit("create");
  t.savas.waves.index = 0;
  t.gec(12);
  const u = kur(t.depo);
  assert.strictEqual(u.veri().bolum["1"].birak, 1);
  assert.strictEqual(u.veri().oturum, 2);
});

test("zorluk ayri anahtar; kayittan devam baslangic sayilmaz", () => {
  const t = kur();
  t.savas.mod = "demir";
  t.savas.init0 = { resume: {} };
  t.savas.events.emit("create");
  const b = t.veri().bolum["1:demir"];
  assert.deepStrictEqual([b.basla, b.devam], [0, 1]);
});

test("arka planda sure islemez; uzun aradan sonra yeni oturum", () => {
  const t = kur();
  t.gec(10);
  t.document.hidden = true;
  t.dinle.visibilitychange();
  t.atla(6 * 60e3);
  t.document.hidden = false;
  t.dinle.visibilitychange();
  t.gec(5);
  const v = t.veri();
  assert.strictEqual(v.oturum, 2);
  assert.strictEqual(Math.round(v.toplamSn), 15);
  assert.deepStrictEqual(v.oturumlar.map(Math.round), [10, 5]);
});

test("huni ilk 10 dakikayla sinirli", () => {
  const t = kur();
  t.aktif.add("Map");
  t.gec(2);
  t.aktif.clear();
  t.gec(700);
  t.savas.stage.id = 2;
  t.savas.events.emit("create");
  const h = t.veri().huni;
  assert.strictEqual(h.harita, 1);
  assert.strictEqual(h.dk5, 300);
  assert.strictEqual(h.dk10, 598);
  assert.strictEqual(h.b2_basla, undefined);
});

test("olcumden once kaydi olan oyuncuda huni tutulmaz", () => {
  const t = kur(new Map([["hanedan-kusatmasi-save-v1", "{}"]]));
  t.gec(3);
  assert.deepStrictEqual(t.veri().huni, {});
});

test("kisisel veri ve kimlik yazilmaz; yalniz tek anahtar", () => {
  const t = kur();
  t.savas.events.emit("create");
  assert.deepStrictEqual([...t.depo.keys()], ["hk-analitik"]);
  assert.deepStrictEqual(Object.keys(t.veri()).sort(), ["acik", "bolum", "eski", "gelir", "huni", "oturum", "oturumlar", "toplamSn", "v"]);
  assert.ok(!/fetch|XMLHttpRequest|sendBeacon|hk-kurulum-id|WebSocket/.test(KOD), "analitik ag ya da kurulum kimligi kullanmamali");
});

test("bozuk kayit ya da depo hatasi oyunu durdurmaz", () => {
  assert.strictEqual(kur(new Map([["hk-analitik", "{bozuk"]])).veri().oturum, 1);
  const t = kur(new Map(), { bozukDepo: true });
  assert.doesNotThrow(() => { t.gec(20); t.savas.events.emit("create"); t.savas.events.emit("end"); t.savas.events.emit("shutdown"); });
});

const GUN = 864e5;
test("etkin gunler D1/D7 icin yazilir", () => {
  const t = kur();
  kur(t.depo, { an: 101 * GUN });
  const u = kur(t.depo, { an: 107 * GUN });
  assert.deepStrictEqual(u.veri().gelir.gunler, [0, 1, 7]);
});

test("satin alma oyun kaydindan bir kez sayilir; kayit degismez", () => {
  const kayit = JSON.stringify({ magaza: { alim: [{ k: "p1", t: 100 * GUN }] }, reklam: { gunSayi: 1 } });
  const depo = new Map([["hanedan-kusatmasi-save-v1", kayit]]);
  const t = kur(depo);
  t.gec(25);
  assert.deepStrictEqual(t.veri().gelir.alim, { p1: 1 });
  assert.strictEqual(t.veri().gelir.habercisiz, false);
  assert.strictEqual(depo.get("hanedan-kusatmasi-save-v1"), kayit);
  depo.set("hanedan-kusatmasi-save-v1", JSON.stringify({ magaza: { alim: [{ k: "p1", t: 100 * GUN }, { k: "muhur", t: 100 * GUN + 9 }], reklamsiz: true } }));
  t.gec(25);
  assert.deepStrictEqual(t.veri().gelir.alim, { p1: 1, muhur: 1 });
  assert.strictEqual(t.veri().gelir.habercisiz, true);
});

test("odullu reklam sarilir, sonuc degismez", async () => {
  let sonuc = true;
  const t = kur(new Map(), { ek: { reklamIzle: () => Promise.resolve(sonuc) } });
  assert.strictEqual(await t.c.reklamIzle(null, "sandik"), true);
  sonuc = false;
  assert.strictEqual(await t.c.reklamIzle(null, "sandik"), false);
  assert.strictEqual(JSON.stringify(t.veri().gelir.odullu), '{"sandik":{"basla":2,"izle":1}}');
});

test("Habercisiz sahibinin beklemesiz odulu izleme sayilmaz; donusum ve izleme orani", async () => {
  const t = kur(new Map(), { ek: { habercisiz: () => true, reklamIzle: () => Promise.resolve(true) } });
  assert.strictEqual(await t.c.reklamIzle(null, "sandik"), true);
  assert.strictEqual(JSON.stringify(t.veri().gelir.odullu), "{}");
  const o = (habercisiz, odullu) => ({ eski: false, gelir: { ilkGun: 0, gunler: [0, 1], alim: {}, odullu, habercisiz } });
  const p = t.A.panel([o(true, {}), o(false, { sandik: { basla: 1, izle: 1 } }), o(false, {}), o(false, {})], { bugun: 40 });
  assert.deepStrictEqual([p.habercisizDonusum, p.reklamIzleyenOrani, p.odulluGunBasina], [0.25, 1 / 3, 1 / 6]);
});

test("panel: tutunma, odeme orani, ARPDAU, LTV30", () => {
  const t = kur();
  const o = (gunler, alim = {}) => ({ eski: false, gelir: { ilkGun: 0, gunler, alim, odullu: { sandik: { basla: 2, izle: 1 } } } });
  const p = t.A.panel([o([0, 1, 7, 30], { p1: 1 }), o([0])], { bugun: 40, fiyat: { p1: 5 }, net: 1 });
  assert.deepStrictEqual([p.d1, p.d7, p.d30, p.odemeOrani, p.arpdau, p.reklamTamamlama], [0.5, 0.5, 0.5, 0.5, 1, 0.5]);
  assert.strictEqual(p.ltv30, 16);
  assert.strictEqual(t.A.panel([o([0])], { bugun: 1 }).d1, null);
});
