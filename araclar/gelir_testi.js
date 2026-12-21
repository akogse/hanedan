// N142 gelir kuralları. Kullanım: node --test araclar/gelir_testi.js
const test = require("node:test"), assert = require("node:assert"), fs = require("fs"), path = require("path");
const G = require("../kaynak/gelir.js"), E = require("../kaynak/ekonomi_sezon.js");
const OYUN = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8").replace(/\r\n/g, "\n");
const H = 3600e3, T0 = 1e12;
const kayit = () => ({ diamonds: 10, treasure: 5, bestStars: {}, magaza: {} });

test("teklif: bir kez baslar, 48 saat surer, geri sayim yeniden baslamaz", () => {
  const k = kayit();
  assert.strictEqual(G.teklifKalan(k, T0), null);
  assert.ok(G.baslangicSatista(k, T0), "teklif oncesi paket magazada");
  assert.ok(G.teklifBaslat(k, T0));
  assert.strictEqual(G.teklifBaslat(k, T0 + H), false);
  assert.strictEqual(G.teklifKalan(k, T0), 48 * H);
  assert.strictEqual(G.teklifKalan(k, T0 + 10 * H), 38 * H);
  assert.strictEqual(G.teklifKalan(k, T0), 38 * H, "saat geri alininca uzamaz");
  assert.strictEqual(G.teklifKalan(k, T0 + 50 * H), 0);
  assert.strictEqual(G.baslangicSatista(k, T0), false);
  assert.strictEqual(G.teklifBekliyor(k, T0), false);
});

test("teklif penceresi bir kez; satin alana acilmaz; olcum yalniz gosterilen ve suresinde alinan", () => {
  const k = kayit();
  G.teklifBaslat(k, T0);
  assert.ok(G.teklifBekliyor(k, T0));
  G.teklifSatinAlindi(k, T0);
  assert.strictEqual(k.teklif.alindi, false, "gosterilmeden sayilmaz");
  k.teklif.gosterildi = true;
  assert.strictEqual(G.teklifBekliyor(k, T0), false);
  G.teklifSatinAlindi(k, T0 + H);
  assert.strictEqual(k.teklif.alindi, true);
  const s = { magaza: { baslangic: true } };
  assert.strictEqual(G.teklifBaslat(s, T0), false);
  assert.strictEqual(G.baslangicSatista(s, T0), false);
});

test("uzak ayar: bagli degilken varsayilan; sinir disi ve bilinmeyen deger yok sayilir; devam eden sure oynamaz", () => {
  G.uzakAyarUygula(null);
  assert.deepStrictEqual(G.ayarlar(kayit()), G.VARSAYILAN);
  const once = kayit();
  G.teklifBaslat(once, T0, () => 0.9);
  G.uzakAyarUygula({ genel: { teklifSaat: 1, sonDirenisSn: 999, fiyat: 0 }, gruplar: { b: { teklifSaat: 24 } } });
  assert.deepStrictEqual(G.ayarlar({ ab: "a" }), G.VARSAYILAN);
  assert.strictEqual(G.ayarlar({ ab: "b" }).teklifSaat, 24);
  assert.strictEqual(G.teklifKalan(once, T0), 48 * H);
  const b = kayit();
  G.teklifBaslat(b, T0, () => 0.9);
  assert.strictEqual(b.ab, "b");
  assert.strictEqual(b.teklif.saat, 24);
  G.uzakAyarUygula({ genel: { teklifAcik: false } });
  assert.strictEqual(G.teklifBaslat(kayit(), T0), false);
  G.uzakAyarUygula(null);
  assert.ok(!/fetch\(|XMLHttpRequest|WebSocket/.test(fs.readFileSync(path.join(__dirname, "..", "kaynak", "gelir.js"), "utf8")), "ag cagrisi yok");
  const sablon = JSON.parse(JSON.parse(fs.readFileSync(path.join(__dirname, "..", "sunucu", "remoteconfig.template.json"), "utf8")).parameters.gelir.defaultValue.value);
  assert.deepStrictEqual(G.uzakAyarUygula(sablon).genel, G.VARSAYILAN);
  G.uzakAyarUygula(null);
});

test("son direnis: siralama/lig modlarinda ve ikinci kez kapali", () => {
  const n = { zafer: false, kullanildi: false, mod: "normal", gunluk: null, etk: null };
  assert.ok(G.sonDirenisUygun(n));
  assert.ok(G.sonDirenisUygun({ ...n, mod: "heroic" }));
  for (const fark of [{ zafer: true }, { kullanildi: true }, { sonsuz: true }, { gunluk: "akin" }, { etk: "gunluk" }, { etk: "haftalik" }, { mod: "demir" }, { mod: "lig" }, { sirali: true }])
    assert.strictEqual(G.sonDirenisUygun({ ...n, ...fark }), false, JSON.stringify(fark));
});

test("oyun baglantisi: savas basina sifirlanir, surdurmede korunur, sure kadar darbe yok", () => {
  for (const s of [/\(this\.ikinciSans = !1\),\n\s*\(this\.direnisSn = 0\)/, /this\.ikinciSans = !!t\?\.sonDirenis;/, /sonDirenis: this\.ikinciSans \|\| void 0/, /sn\.sonDirenis = !0/, /let hasar = this\.direnisSn > 0 \? 0 : e\.def\.castleDamage;/, /Gelir\.sonDirenisUygun\(/, /this\.direnisSn = Gelir\.ayarlar\(P\(\)\)\.sonDirenisSn/])
    assert.match(OYUN, s);
});

test("oyun baglantisi: odullu noktalar ve teklif akisi", () => {
  for (const s of [/reklamIzle\(sc, "ganimet"\)/, /reklamIzle\(this, "ikinciSans"\)/, /Gelir\.teklifBaslat\(t, Date\.now\(\)\)/, /this\.zaferTeklifi\(e\?\.secimAc\)/, /Gelir\.baslangicSatista\(/, /Gelir\.teklifSatinAlindi\(/])
    assert.match(OYUN, s);
});

test("kozmetik: guc vermez, sahip olunmayan kusanilmaz, geri yuklenir, oyuncuya kapali", () => {
  const k = kayit();
  assert.strictEqual(E.kozmetikKusan(k, "arma", "arma_kurt"), false);
  assert.strictEqual(E.kozmetikSatinAlindi(k, "yok"), false);
  for (const q of E.KOZMETIK) (E.kozmetikSatinAlindi(k, q.id), E.kozmetikSatinAlindi(k, q.id));
  assert.strictEqual(k.kozmetik.alinan.length, E.KOZMETIK.length);
  assert.ok(E.kozmetikKusan(k, "arma", "arma_kurt"));
  assert.strictEqual(E.kozmetikKusan(k, "kule", "arma_kurt"), false);
  assert.ok(E.kozmetikKusan(k, "arma", null));
  const { kozmetik, ...gerisi } = k;
  assert.deepStrictEqual(gerisi, kayit(), "kozmetik baska alana dokunmaz");
  for (const q of E.KOZMETIK) assert.deepStrictEqual(Object.keys(q).sort(), ["ad", "android", "id", "ios", "taslak", "taslakUsd", "tur", "yuva"]);
  const y = kayit();
  E.geriYukle(y, 600, [E.KOZMETIK[0].ios]);
  assert.deepStrictEqual(y.kozmetik.alinan, [E.KOZMETIK[0].id]);
  assert.strictEqual(E.ACIK, false);
});

test("uyelik: gunluk giris odulu; iptalde alinan hicbir sey kaybolmaz", () => {
  const k = kayit();
  E.savasPuani(k, 600, { zafer: true, yildiz: 3 });
  E.kozmetikSatinAlindi(k, "sancak_zafer");
  E.uyelikGuncelle(k, true);
  assert.strictEqual(E.uyelikGunlukAl(k, 600), 150);
  const once = JSON.parse(JSON.stringify(k));
  E.uyelikGuncelle(k, false);
  assert.strictEqual(E.uyelikGunlukAl(k, 601), 0);
  assert.deepStrictEqual({ ...k, uyelik: null }, { ...once, uyelik: null });
});
