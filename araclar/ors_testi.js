// Eşya geliştirme şansı: tablo, acıma, reklam, elmas ve ortalama bedel (N388)
const fs = require("fs"), s = fs.readFileSync(__dirname + "/../kaynak/oyun.js", "utf8");
const al = (a, b) => { const i = s.indexOf(a); if (i < 0) throw a; return s.slice(i, s.indexOf(b, i)); };
let P0 = { treasure: 1e15, diamonds: 1e6, toz: 0 }, hata = 0;
const kod = "var HZ=100,GANIMET_SEVIYE=50;" + al("var YUMUSAK_SEVIYE", "function egitimXp") + al("var ORS_SANS", "function orsEksik") + "return {orsSans,orsElmas,orsTaban,orsBeklenen,ganimetBedel,ganimetGelistir,seviyeEgrisi}";
const yuv = (n) => { const b = Math.pow(10, Math.max(0, Math.floor(Math.log10(n)) - 1)); return Math.round(n / b) * b; };
const K = new Function("P", "j", "yuvarlak", kod)(() => P0, () => {}, yuv);
const bek = (ad, a, b) => { if (a !== b) (hata++, console.log("HATA", ad, a, "beklenen", b)); };
[[1, 100], [4, 100], [5, 85], [9, 85], [10, 70], [19, 70], [20, 60], [29, 60], [30, 50], [40, 40], [49, 40]].forEach(([l, p]) => bek("taban " + l, K.orsTaban(l), p));
bek("3 reklam 15", K.orsSans({ lv: 15, r: 3 }), 100); bek("elmas 15", K.orsElmas({ lv: 15 }), 60); bek("elmas 25 3 reklam", K.orsElmas({ lv: 25, r: 3 }), 20); bek("elmas kesin", K.orsSans({ lv: 45, k: 1 }), 100);
bek("tavan", K.ganimetBedel({ lv: 50, q: 0 }), null);
for (const lv of [7, 15, 25, 35, 45]) { // gerçek zarla ortalama deneme ve en uzun seri
  let top = 0, uzun = 0, N = 40000, seviyeDustu = 0;
  for (let i = 0; i < N; i++) { let g = { lv, q: 0 }, n = 0, x; do { x = K.ganimetGelistir(g); n++; if (g.lv < lv) seviyeDustu++; } while (x < 0); top += n; uzun = Math.max(uzun, n); }
  const o = top / N, e = K.orsBeklenen(K.orsTaban(lv)), enc = Math.ceil((100 - K.orsTaban(lv)) / 10) + 1;
  if (Math.abs(o - e) > 0.03) (hata++, console.log("HATA ortalama", lv, o, e)); if (uzun > enc) (hata++, console.log("HATA seri", lv, uzun, enc)); bek("seviye düştü", seviyeDustu, 0);
}
{ let g = { lv: 10, q: 0, f: 0 }, d; const r = Math.random; Math.random = () => 0.999; d = P0.diamonds; bek("tutmadı", K.ganimetGelistir(g), -1); bek("tutmazsa kapı elması alınmaz", P0.diamonds, d); Math.random = () => 0; K.ganimetGelistir(g); bek("tutunca alınır", P0.diamonds, d - 100); bek("sayaç silinir", g.f, undefined); Math.random = r; }
{ P0 = { treasure: 10, diamonds: 0, toz: 0 }; let g = { lv: 15, q: 0, r: 2 }; bek("yetmez", K.ganimetGelistir(g), 0); bek("reklam puanı durur", g.r, 2); }
console.log(hata ? "KIRMIZI " + hata : "TEMIZ ors"); process.exit(hata ? 1 : 0);
