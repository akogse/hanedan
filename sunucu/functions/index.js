// Cloud Functions sarmalayıcıları. İş mantığı servis/ ve cekirdek/ içindedir; burada yalnız kimlik, saat ve hata çevirisi var.
// Emülatörde sınandı: test/islev_emulator.js (npm run islevler). Bölge: europe-west1 (KVKK).
const { initializeApp } = require("firebase-admin/app");
const { getFirestore } = require("firebase-admin/firestore");
const { getAuth } = require("firebase-admin/auth");
const { getMessaging } = require("firebase-admin/messaging");
const { onCall, HttpsError } = require("firebase-functions/v2/https");
const { onSchedule } = require("firebase-functions/v2/scheduler");
const { setGlobalOptions } = require("firebase-functions/v2");
const { Hata } = require("./cekirdek/hata");
const Z = require("./cekirdek/zaman");
const B = require("./cekirdek/bildirim");
const hesap = require("./servis/hesap");
const skor = require("./servis/skor");
const lig = require("./servis/lig");
const ittifak = require("./servis/ittifak");
const sohbet = require("./servis/sohbet");
const davet = require("./servis/davet");
const dunya = require("./servis/dunya");

initializeApp();
setGlobalOptions({ region: "europe-west1", maxInstances: 10 });
const db = () => getFirestore();

// Kimlik yalnız request.auth'tan alınır; istekteki uid yok sayılır. Saat sunucunun saatidir.
const cagri = (f) =>
  onCall({ enforceAppCheck: process.env.APP_CHECK === "1" }, async (istek) => {
    if (!istek.auth) throw new HttpsError("unauthenticated", "giris");
    try {
      return await f(db(), istek.auth.uid, istek.data || {}, Date.now(), istek.auth);
    } catch (e) {
      if (e instanceof Hata) throw new HttpsError(e.kod, e.ayrinti);
      console.error(e);
      // ortak belgede çakışma (gRPC ABORTED=10): istemci yineler
      if (e.code === 10) throw new HttpsError("aborted", "mesgul");
      throw new HttpsError("internal", "sunucu");
    }
  });

exports.profil = cagri(hesap.profil);
exports.yedekle = cagri(hesap.yedekle);
exports.hesapSil = cagri(async (d, uid, _, simdi) => {
  const r = await hesap.hesapSil(d, uid, simdi);
  await getAuth().deleteUser(uid);
  return r;
});
exports.denemeAc = cagri(skor.denemeAc);
exports.denemeBitir = cagri(skor.denemeBitir);
exports.ittifakKur = cagri(ittifak.kur);
exports.ittifakKatil = cagri(ittifak.katil);
exports.ittifakAyril = cagri(ittifak.ayril);
exports.ittifakAt = cagri(ittifak.at);
exports.ittifakRol = cagri(ittifak.rolVer);
exports.bossVurusAc = cagri(ittifak.vurusAc);
exports.bossVurusBitir = cagri(ittifak.vurusBitir);
exports.bossOdulu = cagri(ittifak.bossOdulu);
exports.mesajGonder = cagri(sohbet.gonder);
exports.sikayet = cagri(sohbet.sikayet);
exports.engelle = cagri(sohbet.engelle);
exports.raporIncele = cagri((d, _, veri, simdi, auth) => sohbet.incele(d, auth.token.moderator === true, veri, simdi));
// kodum'un 5. parametresi rastgele sayı üretecidir: sarmalayıcının verdiği auth oraya geçmesin
exports.davetKodum = cagri((d, uid, veri, simdi) => davet.kodum(d, uid, veri, simdi));
exports.davetKullan = cagri(davet.davetKullan);
exports.yayinciKullan = cagri(davet.yayinciKullan);
exports.odulAl = cagri(davet.odulAl);
exports.ligTablosu = cagri(dunya.ligTablosu);
exports.siralamaTablosu = cagri(dunya.siralamaTablosu);
exports.meclis = cagri(dunya.meclis);
exports.meclisOdulu = cagri(dunya.meclisOdulu);

const TZ = "Europe/Istanbul";
// pazartesi 00:10: biten haftanın ligleri (tekrar çalışması güvenlidir)
exports.ligKapat = onSchedule({ schedule: "10 0 * * 1", timeZone: TZ, retryCount: 3, timeoutSeconds: 540 }, async () => {
  await lig.haftayiKapat(db(), Z.haftaNo(Date.now()) - 1, Date.now());
});
exports.ayKapat = onSchedule({ schedule: "20 0 1 * *", timeZone: TZ, retryCount: 3, timeoutSeconds: 540 }, async () => {
  await lig.ayiKapat(db(), Z.ayAnahtar(Date.now() - 864e5), Date.now());
});
exports.bildirimGonder = onSchedule({ schedule: "0 * * * *", timeZone: TZ }, async () => {
  const simdi = Date.now();
  const docs = (await db().collection("cihaz").where("izin", "==", true).get()).docs;
  for (const d of docs) {
    const c = d.data();
    for (const b of B.secilen(c, simdi)) {
      try {
        await getMessaging().send({ token: c.token, notification: { title: "Dynasty Siege", body: b.metin } });
        await d.ref.update({ ["gonderilen." + b.tur]: Z.gunTarih(simdi) });
      } catch (e) {
        if (e.code === "messaging/registration-token-not-registered") await d.ref.delete();
        else console.warn("bildirim", e.code);
        break;
      }
    }
  }
});
