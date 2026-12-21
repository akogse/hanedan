// YÜK / YARIŞ BETİĞİ. Varsayılan: bellek içi SAHTE veritabanı. "--emulator": Firestore emülatörü + gerçek admin SDK.
// Sınanan: servis mantığının eşzamanlılık, bağlantı kopması, çift gönderim, saat/skor hilesi altında değişmezleri.
// Sınanmayan: gerçek Firestore kotası/gecikmesi, belge başı yazma hızı, güvenlik kuralları, Cloud Functions (test/islev_emulator.js).
// kullanım: npm run yuk -- [oyuncu] [tohum] · npm run yuk:emulator
const assert = require("node:assert");
const SahteDb = require("./sahte_db");
const { durustOzet } = require("./yardimci");
const sv = (x) => require("../functions/servis/" + x);
const hesap = sv("hesap"), skor = sv("skor"), lig = sv("lig"), ittifak = sv("ittifak"), sohbet = sv("sohbet"), davet = sv("davet");
const Z = require("../functions/cekirdek/zaman");

const EMULATOR = process.argv.includes("--emulator");
const sayilar = process.argv.slice(2).filter((x) => x !== "--emulator");
const N = +sayilar[0] || (EMULATOR ? 200 : 240);
let tohum = +sayilar[1] || 20261221;
const rastgele = () => ((tohum = (Math.imul(tohum, 48271) >>> 0) % 2147483647 || 1) / 2147483647);
const AN = Date.parse("2026-12-21T09:00:00Z");
const olay = { istek: 0, kopmaIstek: 0, kopmaYanit: 0, cift: 0, reddedilen: {}, cakisma: {}, enUzunMs: {} };
const ret = (a) => (olay.reddedilen[a] = (olay.reddedilen[a] || 0) + 1);

// Ağ: istek yolda kaybolabilir, yanıt kaybolabilir (sunucu uyguladı), istek iki kez gidebilir. İstemci aynı kimlikle yineler.
async function ag(g) {
  // Ortak belgede kilit çakışması (ABORTED): istemci.js bunu geçici sayar ve artan beklemeyle yineler.
  const ad = String(g).match(/(\w+\.\w+)\(db/)?.[1] || "?";
  const f = async () => {
    for (let k = 0; ; k++) {
      const bas = Date.now();
      try {
        return await g();
      } catch (e) {
        if (e.code !== 10 || k >= 8) throw e;
        olay.cakisma[ad] = (olay.cakisma[ad] || 0) + 1;
        await new Promise((r) => setTimeout(r, rastgele() * 500 * 2 ** Math.min(k, 4)));
      } finally {
        olay.enUzunMs[ad] = Math.max(olay.enUzunMs[ad] || 0, Date.now() - bas);
      }
    }
  };
  for (let d = 0; ; d++) {
    olay.istek++;
    const z = d > 6 ? 1 : rastgele();
    if (z < 0.08) { olay.kopmaIstek++; continue; }
    if (z < 0.16) { olay.kopmaYanit++; await f().catch(() => {}); continue; }
    if (z < 0.28) {
      olay.cift++;
      const [a, b] = await Promise.allSettled([f(), f()]);
      if (a.status === "rejected") throw a.reason;
      assert.deepStrictEqual(a.value, b.status === "fulfilled" ? b.value : b.reason, "çift gönderim farklı sonuç verdi");
      return a.value;
    }
    return f();
  }
}
const bekle = (e) => { if (!e.ayrinti) throw e; ret(e.ayrinti); return null; };

// Yalnız emülatör: FIRESTORE_EMULATOR_HOST yoksa gerçek projeye bağlanmamak için durur.
function emulatorDb() {
  if (!process.env.FIRESTORE_EMULATOR_HOST) throw new Error("FIRESTORE_EMULATOR_HOST yok (emulators:exec ile çalıştırın)");
  const yol = require.resolve("firebase-admin/firestore", { paths: [require("node:path").join(__dirname, "../functions")] });
  const { Firestore } = require(yol);
  return new Firestore({ projectId: "demo-hanedan" });
}
const DB_ADI = EMULATOR ? "Firestore emülatörü + firebase-admin" : "SAHTE bellek içi db; emülatör değil";

(async () => {
  const bas = Date.now();
  const db = EMULATOR ? emulatorDb() : new SahteDb({ gecikme: 3, rastgele, denemeTavani: 400 });
  const uid = Array.from({ length: N }, (_, i) => "o" + i);
  await Promise.all(uid.map((u) => ag(() => hesap.profil(db, u, { kosulKabul: true }, AN))));

  // ittifaklar: kapasiteden fazla istek
  const IT = Math.floor(N / 34) || 1, ittifaklar = [];
  for (let i = 0; i < IT; i++) ittifaklar.push((await ag(() => ittifak.kur(db, uid[i], { ad: "Hanedan " + (i + 1), istekId: "k" }, AN))).id);
  await Promise.all(uid.slice(IT).map((u, i) => ag(() => ittifak.katil(db, u, { id: ittifaklar[i % IT] }, AN + i)).catch(bekle)));

  // Günün Kuşatması: herkes aynı anda; %10 hileci
  const hileci = new Set(uid.filter((_, i) => i % 10 === 7));
  await Promise.all(uid.map(async (u, i) => {
    const d = await ag(() => skor.denemeAc(db, u, { istekId: "g1" }, AN));
    const { ozet, gecenMs } = durustOzet(d, { kaleCan: 1 + (i % 5) });
    let gonderilen = ozet, an = AN + gecenMs + i;
    if (hileci.has(u)) {
      const tur = (i / 10) | 0;
      if (tur % 4 === 0) an = AN + 2000; // hızlandırılmış saat: sunucu süresi yetmez
      else if (tur % 4 === 1) gonderilen = { ...ozet, sureSn: 3, istemciSaati: AN + 1e9 };
      else if (tur % 4 === 2) gonderilen = { ...ozet, oldurme: { ...ozet.oldurme, goblin: 50000 } };
      else gonderilen = { ...ozet, puan: 999999999, oldurme: {} };
    }
    const r = await ag(() => skor.denemeBitir(db, u, { denemeId: d.denemeId, ozet: gonderilen }, an));
    if (!r.kabul) ret("skor_" + r.neden);
    assert.strictEqual(r.kabul, !hileci.has(u), u + " " + r.neden);
    await ag(() => skor.denemeAc(db, u, { istekId: "g2" }, an)).catch(bekle); // ikinci hak yok
  }));

  // boss: her üye 4 kez dener (günlük hak 3), hepsi aynı anda
  const kabulHasar = {};
  await Promise.all(uid.flatMap((u, i) => [0, 1, 2, 3].map(async (n) => {
    const a = await ag(() => ittifak.vurusAc(db, u, { istekId: "v" + n }, AN)).catch(bekle);
    if (!a) return;
    const hasar = 500 + ((i * 7 + n) % 20) * 500;
    const r = await ag(() => ittifak.vurusBitir(db, u, { vurusId: a.vurusId, hasar }, AN + 150e3));
    if (r.kabul) kabulHasar[a.vurusId] = { u, h: r.hasar };
    else ret("boss_" + r.neden);
  })));

  // sohbet
  await Promise.all(uid.map((u, i) => ag(() => sohbet.gonder(db, u, { metin: i % 9 === 0 ? "s1kt1r git" : "boss'a vurdum " + i, istekId: "m" }, AN)).catch(bekle)));

  // davet: herkes aynı koda (tavan 20)
  const { kod } = await davet.kodum(db, uid[0], {}, AN);
  await Promise.all(uid.slice(1).map((u) => ag(() => davet.davetKullan(db, u, { kod }, AN)).catch(bekle)));

  // hafta kapanışı iki kez ve aynı anda
  const hafta = Z.haftaNo(AN);
  const [k1, k2] = await Promise.all([lig.haftayiKapat(db, hafta, AN), lig.haftayiKapat(db, hafta, AN)]);

  // ---- DEĞİŞMEZLER ----
  const veri = async (y) => (await db.doc(y).get()).data();
  const kisiler = (await db.collection("kullanicilar").get()).docs.map((d) => d.data());
  let uyeToplam = 0, bossToplam = 0;
  for (const id of ittifaklar) {
    const i = await veri("ittifaklar/" + id), uyeler = (await db.collection("ittifaklar/" + id + "/uyeler").get()).docs;
    assert.ok(uyeler.length <= 30, "kapasite aşıldı");
    assert.strictEqual(i.uyeSayisi, uyeler.length, "üye sayacı tutmuyor");
    assert.strictEqual(uyeler.filter((d) => d.data().rol === "lider").length, 1);
    uyeToplam += uyeler.length;
    const b = await veri("ittifaklar/" + id + "/boss/" + hafta);
    if (!b) continue;
    const benim = Object.values(kabulHasar).filter((x) => uyeler.some((d) => d.id === x.u));
    assert.strictEqual(b.can - b.kalan, benim.reduce((s, x) => s + x.h, 0), "boss hasarı kayboldu ya da iki kez sayıldı");
    assert.strictEqual(Object.values(b.katki).reduce((a, x) => a + x, 0), b.can - b.kalan);
    assert.ok(Object.values(b.hak).every((h) => h.n <= 3) && b.kalan >= 0);
    bossToplam += b.can - b.kalan;
  }
  assert.strictEqual(kisiler.filter((k) => k.ittifakId).length, uyeToplam);
  const gunluk = await skor.siralama(db, Z.donemler(AN).gunluk, { adet: 100 });
  const hepsi = (await db.collection("siralama/" + Z.donemler(AN).gunluk + "/oyuncular").get()).size;
  assert.strictEqual(hepsi, N - hileci.size, "sıralamada eksik ya da hileci var");
  assert.ok(gunluk.every((x) => !hileci.has(x.uid) && x.puan < 1e6));
  const gruplar = (await db.collection("lig_gruplari").get()).docs;
  let ligde = 0;
  for (const g of gruplar) {
    const n = (await g.ref.collection("lig_uyeleri").get()).size;
    assert.ok(n <= 30, "lig grubu 30'u aştı");
    ligde += n;
  }
  assert.strictEqual(ligde, N - hileci.size, "oyuncu iki gruba ya da hiçbir gruba yazılmadı");
  assert.strictEqual(k1.kapanan + k2.kapanan, gruplar.length, "grup iki kez kapandı");
  assert.strictEqual(kisiler.filter((k) => k.davetEden).length, Math.min(20, N - 1));
  assert.strictEqual((await veri("kullanicilar/" + uid[0])).davetSayisi, Math.min(20, N - 1));

  console.log("SONUÇ: bütün değişmezler sağlandı (" + DB_ADI + ")");
  console.log(JSON.stringify({ oyuncu: N, hileci: hileci.size, ittifak: IT, ligGrubu: gruplar.length, bossToplamHasar: bossToplam, sureSn: (Date.now() - bas) / 1000, ag: { istek: olay.istek, istekKaybi: olay.kopmaIstek, yanitKaybi: olay.kopmaYanit, ciftGonderim: olay.cift }, reddedilen: olay.reddedilen, transaction: db.sayac, ...(EMULATOR && { islemHatasiYenidenDeneme: olay.cakisma, enUzunCagriMs: olay.enUzunMs }) }, null, 2));
  if (EMULATOR) await db.terminate();
})().catch((e) => { console.error("BAŞARISIZ:", e); process.exit(1); });
