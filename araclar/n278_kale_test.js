// N278 birim testi + gerileme kilidi: n278KaleOlcek (oyun kodundan alinir) python modeliyle ayni sonucu verir; sonuc >=200, tepe HUD altinda pay >= 8 px,
// kenarlar icinde; TABLO.avlu.kaleMin/kaleMax araligina clamp (kmax ustune cikmaz). Cikis 0 = temiz.  Kullanim: node araclar/n278_kale_test.js
const fs = require("fs"), path = require("path");
const src = fs.readFileSync(path.join(__dirname, "..", "kaynak", "oyun.js"), "utf8");
const i0 = src.indexOf("function n278KaleOlcek"), i1 = i0 + src.slice(i0).search(/\n\}\r?\n/) + 2; // fonksiyonun kendi kapanisi (arkasina eklenen satirlar testi kirmasin)
const n278KaleOlcek = eval("(" + src.slice(i0, i1).trim().replace(/^function n278KaleOlcek/, "function") + ")");
const KF = [0.115, 0.915]; let bulgu = 0;
const EKR = [[1024, 768], [960, 540], [844, 390], [812, 375], [800, 360], [840, 360], [933, 400], [1280, 800], [667, 375], [1050, 450]];
for (const [w, h] of EKR) {
  const H = 1080, W = (1080 * w) / h, z = 0.6, F = { x: 2158.9, y: 327.4 }, vx = F.x - (W - 300) / z, vy = F.y - 420 / z;
  const r = n278KaleOlcek(F, KF, W, H, z, vx, vy, 110, 150, h, 540, 967);
  const tepe = r.tepeEkranY, kenar = ((F.x - vx) * z + (0.9942 - KF[0]) * r.G * z);
  const ok = r.G >= 200 && r.G <= 967 && tepe >= 110 + (8 * H) / h - 0.5 && kenar <= W - (8 * H) / h + 0.5;
  if (!ok) { bulgu++; console.log("BULGU", w + "x" + h, r.G.toFixed(0), r.bagli, tepe.toFixed(1)); }
}
// N299: kale boyu SABIT (kaleG = 1050x450 sinirinda G); kiskac G <= kaleG, ekran siniri kaleG'den kucukse ekran siniri; 4:3 iPad'de kaleG'yi asmaz
{
  const H = 1080, w0 = 1050, h0 = 450, W0 = (H * w0) / h0, z = 0.6, F = { x: 2158.9, y: 327.4 }, vx0 = F.x - (W0 - 300) / z, vy0 = F.y - 420 / z;
  const gS = n278KaleOlcek(F, KF, W0, H, z, vx0, vy0, 110, 150, h0, null, null).G;
  for (const [w, h] of EKR) {
    const W = (H * w) / h, vx = F.x - (W - 300) / z, vy = F.y - 420 / z, r = n278KaleOlcek(F, KF, W, H, z, vx, vy, 110, 150, h, null, gS), r0 = n278KaleOlcek(F, KF, W, H, z, vx, vy, 110, 150, h, null, null);
    if (r.G > gS + 1e-6 || Math.abs(r.G - Math.min(gS, r0.G)) > 1e-6) { bulgu++; console.log("BULGU kaleG kiskaci", w + "x" + h, r.G.toFixed(0), gS.toFixed(0)); }
  }
}
const t = n278KaleOlcek({ x: 100, y: 100 }, KF, 1920, 1080, 1, 0, 0, 110, 150, 1080, null, 600); if (t.G !== Math.max(200, t.G)) bulgu++;
console.log(`n278 kale olcek testi: ${EKR.length} ekran, ${bulgu} bulgu`); process.exit(bulgu ? 1 : 0);
