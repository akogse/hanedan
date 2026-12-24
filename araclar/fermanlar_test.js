// Fermanlar birim testleri. Kullanim: node --test araclar/fermanlar_test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const F = require("../kaynak/fermanlar.js");

const kuleler = [
  { id: "archer", saldirir: true, hava: true },
  { id: "barracks", saldirir: false, hava: false },
  { id: "fire", saldirir: true, hava: false },
];
const kayit = () => ({ bestStars: { 3: 2 }, treasure: 5 });

test("kapalı: derleme dosyayı oyuna eklemiyor", () => {
  assert.equal(F.ACIK, false);
  assert.ok(!fs.readFileSync(__dirname + "/../kaynak/derle.py", "utf8").includes("fermanlar"));
});

test("yalnız geçilmiş sefer bölümünde sekme açılır", () => {
  assert.equal(F.sekme(kayit(), 3, "tr").length, F.LISTE.length);
  for (let b of [4, 0, 99, 199]) assert.deepEqual(F.sekme({ bestStars: { 99: 3, 199: 3 } }, b, "tr"), []);
  assert.equal(F.sekme(kayit(), 3, "en")[0].ad, "Blood Moon");
});

test("her ferman yalnız kendi etkisini değiştirir", () => {
  for (let f of F.LISTE) {
    let a = F.savasAyari(f.id, { id: 3, kuleler, havaVar: false });
    let fark = Object.keys(F.VARSAYILAN).filter((k) => a[k] !== F.VARSAYILAN[k]);
    assert.deepEqual(fark.sort(), Object.keys(f.etki).sort(), f.id);
  }
  assert.equal(F.savasAyari("yok", { id: 1 }), null);
});

test("tek kule: saldırmayan seçilmez, uçan varsa havayı vuran seçilir, uygun yoksa ferman yok", () => {
  for (let id = 1; id <= 32; id++) {
    assert.notEqual(F.tekKuleSec(id, kuleler, false), "barracks");
    assert.equal(F.tekKuleSec(id, kuleler, true), "archer");
  }
  assert.equal(F.savasAyari("tekKule", { id: 1, kuleler: [kuleler[1]], havaVar: false }), null);
});

test("mühür: yenilgi yazmaz, iyi sonuç yükseltir, kötüsü silmez; eski alanlar değişmez", () => {
  let k = kayit();
  assert.equal(F.muhurle(k, 3, "sis", { victory: false, stars: 0 }), null);
  assert.equal(F.muhurle(k, 4, "sis", { victory: true, stars: 3 }), null);
  assert.deepEqual(F.muhurle(k, 3, "sis", { victory: true, stars: 2 }), { muhur: 2, yeni: true, gelisti: false });
  assert.deepEqual(F.muhurle(k, 3, "sis", { victory: true, stars: 1 }), { muhur: 2, yeni: false, gelisti: false });
  assert.deepEqual(F.muhurle(k, 3, "sis", { victory: true, stars: 3 }), { muhur: 3, yeni: false, gelisti: true });
  assert.equal(F.toplam(k), 1);
  let { ferman, ...kalan } = JSON.parse(JSON.stringify(k));
  assert.deepEqual(kalan, kayit());
  assert.deepEqual(ferman, { muhurler: { 3: { sis: 3 } }, v: 1 });
});

test("ödül yalnız mühür: hazine ve elmas değişmez; bölüm geçilince açılır", () => {
  let k = { bestStars: { 1: 1 }, treasure: 5, diamonds: 7 };
  assert.ok(F.muhurle(k, 1, "kizilAy", { victory: true, stars: 3 }));
  assert.deepEqual([k.treasure, k.diamonds], [5, 7]);
});

test("bozuk kayıt onarılır", () => {
  for (let bozuk of [null, 1, "x", [], { muhurler: 3 }, { muhurler: { 3: null, 4: { sis: "a" } } }]) {
    let k = { ...kayit(), ferman: bozuk };
    assert.equal(F.toplam(k), 0);
    assert.ok(F.muhurle(k, 3, "sis", { victory: true, stars: 3 }));
  }
});
