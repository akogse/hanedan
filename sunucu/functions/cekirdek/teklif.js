// Remote Config: günlük teklifler ve etkinlik takvimi (destan_tasarimi.md §13). Şablon sunucu/remoteconfig.template.json.
const { karma } = require("./skor");
const { gunTarih } = require("./zaman");
// Hata listesi döner; boşsa şablon yayınlanabilir.
function denetle(c) {
  const h = [];
  if (!(c?.teklifler?.ucretsiz?.length > 0)) h.push("ücretsiz hediye yok");
  if (!(c?.teklifler?.indirimli?.length >= 2)) h.push("en az 2 indirimli teklif gerekir");
  for (const t of c?.teklifler?.indirimli || []) {
    if (t.eskiFiyat && !t.eskiFiyatSatisTarihi) h.push(t.id + ": üstü çizili fiyat yalnız gerçekten satıldıysa (tarih yok)");
    if (t.sans) h.push(t.id + ": şans kutusu yasak");
  }
  for (const e of c?.etkinlikler || []) {
    if (!/^\d{4}-\d{2}-\d{2}$/.test(e.bas) || !/^\d{4}-\d{2}-\d{2}$/.test(e.son) || e.bas > e.son) h.push(e.id + ": tarih");
  }
  return h;
}
function gununTeklifi(c, ms) {
  const tarih = gunTarih(ms), h = karma("teklif:" + tarih), u = c.teklifler.ucretsiz, i = c.teklifler.indirimli;
  return { tarih, ucretsiz: u[h % u.length], indirimli: [i[h % i.length], i[(h + 1) % i.length]] };
}
const etkinlikler = (c, ms, ulke) => c.etkinlikler.filter((e) => e.bas <= gunTarih(ms) && gunTarih(ms) <= e.son && (!e.ulkeler || e.ulkeler.includes(ulke)));
module.exports = { denetle, gununTeklifi, etkinlikler };
