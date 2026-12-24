// kaynak/oyun.js içindeki SEFER_DALGA tablosundan sunucunun doğrulama verisini üretir: functions/veri/dalgalar.json
// kullanım: node sunucu/araclar/dalga_cikar.js
const fs = require("fs"), path = require("path");
const kok = path.join(__dirname, "..", "..");
function cikar() {
  const t = fs.readFileSync(path.join(kok, "kaynak", "oyun.js"), "utf8");
  const m = t.match(/\/\/ SEFER-DALGA-BAS[^\n]*\nvar SEFER_DALGA = (\{.*\});?\r?\n\/\/ SEFER-DALGA-SON/);
  if (!m) throw new Error("SEFER_DALGA bulunamadı");
  const d = JSON.parse(m[1]), out = {};
  for (const id in d)
    out[id] = d[id].waves.map((w) => w.groups.map((g) => ({ e: g.enemy, n: g.count, a: g.interval, g: g.delay, ...(g.boss ? { boss: 1 } : {}) })));
  return out;
}
module.exports = cikar;
if (require.main === module) {
  fs.writeFileSync(path.join(__dirname, "..", "functions", "veri", "dalgalar.json"), JSON.stringify(cikar()) + "\n");
  console.log("dalgalar.json yazıldı");
}
