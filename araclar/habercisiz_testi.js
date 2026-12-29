// N141: Habercisiz Krallık (ürün "reklamsiz"). Kullanım: node --test araclar/habercisiz_testi.js
// oyun.js'deki gerçek işlevler kesilip sahte kayıtla çalıştırılır.
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path"), vm = require("vm");
const OYUN = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8").replace(/\r\n/g, "\n");
const tanim = (bas) => {
  const a = OYUN.indexOf("\n" + bas);
  assert.ok(a >= 0, "tanim yok: " + bas);
  const b = OYUN.slice(a).match(/\n\};?\n/);
  return OYUN.slice(a, a + b.index + b[0].length);
};
const KOD = ["var REKLAM = {", "var MAGAZA = {", "function reklamKayit()", "function reklamSay()", "function habercisiz()", "function sandikDoldu()", "function sandikKazan()", "function reklamIzle(", "function magazaTeslim("].map(tanim).join("\n");
function kur(kayit = {}, rastgele = 0.5) {
  const c = {
    gun: "2026-12-21",
    izlenen: 0,
    setTimeout,
    clearTimeout,
    REKLAM_SON: "",
    HZ: 100,
    Odeme: { uygulama: () => true },
    Math: Object.assign(Object.create(Math), { random: () => rastgele }),
    j: () => {},
    Hesap: { bagli: () => false, acik: () => false, iste: () => {}, esitle: () => {}, gonder: () => {} },
  };
  c.P = () => kayit;
  c.gunTarih = () => c.gun;
  c.window = { HanedanReklam: { odullu: () => (c.izlenen++, Promise.resolve(true)) } };
  vm.createContext(c);
  vm.runInContext(KOD, c);
  return { c, kayit };
}
const sahip = () => ({ magaza: { reklamsiz: true }, diamonds: 0 }); // eski satın alma bayrağı aynen okunur

test("sahipken odul aninda verilir, reklam acilmaz", async () => {
  const { c, kayit } = kur(sahip());
  assert.strictEqual(await c.reklamIzle(null, "ganimet"), true);
  assert.strictEqual(c.izlenen, 0);
  assert.strictEqual(kayit.reklam.gunSayi, 1);
});

test("sahip degilken reklam oynar", async () => {
  const { c } = kur({ diamonds: 0 });
  assert.strictEqual(await c.reklamIzle(null, "ganimet"), true);
  assert.strictEqual(c.izlenen, 1);
});

test("sandik odulu sahip olanda ve izleyende ayni", () => {
  const a = kur(sahip()), b = kur({ diamonds: 0 });
  for (let i = 0; i < 5; i++) assert.deepStrictEqual({ ...a.c.sandikKazan() }, { ...b.c.sandikKazan() });
  assert.strictEqual(a.kayit.diamonds, b.kayit.diamonds);
});

// N171: sinir HERKES icin ayni (Habercisiz Krallik yalniz reklam izlemeyi atlar, siniri artirmaz: N141)
for (const [ad, kayit0] of [["sahip", sahip()], ["izleyen", { diamonds: 0 }]]) {
  test("gunluk sinir (" + ad + "): gunde 5 sandik acar, ertesi gun yeniden dolar", () => {
    const { c, kayit } = kur(kayit0);
    const SINIR = c.REKLAM.gunSandikSinir;
    assert.strictEqual(SINIR, 5);
    for (let i = 0; i < SINIR; i++) assert.ok(c.sandikKazan());
    assert.strictEqual(c.sandikDoldu(), true);
    const elmas = kayit.diamonds;
    assert.strictEqual(c.sandikKazan(), null);
    assert.strictEqual(kayit.diamonds, elmas);
    assert.strictEqual(kayit.reklam.gunSandik, SINIR);
    c.gun = "2026-12-22";
    assert.strictEqual(c.sandikDoldu(), false);
    assert.ok(c.sandikKazan());
    assert.strictEqual(kayit.reklam.gunSandik, 1);
  });
}

test("geri yukleme bayragi kurar, elmasi ikinci kez vermez", () => {
  const { c, kayit } = kur({ diamonds: 0 });
  c.magazaTeslim("reklamsiz", "islem-1");
  assert.strictEqual(c.habercisiz(), true);
  c.magazaTeslim("reklamsiz", "islem-1");
  c.magazaTeslim("reklamsiz", "islem-2");
  assert.strictEqual(kayit.diamonds, 1000);
});
