// Servis hataları: kod, HttpsError kodlarından biridir; ayrinti istemcinin sessizce işleyeceği kısa anahtardır.
class Hata extends Error {
  constructor(kod, ayrinti) {
    super(kod + ":" + ayrinti);
    this.kod = kod;
    this.ayrinti = ayrinti;
  }
}
const gecersiz = (a) => new Hata("invalid-argument", a);
const olmaz = (a) => new Hata("failed-precondition", a);
const yok = (a) => new Hata("not-found", a);
const yetkisiz = (a) => new Hata("permission-denied", a);
const sinir = (a) => new Hata("resource-exhausted", a);
const kimlik = (x, ad = "kimlik") => {
  if (typeof x !== "string" || !/^[A-Za-z0-9_-]{1,64}$/.test(x)) throw gecersiz(ad);
  return x;
};
module.exports = { Hata, gecersiz, olmaz, yok, yetkisiz, sinir, kimlik };
