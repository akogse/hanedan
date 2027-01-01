// ARAYÜZ TAKIMI (N134-2). Ekranda yazı yalnız bu dosyadaki bileşenlerle kurulur:
//   Panel (pencere + başlık kurdelesi), Kurdele (sabit sanat, yazı şeritte), Plaka (içerik kadar görsel kutu),
//   Kutu (yazı bloğu), Dugme / MenuDugme / SesAnahtari, Muhur / BildirimMuhru, UcanSayi (tek uçan yazı istisnası).
// İç yuvalar YUVALAR'dan gelir (derle.py, araclar/yuvalar.json'u gömer; geçit aynı dosyayla denetler).
// Renk, kalınlık, kontur burada rol olarak tanımlıdır; N117 rol boyaması (yaziRol) her yazıya kendiliğinden uygulanır.
// Bileşen dışı add.text sayısı artamaz (araclar/gerileme.py: arayuz_mandal).
// px: sabit boy; px yoksa boy çağrıdan gelir ve z() ile aynı okuma tabanından geçer. dd: başlık ailesi.
const ARAYUZ_ROL = {
  panelBaslik: { px: 44, agirlik: "700", renk: "#d9b25a", kontur: ["#3a2206", 4], harf: 2.5, golge: [0, 3, "#000000", 6, !1, !0] },
  afis: { dd: !0, px: 44, agirlik: "700", renk: "#ffe6a0", kontur: ["#1a1206", 6], harf: 3, golge: [0, 3, "#000", 8, !1, !0] },
  uyariBaslik: { dd: !0, px: 44, agirlik: "900", renk: "#ff9a6a", kontur: ["#1a0804", 6], harf: 2 },
  sayac: { dd: !0, px: 48, agirlik: "900", renk: "#f4dc90" },
  govde: { agirlik: "700", renk: "#f1e7cd" },
  eposta: { agirlik: "700", renk: "#e9d9ae" },
  soluk: { agirlik: "700", renk: "#b9b29e" },
  bilgi: { agirlik: "800", renk: "#9fd0ff" },
  deger: { agirlik: "800", renk: "#f4dc90" },
  eksik: { agirlik: "800", renk: "#c98a7a" },
  bolum: { agirlik: "900", renk: "#c9a24a", harf: 3 },
  oge: { agirlik: "900", renk: "#f2e6c8" },
  murekkep: { agirlik: "800", renk: "#3b2412" },
  krem: { agirlik: "800", renk: "#e9e1cc" },
  rapor: { agirlik: "900", renk: "#e9e1cc", kontur: ["#05070d", 4] },
  raporSon: { agirlik: "900", renk: "#ffd27a", kontur: ["#05070d", 4] },
  oneri: { agirlik: "900", renk: "#9fd0ff", kontur: ["#05070d", 4] },
  aliskanlik: { agirlik: "800", renk: "#e9d49a", kontur: ["#05070d", 4] },
  // harita ve üst çubuk (renk ve kalınlık burada; aralık/gölge/kontur yerine göre)
  baslikAltin: { px: 39, agirlik: "700", renk: "#f4dc90" },
  cagBaslik: { px: 56, agirlik: "700", renk: "#e8dcc0" },
  sisBaslik: { px: 39, agirlik: "700", renk: "#e8d3a2" },
  sisSayi: { agirlik: "700", renk: "#e8c87a", kontur: ["#1c140e", 3] },
  parsomenBaslik: { px: 39, agirlik: "700", renk: "#2a1d12" },
  dugumNo: { px: 44, agirlik: "900", renk: "#ffe9a8" },
  dugumNoDuz: { px: 39, agirlik: "700", renk: "#f1e3c2" },
  dugumAd: { px: 39, agirlik: "700", renk: "#f8e8c0" },
  dugumAdKilit: { px: 39, agirlik: "700", renk: "#c8bca4" },
  soru: { dd: !0, px: 44, agirlik: "900", renk: "#ffd9a0" },
  unlem: { dd: !0, px: 39, agirlik: "900", renk: "#ffe6a0" },
  gucDeger: { agirlik: "900", renk: "#ffe6a0" },
  gucToplam: { px: 60, agirlik: "900", renk: "#ffe6a0", kontur: ["#05070d", 6] },
  gucSatirAd: { agirlik: "800", renk: "#e9e1cc" },
  gucSatirDeger: { agirlik: "900", renk: "#f4dc90", kontur: ["#05070d", 5] },
  unvanBen: { agirlik: "900", renk: "#ffe6a0" },
  unvanBenEsik: { agirlik: "900", renk: "#ffe6a0", kontur: ["#05070d", 5] },
  unvanGecti: { agirlik: "900", renk: "#e9e1cc" },
  unvanGectiEsik: { agirlik: "900", renk: "#e9e1cc", kontur: ["#05070d", 5] },
  unvanKilit: { agirlik: "900", renk: "#8d8676" },
  unvanKilitEsik: { agirlik: "900", renk: "#d6cfb8", kontur: ["#05070d", 5] },
  hedef: { agirlik: "900", renk: "#f2d98a" },
  sayacAltin: { agirlik: "700", renk: "#f4dc90", kontur: ["#1c140e", 3] },
  arti: { px: 44, agirlik: "900", renk: "#f4dc90" },
  sutunMavi: { px: 39, agirlik: "700", renk: "#bfe0ff" },
  sutunKapali: { px: 39, agirlik: "700", renk: "#9c958a" },
  altinParsomen: { agirlik: "800", renk: "#f2d98a" },
  turuncu: { agirlik: "800", renk: "#ffcf7a" },
  kapali: { agirlik: "800", renk: "#8d8676" },
  solukAlt: { agirlik: "800", renk: "#cfc6ae" },
  duyuru: { dd: !0, agirlik: "900", renk: "#ffe6a0", kontur: ["#1a1206", 6] },
  haberBaslik: { agirlik: "900", renk: "#fff1c8" },
  surdur: { agirlik: "800", renk: "#e9dcc0" },
  // brifing ve karşı saldırı seçimi
  degerAltin: { px: 39, agirlik: "700", renk: "#ffe6a0" },
  fildisi: { agirlik: "800", renk: "#f2ead6" },
  odak: { agirlik: "800", renk: "#f2c45a" },
  havaMavi: { agirlik: "800", renk: "#bfe0ff" },
  meydanAcik: { agirlik: "800", renk: "#ffd27a" },
  meydanKilit: { agirlik: "800", renk: "#b9b29e" },
  uyari: { agirlik: "800", renk: "#ff9a7a" },
  kuralUyari: { agirlik: "800", renk: "#ffb49a" },
  madalyonAd: { agirlik: "800", renk: "#e9e1cc" },
  rozetNo: { agirlik: "900", renk: "#f4dc90" },
  kilitNot: { agirlik: "800", renk: "#c9b98f" },
  oneriYesil: { agirlik: "900", renk: "#9fe39a" },
  oneriAltin: { agirlik: "900", renk: "#f4dc90" },
  komutanEtki: { agirlik: "700", renk: "#e9e1cc" },
  bedel: { agirlik: "900", renk: "#fff8e0" },
  takviyeAd: { agirlik: "900", renk: "#f4dc90" },
  takviyeEtki: { agirlik: "700", renk: "#e9e1cc" },
  keseAltin: { agirlik: "900", renk: "#f4dc90" },
  keseElmas: { agirlik: "900", renk: "#9fd0ff" },
  savasYazi: { px: 39, agirlik: "700", renk: "#fff1c8", harf: 3, golge: [0, 3, "#2a0505", 6, !0, !0] },
  havaKart: { px: 39, agirlik: "700", renk: "#cfe2ff" },
};
// yazı bloğu. o: boy (ya da sabit px), sar (satır genişliği), ara (satır arası), hiza, kok [ox, oy], sigdir (en çok genişlik),
// harf (harf aralığı), golge [x, y, renk, bulanık, kontur, dolgu], kontur [renk, kalınlık], italik, ic (iç boşluk)
function Kutu(sc, x, y, metin, rol, o = {}) {
  let r = ARAYUZ_ROL[rol],
    st = { fontFamily: r.dd ? DD : D, fontStyle: (o.italik ? "italic " : "") + r.agirlik, fontSize: (o.px ?? r.px ?? (o.boy <= YAZI_TABAN ? YAZI_TABAN : Math.round(o.boy * YK))) + "px", color: r.renk },
    kontur = o.kontur ?? r.kontur;
  if (kontur) ((st.stroke = kontur[0]), (st.strokeThickness = kontur[1]));
  if (o.ic) st.padding = o.ic;
  if (o.sar) st.wordWrap = { width: o.sar, useAdvancedWrap: !0 };
  if (o.ara !== void 0) st.lineSpacing = o.ara;
  if (o.hiza) st.align = o.hiza;
  let t = sc.add.text(x, y, metin, st);
  if (o.kok) t.setOrigin(o.kok[0], o.kok[1]);
  if (o.harf ?? r.harf) t.setLetterSpacing(o.harf ?? r.harf);
  if (o.golge ?? r.golge) t.setShadow(...(o.golge ?? r.golge));
  if (o.sigdir) sigdir(t, o.sigdir);
  return t;
}
// yazının çizilmeden önceki genişliği (yerleşim hesabı)
function YaziEni(sc, metin, rol, o = {}) {
  let t = Kutu(sc, 0, 0, metin, rol, o),
    en = t.width;
  t.destroy();
  return en;
}
// verilen Phaser yazı stiliyle çizilmeden önceki genişlik (rol dışı eski stiller için ölçüm; N339: serbest add.text yerine bileşen)
function StilEni(sc, metin, stil) {
  let t = sc.add.text(0, -999, metin, stil),
    en = t.width;
  t.destroy();
  return en;
}
// sarılmış bir yazının tek satırdaki genişliği (satır dengeleme)
function TekSatirEni(sc, t) {
  let ham = sc.add.text(0, 0, t.text, { ...t.style.toJSON(), wordWrap: null }),
    en = ham.width;
  ham.destroy();
  return en;
}
// tek satır yazı: dikeyde ortalı; en verilirse sığana dek küçülür (ox: 0 sol, 0.5 orta, 1 sağ)
function Yazi(sc, x, y, metin, stil, en, ox = 0.5) {
  let q = sc.add.text(x, y, metin, stil).setOrigin(ox, 0.5);
  return en ? sigdir(q, en) : q;
}
// 28 Ara: levhanın camı yazının ÜSTÜNDE durur. Cam görseli levhayla aynı ölçüde hazırlandığı için aynı yer, boy ve dilimle
// konur (araclar/altin_yazi/uret.py). Yazı eklendikten sonra çağrılır; kap verilirse kaba, yoksa sahneye aynı derinlikte.
function Cam(sc, levha, kap) {
  let k = "cam_" + levha.texture.key;
  if (!M(k) || !sc.textures.exists(k)) return null;
  let c =
    levha.type === "NineSlice"
      ? sc.add.nineslice(0, 0, k, void 0, levha.width, levha.height, levha.leftWidth, levha.rightWidth, levha.is3Slice ? 0 : levha.topHeight, levha.is3Slice ? 0 : levha.bottomHeight)
      : sc.add.image(0, 0, k);
  c.levha = levha;
  c.uy = () => {
    let k1 = "cam_" + levha.texture.key;
    if (c.texture.key !== k1 && sc.textures.exists(k1)) c.setTexture(k1);
    if (levha.type === "NineSlice") c.setSize(levha.width, levha.height);
    c.setPosition(levha.x, levha.y).setScale(levha.scaleX, levha.scaleY).setOrigin(levha.originX, levha.originY).setVisible(levha.visible);
    return c;
  };
  (c.uy(), c.setDepth(levha.depth));
  (kap ?? levha.parentContainer)?.add(c);
  return c;
}
// sayfa başı: ilk harf iki satır boyunda kızıl mürekkep, metin yanından sarar. Kap döner (yukseklik: kap.yuk); üst kenar y = 0, yatayda ortalı
function basHarfliMetin(sc, metin, stil, W, ara) {
  let kap = sc.add.container(0, 0),
    fs = parseFloat(stil.fontSize),
    ilk = metin[0],
    st = { ...stil, lineSpacing: ara },
    t0 = sc.add.text(0, 0, metin, { ...st, wordWrap: { width: W, useAdvancedWrap: !0 } });
  if (!/\p{Lu}/u.test(ilk) || t0.getWrappedText().length < 5) {
    (t0.setPosition(-W / 2, 0), kap.add(t0), (kap.yuk = t0.height), (kap.metinler = [t0]));
    return kap;
  }
  // satır adımı: aynı tiple iki ve bir satırlık ölçüm farkı
  let olc = sc.add.text(0, 0, "A\nA", st),
    adim = olc.height;
  ((adim -= olc.setText("A").height), olc.destroy());
  // baş harf aynı kalemin kızıl mürekkebiyle (el yazmalarındaki gibi); boyu iki satırın büyük harf yüksekliğine göre
  let bas = { fontFamily: stil.fontFamily, fontStyle: "400", color: "#7a1a12" },
    b = sc.add.text(-W / 2, 0, ilk, { ...bas, fontSize: "100px" }),
    BH = t0.context.measureText("H").actualBoundingBoxAscent || fs * 0.66;
  b.setFontSize((parseFloat(b.style.fontSize) * (adim + BH)) / Math.max(1, b.context.measureText(ilk).actualBoundingBoxAscent));
  let bw = b.width + fs * 0.2,
    kalan = metin.slice(1).trimStart(),
    bitisik = metin[1] !== " ";
  t0.setWordWrapWidth(W - bw, !0).setText(kalan);
  let ust = t0.getWrappedText().slice(0, 2),
    n = ust.join(" ").replace(/\s+/g, " ").length,
    i = 0,
    say = 0,
    duz = (x) => x.replace(/\s+/g, "").length;
  for (; i < kalan.length && say < duz(ust.join("")); i++) if (!/\s/.test(kalan[i])) say++;
  t0.setText(kalan.slice(0, i)).setPosition(-W / 2 + bw - (bitisik ? fs * 0.02 : 0), 0);
  let t1 = sc.add.text(-W / 2, 2 * adim, kalan.slice(i).trimStart(), { ...st, wordWrap: { width: W, useAdvancedWrap: !0 } });
  // baş harfin tepesi ilk satırın büyük harf tepesine, tabanı ikinci satırın tabanına oturur
  let mt = t0.getTextMetrics(),
    mb = b.getTextMetrics();
  b.setY(t0.padding.top + mt.ascent + adim - (b.padding.top + mb.ascent) - (b.style.strokeThickness - (t0.style.strokeThickness || 0)) / 2);
  kap.add([t0, t1, b]);
  ((kap.yuk = 2 * adim + t1.height), (kap.metinler = [t0, t1]));
  return kap;
}
// içerik kadar görsel kutu: yazı görselin iç yuvasında ortalanır, kutu yazıya göre boyanır (enAz altına inmez).
// Yükseklik geçidin ölçtüğü mürekkep kutusundan hesaplanır (satır boşluğu yuvaya sayılmaz). (x, y) görselin ortası.
function Plaka(sc, x, y, gorsel, metin, rol, o = {}) {
  let [x0, y0, x1, y1] = YUVALAR[gorsel][o.yuva ?? 0],
    t = Kutu(sc, 0, 0, metin, rol, { ...o, kok: [0.5, 0.5], hiza: "center" }),
    satir = t.height / t.getWrappedText().length,
    W = o.gen ?? Math.ceil(t.width / (x1 - x0)),
    H = Math.max(o.enAz ?? 0, Math.ceil((t.height - 0.44 * satir) / (y1 - y0)) + 8 + (o.pay ?? 0)),
    c = sc.add.container(x, y);
  let lv = M(gorsel) ? C(sc, 0, 0, gorsel, 1).setDisplaySize(W, H) : null;
  if (lv) c.add(lv);
  t.setPosition(o.dx ?? 0, ((y0 + y1) / 2 - 0.5) * H);
  c.add(t);
  if (lv) Cam(sc, lv, c);
  c.yazi = t;
  c.yuk = H;
  return c;
}
// sanat oranı bozulmayan şerit/afiş: yazı yuvanın düz bandında. o.gen sayı ya da yazı genişliğinden hesap.
// Görsel ve yazı ayrı döner (çağıran aynı kaba ekler; açılış hareketi yalnız görselde olabilir).
function Kurdele(sc, x, y, gorsel, metin, rol, o = {}) {
  let [x0, y0, x1, y1] = YUVALAR[gorsel][o.yuva ?? 0],
    yazi = Kutu(sc, x, 0, metin, rol, { ...o, kok: [0.5, 0.5] }),
    gen = typeof o.gen === "function" ? o.gen(yazi.width) : o.gen,
    im = sc.add.image(x, y, gorsel);
  im.setDisplaySize(gen, typeof o.yuk === "function" ? o.yuk(gen) : (gen * im.height) / im.width);
  yazi.setY(y + ((o.merkez ?? (y0 + y1) / 2) - 0.5) * im.displayHeight + (o.dy ?? 0));
  let enCok = gen * (o.genOran ?? x1 - x0);
  if (yazi.width > enCok) yazi.setScale(enCok / yazi.width);
  return { gorsel: im, yazi };
}
// N164: pencere gölgesi. assets/ui/panel_golge.webp (araclar/paket11a_isle.py: 627x627, alfa = gölge, 9 dilim); ışık sol üstten, gölge sağ-alta.
// Dilim çizgileri kenar profilinin sabit olduğu aralıkta (köşeler tek parça, kenar/orta uzar): her pencere boyunda dikişsiz.
// ic: panel kenarının (gölgenin %50 noktası) görselin dış kenarından uzaklığı [sol, sağ, üst, alt] (görsel pikseli); k: oyun birimi / görsel pikseli.
// Gölge bir kutu ölçüsü değildir: getBounds'a katılmaz (pencere sığdırma / tam ekran denetimi bozulmaz).
const PANEL_GOLGE = { sol: 225, sag: 202, ust: 260, alt: 262, ic: [104.5, 102.5, 185.5, 177], k: 0.26, dx: 3, dy: 6 };
function panelGolge(e, t, s) {
  if (!M("panel_golge") || !e.textures.exists("panel_golge")) return null;
  let g = PANEL_GOLGE,
    k = g.k,
    sol = g.ic[0] * k,
    sag = g.ic[1] * k,
    ust = g.ic[2] * k,
    alt = g.ic[3] * k,
    W = t + sol + sag,
    H = s + ust + alt,
    n = e.add.nineslice(0, 0, "panel_golge", void 0, W / k, H / k, g.sol, g.sag, g.ust, g.alt);
  n.setScale(k).setPosition((sag - sol) / 2 + g.dx, (alt - ust) / 2 + g.dy);
  n.getBounds = void 0;
  n.golge = !0;
  return n;
}
// pencere: panel çerçevesi + (varsa) başlık kurdelesi
// harita pencerelerinin arkasındaki tablo: pencerenin konusuna uyan kitap resmi bütün ekranı kaplar, çerçevenin içinden de hafifçe görünür.
// İleri bölümlerin olayını ele veren tablolar kullanılmaz.
var PENCERE_BASLIK = null;
var PENCERE_TABLO = {
  "mg.baslik": "hk_acilis_2",
  "ana.arena": "vaka_07",
  "ana.pazar": "vaka_04",
  "ana.ordu": "vaka_01",
  "ana.krallik": "vaka_15",
  "ana.ittifak": "vaka_15",
  "teklif.baslik": "hk_acilis_2",
  "ana.ittSavas": "vaka_15",
  "ana.sefer": "vaka_donus_01",
  "ana.kahramanlar": "vaka_01",
  "gan.canta": "vaka_13",
  "gor.baslik": "vaka_13",
  "map.glory": "vaka_08",
  "etk.okcu": "vaka_03",
  "etk.ors": "vaka_13",
  "etk.mahzen": "vaka_11",
  "etk.sekme.mini": "vaka_03",
  "du.ad": "vaka_07",
  "bk.sekme": "vaka_14",
  "guc.baslik": "vaka_15",
  "st.siraBaslik": "vaka_15",
  "secim.baslik": "vaka_02",
  "takvim.baslik": "vaka_15",
  "hesap.baslik": "vaka_06",
  "hesap.secBas": "vaka_06",
  "settings.title": "vaka_06",
};
function pencereTablosu(baslik) {
  for (let k in PENCERE_TABLO) if (m(k) === baslik) return PENCERE_TABLO[k];
  return ["vaka_01", "vaka_04", "vaka_donus_02"][(baslik?.length ?? 0) % 3];
}
function Panel(e, t, s, a, i, r) {
  let n = e.add.container(t, s),
    o = e.add.graphics();
  let cer = us(e, a + 24, i + 24);
  ((cer.pencere = [a, i]), r && (PENCERE_BASLIK = r));
  if ((n.add([o, cer]), r)) {
    if (M("baslik_seridi")) {
      // yazı şeridin mavi kadife bandının ortasında (merkez %61); taç direklerine pay kalsın diye yazı en çok %46
      let k = Kurdele(e, 0, -i / 2 - 10, "baslik_seridi", G(r), "panelBaslik", { gen: (yg) => Math.min(a + 40, Math.max(yg / 0.46, 520)), merkez: 0.613, dy: 1, genOran: 0.46 });
      n.add([k.gorsel, k.yazi]);
    } else n.add(Kutu(e, 0, -i / 2 - 2, G(r), "panelBaslik", { kok: [0.5, 0.5] }));
  }
  return n;
}
// uçan hasar / ödül rakamı: bileşen dışı yazının tek istisnası (havuzlanır, biçimi rakamYaz kurar)
// yalnız rakamdan oluşan uçan sayı: hazır rakam dizgisinden (sayiDizgi) çizilir, yeni doku üretmez
function UcanRakam(sc, dizgi, str, boy) {
  return sc.add.bitmapText(0, 0, dizgi, str, boy).setOrigin(0.5);
}
function UcanSayi(sc) {
  return sc.add.text(0, 0, "", { fontFamily: Gs, fontStyle: "900", fontSize: "39px", color: "#ffffff", stroke: "#2a1d14", strokeThickness: 7 }).setOrigin(0.5);
}
// bildirim: altın çerçeveli kadife şerit (harita ve savaş ortak)
function bildirim(e, x, y, yazi, gen = 1000) {
  let c = e.add.container(x, y),
    t = e.add.text(0, 0, yazi, { ...z(30, "#f1e7cd", "800"), wordWrap: { width: gen, useAdvancedWrap: !0 }, align: "center" }).setOrigin(0.5).setShadow(0, 2, "#000", 4, !1, !0),
    // şeridin iç yüksekliği yazı kadardır; ortası esner, iki ucu resimdeki gibi kalır
    H = (t.height + 26) / 0.5,
    W = t.width + (H * 230) / 115;
  if (e.textures.exists("bildirim_serit")) {
    let o = H / 115;
    c.add(e.add.nineslice(0, 0, "bildirim_serit", void 0, Math.max(300, W / o), 115, 150, 150).setScale(o));
  } else {
    let g = e.add.graphics();
    (g.fillStyle(1840142, 0.92), g.fillRoundedRect(-W / 2, -H / 2, W, H, 16), c.add(g));
  }
  return (c.add(t), c.setSize(W, H), c.setAlpha(0).setScale(0.92), e.tweens.add({ targets: c, alpha: 1, scale: 1, duration: 180, ease: "Back.Out" }), c);
}
function ds(e, t, s, a, i = 92) {
  // kapatma her yerde aynı: altın halkalı yuvarlak düğme içinde ✕ (çapraz kılıç "savaş" gibi okunuyordu)
  if (M("ui_dugme_yuvarlak") || !M("dugme_kapat")) return yd(e, t, s, i / 2.2, "✕", a);
  let r = e.add.container(t, s);
  r.add(e.add.image(0, 0, "dugme_kapat").setDisplaySize(i, i));
  let n = e.add.zone(0, 0, Math.max(i + 20, 120), Math.max(i + 20, 120)).setInteractive({ useHandCursor: !0 });
  return (
    r.add(n),
    n.on("pointerdown", () => e.tweens.add({ targets: r, scale: 0.9, duration: 60 })),
    n.on("pointerout", () => e.tweens.add({ targets: r, scale: 1, duration: 80 })),
    n.on("pointerup", () => {
      (e.tweens.add({ targets: r, scale: 1, duration: 80 }), V("click", { volume: 0.7 }), a());
    }),
    r
  );
}
function yd(e, t, s, a, i, r) {
  // yuvarlak simge düğmesi: koyu lacivert, altın kenar
  let n = e.add.container(t, s),
    o = e.add.circle(0, 4, a, 0, 0.45),
    l = M("ui_dugme_yuvarlak") ? e.add.image(0, 0, "ui_dugme_yuvarlak").setDisplaySize(a * 2.3, a * 2.3) : e.add.circle(0, 0, a, 660528, 0.96).setStrokeStyle(Math.max(3, a * 0.09), 14200904, 1),
    d = (i === "‹" || i === "›") && M("ikon_ok_sol") ? (l.setVisible?.(!1), wt(e.add.image(0, 0, i === "‹" ? "ikon_ok_sol" : "ikon_ok_sag"), a * 2.3)) : i === "✕" && M("dugme_kapat") ? (l.setVisible?.(!1), e.add.image(0, 0, "dugme_kapat").setDisplaySize(a * 2.3, a * 2.3)) : i === "‹" || i === "›" ? (e.add.image(i === "‹" ? -a * 0.06 : a * 0.06, 0, "ikon_oynat").setDisplaySize(a * 0.9, a * 1.05).setFlipX(i === "‹")) : e.add.text(0, -a * 0.06, i, { fontFamily: "Georgia, serif", fontStyle: "700", fontSize: Math.round(a * 1.1) + "px", color: "#f4dc90" }).setOrigin(0.5);
  n.add(M("ui_dugme_yuvarlak") || l.visible ? [o, l, d] : [l, d]);
  l.visible || o.destroy();
  let h = e.add.zone(0, 0, Math.max(a * 2.2, 120), Math.max(a * 2.2, 120)).setInteractive({ useHandCursor: !0 });
  return (
    h.on("pointerdown", () => n.setScale(0.92)),
    h.on("pointerout", () => n.setScale(1)),
    h.on("pointerup", () => (n.setScale(1), V("ui_tik"), r())),
    n.add(h),
    n
  );
}
function ne(e, t, s, a, i, r = 30, n = I.ink) {
  return e.add.text(t, s, a, { ...z(r, n, "700"), wordWrap: { width: i, useAdvancedWrap: !0 }, lineSpacing: 6 });
}
// kılıçlı kızıl savaş düğmesi (brifing ve zafer ekranı ortak)
function savasDugmesi(e, x, y, gen, yazi, cb) {
  if (!M("brf_dugme_savas")) return F(e, x, y, gen * 0.9, 104, yazi, cb, "red", { icon: "ikon_kilic", size: 34 });
  let c = e.add.container(x, y),
    im = e.add.image(0, 0, "brf_dugme_savas");
  im.setScale(gen / im.width);
  let y0 = (0.537 - 0.5) * im.displayHeight,
    t = Kutu(e, 0, y0 + 4, G(yazi), "savasYazi", { kok: [0.5, 0.5] });
  if (t.width > gen * 0.68) t.setScale((gen * 0.68) / t.width);
  let z0 = e.add.zone(0, y0, gen * 0.92, Math.max(116, im.displayHeight * 0.7)).setInteractive({ useHandCursor: !0 });
  (z0.on("pointerdown", () => im.setTint(14737632)), z0.on("pointerout", () => im.clearTint()), z0.on("pointerup", () => (im.clearTint(), V("click", { volume: 0.7 }), cb())));
  return (c.add([im, t]), Cam(e, im, c), c.add(z0), c);
}
// kapat düğmesi: konumu panelin iç yuvasından (çerçeve çizgisinin 24 birim içi); N151-4 / N171
function KapatYer(sc, PW, PH, ox = 0, oy = 0, R = 46) {
  let a = sc.textures.get("panel_kucuk").getSourceImage(),
    i = Math.round(a.width * 0.15),
    t = PW + 24,
    s = PH + 24,
    r = Math.min(0.6, Math.max(0.22, Math.min(t, s) / 7 / i)),
    k = Math.round(a.width * 0.112 * r);
  return [ox + t / 2 - k - 24 - R, oy - s / 2 + k + 24 + R];
}
// eski kısa adlar: çağrı yerleri aynı bileşeni kullanır
const F = Dugme,
  pe = Panel;
// "alındı / tamam" mührü: lacivert zemin, altın halka ve altın işaret (yeşil onay işaretinin yerine)
function muhur(sc, x, y, r = 30) {
  if (M("alindi_muhru")) return sc.add.container(x, y, [wt(sc.add.image(0, 0, "alindi_muhru"), r * 2.3)]);
  let c = sc.add.container(x, y),
    g = sc.add.graphics();
  (g.fillStyle(0, 0.45), g.fillCircle(2, 3, r), g.fillStyle(1250856, 1), g.fillCircle(0, 0, r), g.lineStyle(Math.max(2, r * 0.12), 14200904, 1), g.strokeCircle(0, 0, r), g.lineStyle(1, 16771530, 0.6), g.strokeCircle(0, 0, r * 0.8));
  c.add(g);
  if (M("ikon_tamam")) c.add(sc.add.image(0, 0, "ikon_tamam").setDisplaySize(r * 1.25, r * 1.25));
  return c;
}
// menü düğmesi: düz zemin, ince eskitilmiş altın çerçeve; yazı kullanılabilir iç alana (çerçeve içi) göre ortalanır
// N88: menü düğmeleri oyunun düğme görselleri; basılı hal ölçek + ton (kodla çizilen levha yok)
function menuDugme(e, x, y, yazi, cb, birincil, W = MENU.dugmeG, H = MENU.dugmeY) {
  let c = e.add.container(x, y),
    // taçlı görsellerin gövdesi resmin ortasından aşağıda: yazı gövdeye otursun
    g = e.add.image(0, birincil === !0 ? 0 : -H * 0.08, birincil === "tehlike" ? "dugme_tehlike" : birincil ? "dugme_ana" : "dugme_ikincil").setDisplaySize(W * 1.06, H * (birincil ? 1.22 : 1.36)),
    bas = (b) => (b ? g.setTint(0xbdbdbd) : g.clearTint(), e.tweens.add({ targets: c, scale: b ? 0.97 : 1, duration: b ? 60 : 80 }));
  let t = e.add.text(0, 0, yazi, { fontFamily: MENU.yazi, fontStyle: MENU.dugmeAgirlik, fontSize: MENU.dugmePunto + "px", color: MENU.parsomen }).setOrigin(0.5).setShadow(0, 2, "#000", 4, !1, !0);
  // alt uzantılı harfler (ş, ç, ğ) çerçeveye yaklaşmasın: yazı büyük harf gövdesine göre ortalanır
  let mt = t.getTextMetrics?.();
  if (mt) t.setY((mt.descent - mt.ascent * 0.06) / 2 - 1);
  dugmeYazisi(t, H * 0.76);
  mt = t.getTextMetrics?.();
  if (mt) t.setY((mt.descent - mt.ascent * 0.06) / 2 - 1);
  if (t.width > W - 110) t.setScale((W - 110) / t.width);
  let z0 = e.add.zone(0, 0, W, H + MENU.dugmeArasi - 4).setInteractive({ useHandCursor: !0 });
  (z0.on("pointerdown", () => bas(!0)), z0.on("pointerout", () => bas(!1)), z0.on("pointerup", () => (bas(!1), V("click", { volume: 0.7 }), cb())));
  if (birincil === "tehlike") t.y -= H * 0.11; // tehlike görselinin plakası resmin ortasından yukarıda
  c.yazi = t;
  return (c.add([g, t]), Cam(e, g, c), c.add(z0), c);
}
// N88: okunmamış / yeni işareti tek görsel (bildirim_muhru gelene kadar kızıl mühür); sayı ortada
function bildirimMuhru(sc, x, y, r, sayi) {
  let k = M("bildirim_muhru") ? "bildirim_muhru" : "kizil_muhur_mektup",
    c = sc.add.container(x, y, [wt(C(sc, 0, 0, k, 1), r * 2.4).setOrigin(0.5, k === "bildirim_muhru" ? 0.43 : 0.5)]);
  if (sayi) c.add(sc.add.text(0, 0, String(sayi), z(Math.round(r * 1.25), "#fff4d6", "900")).setOrigin(0.5).setStroke("#3a0a08", 6));
  return c;
}
// can ve ilerleme çubuğu: çerçeve ve dolgu resimden; ortası esner, dolgu sağdan kısalır. (x, y) çubuğun ortası
function Cubuk(sc, x, y, W, H, renk, ters) {
  let o = H / 60,
    c = sc.add.container(x, y),
    IW = W - 96 * o,
    x0 = ters ? IW / 2 : -IW / 2,
    dol = sc.add.image(x0, 0.5 * o, "ui_dolgu_" + renk).setOrigin(ters ? 1 : 0, 0.5);
  c.add([sc.add.nineslice(0, 0, "ui_cubuk_cerceve", void 0, W / o, 60, 60, 60).setScale(o), dol]);
  c.ver = (n) => (dol.setVisible(n > 0.002), dol.setDisplaySize(Math.max(1, IW * Math.min(1, n)), H * 0.46), c);
  c.renk = (k) => (dol.texture.key !== "ui_dolgu_" + k && dol.setTexture("ui_dolgu_" + k), c);
  return ((c.oran = 1), c.ver(1));
}
// liste satırı: oyuncunun kendi satırı ışıklı
function Satir(sc, x, y, W, H, ben) {
  let o = H / 102;
  return sc.add.nineslice(x + W / 2, y, ben ? "ui_satir_ben" : "ui_satir", void 0, W / o, 102, 66, 66).setScale(o);
}
// ses anahtarı: ayar adı üstte, anahtar ortada, durum (Açık / Kapalı) altta daha küçük ve mat
function sesAnahtari(e, x, y, tur) {
  let c = e.add.container(x, y),
    TW = 190,
    TH = (TW * 152) / 400,
    et = e.add.text(0, -TH / 2 - 32, m("settings." + tur), { fontFamily: MENU.yazi, fontStyle: MENU.metinAgirlik, fontSize: MENU.ayarPunto + "px", color: MENU.parsomen }).setOrigin(0.5),
    an = e.add.image(0, 0, "ui_anahtar_acik").setDisplaySize(TW, TH),
    dr = e.add.text(0, TH / 2 + 28, "", { fontFamily: MENU.yazi, fontStyle: MENU.metinAgirlik, fontSize: MENU.durumPunto + "px", color: MENU.durumAcik }).setOrigin(0.5);
  let ciz = () => {
    let on = Ee[tur] > 0;
    an.setTexture(on ? "ui_anahtar_acik" : "ui_anahtar_kapali");
    dr.setText(m(on ? "ayar.acik" : "ayar.kapali")).setColor(on ? MENU.durumAcik : MENU.durumKapali);
  };
  let z0 = e.add.zone(0, 0, Math.max(TW + 50, 230), TH + 120).setInteractive({ useHandCursor: !0 });
  z0.on("pointerup", () => (tur === "haptik" ? ((Ee.haptik = !Ee.haptik), sesKaydet(), Ee.haptik && We("medium")) : sesDegistir(tur), V("ui_tik"), ciz(), e.tweens.add({ targets: an, scale: an.scale * 1.06, duration: 90, yoyo: !0 })));
  (c.add([et, an, dr, z0]), ciz());
  return c;
}
// düğme: levha yazıya göre büyür, yazı küçülmez
function Dugme(e, t, s, a, i, r, n, o = "gold", l = {}) {
  let d = e.add.container(t, s),
    u = !0,
    yuv = a < i * 1.5,
    // taçlı/zambaklı büyük sanat yalnız geniş ana düğmede; küçük düğmede sade plaka (uç süsleri yazıyı ezmesin)
    buyuk = a >= 340 && i >= 84 && a >= i * 3.8,
    sx = 1,
    g = yuv ? e.add.image(0, 0, "dugme_yuvarlak") : e.add.nineslice(0, 0, buyuk ? "dg_ana" : "dg_k_ikincil", void 0, buyuk ? 600 : 260, void 0, buyuk ? 250 : 60, buyuk ? 250 : 60, 0, 0),
    v = (bas) => {
      let [k, ray, orta0] = DG[u ? o : "pasif"] ?? DG.stone;
      if (yuv) {
        let b = Math.max(a, i) * 1.12;
        (g.setDisplaySize(b, b * 1.026), u ? (bas ? g.setTint(0xbdbdbd) : g.clearTint()) : g.setTint(0x6a6a6a));
        return;
      }
      g.setTexture(buyuk ? k : k.replace("dg_", "dg_k_"));
      if (!buyuk) (orta0 = g.height / 2 - 3.5), (ray = g.height - 6);
      let sy = (i * (buyuk ? 1.06 : 1.04)) / ray,
        W = (a * (buyuk ? 1.06 : 1.02)) / sy,
        enAz = buyuk ? 520 : 140;
      sx = sy;
      if (W < enAz) ((sx = (sy * W) / enAz), (W = enAz));
      (g.setSize(W, g.height), g.setScale(sx, sy), g.setPosition(0, -(orta0 - g.height / 2) * sy), bas ? g.setTint(0xbdbdbd) : g.clearTint());
      cam?.uy();
    },
    cam = null;
  (v(!1), d.add(g));
  let E = null,
    iw = 0;
  if (l.icon) {
    E = C(e, 0, 0, l.icon, 1).setOrigin(0.5);
    iw = Math.min(i * 0.56, 56);
    (E.setScale(E.scaleX * (iw / Math.max(E.displayWidth, E.displayHeight))), E.setFlipX?.(!!l.cevir), d.add(E));
  }
  let J = YAZI_TABAN, // N171: dugme_yazisi rolü tek boy (39); düğme levhası yazıya göre büyür, l.size yok sayılır
    B = e.add.text(0, 0, basHarf(r), { fontFamily: D, fontStyle: "600", fontSize: J + "px", color: MENU.parsomen }).setOrigin(0.5).setShadow(0, 2, "#000000", 4, !1, !0),
    orta = () => {
      // ş, ç, ğ gibi alt uzantılar çerçeveye yaklaşmasın: büyük harf gövdesine göre ortala
      let mt = B.getTextMetrics?.();
      if (mt) B.setY(((mt.descent - mt.ascent * 0.06) / 2 - 1) * B.scaleY);
    };
  d.add(B);
  let BOY = dugmeYazisi(B, i * (buyuk ? 0.72 : 0.76), o);
  if (E && B.text) ((iw = Math.min(i * 0.56, BOY * 1.15)), E.setScale(E.scaleX * (iw / Math.max(E.displayWidth, E.displayHeight))));
  let N = e.add.zone(0, 0, Math.max(a + 10, 120), Math.max(i + 14, 120)).setInteractive({ useHandCursor: !0 });
  if (!yuv) cam = Cam(e, g, d);
  (d.add(N),
    (d.zone = N),
    N.on("pointerdown", () => u && (v(!0), e.tweens.add({ targets: d, scale: 0.97, duration: 60 }))),
    N.on("pointerout", () => (v(!1), e.tweens.add({ targets: d, scale: 1, duration: 80 }))),
    N.on("pointerup", () => {
      if ((v(!1), e.tweens.add({ targets: d, scale: 1, duration: 80 }), u)) (V("click", { volume: 0.7 }), n());
    }));
  let ee = () => {
    // yazı levhanın iç alanında kalır (uç süslerine binmez); simge varsa simge + yazı birlikte ortalanır
    let icH = () => (yuv ? a * 0.6 : buyuk ? Math.min(a * 0.62, Math.max(a * 0.52, a * 1.06 - 2 * 188 * sx - 4)) : a - 2 * 28 * sx),
      ek = E ? iw + 10 : 0,
      ic = icH();
    // N105: yazı küçülmez, levha büyür (en çok %40): sığmayan etiket okuma boyunun altına inmesin
    if (!yuv && B.text && B.width + (r === "" ? 0 : ek) > ic) {
      let a1 = a * 1.4;
      while (B.width + ek > ic && a < a1) ((a += 6), v(!1), (ic = icH()));
    }
    (B.setScale(Math.min(1, (ic - (r === "" ? 0 : ek)) / B.width, (i * 0.82) / B.height)), orta(), (d.gen = a));
    if (E) {
      let T2 = B.text ? B.displayWidth + ek : iw;
      ((E.x = -T2 / 2 + iw / 2), (B.x = B.text ? T2 / 2 - B.displayWidth / 2 : 0));
    }
  };
  return (
    ee(),
    (d.setLabel = (E2) => {
      (B.setText(basHarf(E2)), ee());
    }),
    (d.setEnabled = (E2) => {
      if (E2 === u) return;
      ((u = E2), v(!1), B.setColor(E2 ? DUGME_YAZI : "#c6c8ce"), E && (E2 ? E.clearTint() : E.setTint(0x8c8c90)));
    }),
    d
  );
}
const Muhur = muhur,
  BildirimMuhru = bildirimMuhru,
  MenuDugme = menuDugme,
  SesAnahtari = sesAnahtari;
// --- koddan çizim yok: zeminler, kutular, seçim ve gölgeler resimden ---
// boyalı kadife disk (madalyon ve yuvaların içi)
function Disk(sc, x, y, r, kizil) {
  return sc.add.image(x, y, kizil ? "portre_kirmizi" : "portre_mavi").setDisplaySize(r * 2, r * 2);
}
// desenli lacivert kumaş zemin: resmin ortasından kesilir, bozulmadan dolar
function Zemin(sc, x, y, W, H) {
  let im = sc.add.image(x, y, "brf_zemin"),
    o = Math.max(W / im.width, H / im.height);
  return im.setScale(o).setCrop((im.width - W / o) / 2, (im.height - H / o) / 2, W / o, H / o);
}
// ince altın çerçeveli kutu (x, y merkez); ben: ışıklı hâli
function Kare(sc, x, y, W, H, ben, k = 0.5) {
  return sc.add.nineslice(x, y, ben ? "ui_satir_ben" : "ui_satir", void 0, W / k, H / k, 66, 66, 48, 48).setScale(k);
}
// içi boş çerçeve
function Cerceve(sc, x, y, W, H, k = 0.3) {
  return sc.add.nineslice(x, y, "panel_kucuk", void 0, W / k, H / k, 154, 154, 154, 154).setScale(k);
}
// seçili işareti: dört altın köşe
function Secili(sc, x, y, W, H, k = 0.3) {
  return sc.add.nineslice(x, y, "rehber_vurgu", void 0, W / k, H / k, 168, 168, 168, 168).setScale(k);
}
// yumuşak kenarlı yer gölgesi (W x H: gölgenin koyu gövdesi)
function Golge(sc, x, y, W, H, a) {
  return sc.add.image(x, y, "golge_yumusak").setDisplaySize(W * 1.36, H * 1.85).setAlpha(a);
}
