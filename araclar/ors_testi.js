// Eşya geliştirme şansı: tablo, acıma, reklam, elmas ve ortalama bedel (N388)
const fs = require("fs"), s = fs.readFileSync(__dirname + "/../kaynak/oyun.js", "utf8");
const al = (a, b) => { const i = s.indexOf(a); if (i < 0) throw a; return s.slice(i, s.indexOf(b, i)); };
let gun = "1", P0 = { treasure: 1e15, diamonds: 1e6, toz: 0 }, hata = 0;
const kod = "var HZ=100,GANIMET_SEVIYE=50;" + al("var YUMUSAK_SEVIYE", "function egitimXp") + al("var ORS_SANS", "function orsEksik") + "return {orsSans,tasAdet,taslar,tasTak,tasSok,pazarAl,pazarKayit,orsTaban,orsBeklenen,ganimetBedel,ganimetGelistir,seviyeEgrisi}";
const yuv = (n) => { const b = Math.pow(10, Math.max(0, Math.floor(Math.log10(n)) - 1)); return Math.round(n / b) * b; };
const K = new Function("P", "j", "yuvarlak", "gunTarih", "hzOdul", kod)(() => P0, () => {}, yuv, () => gun, (n) => n * 100);
const bek = (ad, a, b) => { if (a !== b) (hata++, console.log("HATA", ad, a, "beklenen", b)); };
[[1, 100], [4, 100], [5, 85], [9, 85], [10, 70], [19, 70], [20, 60], [29, 60], [30, 50], [40, 40], [49, 40]].forEach(([l, p]) => bek("taban " + l, K.orsTaban(l), p));
bek("3 reklam 15", K.orsSans({ lv: 15, r: 3 }), 100); 
[[5, 1], [19, 1], [20, 2], [29, 2], [30, 3], [40, 4], [49, 4]].forEach(([l, n]) => bek("tas adedi " + l, K.tasAdet(l), n));
{ P0 = { treasure: 1e15, diamonds: 1000, toz: 0 }; let g = { lv: 45, q: 0 }, r = Math.random;
  bek("taş yok", K.tasTak(g, "kral"), false); for (let i = 0; i < 4; i++) K.pazarAl("kral"); bek("elmas", P0.diamonds, 760); bek("takıldı", K.tasTak(g, "kral"), true); bek("kalan taş", K.taslar().kral, 0); bek("şans", K.orsSans(g), 70);
  Math.random = () => 0.999; K.ganimetGelistir(g); bek("tutmayınca taş kalır", g.tas && g.tas.k, "kral"); bek("şans+acıma", K.orsSans(g), 80); Math.random = () => 0; K.ganimetGelistir(g); bek("tutunca taş biter", g.tas, undefined); bek("taş geri gelmez", K.taslar().kral, 0); Math.random = r;
  let h = { lv: 7, q: 0 }; K.pazarAl("usta"); K.tasTak(h, "usta"); bek("6-10 usta", K.orsSans(h), 100); K.tasSok(h); bek("sökünce döner", K.taslar().usta, 1);
  bek("hazine 1", K.pazarAl("hazine"), 1); bek("hazine 2", K.pazarAl("hazine"), 1); bek("hazine 3", K.pazarAl("hazine"), -1); gun = "2"; bek("ertesi gün", K.pazarAl("hazine"), 1); P0.diamonds = 10; bek("elmas yetmez", K.pazarAl("cirak"), 0); bek("elmas düşmez", P0.diamonds, 10);
  P0.diamonds = 520; bek("sandık", K.pazarAl("sandik"), 1); bek("sandık içi", K.taslar().cirak + K.taslar().usta + K.taslar().kral, 16); }
P0 = { treasure: 1e15, diamonds: 1e6, toz: 0 };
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
