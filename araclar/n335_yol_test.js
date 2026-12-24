// N335 yol testi (tarayicisiz): avlu.yolDuz'lu haritalarda kapi onu zikzagi yok, toplam yol uzunlugu eskiyle ayni. node araclar/n335_yol_test.js [cikti.json]
const fs = require("fs"), s = fs.readFileSync(__dirname + "/../kaynak/oyun.js", "utf8").replace(/\r\n/g, "\n");
const parca = (a, z) => { const i = s.indexOf(a), j = s.indexOf(z, i); if (i < 0 || j < 0) throw Error("parca yok: " + a); return s.slice(i, j); };
const sinif = parca("class ks {", "\n}\n") + "\n}\n", fn = parca("function yolDuzelt(", "\n}\n") + "\n}\n", bir = parca("function yolBirlestir(", "\n}\n") + "\n}\n";
const { ks, yolDuzelt, yolBirlestir } = new Function(sinif + fn + bir + "return {ks,yolDuzelt,yolBirlestir}")();
const satir = [...s.matchAll(/^  (harita_\w+): \{\n([\s\S]*?)^  \},/gm)].filter((m) => /yolDuz: \{/.test(m[2]));
let bulgu = 0; const cik = {};
const geri = (Y) => { let g = 0; const a = Y.at(Y.length), L = Math.min(700, Y.length); let en = 1e9; for (let d = Y.length - L; d <= Y.length; d += 10) { const q = Y.at(d), u = Math.hypot(q.x - a.x, q.y - a.y); en = Math.min(en, u); g = Math.max(g, u - en); } return Math.round(g); };
for (const [, ad, g] of satir) {
  const b = (x, y) => ({ x, y }), deg = (k) => new Function("b", "return " + g.match(new RegExp("^    " + k + ": (.*?),?(?: //.*)?$", "m"))[1])(b);
  const yol = yolBirlestir(deg("paths"), deg("castle")), av = g.match(/^    avlu: (.*?\}),?(?: \/\/.*)?$/m)[1], AV = new Function("return " + av)();
  const G = AV.kale; cik[ad] = [];
  yol.map((p) => new ks(p)).forEach((P, no) => {
    // eski kesim noktasi oyunda kopru ayagina gore; testte resimdeki yolun sonu (ayni ya da biraz ilerisi)
    const D = AV.kapi, yeni = P.pts.filter((_, k) => k % 3 === 0 || k === P.pts.length - 1), eski = new ks([...yeni, ...AV.yol, D]), Y = yolDuzelt(P.pts, AV.yolDuz, no, D, eski.length);
    const fark = Math.abs(Y.length - eski.length), z0 = geri(eski), z1 = geri(Y), b0 = Y.at(0);
    if (fark > 1) (bulgu++, console.log("BULGU uzunluk", ad, no, eski.length, Y.length));
    if (z1 > 40) (bulgu++, console.log("BULGU geri donus", ad, no, z1));
    console.log(ad, no, "boy", Math.round(eski.length), Math.round(Y.length), "geri donus", z0, ">", z1, "bas", Math.round(b0.x), Math.round(b0.y)); cik[ad].push(Y.pts.map((q) => [Math.round(q.x), Math.round(q.y)]));
  });
}
if (satir.length !== 4) (bulgu++, console.log("BULGU yolDuz satiri", satir.length));
console.log("n335 yol testi:", bulgu, "bulgu"); if (process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify(cik)); process.exit(bulgu ? 1 : 0);
