// Davet kodu ve yayıncı kodu kuralları (saf).
const ALFABE = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // 0/O, 1/I yok
const YENI_HESAP_MS = 7 * 864e5, DAVET_TAVAN = 20;
// Kötüye kullanım sınırları: günde en çok kod denemesi (tahmin taraması), davet edenin ödülü için gelenin
// dayanması gereken dalga, yayıncı kodunun varsayılan kullanım tavanı.
const KOD_DENEME_GUNLUK = 10, ETKIN_DALGA = 3, YAYINCI_TAVAN = 5000;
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
// -> null | neden. y: yayinci_kodlari belgesi {aktif, sayi, tavan?, son? (YYYY-AA-GG)}
function yayinciUygun(y, gun) {
  if (!y?.aktif || (y.son && gun > y.son)) return "kod";
  return (y.sayi || 0) >= (y.tavan ?? YAYINCI_TAVAN) ? "tavan" : null;
}
module.exports = { KOD_DENEME_GUNLUK, ETKIN_DALGA, YAYINCI_TAVAN, yayinciUygun, ALFABE, YENI_HESAP_MS, DAVET_TAVAN, ODUL_DAVET_EDEN, ODUL_GELEN, ODUL_YAYINCI, kodUret, kodDuzle, davetUygun };
