// Saf modüller. node --test
const test = require("node:test"), assert = require("node:assert");
const fs = require("fs"), path = require("path");
const C = (x) => require("../functions/cekirdek/" + x);
const S = C("skor"), L = C("lig"), B = C("boss"), H = C("sohbet"), D = C("davet"), K = C("kayit"), T = C("teklif"), N = C("bildirim"), Z = C("zaman");
const { durustOzet } = require("./yardimci");
const AN = Date.parse("2026-12-21T12:00:00Z");

test("dalga verisi oyun.js ile aynı", () => {
  assert.deepStrictEqual(S.DALGALAR, require("../araclar/dalga_cikar")(), "node sunucu/araclar/dalga_cikar.js çalıştırın");
});
test("kural listesi oyundaki GUNLUK_KURAL ile aynı", () => {
  const t = fs.readFileSync(path.join(__dirname, "../../kaynak/oyun.js"), "utf8");
  assert.deepStrictEqual(JSON.parse(t.match(/var GUNLUK_KURAL = (\[[^\]]*\])/)[1]), S.KURALLAR);
});
test("gün sınırı UTC+3; hafta pazartesi başlar", () => {
  assert.strictEqual(Z.gunTarih(Date.parse("2026-12-21T21:00:00Z")), "2026-12-22");
  assert.strictEqual(Z.haftaNo(Date.parse("2026-12-20T20:59:00Z")) + 1, Z.haftaNo(Date.parse("2026-12-20T21:00:00Z")));
});
test("günün senaryosu herkese aynı, her bölüm tabloda", () => {
  for (let g = 0; g < 400; g++) assert.ok(S.DALGALAR[S.gununSenaryosu(AN + g * 864e5).bolum]);
  assert.deepStrictEqual(S.gununSenaryosu(AN), S.gununSenaryosu(AN + 36e5));
});
test("dürüst zafer 32 bölümün hepsinde kabul edilir", () => {
  for (let bolum = 1; bolum <= 32; bolum++) {
    const sen = { bolum, kural: "elit" }, { ozet, gecenMs } = durustOzet(sen, { kaleCan: 17 });
    const r = S.dogrula(sen, ozet, gecenMs);
    assert.ok(r.gecerli, bolum + " " + r.neden);
    assert.ok(r.puan > 5000);
  }
});
test("hileli özetler reddedilir", () => {
  const sen = S.gununSenaryosu(AN), { ozet, gecenMs } = durustOzet(sen);
  const dene = (ek, ms = gecenMs) => S.dogrula(sen, { ...ozet, ...ek }, ms).neden;
  assert.strictEqual(dene({}, 3000), "saat"); // saat hilesi: sunucu süresi yetmiyor
  assert.strictEqual(dene({ sureSn: 1 }), "cok_hizli");
  assert.strictEqual(dene({ oldurme: { ...ozet.oldurme, goblin: 90000 } }), "fazla_oldurme");
  assert.strictEqual(dene({ oldurme: {} }), "eksik_oldurme");
  assert.strictEqual(dene({ kaleCan: 99 }), "kale");
  assert.strictEqual(dene({ dalga: ozet.dalga + 1 }), "dalga");
  assert.strictEqual(dene({ dalga: ozet.dalga - 1 }), "sonuc");
  assert.strictEqual(dene({ kaleCan: 0 }), "sonuc");
  assert.strictEqual(dene({}, 7 * 36e5), "suresi_gecmis");
  assert.strictEqual(dene({ oldurme: { goblin: -1 } }), "oldurme");
});
test("istemcinin puan alanı yok sayılır", () => {
  const sen = S.gununSenaryosu(AN), { ozet, gecenMs } = durustOzet(sen);
  assert.strictEqual(S.dogrula(sen, { ...ozet, puan: 1e9 }, gecenMs).puan, S.dogrula(sen, ozet, gecenMs).puan);
});
const uyeler = (n) => Array.from({ length: n }, (_, i) => ({ uid: "u" + String(i).padStart(2, "0"), puan: 1000 - i, t: i }));
test("lig: 30 kişide ilk 5 yükselir, son 5 düşer; uçlarda kademe taşmaz", () => {
  const r = L.kapat(uyeler(30), 1);
  assert.strictEqual(r.filter((x) => x.sonuc === "yukseldi").length, 5);
  assert.strictEqual(r.filter((x) => x.sonuc === "dustu").length, 5);
  assert.ok(r.slice(0, 5).every((x) => x.yeniKademe === 2) && r.slice(-5).every((x) => x.yeniKademe === 0));
  assert.ok(L.kapat(uyeler(30), 0).every((x) => x.yeniKademe >= 0) && L.kapat(uyeler(30), 3).every((x) => x.yeniKademe <= 3));
  assert.strictEqual(L.kapat(uyeler(4), 1).filter((x) => x.sonuc !== "kaldi").length, 0);
  assert.strictEqual(L.degisenSayisi(12), 2);
});
test("boss: tek can barı, fazla hasar sayılmaz, günlük 3 hak", () => {
  let b = { ...B.yeniBoss(5), can: 25000, kalan: 25000 };
  for (let i = 0; i < 3; i++) b = B.vur(b, "a", 5000, 1).boss;
  assert.strictEqual(B.vur(b, "a", 5000, 1).neden, "hak_bitti");
  const r = B.vur(b, "b", 12000, 1);
  assert.strictEqual(r.hasar, 10000);
  assert.ok(r.boss.bitti);
  assert.strictEqual(B.vur(r.boss, "c", 1, 1).neden, "boss_oldu");
  assert.ok(B.vur(b, "a", 1, 2).boss, "ertesi gün hak yenilenir");
  assert.strictEqual(B.hasarTavani(10e3), 1000);
  assert.strictEqual(B.hasarTavani(36e5), B.VURUS_TAVAN);
});
test("süzgeç TR/EN: hileli yazımlar yakalanır, olağan sözler geçer", () => {
  for (const s of ["siktir git", "S İ K T İ R", "s i k t i r", "s1kt1r", "siiiktir", "0r0spu", "AMK", "amına koyayım", "orospu çocuğu", "göt", "you fuck", "F.U.C.K you", "sh1t", "b1tch", "fu\u200bck", "a$$hole", "piç", "yarrak", "motherfucker"])
    assert.strictEqual(H.mesajDenetle(s).neden, "uygunsuz", s);
  for (const s of ["Selam, boss'a vuralım!", "Kuşatma 10. dalgada sıkışık", "malzeme lazım", "götür şunu", "amacımız zafer", "Göktuğ geldi", "good class, pass the assist", "Dickens okudum", "klasik bir analiz", "picture this", "Scunthorpe", "saat 20:30'da herkes gelsin", "5 4 3 2 1 başla"])
    assert.strictEqual(H.mesajDenetle(s).neden, undefined, s);
});
test("sohbet: bağlantı, telefon, uzunluk, yön karakteri, hız sınırı; ad süzgeci", () => {
  for (const s of ["bak http://x.com", "kotu-site.gg gel", "0532 123 45 67", "insta @birisi"]) assert.strictEqual(H.mesajDenetle(s).neden, "baglanti", s);
  assert.strictEqual(H.mesajDenetle("a ".repeat(200)).neden, "uzun");
  assert.strictEqual(H.mesajDenetle("   ").neden, "bos");
  assert.strictEqual(H.mesajDenetle("a\u202eb").metin, "a b");
  let g = [];
  for (let i = 0; i < H.PENCERE_ADET; i++) g = H.hizSinifi(g, 1000 + i);
  assert.strictEqual(H.hizSinifi(g, 2000), null);
  assert.ok(H.hizSinifi(g, 1000 + H.PENCERE_MS + 10));
  assert.ok(H.adDenetle("Kızıl Kartallar").ad);
  for (const a of ["ab", "Admin", "siktir", "x".repeat(21), "<b>x</b>"]) assert.ok(H.adDenetle(a).neden, a);
});
test("davet kuralları", () => {
  const k = { kullanan: { uid: "b", olusturma: AN }, kodSahibi: "a", davetci: {}, simdi: AN + 1000 };
  assert.strictEqual(D.davetUygun(k), null);
  assert.strictEqual(D.davetUygun({ ...k, kodSahibi: "b" }), "kendi_kodu");
  assert.strictEqual(D.davetUygun({ ...k, simdi: AN + 8 * 864e5 }), "eski_hesap");
  assert.strictEqual(D.davetUygun({ ...k, davetci: { davetSayisi: 20 } }), "tavan");
  assert.strictEqual(D.davetUygun({ ...k, davetci: { davetEden: "b" } }), "karsilikli");
  assert.match(D.kodUret(), /^[A-HJ-NP-Z2-9]{7}$/);
});
test("kayıt birleştirme: ileri olan korunur, diğeri saklanır", () => {
  const az = { bestStars: { 1: 3 } }, cok = { bestStars: { 1: 3, 2: 1 } };
  assert.deepStrictEqual(K.sec(az, cok), { kaynak: "bulut", kayit: cok, onceki: az });
  assert.strictEqual(K.sec(cok, az).kaynak, "cihaz");
  assert.strictEqual(K.sec(az, null).kaynak, "cihaz");
});
test("Remote Config şablonu geçerli; günün teklifi 1 ücretsiz + 2 indirimli", () => {
  const c = require("../remoteconfig.template.json");
  const yerel = JSON.parse(c.parameters.icerik.defaultValue.value);
  assert.deepStrictEqual(T.denetle(yerel), []);
  const g = T.gununTeklifi(yerel, AN);
  assert.ok(g.ucretsiz && g.indirimli.length === 2 && g.indirimli[0].id !== g.indirimli[1].id);
  assert.ok(T.etkinlikler(yerel, Date.parse("2026-12-30T12:00:00Z"), "TR").some((e) => e.id === "yilbasi"));
  assert.ok(T.denetle({ ...yerel, teklifler: { ...yerel.teklifler, indirimli: [{ id: "x", eskiFiyat: 5 }] } }).length >= 2);
});
test("bildirim: izin, sessiz saat, günde bir", () => {
  const c = { token: "t", izin: true, dil: "tr", hazineDolum: AN - 1, sonOynama: "2026-12-20" };
  assert.deepStrictEqual(N.secilen(c, AN).map((b) => b.tur), ["hazine", "kusatma"]);
  assert.deepStrictEqual(N.secilen({ ...c, izin: false }, AN), []);
  assert.deepStrictEqual(N.secilen(c, Date.parse("2026-12-21T21:00:00Z")), []);
  assert.deepStrictEqual(N.secilen({ ...c, gonderilen: { hazine: "2026-12-21", kusatma: "2026-12-21" } }, AN), []);
});
