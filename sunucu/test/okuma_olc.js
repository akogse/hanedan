// OKUMA ÖLÇÜMÜ (N139 maliyet düzeltmeleri). Sahte bellek içi db'nin faturalanan okuma/yazma sayacıyla, tipik bir oyun gününde
// oyuncu başına Firestore okumasını ölçer. Emülatör DEĞİL; kota/gecikme ölçmez, yalnız belge sayısı sayar.
// kullanım: npm run okuma -- [oyuncu=200] [pencereDk=120]   (pencere: günlük etkinliğin yayıldığı süre; küçük = yoğun)
// Çıktı: bileşen başına oyuncu başı okuma. "eski" bildirim taraması ve sohbet dinleyicisi modeldir (aşağıda belirtilmiş).
const SahteDb = require("./sahte_db");
const { durustOzet } = require("./yardimci");
const sv = (x) => require("../functions/servis/" + x);
const hesap = sv("hesap"), skor = sv("skor"), ittifak = sv("ittifak"), sohbet = sv("sohbet"), dunya = sv("dunya");
const Z = require("../functions/cekirdek/zaman"), B = require("../functions/cekirdek/bildirim");
let bildirim = null;
try { bildirim = sv("bildirim"); } catch {}

const N = +process.argv[2] || 200, PENCERE = (+process.argv[3] || 120) * 6e4;
const HAFTA = 7 * 864e5, AN0 = Date.parse("2026-12-21T09:00:00Z"), GUN = AN0 + HAFTA; // geçen hafta herkes oynadı (gölge havuzu), bugün ölçülür
const db = new SahteDb();
const uid = Array.from({ length: N }, (_, i) => "o" + i);
const kalem = {}; // bileşen -> okuma
const olc = async (ad, f) => { const o = db.sayac.okuma; const r = await f(); kalem[ad] = (kalem[ad] || 0) + db.sayac.okuma - o; return r; };

async function oyna(u, an, istek) {
  const d = await skor.denemeAc(db, u, { istekId: istek }, an);
  const { ozet, gecenMs } = durustOzet(d, { kaleCan: 1 + (u.length % 5) });
  return { d, ozet, an: an + gecenMs };
}

(async () => {
  await Promise.all(uid.map((u) => hesap.profil(db, u, { kosulKabul: true }, AN0)));
  // ittifaklar: oyuncuların %30'u, 20'şer kişilik
  const uyeler = uid.slice(0, Math.floor(N * 0.3)), IT = Math.ceil(uyeler.length / 20), ids = [];
  for (let i = 0; i < IT; i++) ids.push((await ittifak.kur(db, uyeler[i * 20], { ad: "Hanedan " + (i + 1), istekId: "k" }, AN0)).id);
  for (let i = 0; i < uyeler.length; i++) if (i % 20) await ittifak.katil(db, uyeler[i], { id: ids[Math.floor(i / 20)] }, AN0 + i);
  // geçen hafta: herkes oynar (gölge kayıtları oluşur)
  for (const u of uid) { const o = await oyna(u, AN0, "g0"); await skor.denemeBitir(db, u, { denemeId: o.d.denemeId, ozet: o.ozet }, o.an); }

  // ---- ölçülen gün ----
  db.sayac.okuma = db.sayac.yazma = 0;
  const yedekRev = {};
  for (let i = 0; i < N; i++) {
    const u = uid[i], t = GUN + 9 * 36e5 + Math.floor((PENCERE * i) / N); // gün içinde yayılmış (sunucu saati)
    await olc("profil", () => hesap.profil(db, u, { kosulKabul: true }, t));
    const o = await olc("denemeAc", () => oyna(u, t, "g1"));
    await olc("denemeBitir (+ligeYerlestir)", () => skor.denemeBitir(db, u, { denemeId: o.d.denemeId, ozet: o.ozet }, t + (o.an - t)));
    for (let k = 1; k <= 3; k++) yedekRev[u] = (await olc("yedekle x3", () => hesap.yedekle(db, u, { rev: yedekRev[u] || 0, kayit: { a: k } }, t + k))).rev;
    for (let k = 0; k < 2; k++) await olc("ligTablosu x2", () => dunya.ligTablosu(db, u, {}, t + 1e3 + k));
    for (const [k, d] of Object.values(Z.donemler(t)).entries()) await olc("siralamaTablosu x3", () => dunya.siralamaTablosu(db, u, { donem: d }, t + 2e3 + k));
    await olc("meclis", () => dunya.meclis(db, u, {}, t + 3e3));
  }
  // sohbet: ittifak üyesi 3 mesaj yazar, 2 kez sohbeti açar
  let mesajSayisi = 0;
  for (const u of uyeler) for (let k = 0; k < 3; k++) { await olc("mesajGonder x3 (yalniz ittifak uyesi)", () => sohbet.gonder(db, u, { metin: "selam " + k, istekId: "m" + k }, GUN + 12 * 36e5 + k * 6e4)); mesajSayisi++; }
  const uyeBasiMesaj = mesajSayisi / Math.max(1, uyeler.length), ittifakBoyu = 20;
  const sohbetEski = (uyeBasiMesaj * ittifakBoyu * 3) / 3 * 1; // gelecek kısım aşağıda
  // sözleşme: ilk açılışta son 30; ikinci açılışta yalnız `sonra` (son görülen t) sonrası
  if (sohbet.mesajlar) for (const u of uyeler) {
    const ilk = await olc("sohbet acilis x2 (yalniz ittifak uyesi)", () => sohbet.mesajlar(db, u, { adet: 30 }));
    await olc("sohbet acilis x2 (yalniz ittifak uyesi)", () => sohbet.mesajlar(db, u, ilk.length ? { sonra: ilk[ilk.length - 1].t } : {}));
  }
  // bildirim: kayıtlı cihaz 1,5 x oyuncu, %70 UTC+3; 24 saat boyunca saatlik tarama
  const dagilim = [180, 180, 180, 180, 180, 180, 180, 0, 60, 120, -300, 330], cihazAdet = Math.round(N * 1.5);
  for (let i = 0; i < cihazAdet; i++) await db.doc("cihaz/c" + i).set({ token: "t" + i, izin: true, dil: "tr", utcFarkDk: dagilim[i % dagilim.length], hazineDolum: GUN, sonOynama: "2026-12-01" });
  const bas = db.sayac.okuma, gonderim = [];
  const mesaj = { sendEach: async (m) => ({ responses: m.map((x) => { gonderim.push(x); return { success: true }; }) }), send: async (m) => gonderim.push(m) };
  const eskiBas = db.sayac.okuma;
  for (let s = 0; s < 24; s++) await db.collection("cihaz").where("izin", "==", true).get(); // ESKİ bildirimGonder'in okuması (kod değişmeden önceki hali)
  kalem["bildirim ESKI (24 tarama, model)"] = db.sayac.okuma - eskiBas;
  if (bildirim) {
    const yb = db.sayac.okuma;
    for (let s = 0; s < 24; s++) await bildirim.gonder(db, mesaj, GUN + s * 36e5);
    kalem["bildirim YENI (24 tarama)"] = db.sayac.okuma - yb;
  }
  void bas; void sohbetEski;

  const ph = (x) => +(x / N).toFixed(1);
  const bildirimEski = kalem["bildirim ESKI (24 tarama, model)"], bildirimYeni = kalem["bildirim YENI (24 tarama)"];
  delete kalem["bildirim ESKI (24 tarama, model)"]; delete kalem["bildirim YENI (24 tarama)"];
  const sohbetOkuma = (kalem["sohbet acilis x2 (yalniz ittifak uyesi)"] || 0) / Math.max(1, uyeler.length);
  // sohbet canlı dinleme MODELİ: bir mesaj, o sırada dinleyen her üyeye 1 okuma. Eski: herkes her zaman dinler. Yeni: yalnız sohbet ekranı açıkken (%20) ve açılışta son 30 çekilir.
  const canliEski = uyeBasiMesaj * ittifakBoyu * 1, canliYeni = uyeBasiMesaj * ittifakBoyu * 0.2;
  const gunluk = ph(Object.values(kalem).reduce((a, b) => a + b, 0) - (kalem["mesajGonder x3 (yalniz ittifak uyesi)"] || 0) - (kalem["sohbet acilis x2 (yalniz ittifak uyesi)"] || 0));
  const bil = (x) => +(x / N).toFixed(1);
  const rapor = {
    oyuncu: N, pencereDk: PENCERE / 6e4, ittifakUyesi: uyeler.length,
    oyuncuBasiOkuma: Object.fromEntries(Object.entries(kalem).map(([k, v]) => [k, ph(v)])),
    bildirimOyuncuBasi: { eski: bil(bildirimEski), yeni: bildirimYeni === undefined ? null : bil(bildirimYeni) },
    sohbetUyeBasi: { acilisOkuma: +sohbetOkuma.toFixed(1), canliDinleEski: canliEski, canliDinleYeniModel: canliYeni },
    cekirdekToplam_ittifaksiz_bildirimsiz: gunluk,
  };
  const ittifaksiz = gunluk;
  const toplamEski = ittifaksiz + bil(bildirimEski) + 0.3 * canliEski;
  const toplamYeni = ittifaksiz + (bildirimYeni === undefined ? 0 : bil(bildirimYeni)) + 0.3 * (canliYeni + sohbetOkuma);
  rapor.agirlikliGunlukOkuma = { not: "temel + bildirim + %30 ittifak sohbeti (sohbet canlı dinleme modeldir)", toplam: +(toplamEski).toFixed(1), toplamYeniKod: +(toplamYeni).toFixed(1) };
  rapor.yazma = +(db.sayac.yazma / N).toFixed(1);
  console.log(JSON.stringify(rapor, null, 2));
})().catch((e) => { console.error("BAŞARISIZ:", e); process.exit(1); });
