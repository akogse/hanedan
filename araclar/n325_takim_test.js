// N325 birim testi: avlu takimi (arka -> kale -> on) kaleyle AYNI F ve G'ye oturur. n325Yer oyun kodundan alinir. Cikis 0 = temiz. Kullanim: node araclar/n325_takim_test.js
const fs = require("fs"), path = require("path"), src = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8");
const i0 = src.indexOf("var AVLUTAKIM = {"), i1 = src.indexOf("// bu bolumde kullanilacak uc doku adi", i0);
const yap = (q) => new Function("URLSearchParams", "location", "zt", src.slice(i0, i1) + "; return { A: AVLUTAKIM, Y: n325Yer };")(URLSearchParams, { search: q }, {});
let bulgu = 0; const de = (k, m) => { if (!k) { bulgu++; console.log("BULGU", m); } };
de(yap("").A.acik === false, "bayrak varsayilan kapali olmali"); de(yap("?avlutakim=1").A.acik === true, "?avlutakim=1 acmali");
const { A, Y } = yap(""), F = { x: 1880, y: 640 }, KF = [0.115, 0.915];
for (const G of [540, 780, 1100]) for (const ayna of [false, true]) {
  const y = Y(F, ayna ? [1 - KF[0], KF[1]] : KF, G, ayna);
  // kale pikseli (px,py) iki yoldan ayni dunya noktasina dusmeli: kale sprite'i ve takim tuvali
  for (const [px, py] of [[138, 1098], [360, 924], [0, 0], [1200, 1200]]) {
    const kx = F.x + (ayna ? -1 : 1) * (px / 1200 - KF[0]) * G, ky = F.y + (py / 1200 - KF[1]) * G, tx = px * A.s + A.ox, ty = py * A.s + A.oy;
    for (const ad of ["arka", "on", "dir"]) {
      const [bx, by, bw] = A.kutu[ad], o = y[ad], ol = o.w / bw, wx = y.x + ((ayna ? bw - (tx - bx) : tx - bx) - o.ox * bw) * ol, wy = y.y + (ty - by - o.oy * A.kutu[ad][3]) * ol;
      de(Math.hypot(wx - kx, wy - ky) < 0.01, `hizalama ${ad} G${G} ayna ${ayna} px ${px},${py}: ${Math.hypot(wx - kx, wy - ky).toFixed(2)}`);
    }
  }
  // sira: kale (F.y - 0.55G) < kopru ustundeki ve ucundaki birim (<= F.y) < on katman
  de(F.y - 0.55 * G < F.y && F.y < y.dOn, `derinlik sirasi G${G}`);
}
console.log(`n325 takim testi: ${bulgu} bulgu`); process.exit(bulgu ? 1 : 0);
