// Davet kodu ve yayıncı kodu kuralları (saf).
const ALFABE = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // 0/O, 1/I yok
const YENI_HESAP_MS = 7 * 864e5, DAVET_TAVAN = 20;
const ODUL_DAVET_EDEN = { elmas: 100 }, ODUL_GELEN = { elmas: 100 }, ODUL_YAYINCI = { elmas: 60 };
const kodUret = (rastgele = Math.random, n = 7) => Array.from({ length: n }, () => ALFABE[Math.floor(rastgele() * ALFABE.length)]).join("");
const kodDuzle = (k) => (typeof k === "string" ? k.toUpperCase().replace(/[^A-Z0-9]/g, "").slice(0, 16) : "");
function davetUygun({ kullanan, kodSahibi, davetci, simdi }) {
  if (kodSahibi === kullanan.uid) return "kendi_kodu";
  if (kullanan.davetEden) return "zaten_kullandi";
  if (simdi - kullanan.olusturma > YENI_HESAP_MS) return "eski_hesap";
  if (davetci.davetEden === kullanan.uid) return "karsilikli";
  if ((davetci.davetSayisi || 0) >= DAVET_TAVAN) return "tavan";
  return null;
}
module.exports = { ALFABE, YENI_HESAP_MS, DAVET_TAVAN, ODUL_DAVET_EDEN, ODUL_GELEN, ODUL_YAYINCI, kodUret, kodDuzle, davetUygun };
