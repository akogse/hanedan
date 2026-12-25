// N335 kaide: bayrak mantigi + cift plaka yasagi + acilis yuklemesi. node araclar/n335_kaide_test.js
const fs = require("fs"), path = require("path"), K = path.join(__dirname, ".."), src = fs.readFileSync(path.join(K, "kaynak/oyun.js"), "utf8").split(/\r?\n/).join("\n");
let bulgu = 0; const de = (c, m) => { if (!c) { bulgu++; console.log("BULGU", m); } };
const i0 = src.indexOf("var KAIDE = {"), i1 = src.indexOf("// bu bolumde kullanilacak uc doku adi", i0), zt = {};
const yap = (q) => new Function("URLSearchParams", "location", "zt", "tabloBul", "kaleHavasi", src.slice(i0, i1) + ";return KAIDE")(URLSearchParams, { search: q }, zt, () => null, (e) => ("kaleHava" in e.tablo ? e.tablo.kaleHava : e.hava));
for (const [q, tb, bek] of [["", { kaide: {} }, false], ["", { kaide: { acik: 1 } }, true], ["", {}, false], ["?kaide=1", { kaide: {} }, true], ["?kaide=1", {}, false], ["?kaide=0", { kaide: { acik: 1 } }, false], ["?kaide=1", { kaide: { acik: 1 }, plakaBoyali: true }, false]]) de(yap(q).acikMi(tb) === bek, `bayrak ${q || "yok"} ${JSON.stringify(tb)}`);
const A = yap("?kaide=1"), var_ = (k) => !!zt[k];
for (const [e, bek] of [[{ tablo: { kaide: {} } }, "kaide"], [{ hava: "gece", tablo: { kaide: {} } }, "kaide_gece"], [{ hava: "gece", tablo: { kaide: { hava: "mor" } } }, "kaide_mor"], [{ hava: "gece", tablo: { kaide: {}, kaleHava: null } }, "kaide"], [{ hava: "bilinmeyen", tablo: { kaide: {} } }, "kaide"], [{ tablo: {} }, null]]) de(A.doku(e, var_) === bek, `doku ${JSON.stringify(e)} -> ${A.doku(e, var_)}`);
const AG = eval(src.match(/\nvar AGIR = (\/.*\/);/)[1]);
for (const [k, v] of Object.entries(zt)) { de(AG.test(k), k + " acilista yukleniyor"); de(fs.existsSync(path.join(K, v)), v + " yok"); }
for (const m of src.slice(src.indexOf("var TABLO = {")).matchAll(/\n  (harita_\w+): \{([^]*?)\n  \},/g)) { const kd = m[2].match(/\n    kaide: \{([^}]*)\}/); if (!kd) continue; de(!/plakaBoyali: true/.test(m[2]), m[1] + ": boyali plakali haritada kaide satiri"); de(!/acik: 1/.test(kd[1]) || /^harita_stage(12_tam|99_tam|8_tam|5_donus|15_tam|2_tam|3_tam|4_tam|4_donus|13_tam|13_donus|3_donus|8_donus|16_donus|14_donus|9_donus|11_donus)$/.test(m[1]) /* N337, inceleyen 24 Ara 08:55: bu dordu "takim + kaide ile BAGLA" */, m[1] + ": inceleyen onayi olmadan kaide varsayilan acik"); }
console.log(`n335 kaide testi: ${bulgu} bulgu`); process.exit(bulgu ? 1 : 0);
