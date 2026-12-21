// Skor doğrulama ve hesabı. İstemci PUAN GÖNDERMEZ; savaş özeti gönderir, puanı sunucu hesaplar.
// SINIR: oyun Math.random kullanır ve girdi kaydı tutmaz; savaş yeniden oynatılamaz. Buradaki denetim
// "bu özet bu senaryoda ve bu sürede mümkün mü" denetimidir; mümkün sınırlar içinde uydurulmuş özeti yakalayamaz.
const DALGALAR = require("../veri/dalgalar.json");
const { gunTarih } = require("./zaman");

const KURALLAR = ["kitlik", "akin", "elit", "cam", "kislasiz", "oksuz", "devler"]; // oyundaki GUNLUK_KURAL
const HIZ_TAVAN = 2 * 0.85; // en yüksek oyun hızı (2x) * OYUN_TEMPO
const PAY = 0.95; // ölçüm/yuvarlama payı
const BOLUNEN = { swampSlime: 2 }; // ölünce ikiye bölünen
const CAGIRAN = ["necromancer", "goblinChief", "alphaWolf", "banditCaptain", "garrik", "iskar", "kemikKral", "varholKomutani", "buzTroluReisi", "kemikDevAta"];
const CAGRI_SN = 8, CAGRI_ADET = 3; // cömert üst sınır: her çağıran 8 sn'de en çok 3 yardımcı
const DENEME_OMRU_MS = 6 * 36e5;

const karma = (s) => [...s].reduce((h, c) => (Math.imul(h, 31) + c.charCodeAt(0)) >>> 0, 0);

// Günün Kuşatması: herkese aynı bölüm + kural + tohum (destan_tasarimi.md §13).
function gununSenaryosu(ms) {
  const tarih = gunTarih(ms), h = karma("hanedan:" + tarih);
  return { tarih, bolum: 5 + (h % 28), kural: KURALLAR[(h >>> 7) % KURALLAR.length], tohum: h };
}

const dalgaSayimi = (w) => w.reduce((n, g) => n + g.n, 0);
const dalgaSuresi = (w) => Math.max(0, ...w.map((g) => g.g + (g.n - 1) * g.a));
const kaleTavan = (kural) => (kural === "cam" ? 5 : 20); // eşit seviye: kahraman/emanet/takviye eki yok

const tamsayi = (x, alt, ust) => Number.isInteger(x) && x >= alt && x <= ust;

// ozet: { dalga, zafer, kaleCan, sureSn (oyun saniyesi), oldurme: {dusman: adet} }
// gecenMs: sunucunun denemeyi verdiği andan bu yana geçen gerçek süre.
function dogrula(senaryo, ozet, gecenMs, dalgalar = DALGALAR) {
  const ret = (neden) => ({ gecerli: false, neden });
  const tablo = dalgalar[senaryo.bolum];
  if (!tablo) return ret("senaryo");
  if (!ozet || typeof ozet !== "object") return ret("ozet");
  const { dalga, zafer, kaleCan, sureSn, oldurme } = ozet;
  if (typeof zafer !== "boolean") return ret("ozet");
  if (!tamsayi(dalga, 0, tablo.length)) return ret("dalga");
  const kMax = kaleTavan(senaryo.kural);
  if (!tamsayi(kaleCan, 0, kMax)) return ret("kale");
  if (zafer !== kaleCan > 0 || (zafer && dalga !== tablo.length)) return ret("sonuc");
  if (!Number.isFinite(sureSn) || sureSn < 0) return ret("sure");
  if (!oldurme || typeof oldurme !== "object" || Array.isArray(oldurme)) return ret("oldurme");
  if (gecenMs > DENEME_OMRU_MS) return ret("suresi_gecmis");
  // bir sonraki dalga ancak öncekinin doğuşu bitince çağrılabilir
  const altSn = tablo.slice(0, Math.max(0, zafer ? dalga : dalga - 1)).reduce((s, w) => s + dalgaSuresi(w), 0);
  if (sureSn < altSn * PAY) return ret("cok_hizli");
  if (gecenMs < (sureSn / HIZ_TAVAN) * 1000 * PAY) return ret("saat");
  const acik = tablo.slice(0, Math.min(tablo.length, dalga + 1));
  const dogan = {};
  for (const w of acik) for (const g of w) dogan[g.e] = (dogan[g.e] || 0) + g.n;
  const cagiran = CAGIRAN.reduce((n, e) => n + (dogan[e] || 0), 0);
  let ekPay = cagiran * CAGRI_ADET * Math.ceil(sureSn / CAGRI_SN);
  for (const e in BOLUNEN) ekPay += (dogan[e] || 0) * BOLUNEN[e];
  let toplam = 0, tablodan = 0, fazla = 0;
  for (const [e, n] of Object.entries(oldurme)) {
    if (!tamsayi(n, 0, 100000)) return ret("oldurme");
    toplam += n;
    const s = dogan[e] || 0;
    tablodan += Math.min(n, s);
    fazla += Math.max(0, n - s);
  }
  if (fazla > ekPay) return ret("fazla_oldurme");
  // zaferde doğan her düşman ya öldürülmüştür ya da kaleden can götürmüştür
  if (zafer) {
    const hepsi = acik.reduce((s, w) => s + dalgaSayimi(w), 0);
    if (tablodan < hepsi - (kMax - kaleCan)) return ret("eksik_oldurme");
  }
  // inceleme işareti (ret değil): kusursuz ve neredeyse en hızlı sonuç
  const supheli = zafer && kaleCan === kMax && sureSn < altSn * 1.05;
  return { gecerli: true, puan: puanla(tablo, kMax, ozet, toplam, altSn), supheli };
}

function puanla(tablo, kMax, { dalga, zafer, kaleCan, sureSn, oldurme }, toplam, altSn) {
  const bosslar = new Set(tablo.flat().filter((g) => g.boss).map((g) => g.e));
  let p = dalga * 1000 + toplam * 10;
  for (const [e, n] of Object.entries(oldurme)) if (bosslar.has(e) && n > 0) p += 500;
  if (zafer) p += 5000 + Math.round((kaleCan / kMax) * 4000) + Math.max(0, Math.round((altSn * 3 - sureSn) * 5));
  return p;
}

module.exports = { KURALLAR, HIZ_TAVAN, DENEME_OMRU_MS, DALGALAR, gununSenaryosu, dogrula, puanla, dalgaSuresi, dalgaSayimi, kaleTavan, karma };
