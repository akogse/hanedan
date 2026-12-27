// N142-8 Hanedan rütbesi: toplam gerçek harcamaya göre YALNIZ statü (Bey → Paşa → Sultan). Güç vermez.
// OYUNCUYA KAPALI: derle.py bu dosyayı oyuna KOYMAZ; arayüz yoktur. Eşikler TASLAKTIR (inceleyen onaylar).
// Tutar sent (USD liste fiyatı) olarak tutulur: kur ve bölge fiyatı rütbeyi oynatmaz. Elmasla alınan şey harcama sayılmaz
// (elmas satın alındıysa parası zaten sayılmıştır). Rütbe geri düşmez. Yazılan tek alan: kayit.rutbe.
var Rutbe = (() => {
  const ACIK = !1,
    // renk: isim yanı nişanı, sıralama çerçevesi ve ittifak unvanı için rütbe rengi (görsel gelene kadar veri)
    RUTBELER = [
      { id: "bey", esik: 499, ad: { tr: "Bey", en: "Bey" }, renk: "#b08d57" },
      { id: "pasa", esik: 2999, ad: { tr: "Paşa", en: "Pasha" }, renk: "#8fb4d9" },
      { id: "sultan", esik: 9999, ad: { tr: "Sultan", en: "Sultan" }, renk: "#c2403f" },
    ],
    // oyundaki MAGAZA[k].fiyat.en ile aynı (test eşitliği denetler)
    FIYAT = { baslangic: 299, p1: 499, p2: 999, p3: 1999, p4: 3499, p5: 7999, p6: 14999, reklamsiz: 699, muhur: 499 },
    TOREN_MS = 3000;

  const sayi = (x) => (Number.isFinite(x) && x > 0 ? Math.round(x) : 0);
  function alan(kayit) {
    let r = kayit.rutbe;
    if (!r || typeof r !== "object" || Array.isArray(r)) r = kayit.rutbe = {};
    r.ek = sayi(r.ek);
    if (!Array.isArray(r.islemler)) r.islemler = [];
    if (!Array.isArray(r.gorulen)) r.gorulen = [];
    return r;
  }
  // mağaza paketleri mevcut kayıttan (magaza.alim) okunur: rütbe açıldığında eski harcama da sayılır
  // tek seferlikler bir kez sayılır: geri yükleme aynı ürünü listeye yeniden yazabilir
  const TEK = ["baslangic", "reklamsiz"],
    paketToplami = (kayit) => (kayit.magaza?.alim ?? []).reduce((t, a, i, l) => t + (Object.hasOwn(FIYAT, a?.k) && !(TEK.includes(a.k) && l.findIndex((b) => b?.k === a.k) < i) ? FIYAT[a.k] : 0), 0),
    toplam = (kayit) => paketToplami(kayit) + sayi(kayit.rutbe?.ek);
  // magaza.alim'e girmeyen gerçek para alımları (kozmetik, Sefer Sancağı, üyelik): mağaza onayında, işlem kimliğiyle bir kez.
  // "Satın alımları geri yükle" bunu ÇAĞIRMAZ.
  function harcamaEkle(kayit, usd, islem) {
    if (!islem || !(Number.isFinite(usd) && usd > 0)) return !1;
    const r = alan(kayit);
    if (r.islemler.includes(islem)) return !1;
    r.islemler.push(islem);
    r.ek += Math.round(usd * 100);
    return !0;
  }
  const rutbe = (kayit) => RUTBELER.findLast((x) => toplam(kayit) >= x.esik) ?? null;
  // Rütbe atlama töreni (Taç Giyme benzeri, kısa): görülmemiş en yüksek rütbe; yoksa null
  function toren(kayit, dil = "tr") {
    const x = rutbe(kayit);
    if (!x || kayit.rutbe?.gorulen?.includes(x.id)) return null;
    return { rutbe: x.id, ad: x.ad[dil] ?? x.ad.tr, renk: x.renk, sureMs: TOREN_MS };
  }
  // alttaki rütbeler de görülmüş sayılır: tek alışta iki basamak atlayan geriye dönük tören görmez
  function torenBitti(kayit) {
    const x = rutbe(kayit);
    if (!x) return !1;
    const r = alan(kayit);
    for (const y of RUTBELER) if (y.esik <= x.esik && !r.gorulen.includes(y.id)) r.gorulen.push(y.id);
    return !0;
  }
  return { ACIK, RUTBELER, FIYAT, TOREN_MS, toplam, harcamaEkle, rutbe, toren, torenBitti };
})();
if (typeof module === "object") module.exports = Rutbe;
