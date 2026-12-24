// kaynak/sunucu/istemci.js: sunucu yokken sessiz bekler, bağlantı gelince eşitler. node --test
const test = require("node:test"), assert = require("node:assert");
const fs = require("fs"), path = require("path");
const I = require("../../kaynak/sunucu/istemci");
const depo = () => { const m = new Map(); return { getItem: (k) => m.get(k) ?? null, setItem: (k, v) => m.set(k, v) }; };

test("oyuncuya kapalı ve oyuna bağlı değil", async () => {
  assert.strictEqual(I.ACIK, false);
  const s = I.kur({ tasiyici: () => assert.fail("çağrılmamalı"), depo: depo() });
  assert.strictEqual(s.ekle("denemeBitir"), null);
  assert.strictEqual(await s.sor("siralama"), null);
  const kok = path.join(__dirname, "../..");
  for (const f of ["kaynak/derle.py", "kaynak/oyun.js", "kaynak/sablon.html", "index.html", "araclar/www_hazirla.js"])
    assert.ok(!/kaynak\/sunucu|sunucu\/istemci|hk-sunucu/.test(fs.readFileSync(path.join(kok, f), "utf8")), f);
});
test("çevrimdışı kuyruk kalıcıdır, hata fırlatmaz; bağlantı gelince aynı istekId ile gider", async () => {
  const d = depo(), giden = [];
  let ag = false;
  const tasiyici = async (ad, veri) => { if (!ag) throw { code: "functions/unavailable" }; giden.push([ad, veri]); };
  const s = I.kur({ tasiyici, depo: d, acik: true });
  const id = s.ekle("denemeBitir", { denemeId: "x" });
  s.ekle("yedekle", { rev: 1 });
  s.ekle("yedekle", { rev: 2 });
  await s.bosalt(true);
  assert.strictEqual(s.bekleyen(), 2);
  assert.strictEqual(await s.sor("siralama"), null);
  ag = true;
  const yeniden = I.kur({ tasiyici, depo: d, acik: true }); // uygulama yeniden açıldı
  await yeniden.cevrimici();
  assert.strictEqual(yeniden.bekleyen(), 0);
  assert.strictEqual(giden[0][1].istekId, id);
  assert.deepStrictEqual(giden.map((g) => g[1].rev).slice(1), [2]);
});
test("kalıcı ret kuyruğu tıkamaz; bozuk depo açılışı bozmaz", async () => {
  const giden = [];
  const s = I.kur({ acik: true, depo: { getItem: () => "{bozuk", setItem() { throw new Error("dolu"); } }, tasiyici: async (ad) => { if (ad === "a") throw { code: "functions/failed-precondition" }; giden.push(ad); } });
  s.ekle("a");
  s.ekle("b");
  await s.bosalt(true);
  await s.bosalt(true);
  assert.deepStrictEqual(giden, ["b"]);
  assert.strictEqual(s.bekleyen(), 0);
});
