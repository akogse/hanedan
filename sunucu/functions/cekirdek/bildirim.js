// Bildirim seçimi (saf): hazine doldu, günün kuşatması. İzinsiz ve gece (22-09 yerel) gönderilmez; her tür günde en çok bir.
const { gunTarih } = require("./zaman");
const METIN = {
  hazine: { tr: "Hazine doldu, mahzen seni bekliyor.", en: "Your treasury is full." },
  kusatma: { tr: "Günün Kuşatması başladı.", en: "Today's Siege has begun." },
};
// cihaz: {token, izin, dil, utcFarkDk, hazineDolum (ms), gonderilen: {tur: tarih}, sonOynama: "YYYY-AA-GG"}
function secilen(cihaz, simdi) {
  if (!cihaz?.izin || !cihaz.token) return [];
  const saat = new Date(simdi + (cihaz.utcFarkDk ?? 180) * 6e4).getUTCHours();
  if (saat < 9 || saat >= 22) return [];
  const bugun = gunTarih(simdi), g = cihaz.gonderilen || {}, out = [];
  if (cihaz.hazineDolum && cihaz.hazineDolum <= simdi && g.hazine !== bugun) out.push("hazine");
  if (saat >= 12 && cihaz.sonOynama !== bugun && g.kusatma !== bugun) out.push("kusatma");
  return out.map((tur) => ({ tur, metin: METIN[tur][cihaz.dil === "en" ? "en" : "tr"] }));
}
module.exports = { METIN, secilen };
