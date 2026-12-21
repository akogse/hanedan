// N143: sıralama / lig satırı, ittifak salonu ve sohbette gösterilen görünüm (arma, kale). Yalnız süs: puana girmez.
// İstemci kimlik gönderir (kaynak/kozmetik.js parça kimliği). Sunucu BİÇİMİ denetler, SAHİPLİĞİ denetlemez (satın alma kaydı henüz yok).
const { gecersiz } = require("./hata");
const YUVALAR = ["arma", "kale"];
// undefined: dokunma; null: varsayılana dön
function uygula(hedef, veri) {
  for (const y of YUVALAR) {
    const x = veri[y];
    if (x === undefined) continue;
    if (x === null) delete hedef[y];
    else if (typeof x === "string" && x.length <= 40 && new RegExp("^" + y + "_[a-z0-9_]+$").test(x)) hedef[y] = x;
    else throw gecersiz("gorunum");
  }
  return hedef;
}
// N142-8 hanedan rütbesi (statü: nişan, çerçeve, unvan, renk). İstemciden ALINMAZ (harcama taklit edilirdi):
// kullanicilar/{uid}.rutbe'yi ileride yalnız satın alma makbuzunu doğrulayan sunucu işlevi yazar (henüz yok).
const RUTBELER = ["bey", "pasa", "sultan"];
// başka belgelere kopyalanacak alanlar (yoksa hiç yazılmaz)
const alanlar = (k) => ({
  ...Object.fromEntries(YUVALAR.filter((y) => k?.[y]).map((y) => [y, k[y]])),
  ...(RUTBELER.includes(k?.rutbe) ? { rutbe: k.rutbe } : {}),
});
module.exports = { YUVALAR, RUTBELER, uygula, alanlar };
