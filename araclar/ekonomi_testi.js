// kaynak/ekonomi_sezon.js birim testi. Kullanim: node --test araclar/ekonomi_testi.js
const test = require("node:test"), assert = require("node:assert");
const E = require("../kaynak/ekonomi_sezon.js");
const G = 600, SEZON = E.sezonNo(G), H = 3600e3;
const yeni = () => ({ diamonds: 0, treasure: 0, bestStars: { 1: 3 }, magaza: {} });
const oyna = (k, n, gun = G) => { for (let i = 0; i < n; i++) E.savasPuani(k, gun, { zafer: true, yildiz: 3 }); };

test("oyuncuya kapali; urun kimlikleri taslak", () => {
  assert.strictEqual(E.ACIK, false);
  for (const u of [E.URUNLER.sancak(3), E.URUNLER.uyelik, E.URUNLER.baslangic]) assert.ok(u.taslak && u.ios.startsWith("com.dynastysiege."));
});

test("kademe oynayarak ilerler ve 30'da durur", () => {
  const k = yeni();
  oyna(k, 2);
  assert.strictEqual(E.kademe(k), 2);
  oyna(k, 100);
  assert.strictEqual(E.kademe(k), 30);
});

test("altin yol satin alinmadan verilmez, alininca geriye donuk acilir, iki kez verilmez", () => {
  const k = yeni();
  oyna(k, 8);
  const n = E.kademe(k);
  assert.strictEqual(E.odulAl(k, "altin", 1), null);
  assert.deepStrictEqual(E.bekleyen(k), { emek: n, altin: n, altinSatinAlindi: false });
  assert.ok(E.altinYolAc(k, G, SEZON));
  for (let i = 1; i <= n; i++) assert.ok(E.odulAl(k, "altin", i));
  assert.strictEqual(E.odulAl(k, "altin", 1), null);
  assert.strictEqual(E.odulAl(k, "emek", n + 1), null);
  assert.strictEqual(E.bekleyen(k).altin, 0);
});

test("sezon bitince acilmis oduller kendiliginden verilir; saat geri alinca sifirlanmaz", () => {
  const k = yeni();
  oyna(k, 12);
  E.altinYolAc(k, G, SEZON);
  E.sezonGuncelle(k, G + 30);
  assert.ok(k.diamonds > 0 && k.treasure > 0);
  assert.ok(k.sezon.kozmetik.includes("arma_s" + SEZON));
  assert.deepStrictEqual([k.sezon.no, k.sezon.puan, k.sezon.altin], [SEZON + 1, 0, false]);
  oyna(k, 1, G);
  assert.strictEqual(k.sezon.no, SEZON + 1);
});

test("eski sezonun urunu yeni sezonu acmaz", () => {
  assert.strictEqual(E.altinYolAc(yeni(), G, SEZON - 1), false);
});

test("oduller: sans yok, yalniz mevcut birimler ve gorunum, her birinde hikaye", () => {
  const t = E.odulTablosu(1);
  assert.strictEqual(t.length, 30);
  assert.deepStrictEqual(t, E.odulTablosu(1));
  for (const s of t) for (const o of [s.emek, s.altin]) {
    assert.ok(["elmas", "hazine", "kozmetik"].includes(o.tur));
    assert.ok(o.hikaye.tr && o.hikaye.en);
  }
});

test("uyelik: cevrimdisi durum korunur, gunde bir elmas, birikmez, saat geri alinca verilmez", () => {
  const k = yeni();
  E.uyelikGuncelle(k, true);
  assert.strictEqual(E.uyelikGuncelle(k, null), true);
  assert.strictEqual(E.uyelikGunlukAl(k, G), 150);
  assert.strictEqual(E.uyelikGunlukAl(k, G), 0);
  assert.strictEqual(E.uyelikGunlukAl(k, G - 5), 0);
  assert.strictEqual(E.uyelikGunlukAl(k, G + 9), 150);
  assert.strictEqual(k.diamonds, 300);
  E.uyelikGuncelle(k, false);
  assert.strictEqual(E.uyelikGunlukAl(k, G + 10), 0);
  assert.strictEqual(E.ayricaliklar({ magaza: { muhurAbone: true } }).reklamsiz, true);
});

test("baslangic paketi: 72 saat, geri sayim yeniden baslamaz", () => {
  const k = yeni();
  assert.strictEqual(E.baslangicTeklifi(k, 0).kalanMs, 72 * H);
  assert.strictEqual(E.baslangicTeklifi(k, 10 * H).kalanMs, 62 * H);
  assert.strictEqual(E.baslangicTeklifi(k, 0).kalanMs, 62 * H);
  assert.strictEqual(E.baslangicTeklifi(k, 80 * H).gorunur, false);
  assert.strictEqual(E.baslangicTeklifi(k, 1).gorunur, false);
  assert.strictEqual(E.baslangicTeklifi({ magaza: { baslangic: true } }, 0).gorunur, false);
});

test("geri yukleme sancak ve uyeligi getirir, tekrarlanabilir, odul cogaltmaz", () => {
  const k = yeni();
  oyna(k, 5);
  const sahip = [E.URUNLER.sancak(SEZON).ios, E.URUNLER.uyelik.ios];
  assert.deepStrictEqual(E.geriYukle(k, G, sahip), { sancak: true, uyelik: true });
  E.geriYukle(k, G, sahip);
  assert.strictEqual(k.diamonds, 0);
});

test("mevcut kayit alanlari degismez, yalniz yeni alan eklenir", () => {
  const k = yeni(), once = JSON.stringify(k);
  oyna(k, 3);
  E.baslangicTeklifi(k, 0);
  E.uyelikGuncelle(k, false);
  const { sezon, teklif, uyelik, ...eski } = k;
  assert.strictEqual(JSON.stringify(eski), once);
  assert.deepStrictEqual(JSON.parse(JSON.stringify(k)), k);
});
