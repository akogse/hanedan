// Vakayiname birim testleri. Kullanim: node --test araclar/vakayiname_test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const V = require("../kaynak/vakayiname.js");

const veri = (ek) => ({ bolum: 1, yildiz: 2, kahraman: "aldric", ilkZafer: true, can: 15, enAz: 15, canMax: 20, boss: null, ...ek });
const turler = (s) => s.sayfa.kayitlar.map((q) => q.t);
const cevir = (a) => ({ "enemy.alphaWolf": "Ulu Kurt", "tower.okcu": "Okçu Kulesi" })[a] ?? a;

test("öncelik: boss, kıl payı; en fazla iki kayıt", () => {
  let k = {};
  assert.deepEqual(turler(V.kaydet(k, veri({ boss: "alphaWolf", can: 3, enAz: 3 }))), ["boss", "kilpayi"]);
  assert.equal(k.kronik.sayfalar[1].kayitlar[1].p.can, 3);
});

test("kusursuz ve ilk kahraman; ikinci savaşta ilk kez denmez", () => {
  let k = {};
  assert.deepEqual(turler(V.kaydet(k, veri({ can: 20, enAz: null }))), ["kusursuz", "ilk"]);
  assert.deepEqual(turler(V.kaydet(k, veri({ bolum: 2 }))), ["an_aldric"]);
});

test("eski oyuncunun zafer kazanmış kahramanı ilk sayılmaz", () => {
  assert.deepEqual(turler(V.kaydet({}, veri({ eskiKahramanlar: ["aldric"] }))), ["an_aldric"]);
});

test("kıl payı: en düşük can ölçülür; ikinci şansta ayrı cümle; tek canlı modda yok", () => {
  assert.equal(turler(V.kaydet({}, veri({ can: 20, enAz: 4 })))[0], "kilpayi");
  assert.equal(turler(V.kaydet({}, veri({ can: 20, enAz: 0 })))[0], "yikildi");
  assert.notEqual(turler(V.kaydet({}, veri({ can: 20, enAz: 5 })))[0], "kilpayi");
  assert.equal(turler(V.kaydet({}, veri({ can: 1, enAz: null, canMax: 1 })))[0], "kusursuz");
});

test("devam eden savaşta eksik can kusursuz sayılmaz", () => {
  assert.ok(!turler(V.kaydet({}, veri({ can: 12, enAz: null }))).includes("kusursuz"));
});

test("boss: tekrar oynanışta ve ikinci karşılaşmada başlık yok; kaçış yenilgiden ayrı", () => {
  let k = {};
  assert.equal(turler(V.kaydet(k, veri({ bolum: 4, boss: "alphaWolf", bossKacti: true })))[0], "kacti");
  assert.equal(turler(V.kaydet(k, veri({ bolum: 20, boss: "alphaWolf" })))[0], "boss");
  assert.ok(!turler(V.kaydet(k, veri({ bolum: 21, boss: "alphaWolf" }))).includes("boss"));
  assert.ok(!turler(V.kaydet({}, veri({ boss: "alphaWolf", ilkZafer: false }))).includes("boss"));
  assert.ok(!turler(V.kaydet({}, veri({ boss: "goblin" }))).includes("boss"));
});

test("daha iyi sonuç yeniden yazar, eski mühür ve boss başlığı kalır; kötü sonuç dokunmaz", () => {
  let k = {};
  V.kaydet(k, veri({ yildiz: 2, boss: "alphaWolf" }));
  let once = JSON.stringify(k.kronik.sayfalar);
  assert.equal(V.kaydet(k, veri({ yildiz: 2, ilkZafer: false })), null);
  assert.equal(V.kaydet(k, veri({ yildiz: 1, ilkZafer: false })), null);
  assert.equal(JSON.stringify(k.kronik.sayfalar), once);
  let r = V.kaydet(k, veri({ yildiz: 3, ilkZafer: false, boss: "alphaWolf", can: 20, enAz: null }));
  assert.ok(r.yeniden);
  assert.deepEqual(r.sayfa.eski, [2]);
  assert.deepEqual(turler(r), ["boss", "kusursuz"]);
  let m = V.sayfaMetni(r.sayfa, "tr", cevir);
  assert.equal(m.not, "Yeniden yazıldı");
  assert.equal(m.muhur, "altin");
  assert.deepEqual(m.eskiMuhurler, ["gumus"]);
});

test("yıl: her 5 bölüm 1 yıl; etkinlik bölümü son sefer yılını alır", () => {
  let k = {};
  assert.equal(V.kaydet(k, veri({ bolum: 5 })).sayfa.yil, 1);
  assert.equal(V.kaydet(k, veri({ bolum: 6 })).sayfa.yil, 2);
  assert.equal(V.kaydet(k, veri({ bolum: 199 })).sayfa.yil, 2);
});

test("kayıt biçimi: eski alanlar değişmez, kronik JSON turundan sağ çıkar, bozuk kronik onarılır", () => {
  let k = { version: 1, bestStars: { 1: 2 }, treasure: 7, zaferKahraman: ["aldric"] };
  let eski = JSON.stringify(k);
  V.kaydet(k, veri({}));
  let { kronik, ...kalan } = JSON.parse(JSON.stringify(k));
  assert.equal(JSON.stringify(kalan), eski);
  assert.equal(kronik.v, 1);
  for (let bozuk of [null, 3, "x", [], { sayfalar: 5 }, { sayfalar: { 1: null, 2: { kayitlar: 1 } }, boss: "a" }]) {
    let y = { kronik: bozuk };
    assert.ok(V.kaydet(y, veri({})));
    assert.deepEqual(Object.keys(y.kronik.sayfalar), ["1"]);
  }
});

test("her şablon iki dilde, aynı sayıda ve boşluksuz dolar", () => {
  assert.deepEqual(Object.keys(V.SABLON.tr), Object.keys(V.SABLON.en));
  for (let t in V.SABLON.tr) {
    if (!Array.isArray(V.SABLON.tr[t])) continue;
    assert.equal(V.SABLON.tr[t].length, V.SABLON.en[t].length, t);
    for (let dil of ["tr", "en"])
      V.SABLON.tr[t].forEach((_, s) => {
        let c = V.cumle({ t, s, p: { boss: "alphaWolf", can: 3, kahraman: "sarya", kule: "okcu", n: 12 } }, dil, cevir);
        assert.ok(c && !/[{}]|undefined/.test(c), t + " " + dil + ": " + c);
      });
  }
});

test("kitap: sıralı sayfalar, bölge tamamlanınca çağ sonu; kapalı", () => {
  let k = {};
  for (let b of [4, 2, 1, 3, 8]) V.kaydet(k, veri({ bolum: b }));
  assert.deepEqual(V.kitap(k).map((s) => s.bolum ?? "cag" + s.bolge), [1, 2, 3, 4, "cag1", 8]);
  assert.equal(V.ACIK, false);
});

test("eski oyuncu: yalnız bilinenle kısa sayfa, ayrıntı uydurulmaz, tekrar çağrı bozmaz", () => {
  let k = { bestStars: { 1: 3, 2: 1, 99: 3, 199: 3, 5: 0 } };
  assert.equal(V.geriDoldur(k), 2);
  assert.equal(V.geriDoldur(k), 0);
  assert.deepEqual(Object.keys(k.kronik.sayfalar), ["1", "2"]);
  let m = V.savasKaydi(k, 1, "tr", cevir, "Sınır Karakolu");
  assert.equal(m.baslik, "Eski Kayıtlardan");
  assert.deepEqual(m.satirlar, ["Sınır Karakolu zaferi kayıtlarda duruyor. Yıldız: 3."]);
  assert.equal(m.gravur, null);
  assert.equal(V.savasKaydi(k, 2, "en", cevir, "X").baslik, "From the Old Records");
  assert.equal(V.savasKaydi(k, 5, "tr", cevir, "X"), null);
  assert.deepEqual([k.kronik.boss, k.kronik.kahraman], [[], []]);
});

test("eski kayıt sayfası: aynı ya da iyi sonuç gerçek kayda çevirir, kötüsü dokunmaz", () => {
  let k = { bestStars: { 1: 2 } };
  V.geriDoldur(k);
  assert.equal(V.kaydet(k, veri({ yildiz: 1, ilkZafer: false })), null);
  assert.ok(k.kronik.sayfalar[1].eskiKayit);
  let r = V.kaydet(k, veri({ yildiz: 2, ilkZafer: false }));
  assert.ok(!r.yeniden && !r.sayfa.eskiKayit && r.sayfa.kayitlar.length);
  assert.deepEqual(r.sayfa.eski, []);
});

test("kitap açılmadan tekrar oynanan bölümün eski mührü kaybolmaz", () => {
  let b = { stage: { waves: [] }, heroId: "sarya", castleHp: 20, castleMax: 20 };
  let k = {};
  assert.equal(V.zafer(k, b, { stageId: 3, stars: 1 }, 3), null);
  assert.equal(k.kronik.sayfalar[3].muhur, 3);
  assert.ok(k.kronik.sayfalar[3].eskiKayit);
});

test("boss gravürü: 7 boss + 3 şampiyon = 10", () => {
  assert.equal(V.BOSSLAR.length, 10);
});

test("zafer: sahneden veri toplar; günlük ve sonsuz yazılmaz; hata yutulur", () => {
  let b = { stage: { bossName: "alphaWolf", waves: [{ groups: [{ enemy: "alphaWolf", boss: "kacar" }] }] }, heroId: "sarya", castleHp: 20, castleMax: 20, enAz: undefined };
  let r = V.zafer({}, b, { stageId: 3, stars: 3, rapor: { kule: null } }, 0);
  assert.deepEqual(turler(r), ["kacti", "kusursuz"]);
  assert.equal(V.zafer({}, { ...b, gunluk: "akin" }, { stageId: 3, stars: 3 }, 0), null);
  assert.equal(V.zafer({}, { ...b, stage: { sonsuz: true } }, { stageId: 99, stars: 3 }, 0), null);
  let uyar = console.warn;
  console.warn = () => {};
  assert.equal(V.zafer(null, b, { stageId: 3, stars: 3 }, 0), null);
  console.warn = uyar;
});
