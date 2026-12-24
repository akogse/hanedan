const S = require("../functions/cekirdek/skor");
// senaryoya uyan dürüst bir zafer özeti ve geçmesi gereken en az gerçek süre
function durustOzet(sen, { kaleCan } = {}) {
  const t = S.DALGALAR[sen.bolum], oldurme = {};
  for (const w of t) for (const g of w) oldurme[g.e] = (oldurme[g.e] || 0) + g.n;
  const sureSn = Math.ceil(t.reduce((s, w) => s + S.dalgaSuresi(w) + 6, 0));
  return { ozet: { dalga: t.length, zafer: true, kaleCan: kaleCan ?? S.kaleTavan(sen.kural), sureSn, oldurme }, gecenMs: Math.ceil((sureSn / S.HIZ_TAVAN) * 1000) + 2000 };
}
module.exports = { durustOzet };
