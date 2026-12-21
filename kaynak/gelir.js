// N142: gelir kuralları (saf mantık): ana bağlı Başlangıç Paketi teklifi, son direniş koşulu, uzaktan ayar (A/B).
// derle.py bu dosyayı oyuna ekler. İşlevler oyun kaydını parametre alır; yalnız yeni alanlara yazar (teklif, ab).
// Uzaktan ayar BAĞLI DEĞİLDİR: ağ çağrısı yoktur, oyun VARSAYILAN ile çalışır (Kol E canlı olunca uzakAyarUygula çağrılır).
var Gelir = (() => {
  const SAAT = 3600e3,
    VARSAYILAN = { teklifAcik: !0, teklifSaat: 48, sonDirenisSn: 8 },
    // uzaktan gelen değer bu sınırların dışındaysa yok sayılır
    SINIR = { teklifSaat: [24, 72], sonDirenisSn: [0, 15] };
  let uzak = { genel: {}, gruplar: { a: {}, b: {} } };

  const suz = (n) => {
    const s = {};
    for (const [k, v] of Object.entries(n ?? {})) {
      if (k === "teklifAcik" && typeof v === "boolean") s[k] = v;
      else if (SINIR[k] && Number.isFinite(v) && v >= SINIR[k][0] && v <= SINIR[k][1]) s[k] = v;
    }
    return s;
  };
  // biçim: { genel: {...}, gruplar: { a: {...}, b: {...} } }. Her çağrı öncekinin yerine geçer.
  function uzakAyarUygula(n) {
    uzak = { genel: suz(n?.genel), gruplar: { a: suz(n?.gruplar?.a), b: suz(n?.gruplar?.b) } };
    return uzak;
  }
  // A/B grubu: cihazda bir kez çekilir, kayda yazılır (kimlik değildir)
  const abGrup = (kayit, rastgele = Math.random) => (kayit.ab ??= rastgele() < 0.5 ? "a" : "b"),
    ayarlar = (kayit) => ({ ...VARSAYILAN, ...uzak.genel, ...uzak.gruplar[kayit?.ab] });

  // İlk boss zaferinde bir kez başlar. Süre başlarken kayda yazılır: sonradan gelen uzak ayar geri sayımı oynatmaz.
  function teklifBaslat(kayit, simdi, rastgele) {
    if (kayit.teklif || kayit.magaza?.baslangic) return !1;
    abGrup(kayit, rastgele);
    const a = ayarlar(kayit);
    if (!a.teklifAcik) return !1;
    kayit.teklif = { ilkAn: simdi, enGec: simdi, saat: a.teklifSaat, gosterildi: !1, alindi: !1 };
    return !0;
  }
  // kalan süre (ms); teklif hiç başlamadıysa null. Saat geri alınınca süre uzamaz (görülen en geç an tutulur).
  function teklifKalan(kayit, simdi) {
    const t = kayit.teklif;
    if (!t) return null;
    t.enGec = Math.max(t.enGec, simdi);
    return Math.max(0, t.ilkAn + t.saat * SAAT - t.enGec);
  }
  // pencere bir kez açılır
  const teklifBekliyor = (kayit, simdi) => !kayit.magaza?.baslangic && !!kayit.teklif && !kayit.teklif.gosterildi && teklifKalan(kayit, simdi) > 0,
    // teklif başlamadan önce paket mağazada eskisi gibidir; başladıysa yalnız süresi içinde satılır (geri sayım gerçek)
    baslangicSatista = (kayit, simdi) => !kayit.magaza?.baslangic && teklifKalan(kayit, simdi) !== 0;
  // ölçüm: gösterilen teklifin süresi içinde satın alma
  function teklifSatinAlindi(kayit, simdi) {
    if (kayit.teklif?.gosterildi && teklifKalan(kayit, simdi) > 0) kayit.teklif.alindi = !0;
  }

  // Son direniş: kale düşerken savaş başına bir kez. Sıralamaya giren her modda KAPALI (sonsuz rekoru, günlük / haftalık / akın,
  // demir; ileride lig ve sıralı modlar).
  const sonDirenisUygun = ({ zafer, kullanildi, sonsuz, mod, gunluk, etk, sirali }) => !zafer && !kullanildi && !sonsuz && !gunluk && !etk && !sirali && mod !== "demir" && mod !== "lig";

  return { VARSAYILAN, uzakAyarUygula, abGrup, ayarlar, teklifBaslat, teklifKalan, teklifBekliyor, baslangicSatista, teklifSatinAlindi, sonDirenisUygun };
})();
if (typeof module === "object") module.exports = Gelir;
