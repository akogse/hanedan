// N325 birim testi: avlu takimi (arka -> kale -> on) kaleyle AYNI F ve G'ye oturur. n325Yer oyun kodundan alinir. Cikis 0 = temiz. Kullanim: node araclar/n325_takim_test.js
const fs = require("fs"), path = require("path"), src = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8");
const i0 = src.indexOf("var AVLUTAKIM = {"), i1 = src.indexOf("// bu bolumde kullanilacak uc doku adi", i0);
const yap = (q) => new Function("URLSearchParams", "location", "zt", src.slice(i0, i1) + "; return { A: AVLUTAKIM, Y: n325Yer };")(URLSearchParams, { search: q }, {});
let bulgu = 0; const de = (k, m) => { if (!k) { bulgu++; console.log("BULGU", m); } };
for (const [q, tb, bek] of [["", {}, false], ["", { takim: { x: 1 } }, false], ["", { takim: { acik: 1 } }, true], ["?avlutakim=1", {}, true], ["?avlutakim=0", { takim: { acik: 1 } }, false]]) de(yap(q).A.acikMi(tb) === bek, `bayrak ${q || "yok"} ${JSON.stringify(tb)} -> ${bek} olmali`);
// N333: varsayilan acik takim yalniz inceleyen onayli haritalarda
{ const T = src.slice(src.indexOf("var TABLO = {")), ac = [...T.matchAll(/\n  harita_(\w+): \{[^]*?(?=\n  harita_|\n\};)/g)].filter((m) => /\n    takim: \{ acik: 1/.test(m[0])).map((m) => m[1]); de(ac.join() === "stage1_donus,stage1_tam,stage2_tam,stage3_tam,stage4_tam,stage5_tam,stage6_tam,stage7_tam,stage8_tam,stage2_donus,stage3_donus,stage5_donus,stage6_donus,stage7_donus,stage9_tam,stage10_tam,stage11_tam,stage14_tam,stage15_tam,stage16_tam,stage9_donus,stage10_donus,stage11_donus,stage12_donus,stage15_donus,stage16_donus,stage99_tam,stage4_donus,stage8_donus,stage12_tam,stage13_tam,stage13_donus,stage14_donus" /* N382: h11t h12d h14t h16t (BILGISAYAR; inceleyen gozu bekliyor) */ /* N361/N366 h01t: inceleyen "BULUT, onaydan once dalda hazirla" */ /* N353 on onayi (inceleyen 24 Ara 20:12): stage8_donus stage16_donus stage14_donus stage9_donus stage11_donus */ /* N353 on onayi (inceleyen 24 Ara 20:12): stage3_donus */ /* N353 on onayi (inceleyen 24 Ara 20:12): stage13_tam stage13_donus */ /* N353 on onayi (inceleyen 24 Ara 20:12): stage15_tam stage2_tam stage3_tam stage4_tam stage4_donus */ /* son dordu: N337, inceleyen 24 Ara 08:55 "takim + kaide ile BAGLA" */, "varsayilan acik haritalar: " + ac.join()); }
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
// N333: avlu dokulari acilista (ana ekran/harita) yuklenmez, yalniz takimli bolum acilirken
{ const AG = eval(src.match(/\nvar AGIR = (\/.*\/);/)[1]); for (const h of ["", "_gece", "_kis", "_firtina"]) for (const a of ["arka", "on", "dir"]) de(AG.test(`avlu_${a}${h}`), `avlu_${a}${h} acilista yukleniyor`); }
console.log(`n325 takim testi: ${bulgu} bulgu`); process.exit(bulgu ? 1 : 0);
