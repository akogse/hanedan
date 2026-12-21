// N142-8 Hanedan rütbesi. Kullanım: node --test araclar/rutbe_testi.js
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path");
const R = require("../kaynak/rutbe.js");
const oku = (p) => fs.readFileSync(path.join(__dirname, "..", p), "utf8").replace(/\r\n/g, "\n");
const alim = (...k) => ({ diamonds: 0, magaza: { alim: k.map((x, i) => ({ k: x, t: i + 1 })) } });
const id = (k) => R.rutbe(k)?.id ?? null;

test("esikler: toplam harcamaya gore Bey, Pasa, Sultan", () => {
  assert.strictEqual(id({}), null);
  assert.strictEqual(id(alim("baslangic")), null);
  assert.strictEqual(id(alim("p1")), "bey");
  assert.strictEqual(id(alim("p3", "p2")), "bey");
  assert.strictEqual(id(alim("p3", "p2", "baslangic")), "pasa");
  assert.strictEqual(id(alim("p4", "p4", "p4")), "sultan");
  assert.strictEqual(R.toplam(alim("p1", "yok", "__proto__", "toString")), 499);
  assert.strictEqual(R.toplam(alim("reklamsiz", "reklamsiz", "p1", "p1")), 699 + 2 * 499);
});

test("paket disi alim: islem kimligiyle bir kez; gecersiz deger sayilmaz; baska alana dokunmaz", () => {
  const k = { diamonds: 7 };
  assert.ok(R.harcamaEkle(k, 19.99, "a"));
  assert.strictEqual(R.harcamaEkle(k, 19.99, "a"), false);
  for (const [u, i] of [[-5, "b"], [NaN, "c"], [Infinity, "d"], [5, ""], [5, undefined]]) assert.strictEqual(R.harcamaEkle(k, u, i), false);
  assert.strictEqual(R.toplam(k), 1999);
  const { rutbe, ...gerisi } = k;
  assert.deepStrictEqual(gerisi, { diamonds: 7 });
});

test("toren: rutbe basina bir kez; cift atlamada geriye donuk yok", () => {
  const k = alim("p4");
  const t = R.toren(k, "en");
  assert.deepStrictEqual([t.rutbe, t.ad, t.sureMs <= 5000], ["pasa", "Pasha", true]);
  assert.ok(R.torenBitti(k));
  assert.strictEqual(R.toren(k), null);
  assert.deepStrictEqual(k.rutbe.gorulen, ["bey", "pasa"]);
});

test("guc vermez ve oyuncuya kapali", () => {
  for (const x of R.RUTBELER) assert.deepStrictEqual(Object.keys(x).sort(), ["ad", "esik", "id", "renk"]);
  assert.strictEqual(R.ACIK, false);
  assert.ok(!/Rutbe\b|rutbe\.js/.test(oku("kaynak/oyun.js") + oku("kaynak/derle.py")) && !/var Rutbe\b/.test(oku("index.html")));
  assert.ok(!/Rutbe|rutbe/.test(oku("kaynak/kozmetik.js")), "savas gucu rutbeyi okumaz");
});

test("fiyatlar oyundaki magaza fiyatiyla ayni", () => {
  const m = oku("kaynak/oyun.js").match(/var MAGAZA = \{[\s\S]*?\n\};/)[0];
  for (const [k, sent] of Object.entries(R.FIYAT)) assert.strictEqual(Math.round(+new RegExp("\\b" + k + ": \\{[^\\n]*en: \"\\$([\\d.]+)\"").exec(m)[1] * 100), sent, k);
});
