// Bulut yedeği: hangi kaydın korunacağı. Anonim hesap Apple/Google'a bağlanırken o kimlikte eski bir hesap
// varsa ilerleme KAYBOLMAZ: daha ileri olan seçilir, diğeri "onceki" olarak saklanır.
const BOYUT_TAVAN = 200 * 1024;
const olcu = (k) => [
  Object.keys(k?.bestStars || {}).length,
  Object.values(k?.bestStars || {}).reduce((a, b) => a + (+b || 0), 0),
  Object.values(k?.heroXp || {}).reduce((a, b) => a + (+b || 0), 0),
  +k?.sonsuzRekor || 0,
];
// >0: a daha ileri
function karsilastir(a, b) {
  const x = olcu(a), y = olcu(b);
  for (let i = 0; i < x.length; i++) if (x[i] !== y[i]) return x[i] - y[i];
  return 0;
}
function sec(cihaz, bulut) {
  if (!bulut) return { kaynak: "cihaz", kayit: cihaz };
  if (!cihaz) return { kaynak: "bulut", kayit: bulut };
  return karsilastir(cihaz, bulut) >= 0 ? { kaynak: "cihaz", kayit: cihaz, onceki: bulut } : { kaynak: "bulut", kayit: bulut, onceki: cihaz };
}
module.exports = { BOYUT_TAVAN, olcu, karsilastir, sec };
