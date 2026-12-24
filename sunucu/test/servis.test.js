// Servisler, bellek içi sahte db ile (emülatör değil). node --test
const test = require("node:test"), assert = require("node:assert");
const SahteDb = require("./sahte_db");
const { durustOzet } = require("./yardimci");
const sv = (x) => require("../functions/servis/" + x);
const hesap = sv("hesap"), skor = sv("skor"), lig = sv("lig"), ittifak = sv("ittifak"), sohbet = sv("sohbet"), davet = sv("davet");
const Z = require("../functions/cekirdek/zaman"), S = require("../functions/cekirdek/skor");
const AN = Date.parse("2026-12-21T09:00:00Z");

async function kur(n, db = new SahteDb()) {
  for (let i = 0; i < n; i++) await hesap.profil(db, "u" + i, { kosulKabul: true }, AN);
  return db;
}
async function gunlukOyna(db, uid, an = AN, kaleCan) {
  const d = await skor.denemeAc(db, uid, { istekId: "i" + an }, an);
  const { ozet, gecenMs } = durustOzet(d, { kaleCan });
  return { d, ozet, an: an + gecenMs, sonuc: await skor.denemeBitir(db, uid, { denemeId: d.denemeId, ozet }, an + gecenMs) };
}
const veri = async (db, yol) => (await db.doc(yol).get()).data();

test("deneme: tek hak; tekrar istek aynı denemeyi döndürür; çift gönderim bir kez sayılır", async () => {
  const db = await kur(2);
  const { d, ozet, an, sonuc } = await gunlukOyna(db, "u0");
  assert.ok(sonuc.kabul);
  assert.deepStrictEqual(await skor.denemeBitir(db, "u0", { denemeId: d.denemeId, ozet }, an + 5), sonuc);
  assert.strictEqual((await skor.denemeAc(db, "u0", { istekId: "i" + AN }, an)).denemeId, d.denemeId);
  await assert.rejects(skor.denemeAc(db, "u0", { istekId: "yeni" }, an), { ayrinti: "hak_bitti" });
  await assert.rejects(skor.denemeBitir(db, "u1", { denemeId: d.denemeId, ozet }, an), { ayrinti: "deneme" });
  const t = Z.donemler(AN);
  for (const x of [t.gunluk, t.haftalik, t.aylik]) assert.strictEqual((await skor.siralama(db, x))[0].puan, sonuc.puan);
  // ertesi gün: haftalık toplanır, günlük ayrı
  const y = await gunlukOyna(db, "u0", AN + 864e5);
  assert.strictEqual((await skor.siralama(db, t.haftalik))[0].puan, sonuc.puan + y.sonuc.puan);
  assert.strictEqual((await skor.siralama(db, t.gunluk)).length, 1);
});

test("reddedilen özet sıralamaya yazılmaz ve yeniden denenemez", async () => {
  const db = await kur(1);
  const d = await skor.denemeAc(db, "u0", { istekId: "a" }, AN);
  const { ozet, gecenMs } = durustOzet(d);
  assert.deepStrictEqual(await skor.denemeBitir(db, "u0", { denemeId: d.denemeId, ozet }, AN + 1000), { kabul: false, neden: "saat" });
  assert.strictEqual((await skor.denemeBitir(db, "u0", { denemeId: d.denemeId, ozet }, AN + gecenMs)).kabul, false);
  assert.strictEqual((await skor.siralama(db, Z.donemler(AN).gunluk)).length, 0);
});

test("lig: 30'luk gruplar, hafta kapanışı bir kez uygular", async () => {
  const db = await kur(65);
  // geçen hafta kalabalıktı: bu hafta grup boyu 30
  await db.doc("lig_sayaclari/" + (Z.haftaNo(AN) - 1) + "_0").set({ grup: 2, sayi: 5, toplam: 65, golge: 0, boy: 30 });
  for (let i = 0; i < 65; i++) await gunlukOyna(db, "u" + i, AN, 1 + (i % 5 === 0 && S.gununSenaryosu(AN).kural === "cam" ? i % 5 : i % 20 % 5));
  const hafta = Z.haftaNo(AN);
  const gruplar = (await db.collection("lig_gruplari").get()).docs;
  const boylar = [];
  for (const g of gruplar) boylar.push((await g.ref.collection("lig_uyeleri").get()).size);
  assert.deepStrictEqual(boylar.sort((a, b) => a - b), [5, 30, 30]);
  assert.deepStrictEqual(await lig.haftayiKapat(db, hafta, AN), { grup: 3, kapanan: 3 });
  assert.deepStrictEqual(await lig.haftayiKapat(db, hafta, AN), { grup: 3, kapanan: 0 });
  const k = (await db.collection("kullanicilar").get()).docs.map((d) => d.data());
  assert.strictEqual(k.filter((x) => x.lig === 1).length, 10);
  // yeni haftada kademeye göre ayrı gruplar
  const yukselen = k.find((x) => x.lig === 1);
  const r = await gunlukOyna(db, yukselen.uid, AN + 7 * 864e5);
  assert.strictEqual(r.sonuc.grupId, hafta + 1 + "_1_0");
  assert.strictEqual((await lig.ayiKapat(db, Z.ayAnahtar(AN), AN)).unvan, 1);
});

test("ittifak: kapasite, ad tekilliği, rol, lider ayrılınca devir, boşalınca kapanış", async () => {
  const db = await kur(32);
  const { id } = await ittifak.kur(db, "u0", { ad: "Kızıl Kartallar", istekId: "a" }, AN);
  await assert.rejects(ittifak.kur(db, "u1", { ad: "kizil  kartallar", istekId: "a" }, AN), { ayrinti: "ad_alinmis" });
  for (let i = 1; i < 30; i++) await ittifak.katil(db, "u" + i, { id }, AN + i);
  await assert.rejects(ittifak.katil(db, "u30", { id }, AN), { ayrinti: "dolu" });
  await assert.rejects(ittifak.at(db, "u1", { hedef: "u2" }), { ayrinti: "rol" });
  await ittifak.rolVer(db, "u0", { hedef: "u5", rol: "yardimci" });
  await ittifak.at(db, "u5", { hedef: "u2" });
  await assert.rejects(ittifak.at(db, "u5", { hedef: "u0" }), { ayrinti: "rol" });
  await ittifak.ayril(db, "u0");
  assert.strictEqual((await veri(db, "ittifaklar/" + id)).lider, "u5");
  assert.strictEqual((await veri(db, "ittifaklar/" + id)).uyeSayisi, 28);
  for (const u of (await db.collection("ittifaklar/" + id + "/uyeler").get()).docs) await ittifak.ayril(db, u.id);
  assert.strictEqual(await veri(db, "ittifaklar/" + id), undefined);
  await ittifak.kur(db, "u1", { ad: "Kızıl Kartallar", istekId: "b" }, AN);
});

test("boss: eşzamanlı vuruşlar kaybolmaz, ödül bir kez", async () => {
  const db = await kur(10, new SahteDb({ gecikme: 2 }));
  const { id } = await ittifak.kur(db, "u0", { ad: "Demir Ocak", istekId: "a" }, AN);
  for (let i = 1; i < 10; i++) await ittifak.katil(db, "u" + i, { id }, AN);
  const vur = async (u, n, hasar) => {
    const { vurusId } = await ittifak.vurusAc(db, u, { istekId: "v" + n }, AN);
    const g = () => ittifak.vurusBitir(db, u, { vurusId, hasar }, AN + 150e3);
    const [a, b] = await Promise.all([g(), g()]); // çift gönderim
    assert.deepStrictEqual(a, b);
    return a;
  };
  const hepsi = await Promise.all(Array.from({ length: 30 }, (_, i) => vur("u" + (i % 10), (i / 10) | 0, 1000)));
  assert.ok(hepsi.every((r) => r.kabul));
  const hafta = Z.haftaNo(AN), b = await veri(db, "ittifaklar/" + id + "/boss/" + hafta);
  assert.strictEqual(b.can - b.kalan, 30000);
  assert.strictEqual((await vur("u0", 9, 100)).neden, "hak_bitti");
  await assert.rejects(ittifak.bossOdulu(db, "u0", { hafta }, AN), { ayrinti: "odul_yok" });
  db._yaz("ittifaklar/" + id + "/boss/" + hafta, { ...b, kalan: 0, bitti: true });
  const [x, y] = await Promise.all([ittifak.bossOdulu(db, "u0", { hafta }, AN), ittifak.bossOdulu(db, "u0", { hafta }, AN)]);
  assert.deepStrictEqual(x, y);
});

test("sohbet: süzgeç, koşul, hız, şikâyet eşiği, engel, moderatör", async () => {
  const db = await kur(6);
  const { id } = await ittifak.kur(db, "u0", { ad: "Gölge Nöbeti", istekId: "a" }, AN);
  for (let i = 1; i < 5; i++) await ittifak.katil(db, "u" + i, { id }, AN);
  await assert.rejects(sohbet.gonder(db, "u5", { metin: "selam", istekId: "a" }, AN), { ayrinti: "uye_degil" });
  await assert.rejects(sohbet.gonder(db, "u1", { metin: "siktir", istekId: "a" }, AN), { ayrinti: "uygunsuz" });
  const { mesajId } = await sohbet.gonder(db, "u1", { metin: "selam", istekId: "a" }, AN);
  await sohbet.gonder(db, "u1", { metin: "selam", istekId: "a" }, AN);
  for (const x of ["b", "c", "d", "e"]) await sohbet.gonder(db, "u1", { metin: x + " vurdum", istekId: x }, AN);
  await assert.rejects(sohbet.gonder(db, "u1", { metin: "f", istekId: "f" }, AN), { ayrinti: "yavas" });
  assert.strictEqual((await sohbet.mesajlar(db, "u2")).length, 5);
  for (const u of ["u2", "u2", "u3"]) await sohbet.sikayet(db, u, { mesajId, neden: "taciz" }, AN);
  assert.strictEqual((await sohbet.mesajlar(db, "u0")).length, 5);
  await sohbet.sikayet(db, "u4", { mesajId, neden: "taciz" }, AN);
  assert.strictEqual((await sohbet.mesajlar(db, "u0")).length, 4);
  await sohbet.engelle(db, "u2", { hedef: "u1" }, AN);
  assert.strictEqual((await sohbet.mesajlar(db, "u2")).length, 0);
  const raporId = mesajId + "_u2";
  await assert.rejects(sohbet.incele(db, false, { raporId, eylem: "sil" }, AN), { ayrinti: "moderator" });
  await sohbet.incele(db, true, { raporId, eylem: "sil" }, AN);
  await assert.rejects(sohbet.gonder(db, "u1", { metin: "yine ben", istekId: "g" }, AN + 60e3), { ayrinti: "susturuldu" });
});

test("davet, yayıncı kodu ve ödül bir kez", async () => {
  const db = await kur(3);
  const { kod } = await davet.kodum(db, "u0", {}, AN);
  assert.strictEqual((await davet.kodum(db, "u0", {}, AN)).kod, kod);
  await assert.rejects(davet.davetKullan(db, "u0", { kod }, AN), { ayrinti: "kendi_kodu" });
  await Promise.all([davet.davetKullan(db, "u1", { kod: kod.toLowerCase() }, AN), davet.davetKullan(db, "u1", { kod }, AN)]);
  assert.strictEqual((await veri(db, "kullanicilar/u0")).davetSayisi, 1);
  await db.doc("yayinci_kodlari/YAYIN1").set({ yayinciId: "y", aktif: true, sayi: 0 });
  await davet.yayinciKullan(db, "u1", { kod: "yayin1" }, AN);
  await davet.yayinciKullan(db, "u1", { kod: "yayin1" }, AN);
  assert.strictEqual((await veri(db, "yayinci_kodlari/YAYIN1")).sayi, 1);
  await davet.odulAl(db, "u1", { odulId: "davet", istekId: "x" });
  assert.ok((await davet.odulAl(db, "u1", { odulId: "davet", istekId: "x" })).alindi);
  await assert.rejects(davet.odulAl(db, "u1", { odulId: "davet", istekId: "y" }), { ayrinti: "alinmis" });
});

test("bulut yedeği: eski sürüm ileri kaydı ezemez, kayıp yanıt tekrarı zararsız", async () => {
  const db = await kur(1);
  const az = { bestStars: { 1: 3 } }, cok = { bestStars: { 1: 3, 2: 3 } };
  assert.strictEqual((await hesap.yedekle(db, "u0", { rev: 0, kayit: cok }, AN)).rev, 1);
  assert.deepStrictEqual(await hesap.yedekle(db, "u0", { rev: 0, kayit: cok }, AN), { rev: 1 });
  const r = await hesap.yedekle(db, "u0", { rev: 0, kayit: az }, AN);
  assert.ok(r.cakisma);
  assert.deepStrictEqual(r.kayit, cok);
  await assert.rejects(hesap.yedekle(db, "u0", { rev: 1, kayit: { x: "a".repeat(3e5) } }, AN), { ayrinti: "boyut" });
});

test("hesap silme: hiçbir belgede uid kalmaz (belgelenen istisnalar dışında)", async () => {
  const db = await kur(3);
  const uid = "silinecek";
  await hesap.profil(db, uid, { ad: "Gidecek Olan", kosulKabul: true }, AN);
  const { id } = await ittifak.kur(db, "u0", { ad: "Son Kale", istekId: "a" }, AN);
  await ittifak.katil(db, uid, { id }, AN);
  await gunlukOyna(db, uid);
  const { vurusId } = await ittifak.vurusAc(db, uid, { istekId: "v" }, AN);
  await ittifak.vurusBitir(db, uid, { vurusId, hasar: 500 }, AN + 100e3);
  await sohbet.gonder(db, uid, { metin: "elveda", istekId: "m" }, AN);
  const { mesajId } = await sohbet.gonder(db, "u0", { metin: "güle güle", istekId: "n" }, AN);
  await sohbet.sikayet(db, uid, { mesajId, neden: "diger" }, AN);
  await sohbet.engelle(db, uid, { hedef: "u0" }, AN);
  const { kod } = await davet.kodum(db, uid, {}, AN);
  await davet.davetKullan(db, "u1", { kod }, AN);
  await davet.davetKullan(db, uid, { kod: (await davet.kodum(db, "u2", {}, AN)).kod }, AN); // silinen hem davet eden hem gelen
  await hesap.yedekle(db, uid, { rev: 0, kayit: { a: 1 } }, AN);
  await db.doc("cihaz/" + uid).set({ token: "t", izin: true });
  await hesap.hesapSil(db, uid, AN);
  const kalan = [...db.belgeler].filter(([yol, v]) => (yol + JSON.stringify(v)).includes(uid)).map(([y]) => y);
  // ittifak ve mesaj kimliği sahibinin uid'ini taşır; burada sahip silinen kişi değil
  assert.deepStrictEqual(kalan, []);
  assert.strictEqual((await veri(db, "ittifaklar/" + id)).uyeSayisi, 1);
  await hesap.hesapSil(db, uid, AN); // tekrar güvenli
});

test("gorunum: arma/kale profilden siralama, lig, ittifak ve sohbete kopyalanir; bozuk kimlik reddedilir", async () => {
  const db = await kur(1);
  await assert.rejects(hesap.profil(db, "u0", { arma: "<img>" }, AN), { ayrinti: "gorunum" });
  await assert.rejects(hesap.profil(db, "u0", { kale: "arma_x" }, AN), { ayrinti: "gorunum" });
  await hesap.profil(db, "u0", { arma: "arma_kizil_ay", kale: "kale_kizil_ay" }, AN);
  const { sonuc } = await gunlukOyna(db, "u0");
  const t = Z.donemler(AN);
  const satir = (await skor.siralama(db, t.gunluk))[0];
  assert.deepStrictEqual([satir.arma, satir.kale], ["arma_kizil_ay", "kale_kizil_ay"]);
  assert.strictEqual((await veri(db, "lig_gruplari/" + sonuc.grupId + "/lig_uyeleri/u0")).arma, "arma_kizil_ay");
  const { id } = await ittifak.kur(db, "u0", { ad: "Kuzey Kurtlari", istekId: "a" }, AN);
  assert.strictEqual((await veri(db, "ittifaklar/" + id + "/uyeler/u0")).arma, "arma_kizil_ay");
  const { mesajId } = await sohbet.gonder(db, "u0", { metin: "selam", istekId: "m" }, AN);
  assert.strictEqual((await veri(db, "ittifaklar/" + id + "/mesajlar/" + mesajId)).kale, "kale_kizil_ay");
  await hesap.profil(db, "u0", { arma: null }, AN);
  assert.strictEqual((await veri(db, "kullanicilar/u0")).arma, undefined);
});

test("rutbe: istemciden alinmaz; sunucudaki deger siralamaya ve ittifaka kopyalanir", async () => {
  const db = await kur(1);
  await hesap.profil(db, "u0", { rutbe: "sultan" }, AN);
  assert.strictEqual((await veri(db, "kullanicilar/u0")).rutbe, undefined);
  await db.doc("kullanicilar/u0").update({ rutbe: "pasa" });
  await gunlukOyna(db, "u0");
  assert.strictEqual((await skor.siralama(db, Z.donemler(AN).gunluk))[0].rutbe, "pasa");
  const { id } = await ittifak.kur(db, "u0", { ad: "Kuzey Kurtlari", istekId: "a" }, AN);
  assert.strictEqual((await veri(db, "ittifaklar/" + id + "/uyeler/u0")).rutbe, "pasa");
});
