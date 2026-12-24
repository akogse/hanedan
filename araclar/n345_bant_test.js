// N345 bant kilidi: her ekranda tuval orani = ekran orani (FIT olceginde bos bant 0); telefonlarda T eski formulle ayni (16:9 ve genis ekran degismez)
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8");
const m = src.match(/T = Math\.round\(Math\.min\(Math\.max\(\(w \* st\.w\) \/ st\.h, (\d+)\), (\d+)\)\)/);
let n = 0;
const de = (k, msg) => { if (!k) { n++; console.log("BULGU " + msg); } };
de(m, "T formulu bulunamadi");
if (m) {
  const T = (W, H, alt) => Math.round(Math.min(Math.max((1080 * W) / H, alt), +m[2]));
  for (const [W, H] of [[1024, 768], [1080, 810], [1133, 744], [1180, 820], [1194, 834], [1366, 1024], [667, 375], [844, 390], [932, 430], [1050, 450]])
    de(Math.abs(T(W, H, +m[1]) / 1080 - W / H) < 0.002, `${W}x${H}: bos bant (T=${T(W, H, +m[1])})`);
  for (const [W, H] of [[844, 390], [932, 430], [1050, 450]]) de(T(W, H, +m[1]) === T(W, H, 1920), `${W}x${H}: telefon tuvali degisti`);
}
console.log(`n345 bant testi: ${n} bulgu`);
process.exit(n ? 1 : 0);
