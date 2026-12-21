// N143 kozmetik mantığı. Kullanım: node --test araclar/kozmetik_testi.js
// Gerçek savaşta aynı tohum karşılaştırması tarayıcıda: python araclar/gerileme.py t_kozmetik_guc
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path");
const K = require("../kaynak/kozmetik.js"), V = require("../kaynak/vakayiname.js"), E = require("../kaynak/ekonomi_sezon.js");
const oku = (p) => fs.readFileSync(path.join(__dirname, "..", p), "utf8").replace(/\r\n/g, "\n");
const kayit = () => ({ diamonds: 10000, treasure: 5, bestStars: { 1: 3, 2: 2 }, hero: "sarya", kingdom: "Kuzeyhan" });
const kopya = (x) => JSON.parse(JSON.stringify(x));
const SAVAS = { bolum: 9, mod: "normal", kurallar: [] };
const hepsi = () => {
  const k = kayit();
  for (const u of K.URUNLER) K.satinAlindi(k, u.id);
  K.setKusan(k, "kizil_ay");
  return k;
};

test("katalog: kimlikler tekil, fiyat iki birimde, sans yok", () => {
  const id = K.URUNLER.map((u) => u.id);
  assert.strictEqual(new Set(id).size, id.length);
  for (const u of K.URUNLER) assert.ok(u.ios && u.android && u.taslak && u.taslakUsd > 0 && u.elmas > 0 && u.parcalar.length, u.id);
  assert.ok(!/Math\.random|getRandomValues/.test(oku("kaynak/kozmetik.js")));
  assert.ok(K.FIYAT.sandik.usd < K.SETLER.length * K.FIYAT.efsane.usd, "sandik indirimli");
});

test("sahiplik ve kusanma: sahip olunmayan ya da yanlis yuva reddedilir; yalniz kozmetik alani degisir", () => {
  const k = kayit();
  assert.strictEqual(K.kusan(k, "kale", "kale_kizil_ay"), false);
  assert.strictEqual(K.satinAlindi(k, "yok"), false);
  assert.ok(K.kusan(k, "arma", "arma_temel_kurt") === false && K.kusan(k, "arma", "arma_temel_kalkan"), "temel motif ucretsiz");
  K.satinAlindi(k, "kale_kizil_ay");
  K.satinAlindi(k, "kale_kizil_ay");
  assert.strictEqual(k.kozmetik.alinan.length, 1);
  assert.strictEqual(K.kusan(k, "arma", "kale_kizil_ay"), false);
  assert.ok(K.kusan(k, "kale", "kale_kizil_ay"));
  assert.deepStrictEqual(K.gorunum(k), { kale: "kale_kizil_ay", arma: "arma_temel_kalkan" });
  assert.ok(K.kusan(k, "kale", null));
  const { kozmetik, ...gerisi } = k;
  assert.deepStrictEqual(gerisi, kayit());
  assert.deepStrictEqual(K.gorunum({ kozmetik: { alinan: 5, secili: "x" } }), {}, "bozuk kayit cokertmez");
});

test("elmasla alim: yetmezse ya da sahipse hicbir sey degismez", () => {
  const k = kayit();
  k.diamonds = 299;
  const once = kopya(k);
  assert.strictEqual(K.elmasIleAl(k, "kale_buz_tahti"), false);
  assert.deepStrictEqual(k, once);
  k.diamonds = 2000;
  assert.ok(K.elmasIleAl(k, "set_buz_tahti"));
  assert.strictEqual(k.diamonds, 400);
  assert.strictEqual(K.elmasIleAl(k, "set_buz_tahti"), false);
  assert.strictEqual(K.elmasIleAl(k, "kale_buz_tahti"), false);
  assert.strictEqual(k.diamonds, 400);
});

test("set nisani, kademe, geri yukleme, ucretsiz sancak", () => {
  const k = kayit();
  for (const y of K.YUVALAR) K.satinAlindi(k, K.parcaId(y, "altin_cag"));
  assert.deepStrictEqual(K.nisanlar(k), ["altin_cag"]);
  assert.strictEqual(K.setKademesi(k, "altin_cag"), "soylu");
  const y = kayit();
  assert.strictEqual(E.geriYukle(y, 600, [K.bul("efsane_kizil_ay").ios, "baska"]).sancak, false);
  E.geriYukle(y, 600, [K.bul("efsane_kizil_ay").android]);
  assert.deepStrictEqual([y.kozmetik.alinan, K.setKademesi(y, "kizil_ay"), K.nisanlar(y)], [["efsane_kizil_ay"], "efsane", ["kizil_ay"]]);
  for (const s of [0, 1, 2]) {
    const o = E.odulTablosu(s)[11].emek;
    assert.strictEqual(K.yuvasi(o.ad), "sancak");
  }
});

test("guc: yalniz sefer; bilinmeyen her mod kapali", () => {
  const k = hepsi();
  assert.ok(K.savasGucu(k, SAVAS));
  assert.ok(K.savasGucu(k, { ...SAVAS, mod: "heroic" }));
  for (const fark of [{ sirali: true }, { mod: "lig" }, { mod: "demir" }, { mod: "yeni_mod" }, { sonsuz: true }, { kizilay: true }, { gunluk: "cam" }, { etk: "gunluk" }, { etk: "haftalik" }, { etk: "akin" }, { kurallar: ["devler"] }, { bolum: 99 }, { bolum: undefined }])
    assert.strictEqual(K.savasGucu(k, { ...SAVAS, ...fark }), null, JSON.stringify(fark));
  assert.strictEqual(K.savasGucu(kayit(), SAVAS), null, "kozmetiksiz");
});

test("guc: kademeye gore, setler toplanmaz, tavan %8", () => {
  const k = kayit();
  K.satinAlindi(k, "kule_fire_kizil_ay");
  K.satinAlindi(k, "kale_buz_tahti");
  K.kusan(k, "kule_fire", "kule_fire_kizil_ay");
  K.kusan(k, "kale", "kale_buz_tahti");
  assert.deepStrictEqual(K.savasGucu(k, SAVAS), { kule: { fire: 2 }, kale: 3, altin: 0 });
  K.satinAlindi(k, "set_kizil_ay");
  assert.deepStrictEqual(K.savasGucu(k, SAVAS), { kule: { fire: 4 }, kale: 3, altin: 5 });
  K.satinAlindi(k, "set_buz_tahti");
  K.satinAlindi(k, "efsane_altin_cag");
  assert.deepStrictEqual(K.savasGucu(k, SAVAS), { kule: { fire: 4 }, kale: 5, altin: 10 }, "en buyugu gecer");
  const g = K.savasGucu(hepsi(), SAVAS);
  assert.deepStrictEqual([Object.values(g.kule), g.kale, g.altin], [Array(6).fill(6), 8, 10]);
  for (const s of Object.values(K.GUC)) assert.ok(s.kule <= K.TAVAN && s.kale <= K.TAVAN);
  assert.strictEqual(K.TAVAN, 8);
});

test("onizleme: kaydin kopyasiyla 1 dalga; asil kayit degismez, guc yok", () => {
  const k = kayit(),
    once = kopya(k);
  const son = K.onizlemeOyna(k, "efsane_buz_tahti", (a) => {
    a.kayit.diamonds = 0;
    a.kayit.kozmetik.secili.kale = null;
    return a;
  });
  assert.deepStrictEqual(k, once);
  assert.deepStrictEqual([son.dalga, son.kaydet, son.gorunum.kule_fire], [1, false, "kule_fire_buz_tahti"]);
  assert.strictEqual(K.savasGucu(son.kayit, { ...SAVAS, sirali: son.sirali }), null);
});

test("tac giyme: yalniz sahip olunan icin bir kez; vakayiname sayfasi Kol D bicimiyle", () => {
  const k = kayit();
  assert.strictEqual(K.toren(k, "set_kizil_ay"), null);
  K.satinAlindi(k, "set_kizil_ay");
  const t = K.toren(k, "set_kizil_ay", "tr");
  assert.ok(t.sureMs >= 4000 && t.sureMs <= 5000);
  assert.strictEqual(t.kahraman, "sarya");
  assert.ok(K.torenBitti(k, "set_kizil_ay", V));
  assert.strictEqual(K.toren(k, "set_kizil_ay"), null);
  K.torenBitti(k, "set_kizil_ay", V);
  assert.strictEqual(k.kronik.tac.length, 1);
  const s = K.vakaMetni(k.kronik.tac[0], "tr", k.kingdom, V);
  assert.deepStrictEqual(s.satirlar, ["Hükümdar Kuzeyhan, Kızıl Ay arması altında hüküm sürmeye başladı."]);
  assert.strictEqual(s.yil, "Hanedanın 1. yılı");
  V.onar(k);
  assert.strictEqual(k.kronik.tac.length, 1, "kronik onarimi sayfayi korur");
});

test("oyuncuya kapali: modul derlemede yok, ag / magaza cagrisi yok, TABLO.zor okunmuyor", () => {
  assert.strictEqual(K.ACIK, false);
  assert.ok(!/kozmetik\.js/.test(oku("kaynak/derle.py")) && !/var Kozmetik\b/.test(oku("index.html")));
  assert.ok(!/fetch\(|XMLHttpRequest|Odeme|zor/.test(oku("kaynak/kozmetik.js").replace(/\/\/.*$/gm, "")));
});
