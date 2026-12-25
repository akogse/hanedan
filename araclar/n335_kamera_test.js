// N316(3) kamera taslagi: bayrak + saf kameraUst (oyundan okunan olcum_once.json sayilariyla). node araclar/n335_kamera_test.js
const fs = require("fs"), path = require("path"), K = path.join(__dirname, ".."), src = fs.readFileSync(path.join(K, "kaynak/oyun.js"), "utf8").split(/\r?\n/).join("\n");
let bulgu = 0; const de = (c, m) => { if (!c) { bulgu++; console.log("BULGU", m); } };
const i0 = src.indexOf("var KAMERA = {"), i1 = src.indexOf("// N335: kule kaidesi", i0), yap = (q) => new Function("URLSearchParams", "location", src.slice(i0, i1) + ";return {K:KAMERA,U:kameraUst}")(URLSearchParams, { search: q });
for (const [q, tb, bek] of [["", { kamera: {} }, false], ["", { kamera: { acik: 1 } }, true], ["", {}, false], ["?kamera=1", { kamera: {} }, true], ["?kamera=1", {}, false], ["?kamera=0", { kamera: { acik: 1 } }, false]]) de(yap(q).K.acikMi(tb) === bek, `bayrak ${q || "yok"} ${JSON.stringify(tb)}`);
// N370: inceleyen onayli haritalar; N372: stage9_donus (h09d, "kamera acik")
{ const T = src.slice(src.indexOf("var TABLO = {")), ac = [...T.matchAll(/\n  harita_(\w+): \{[^]*?(?=\n  harita_|\n\};)/g)].filter((m) => /\n    kamera: \{[^}]*acik: 1/.test(m[0])).map((m) => m[1]); de(ac.every((k) => ["stage7_tam", "stage7_donus", "stage9_tam", "stage6_tam", "stage6_donus", "stage5_tam", "stage9_donus"].includes(k)), "inceleyen onayi olmadan kamera varsayilan acik: " + ac); }
const J = JSON.parse(fs.readFileSync(path.join(K, "notlar/inceleme/n335/olcum_once.json"), "utf8")), U = yap("").U;
for (const [ad, r] of Object.entries(J)) {
  const m = ad.match(/^h(\d+)([td])/), key = `  harita_stage${+m[1]}_${m[2] === "t" ? "tam" : "donus"}: {`, blok = src.slice(src.indexOf(key), src.indexOf("\n  },\n", src.indexOf(key))), kam = blok.match(/\n    kamera: \{(?: z: ([\d.]+) )?\}/); if (!kam) continue;
  const yuva = [...blok.match(/\n    spots: \[(.*)\]/)[1].matchAll(/b\((-?[\d.]+), (-?[\d.]+)\)/g)].map((q) => ({ x: +q[1], y: +q[2] })), z0 = r.zoom, z = z0 * +(kam[1] ?? 1), o = { W: r.W, H: r.H, z, z0, vl: 1152 - r.W / z / 2, vl0: 1152 - r.W / z0 / 2, ust0: r.gorus[1], ustSinir: r.sinir[1], alt: r.sinir[3], kale: r.kale, yuva };
  const t = U(o), s = r.H / 1125, ust = (r.kale[1] - t) * z, alt = (r.kale[3] - t) * z, sag = (r.kale[2] - o.vl) * z; console.log(ad, "kayma", Math.round(t - r.gorus[1]), "kale ekranda y", Math.round(ust), Math.round(alt), "/", r.H);
  de(t >= r.sinir[1] - 1 && t + r.H / z <= Math.max(r.sinir[3], r.sinir[1] + r.H / z) + 1, ad + " kamera siniri disi");
  if (/^h(14t|06)/.test(ad) && sag > r.W - 620 * s) de(alt <= r.H - 185 * s + 0.12 * (alt - ust), ad + " kale dugmenin altinda");
  de(ust >= -0.2 * (alt - ust), ad + " kale tepesi %20'den fazla kesik");
}
console.log("n335 kamera testi:", bulgu, "bulgu"); process.exit(bulgu ? 1 : 0);
