// N144 "boş dünya" kuralları (saf). İLKE: gerçek oyuncu gibi görünen sahte kayıt YOKTUR.
// Sıralama / lig / ittifak / sohbet verisindeki her satır ya gercek:true (bir kullanıcıya ait) ya da
// gercek:false + açık tür (golge | efsane | npc) taşır. Sahte sohbet mesajı hiç üretilmez.
const S = require("./skor");
const { duzle } = require("./sohbet");

const KURGU_TURLERI = ["golge", "efsane", "npc"];
const GOLGE_AD = "Gölge Kuşatma";
// Geçit kuralı. -> null | hata. gercekUidler: kullanicilar koleksiyonundaki kimlikler.
function denetle(x, gercekUidler) {
  if (x?.gercek === true) {
    if (x.tur && x.tur !== "oyuncu") return "gerçek kayıtta kurgu türü";
    if (x.uid === undefined && x.sira !== undefined) return null; // görünüm satırı
    return gercekUidler.has(x.uid) ? null : "gerçek işaretli ama kullanıcısı yok";
  }
  if (x?.gercek !== false) return "'gercek' bayrağı yok";
  if (!KURGU_TURLERI.includes(x.tur)) return "kurgu kaydın türü yok";
  if (x.uid !== undefined) return "kurgu kayıtta kullanıcı kimliği";
  if (x.tur === "golge" && (x.isaret !== "gölge" || !/^\d{4}-\d{2}-\d{2}$/.test(x.tarih) || x.ad !== GOLGE_AD)) return "gölge işareti / tarihi eksik";
  if (x.tur === "efsane" && (x.etiket !== "efsane" || x.kurgu !== true || !x.arma)) return "efsane etiketi / arması eksik";
  if (x.tur === "npc" && !x.etiket) return "npc etiketi yok";
  return null;
}

// Gölge satırı: kaydın sahibi görünmez (ad ve kimlik yok), yalnız puan ve tarih.
const golgeSatiri = (g) => ({ gercek: false, tur: "golge", isaret: "gölge", ad: GOLGE_AD, puan: g.puan, t: g.t, tarih: g.tarih });

// Gruba konacak gölgeler: en yeni haftalar önce, kaynak başına en çok bir, ilk gelenin kendisi hariç.
function golgeSec(adaylar, adet, haric, tuz) {
  const sirali = adaylar
    .filter((g) => g.puan > 0 && g.kaynakUid !== haric)
    .sort((a, b) => b.hafta - a.hafta || S.karma(tuz + a.kaynakUid) - S.karma(tuz + b.kaynakUid));
  const gorulen = new Set();
  return sirali.filter((g) => !gorulen.has(g.kaynakUid) && gorulen.add(g.kaynakUid)).slice(0, Math.max(0, adet));
}

// Hikâye hanedanları (notlar/senaryo.md): kurgu hedefler. oran: kusursuz zafer puanına göre.
const EFSANELER = [
  { id: "garrik", ad: "Kızıl Pençe Hanedanı", arma: "kahraman_garrik_portre", oran: 0.45 },
  { id: "iskar", ad: "Iskar'ın Kuzgunları", arma: "kahraman_iskar_portre", oran: 0.65 },
  { id: "varhol", ad: "Varhol Hanedanı", arma: "kahraman_varhol_portre", oran: 0.85 },
  { id: "kemikKral", ad: "Kemik Kral'ın Hanedanı", arma: "kahraman_kemikKral_portre", oran: 1 },
];
const DONEM_KATI = { g: 1, h: 5, a: 20 }; // günlük puan; hafta ~5, ay ~20 kuşatma
const ORTA_BOLUM = 16;
// Kalesi hiç darbe almamış, makul hızda (en hızlının 1.5 katı) bir zaferin puanı: hedefler bu yüzden erişilebilir.
function zaferPuani(bolum, kural) {
  const tablo = S.DALGALAR[bolum], kMax = S.kaleTavan(kural), oldurme = {};
  for (const w of tablo) for (const g of w) oldurme[g.e] = (oldurme[g.e] || 0) + g.n;
  const altSn = tablo.reduce((s, w) => s + S.dalgaSuresi(w), 0), toplam = Object.values(oldurme).reduce((a, b) => a + b, 0);
  return S.puanla(tablo, kMax, { dalga: tablo.length, zafer: true, kaleCan: kMax, sureSn: altSn * 1.5, oldurme }, toplam, altSn);
}
function efsaneler(donem) {
  const gunluk = donem[0] === "g" ? S.gununSenaryosu(Date.parse(donem.slice(2) + "T09:00:00Z")) : null;
  const taban = zaferPuani(gunluk?.bolum ?? ORTA_BOLUM, gunluk?.kural) * DONEM_KATI[donem[0]];
  return EFSANELER.map((e) => ({ gercek: false, tur: "efsane", etiket: "efsane", kurgu: true, id: e.id, ad: e.ad, arma: e.arma, puan: Math.round(taban * e.oran) }));
}

// Hanedan Meclisi: ittifakı olmayan oyuncuya görünen NPC ittifakı. Sohbeti yoktur.
const npc = (id, ad) => ({ gercek: false, tur: "npc", etiket: "hikâye", id, ad });
const MECLIS = {
  ...npc("hanedan_meclisi", "Hanedan Meclisi"),
  uyeler: [npc("aldric", "Sör Aldric"), npc("velmora", "Velmora"), npc("sarya", "Sarya"), npc("thorgar", "Thorgar")],
};
// Haftalık hikâye görevleri. alan: sayaclar/meclis içindeki ölçü (yalnız sunucuda doğrulanmış savaşlardan).
const GOREVLER = [
  { id: "sur", veren: "aldric", alan: "zafer", hedef: 1, odul: { elmas: 30 }, tr: "Kuzey surlarını tut: bir Günün Kuşatması kazan.", en: "Hold the northern wall: win one Daily Siege." },
  { id: "nobet", veren: "sarya", alan: "gun", hedef: 3, odul: { elmas: 30 }, tr: "Kuzgun nöbeti: üç ayrı gün kuşatmaya katıl.", en: "Raven watch: join the siege on three different days." },
  { id: "defter", veren: "velmora", alan: "dalga", hedef: 40, odul: { elmas: 20 }, tr: "Rün defteri: toplam 40 dalga dayan.", en: "The rune ledger: endure 40 waves in total." },
  { id: "ocak", veren: "thorgar", alan: "oldurme", hedef: 400, odul: { elmas: 20 }, tr: "Ocağın isi: toplam 400 düşman devir.", en: "Soot of the forge: fell 400 foes in total." },
];
const bosSayac = (hafta) => ({ hafta, gunler: [], zafer: 0, dalga: 0, oldurme: 0 });
function sayacEkle(eski, hafta, gun, ozet) {
  const s = eski?.hafta === hafta ? eski : bosSayac(hafta);
  return {
    hafta,
    gunler: s.gunler.includes(gun) ? s.gunler : [...s.gunler, gun],
    zafer: s.zafer + (ozet.zafer ? 1 : 0),
    dalga: s.dalga + ozet.dalga,
    oldurme: s.oldurme + Object.values(ozet.oldurme).reduce((a, b) => a + b, 0),
  };
}
const ilerleme = (sayac, g) => (g.alan === "gun" ? sayac.gunler.length : sayac[g.alan]);

// Kurgu adlar oyunculara kapalı: hiçbir oyuncu ya da ittifak "efsane" / "meclis" / "gölge" gibi görünemez.
const AYRILMIS = [MECLIS.ad, GOLGE_AD, "efsane", ...EFSANELER.map((e) => e.ad)].map(duzle);
const ayrilmisAd = (ad) => AYRILMIS.some((a) => duzle(ad).replace(/\s+/g, " ").includes(a));

module.exports = { KURGU_TURLERI, GOLGE_AD, denetle, golgeSatiri, golgeSec, EFSANELER, efsaneler, zaferPuani, MECLIS, GOREVLER, bosSayac, sayacEkle, ilerleme, ayrilmisAd };
