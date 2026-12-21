// Fermanlar (notlar/tasarim/destan_tasarimi.md §4): bitmiş bölümü tek kural değişikliğiyle yeniden oynama, ayrı mühür.
// Yalnız mantık; OYUNCUYA KAPALI: derle.py bu dosyayı oyuna eklemez, mevcut bölümler etkilenmez. node testleri require eder.
// N140: ödül yalnız mühürdür (hazine/elmas verilmez); ferman bölüm geçilince açılır (seferin bitmesi beklenmez).
// Kayıt: yeni alan kayit.ferman = { v, muhurler: { "<bölüm>": { "<ferman>": yıldız 1..3 } } }. Eski alanlara dokunulmaz.
var Fermanlar = (() => {
  const ACIK = false,
    SURUM = 1,
    SON_BOLUM = 32;
  // etki: savaşta uygulanacak değişiklik (VARSAYILAN'dan fark). Ekran ve savaş kancaları henüz yok.
  const LISTE = [
    { id: "kizilAy", ad: { tr: "Kızıl Ay", en: "Blood Moon" }, aciklama: { tr: "Düşmanlar daha hızlı, altın iki kat.", en: "Faster foes, double gold." }, etki: { dusmanHiz: 1.3, altin: 2 } },
    { id: "kahramansiz", ad: { tr: "Kahramansız Gece", en: "Night Without Heroes" }, aciklama: { tr: "Kahramanın sahaya çıkmaz.", en: "Your hero does not take the field." }, etki: { kahraman: false } },
    { id: "kisaMenzil", ad: { tr: "Yarı Menzil", en: "Half Sight" }, aciklama: { tr: "Kulelerin menzili yarıya iner.", en: "Towers see only half as far." }, etki: { menzil: 0.5 } },
    { id: "tekKule", ad: { tr: "Tek Sancak", en: "One Banner" }, aciklama: { tr: "Yalnız tek tür kule kurulabilir.", en: "Only one kind of tower may be raised." }, etki: { tekKule: true } },
    { id: "sis", ad: { tr: "Sis Çöker", en: "The Mist Falls" }, aciklama: { tr: "Yol sisin altında kalır.", en: "The road lies hidden in mist." }, etki: { sis: true }, gorselGerekli: true },
    { id: "safak", ad: { tr: "Şafağa Kadar Dayan", en: "Hold Until Dawn" }, aciklama: { tr: "Gün doğana dek dayan.", en: "Hold until the sun rises." }, etki: { safak: true }, gorselGerekli: true },
  ];
  const VARSAYILAN = { dusmanHiz: 1, altin: 1, menzil: 1, kahraman: true, tekKule: null, sis: false, safak: false };

  const nesne = (x) => !!x && typeof x === "object" && !Array.isArray(x);
  const bul = (id) => LISTE.find((f) => f.id === id) ?? null;

  function onar(kayit) {
    let f = nesne(kayit.ferman) ? kayit.ferman : (kayit.ferman = {});
    if (!nesne(f.muhurler)) f.muhurler = {};
    for (let b in f.muhurler) {
      if (!nesne(f.muhurler[b])) delete f.muhurler[b];
      else
        for (let id in f.muhurler[b]) {
          let y = Math.round(+f.muhurler[b][id]);
          if (y >= 1) f.muhurler[b][id] = Math.min(3, y);
          else delete f.muhurler[b][id];
        }
    }
    f.v = SURUM;
    return f;
  }

  // yalnız geçilmiş sefer bölümleri (sonsuz ve etkinlik bölümleri hariç)
  const bolumAcik = (kayit, bolum) => Number.isInteger(bolum) && bolum >= 1 && bolum <= SON_BOLUM && (kayit.bestStars?.[bolum] ?? 0) > 0;

  // kuleler: o bölümde kurulabilen [{ id, saldirir, hava }]. Uçan düşman varsa seçilen kule havayı vurabilmeli.
  function tekKuleSec(bolum, kuleler, havaVar) {
    let uygun = (kuleler ?? []).filter((k) => k.saldirir && (!havaVar || k.hava));
    return uygun.length ? uygun[(bolum - 1) % uygun.length].id : null;
  }

  // bolumBilgi: { id, kuleler, havaVar }. Uygulanamıyorsa null.
  function savasAyari(fermanId, bolumBilgi) {
    let f = bul(fermanId);
    if (!f) return null;
    let a = { ...VARSAYILAN, ...f.etki, ferman: f.id };
    if (f.etki.tekKule && !(a.tekKule = tekKuleSec(bolumBilgi.id, bolumBilgi.kuleler, bolumBilgi.havaVar))) return null;
    return a;
  }

  // bölümün Fermanlar sekmesi: her ferman için ad, açıklama, mühür, hazır mı
  function sekme(kayit, bolum, dil) {
    if (!bolumAcik(kayit, bolum)) return [];
    let m = onar(kayit).muhurler[bolum] ?? {};
    return LISTE.map((f) => ({ id: f.id, ad: f.ad[dil] ?? f.ad.tr, aciklama: f.aciklama[dil] ?? f.aciklama.tr, muhur: m[f.id] ?? 0, hazir: !f.gorselGerekli }));
  }

  // ferman zaferini mühürler; daha iyi yıldız yazılır, kötüsü silmez. j() çağrısı arayanındır.
  function muhurle(kayit, bolum, fermanId, sonuc) {
    if (!bul(fermanId) || !bolumAcik(kayit, bolum) || !sonuc?.victory) return null;
    let y = Math.min(3, Math.max(1, Math.round(sonuc.stars) || 1)),
      f = onar(kayit),
      b = (f.muhurler[bolum] ??= {}),
      once = b[fermanId] ?? 0;
    if (y <= once) return { muhur: once, yeni: false, gelisti: false };
    b[fermanId] = y;
    return { muhur: y, yeni: !once, gelisti: once > 0 };
  }

  const toplam = (kayit) => Object.values(onar(kayit).muhurler).reduce((n, b) => n + Object.keys(b).length, 0);

  return { ACIK, LISTE, VARSAYILAN, onar, bolumAcik, tekKuleSec, savasAyari, sekme, muhurle, toplam };
})();
if (typeof module !== "undefined" && module.exports) module.exports = Fermanlar;
