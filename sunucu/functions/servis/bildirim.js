// Saatlik bildirim taraması (zamanlanmış). N139 maliyet düzeltmesi:
//  - yalnız yerel saati 09-22 arası olan saat dilimlerinin cihazları okunur (utcFarkDk 'in' sorgusu): gece okuma yok
//  - sayfalı okuma (belge adı imleci): tek sorguda bütün koleksiyon bellekte durmaz
//  - gönderim parça parça ve eşzamanlı (sendEach <= 500); sıralı tek tek await yok
//  - süre bütçesi: zaman aşımına yaklaşınca kalan işi bırakır (bir sonraki saat zaten tarar; günde-bir kuralı çift göndermez)
const B = require("../cekirdek/bildirim");
const Z = require("../cekirdek/zaman");

const SAYFA = 500; // sendEach üst sınırı da 500
const SURE_BUTCESI_MS = 480e3; // onSchedule timeoutSeconds: 540
const IN_SINIRI = 30; // Firestore 'in' en çok 30 değer
const ESZAMANLI_YAZMA = 50;

// 15 dakikalık adımlarla dünya saat dilimleri (UTC-12:00 .. UTC+14:00)
const FARKLAR = Array.from({ length: (14 * 60 + 12 * 60) / 15 + 1 }, (_, i) => -720 + i * 15);
// Bu anda yerel saati 09-22 arası olanlar (cekirdek/bildirim.js secilen ile aynı pencere)
const uygunFarklar = (simdi) => FARKLAR.filter((f) => { const s = new Date(simdi + f * 6e4).getUTCHours(); return s >= 9 && s < 22; });

async function havuz(isler, sinir) {
  let i = 0;
  await Promise.all(Array.from({ length: Math.min(sinir, isler.length) }, async () => { while (i < isler.length) await isler[i++](); }));
}

// mesajlasma: {sendEach(mesajlar) -> {responses:[{success, error?}]}} (firebase-admin getMessaging()). Döner: {okunan, gonderilen, silinen}
async function gonder(db, mesajlasma, simdi, { sayfa = SAYFA, butceMs = SURE_BUTCESI_MS, saat = Date.now } = {}) {
  const bas = saat(), bugun = Z.gunTarih(simdi), sonuc = { okunan: 0, gonderilen: 0, silinen: 0, yarida: false };
  const farklar = uygunFarklar(simdi);
  for (let i = 0; i < farklar.length; i += IN_SINIRI) {
    const dilim = farklar.slice(i, i + IN_SINIRI);
    let imlec = null;
    for (;;) {
      if (saat() - bas > butceMs) { sonuc.yarida = true; return sonuc; }
      let q = db.collection("cihaz").where("izin", "==", true).where("utcFarkDk", "in", dilim).orderBy("__name__").limit(sayfa);
      if (imlec) q = q.startAfter(imlec);
      const docs = (await q.get()).docs;
      sonuc.okunan += docs.length;
      const giden = [];
      for (const d of docs) {
        const c = d.data();
        for (const b of B.secilen(c, simdi)) giden.push({ ref: d.ref, tur: b.tur, mesaj: { token: c.token, notification: { title: "Dynasty Siege", body: b.metin } } });
      }
      if (giden.length) {
        const yanit = (await mesajlasma.sendEach(giden.map((g) => g.mesaj))).responses;
        // bir cihaza aynı turda birden çok tür gidebilir: işaretler cihaz başına tek güncellemede yazılır
        const yaz = new Map();
        giden.forEach((g, n) => {
          const y = yanit[n] || {};
          const e = y.error;
          const kayit = yaz.get(g.ref.path) || { ref: g.ref, gonderilen: {}, sil: false };
          if (y.success) { kayit.gonderilen["gonderilen." + g.tur] = bugun; sonuc.gonderilen++; }
          else if (e?.code === "messaging/registration-token-not-registered") kayit.sil = true;
          else console.warn("bildirim", e?.code);
          yaz.set(g.ref.path, kayit);
        });
        await havuz([...yaz.values()].map((k) => async () => {
          try {
            if (k.sil) { await k.ref.delete(); sonuc.silinen++; }
            else if (Object.keys(k.gonderilen).length) await k.ref.update(k.gonderilen);
          } catch (e) { console.warn("bildirim_yaz", e.code); }
        }), ESZAMANLI_YAZMA);
      }
      if (docs.length < sayfa) break;
      imlec = docs[docs.length - 1];
    }
  }
  return sonuc;
}
module.exports = { SAYFA, SURE_BUTCESI_MS, FARKLAR, uygunFarklar, gonder };
