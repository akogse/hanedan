// ===== SADE ANA EKRAN (30 Ara, kullanıcı onayı): haritada tek büyük iş, dört yer; her yer kart kart açılır =====
// Üstte kim olduğun ve iki kese, altta Pazar · Ordu · Savaşa Gir · Arena · İttifak. Kilitli olan hiç görünmez.
function siradakiBolum() {
  let b = P().bestStars,
    l = ce.filter((e) => e.playable && e.id <= 32 && At(e.id) && (e.era !== 2 || cag2Acik()));
  return l.find((e) => !(b[e.id] > 0)) ?? l.find((e) => (b[e.id] ?? 0) < 3) ?? l.at(-1) ?? ce[0];
}
const ANA_GOLGE = [0, 3, "#000", 6, !1, !0];
function anaYazi(sc, x, y, metin, boy, renk, ox = 0.5, en) {
  return Yazi(sc, x, y, metin, z(boy, renk, "900"), en, ox).setShadow(...ANA_GOLGE);
}
function anaDokun(sc, x, y, W, H, is) {
  return sc.add
    .zone(x, y, W, H)
    .setInteractive({ useHandCursor: !0 })
    .setDepth(66)
    .on("pointerup", () => sc.modal.length || sc.drag?.moved || (V("ui_tik"), is()));
}
function anaUst(sc) {
  let e = P(),
    kenar = Math.max(Be, 30),
    g = sc.add.graphics().setDepth(60),
    px = kenar + 96,
    py = 112,
    tx = px + 104,
    hd = hamiDuzey();
  (g.fillGradientStyle(396060, 396060, 396060, 396060, 0.88, 0.88, 0, 0), g.fillRect(-Ke, 0, at, 190));
  // kahraman portresi altın yuvasında; dokununca Krallığın sayfası
  let kap = sc.add.container(0, 0).setDepth(63),
    pr = Ae(sc, px, py, 62, "kahraman_" + (e.hero || "aldric") + "_portre", 15255674),
    fr = sc.add.image(px, py, "brf_kahraman_yuva_secili");
  (fr.setScale(128 / 0.645 / fr.width), fr.setY(py - (0.521 - 0.5) * fr.displayHeight));
  let ad = anaYazi(sc, tx, py - 24, basHarf(e.kingdom || m("intro.kingdomDefault")), 40, hd === 2 ? "#ffd76a" : hd ? "#bfe0ff" : "#f4dc90", 0, 520),
    yaz = (n) => (hd ? m(hd === 2 ? "mg.naip" : "mg.hami") + " · " : "") + m("guc.kisa", { n: sayiYaz(n) }),
    guc = kralGucu().toplam,
    once = Math.min(e.sonGuc ?? guc, guc),
    gy = anaYazi(sc, tx, py + 24, yaz(once), 32, "#cfe2ff", 0);
  // pencere açılınca hepsi birlikte gizlenir
  kap.add([pr, fr, ad, gy]);
  // yükselen güç sayaçla tırmanır
  if (guc > once) {
    let o = { v: once };
    sc.tweens.add({ targets: o, v: guc, delay: 900, duration: 1400, ease: "Cubic.Out", onUpdate: () => gy.setText(yaz(Math.round(o.v))), onComplete: () => (Ie("seviye_atlama", "muhur", { volume: 0.6 }), sc.tweens.add({ targets: gy, scale: 1.12, yoyo: !0, duration: 160 })) });
  }
  e.sonGuc !== guc && ((e.sonGuc = guc), j());
  let kw = 200 + Math.max(ad.displayWidth, gy.width);
  sc.portreYer = { x: px - 96 + kw / 2, y: py, w: kw, h: 190 };
  anaDokun(sc, sc.portreYer.x, py, kw, 190, () => krallikAc(sc));
  if (e.yeniVaka || e.yeniMektup || hikYeni().length || hikYeni("kamp").length) sc.vakaMuhru = bildirimMuhru(sc, px + 58, py - 54, 24, 1).setDepth(65);
  // sağda ayar, elmas, hazine: simge ve sayı; kese dokununca mağazayı açar
  let x = T - kenar - 56,
    Y = 86;
  (wt(C(sc, x, Y, "ikon_disli", 1), 66).setDepth(64), anaDokun(sc, x, Y, 120, 120, () => sc.settings()));
  x -= 76;
  ((sc.ustPlaka = []), (sc.plakaYazi = []), (sc.keseler = []));
  for (let [i, ik, n] of [
    [1, "ikon_elmas", e.diamonds ?? 0],
    [0, "ikon_hazine", e.treasure ?? 0],
  ]) {
    let sag = x,
      t = anaYazi(sc, sag, Y, sayiYaz(n), 40, "#fff1c8", 1).setDepth(64),
      s = wt(C(sc, 0, Y, ik, 1), 68).setDepth(64),
      yer = (sc.ustPlaka[i] = { x: 0, y: Y, w: 0, h: 84, ix: 0 });
    // sayı büyüyünce simge yazının solunda kalır
    t._sig = () => {
      (s.setX(sag - t.width - 48), (yer.ix = s.x), (yer.w = t.width + 96), (yer.x = sag - yer.w / 2 + 8));
    };
    (t._sig(), sc.keseler.push(t, s), (sc.plakaYazi[i] = t), anaDokun(sc, yer.x, Y, yer.w + 20, 120, () => sc.magaza()));
    x = sag - t.width - 118;
  }
}
// sayıyı değiştir ve simgesini yanında tut
function keseYaz(t, n) {
  t?.active && (t.setText(sayiYaz(n)), t._sig?.());
}
function arenaHazir() {
  return [stHazir() > 0, duelloHak() > 0, bekciAcik() && bekciHak() > 0, gunlukAcik() && !gunlukBitti()].filter(Boolean).length;
}
function pazarHazir(sc) {
  return (sandikDoldu() ? 0 : (reklamKayit().gunSandik ?? 0) < REKLAM.gunIlkCift ? 1 : 0) + (["ors", "okcu", "mahzen"].some((k) => sc.miniHazir(k)) ? 1 : 0);
}
function anaAlt(sc) {
  let e = P(),
    ilk = (e.bestStars[1] ?? 0) > 0,
    itt = ilk && Lig.acik(),
    yy = w - 146,
    // dar ekranda (tablet, katlanır) düğme kısalır ki yanındaki yerlere değmesin
    BW = Math.min(720, T - 2 * Be - 4 * 218),
    ar = (T - 2 * Be - BW) / 4,
    g = sc.add.graphics().setDepth(60);
  (g.fillGradientStyle(396060, 396060, 396060, 396060, 0, 0, 0.92, 0.92), g.fillRect(-Ke, w - 300, at, 300));
  let yer = (cx, ik, ad, is, n) => {
    let ds0 = sc.add.image(cx, 0, "brf_madalyon_kule"),
      zem = Disk(sc, cx, yy, 62);
    (ds0.setScale(132 / 0.72 / ds0.width), ds0.setY(yy - (0.538 - 0.5) * ds0.displayHeight));
    sc.add.container(0, 0, [zem, wt(C(sc, cx, yy - 2, ik, 1), 80), ds0, anaYazi(sc, cx, w - 36, ad, 40, "#f4dc90")]).setDepth(63);
    n > 0 && bildirimMuhru(sc, cx + 54, yy - 52, 26, n).setDepth(65);
    anaDokun(sc, cx, w - 125, 200, 230, is);
    return { x: cx, y: w - 118, w: 180, h: 210 };
  };
  let sol = [Be + ar * 0.62, Be + ar * 1.52],
    sag = [T - Be - ar * 1.52, T - Be - ar * 0.62],
    y = (sc.anaYer = {});
  if (ilk) {
    y.pazar = yer(sol[0], "ikon_hazine", m("ana.pazar"), () => pazarAc(sc), pazarHazir(sc));
    y.ordu = yer(sol[1], "ikon_kalkan", m("ana.ordu"), () => orduAc(sc), canta().filter((q) => q.yeni).length);
    y.arena = yer(itt ? sag[0] : (sag[0] + sag[1]) / 2, "ikon_etkinlik", m("ana.arena"), () => arenaAc(sc), arenaHazir());
    if (itt) y.ittifak = yer(sag[1], "ikon_bayrak", m("itt.sekme"), () => sc.etkinlikler("ittifak"), Ittifak.kay().id ? 0 : 1);
  }
  // ortada tek büyük iş: sıradaki savaş; yarım kalan savaş varsa ona dönüş
  let yarim = e.snapshot && bolumBul(e.snapshot.stageId),
    git = () => {
      if (sc.modal.length || sc.drag?.moved) return;
      if (!yarim) return sc.stagePanel(siradakiBolum());
      let don = () => sc.scene.start("Battle", { stageId: e.snapshot.stageId, resume: e.snapshot });
      sc.arkaHazirsa(don) && don();
    },
    d = F(sc, T / 2, w - 104, BW, 140, "", git, "gold", {}).setDepth(63),
    dy = anaYazi(sc, T / 2, w - 106, basHarf(m(yarim ? "ana.don" : "ana.savas")), 58, "#fff1c8", 0.5, BW * 0.62).setDepth(64);
  y.savas = { x: T / 2, y: w - 104, w: BW, h: 140 };
  sc.tweens.add({ targets: [d, dy], scale: 1.025, duration: 1000, yoyo: !0, repeat: -1, ease: "Sine.InOut" });
  if (yarim) {
    let b = anaYazi(sc, T / 2, w - 206, m("ana.yarim", { ad: m(yarim.nameKey), n: e.snapshot.wave + 1 }), 34, "#e9e1cc", 0.5, BW).setDepth(64),
      v = ds(sc, T / 2 + b.displayWidth / 2 + 62, w - 206, () => ((e.snapshot = null), j(), sc.scene.restart()), 68).setDepth(66);
    b.setX(T / 2 - 20);
    void v;
  }
}
// --- kart sayfası: her kart tek resim, ad, bir cümle, bir durum, bir düğme ---
// ek: kartların altındaki serit { boy, ciz(t, y) }
function kartSayfa(sc, baslik, kartlar, ek) {
  let gor = [...new Set(kartlar.flatMap((k) => [k.g, k.on].filter(Boolean)))];
  sc.agirYeni = gor.filter((k) => AGIR.test(k));
  sc.openModal(() => {
    let t = sc.add.container(0, 0);
    ((t.tamEkran = !0), (t.ustGizle = !0));
    t.add((t.zeminR = sc.add.rectangle(-Ke, 0, at, w, 0x060b1c, 0.88).setOrigin(0).setInteractive()));
    PENCERE_BASLIK = baslik;
    t.add(anaYazi(sc, T / 2, 86, basHarf(baslik), 66, "#f4dc90"));
    let n = kartlar.length,
      ARA = 36,
      sigan = T - 2 * Be - 100,
      iki = (sigan - (n - 1) * ARA) / n < 330,
      sut = iki ? Math.ceil(n / 2) : n,
      KW = Math.min(540, (sigan - (sut - 1) * ARA) / sut),
      PAY = ek ? ek.boy + 24 : 0,
      KH = iki ? (w - 170 - 24 - ARA - PAY) / 2 : Math.min(780, w - 210 - PAY),
      // iki sıralı (dar ekran) kartta düğme yok, kartın kendisi düğme: resme yer kalır
      IH = KH - 12 - (iki ? 226 : 316),
      IW = KW - 24;
    kartlar.forEach((k, i) => {
      let sira = Math.floor(i / sut),
        busira = sira ? n - sut : sut,
        x = T / 2 + ((i % sut) - (busira - 1) / 2) * (KW + ARA),
        y = iki ? 160 + KH / 2 + sira * (KH + ARA) : 160 + (w - 180 - PAY) / 2,
        c = sc.add.container(x, y);
      t.add(c);
      c.add(Zemin(sc, 0, 0, KW - 20, KH - 20));
      // sayfa dokunuşta hemen açılır; resim hazır değilse gelince belirir
      let resim = (yavas) => {
        let im = sc.add.image(0, -KH / 2 + 12 + IH / 2, k.g),
          o = k.nesne ? Math.min((IW * 0.86) / im.width, (IH * 0.9) / im.height) : Math.max(IW / im.width, IH / im.height);
        im.setScale(o);
        if (k.nesne) {
          if (M("z_isik")) c.addAt(sc.add.image(0, im.y, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(10479871).setAlpha(0.55).setDisplaySize(IH * 1.1, IH * 1.1), 1);
        } else {
          // resmin asıl konusu kartın ortasına gelir (k.odak: resmin genişliğinin kesri)
          let gw = IW / o,
            gh = IH / o,
            cx = Phaser.Math.Clamp((k.odak ?? 0.5) * im.width - gw / 2, 0, im.width - gw),
            cy = Phaser.Math.Clamp((k.odakY ?? 0.5) * im.height - gh / 2, 0, im.height - gh);
          (im.setCrop(cx, cy, gw, gh), im.setX((im.width / 2 - cx - gw / 2) * o), im.setY(im.y + (im.height / 2 - cy - gh / 2) * o));
        }
        (k.kilit && im.setTint(0x59606e), c.addAt(im, k.nesne && M("z_isik") ? 2 : 1));
        // sahnenin önünde duran asıl nesne (örs, hedef, sandık)
        if (k.on) {
          let on = sc.add.image(0, -KH / 2 + 12 + IH * 0.58, k.on);
          c.addAt(on.setScale(Math.min((IW * 0.66) / on.width, (IH * 0.6) / on.height)), 2);
        }
        yavas && (im.setAlpha(0), sc.tweens.add({ targets: im, alpha: 1, duration: 220 }));
      };
      [k.g, k.on].every((q) => !q || sc.textures.exists(q)) ? resim() : sayfaIste(sc, [k.g, k.on].filter(Boolean), () => (c.active ? resim(!0) : !sc.agirAcik?.includes(k.g) && AGIR.test(k.g) && sayfaBirak(sc, [k.g])));
      let cer = sc.add.nineslice(0, 0, "panel_kucuk", void 0, KW / 0.42, KH / 0.42, 154, 154, 154, 154).setScale(0.42),
        ust = -KH / 2 + 12 + IH;
      c.add(cer);
      c.add(anaYazi(sc, 0, ust + 44, k.ad, 44, k.kilit ? "#a8a08e" : "#f4dc90", 0.5, KW - 116));
      c.add(anaYazi(sc, 0, ust + 98, k.alt, 32, "#e9e1cc", 0.5, KW - 128));
      let durum = anaYazi(sc, 0, ust + 146, k.kilit || k.durum || "", 32, k.kilit ? "#ffb98a" : "#9fd0ff", 0.5, KW - 116);
      c.add(durum);
      // ödül satırı: her ödül kendi simgesiyle, kartın ortasında
      if (k.odul && !k.kilit) {
        durum.setVisible(!1);
        let og = k.odul.map(([ik, yz]) => [wt(C(sc, 0, ust + 146, ik, 1).setOrigin(0.5), 46), anaYazi(sc, 0, ust + 146, yz, 34, "#ffd27a", 0)]),
          gen = og.reduce((a, [, y]) => a + 58 + y.displayWidth, 26 * (og.length - 1)),
          ol = Math.min(1, (KW - 96) / gen),
          x = (-gen * ol) / 2;
        for (let [i, y] of og) (i.setScale(i.scale * ol).setX(x + 23 * ol), y.setScale(y.scale * ol).setX(x + 58 * ol), (x += 84 * ol + y.displayWidth), c.add([i, y]));
      }
      let bas = async () => {
        if (k.kilit || k.neden) return sc.toast(k.kilit || k.neden);
        V("ui_tik");
        k.yerinde ? await k.git(c, durum) : (sc.closeModal(), k.git());
      };
      let kz = sc.add.zone(0, iki ? 0 : -70, KW, iki ? KH : KH - 150).setInteractive({ useHandCursor: !0 });
      (kz.on("pointerup", bas), c.add(kz));
      iki || c.add(F(sc, 0, KH / 2 - 82, KW - 120, 88, k.kilit ? m("common.locked") : (k.dugme ?? m("ana.gir")), bas, k.kilit || k.sonuk ? "stone" : "gold", {}));
      !k.kilit && k.n > 0 && c.add(bildirimMuhru(sc, KW / 2 - 42, -KH / 2 + 42, 26, k.n));
    });
    ek?.ciz(t, w - 20 - ek.boy / 2);
    return [t, ds(sc, T - Math.max(Be, 30) - 56, 86, () => sc.closeModal(), 96)];
  });
}
function arenaAc(sc) {
  let bk = bekciHak(),
    s16 = sonsuzAcik(),
    gA = gunlukAcik();
  kartSayfa(sc, m("ana.arena"), [
    { g: "du_afis", ad: m("du.ad"), alt: m("ana.duello"), durum: m("ana.hak", { n: duelloHak() }), kilit: bekciAcik() ? null : m("bk.kilit"), n: duelloHak(), git: () => sc.etkinlikler("duello") },
    { g: "bk_afis", odak: 0.62, ad: m("bk.sekme"), alt: m("ana.vorgath"), durum: m("ana.hak", { n: bk }), kilit: bekciAcik() ? null : m("bk.kilit"), n: bk, git: () => sc.etkinlikler("bekci") },
    ...(Lig.acik() ? [{ g: "itt_savas", odakY: 0.6, ad: m("ana.ittSavas"), alt: m("ana.itt"), durum: m(Ittifak.kay().id ? "ana.acik" : "ana.ittYok"), git: () => sc.etkinlikler("ittifak") }] : []),
    { g: "son_sahne", ad: m("ana.sonKale"), alt: m("ana.sonKaleD"), durum: m("map.endlessRecord", { n: P().sonsuzRekor ?? 0 }), kilit: s16 ? null : m("map.endlessLocked"), git: () => sc.stagePanel(SONSUZ) },
    { g: "etk_gunun", ad: m("ana.sefer"), alt: m("ana.seferD"), durum: gA ? m(gunlukBitti() ? "daily.done" : "ana.hazir") : "", kilit: gA ? null : m("daily.locked"), n: gA && !gunlukBitti() ? 1 : 0, git: () => sc.etkinlikler("sefer") },
  ], { boy: 130, ciz: (t, y) => stArenaSerit(sc, t, y) });
}
// Günün Savaşı: günlük, haftalık ve akın; Arena'yla aynı kart sayfası
function seferAc(sc) {
  let g0 = gunluk(),
    hf = haftalik(),
    ak = akin(),
    kn = (k) => m("daily.k." + k),
    od = (h, e) => [["ikon_hazine", sayiYaz(hzOdul(h))], ["ikon_elmas", String(e)]],
    st = (b, ek) => sc.stagePanel({ ...ce.find((q) => q.id === b), ...ek });
  kartSayfa(sc, m("ana.sefer"), [
    { g: "etk_gunun", ad: m("daily.kisa"), alt: kn(g0.kural), odul: od(40, ELMAS.gunluk), kilit: gunlukAcik() ? null : m("daily.locked"), sonuk: gunlukBitti(), n: gunlukAcik() && !gunlukBitti() ? 1 : 0, dugme: m(gunlukBitti() ? "etk.yarin" : "etk.basla"), neden: gunlukBitti() ? m("daily.done") : null, git: () => st(g0.bolum, { gunluk: g0.kural, etk: "gunluk", kurallar: [g0.kural] }) },
    { g: "etk_haftalik", ad: m("weekly.title"), alt: hf.kurallar.map(kn).join(" + "), odul: od(150, ELMAS.haftalik), kilit: haftalikAcik() ? null : m("weekly.locked"), sonuk: haftalikBitti(), n: haftalikAcik() && !haftalikBitti() ? 1 : 0, dugme: haftalikBitti() ? m("weekly.kalan", { n: haftaKalanGun() }) : m("etk.basla"), neden: haftalikBitti() ? m("weekly.done", { n: haftaKalanGun() }) : null, git: () => st(hf.bolum, { gunluk: hf.kurallar[0], etk: "haftalik", kurallar: hf.kurallar }) },
    { g: "etk_akin", ad: m("akin.title"), alt: akinBitti() ? m("akin.done", { t: sureYaz(akinKalanDk()) }) : m("akin.kalan", { t: sureYaz(akinKalanDk()) }), odul: od(30, ELMAS.akin), kilit: akinAcik() ? null : m("akin.locked"), sonuk: akinBitti(), n: akinAcik() && !akinBitti() ? 1 : 0, dugme: m(akinBitti() ? "st.bekle" : "etk.basla"), neden: akinBitti() ? m("akin.done", { t: sureYaz(akinKalanDk()) }) : null, git: () => st(ak.bolum, { gunluk: "akin", etk: "akin", kurallar: ["akin"], waves: akinDalgalari(ce.find((q) => q.id === ak.bolum).waves), bossName: null }) },
  ]);
}
// Talimler: her mini oyun kendi sahnesinin resmiyle
function talimAc(sc) {
  kartSayfa(sc, m("etk.sekme.mini"), [
    ["ors", "miniOrs", [["ganimet_toz", m("etk.ors.odul")]], "mini_ors_ors", 0.86],
    ["okcu", "miniOkcu", [["ikon_hazine", m("etk.okcu.odul")]], "mini_okcu_hedef", 0.3],
    ["mahzen", "miniMahzen", [["ikon_hazine", m("etk.okcu.odul")], ["ikon_elmas", m("etk.mahzen.elmas")]], "basarim_zengin", 0.14],
  ].map(([k, is, odul, on, odak]) => {
    let hz = sc.miniHazir(k);
    return { g: "mini_" + k + "_arka", on, odak, ad: m("etk." + k), alt: m("etk." + k + ".d2"), odul, sonuk: !hz, n: hz ? 1 : 0, dugme: m(hz ? "etk.oyna" : "etk.yarin"), neden: hz ? null : m("etk.yarin"), git: () => sc[is]() };
  }));
}
function orduAc(sc) {
  let puan = Math.max(0, tacPuan() - tacHarcanan()),
    yeni = canta().filter((q) => q.yeni).length;
  kartSayfa(sc, m("ana.ordu"), [
    { g: "vaka_05", odak: 0.3, ad: m("ana.kahramanlar"), alt: m("ana.kahD"), durum: m("ana.kahN", { n: vt.filter(kahramanAcik).length, t: vt.length }), dugme: m("ana.ac"), git: () => sc.heroPanel() },
    { g: "tac_agaci_arka", odak: 0.52, ad: m("map.crownTree"), alt: m("ana.tacD"), durum: m("ana.puan", { n: puan }), dugme: m("ana.ac"), git: () => sc.tacAgaci() },
    { g: "canta_ikon", nesne: !0, ad: m("gan.canta"), alt: m("ana.cantaD"), durum: m("ana.esya", { n: canta().length }), n: yeni, dugme: m("ana.ac"), git: () => sc.cantaPanel() },
  ]);
}
function krallikAc(sc) {
  let kamp = hikYeni("kamp").length,
    vakaYeni = P().yeniVaka || P().yeniMektup || hikYeni().length;
  kartSayfa(sc, basHarf(P().kingdom || m("intro.kingdomDefault")), [
    { g: "perde_8", odak: 0.82, ad: m("guc.baslik"), alt: m("ana.gucD"), durum: m("guc.kisa", { n: sayiYaz(kralGucu().toplam) }), dugme: m("ana.ac"), git: () => sc.gucPanel() },
    { g: "zafer_afisi", nesne: !0, ad: m("map.glory"), alt: m("ana.sanD"), durum: m("ana.yildiz", { n: bt() }), dugme: m("ana.ac"), git: () => sc.sanSalonu() },
    { g: "perde_1", odak: 0.8, ad: m("map.chronicle"), alt: m("ana.vakaD"), durum: vakaYeni ? m("ana.vakaYeni") : "", n: vakaYeni ? 1 : 0, dugme: m("ana.ac"), git: () => sc.vakayiname() },
    { g: "hk_kamp", odak: 0.5, odakY: 0.6, ad: m("hik.kamp"), alt: m("hik.kampD"), durum: kamp ? m("hik.kampN", { n: kamp }) : "", n: kamp, dugme: m("ana.ac"), git: () => kampAc(sc) },
  ]);
}
function pazarAc(sc) {
  let durum = () => {
      let gn = reklamKayit().gunSandik ?? 0;
      return sandikDoldu() ? m("sandik.yarin") : gn < REKLAM.gunIlkCift ? m("sandik.cift", { n: REKLAM.gunIlkCift - gn }) : m("sandik.buyuk", { n: REKLAM.buyukSandikHer - ((reklamKayit().sandikToplam ?? 0) % REKLAM.buyukSandikHer) });
    },
    mini = ["ors", "okcu", "mahzen"].filter((k) => sc.miniHazir(k)).length,
    mesgul = !1;
  kartSayfa(sc, m("ana.pazar"), [
    { g: "hazinedar_portre", nesne: !0, ad: m("ana.magaza"), alt: m("ana.magazaD"), durum: "", git: () => sc.magaza() },
    {
      g: "haberci_sandigi",
      nesne: !0,
      ad: m("sandik.adK"),
      alt: m("ana.haberciD"),
      durum: durum(),
      dugme: m(habercisiz() ? "reklam.alKisa" : "ana.dinle"),
      yerinde: !0,
      git: async (kart, yazi) => {
        if (mesgul) return;
        if (sandikDoldu()) return sc.toast(m("sandik.yarin"));
        mesgul = !0;
        let ok = await reklamIzle(sc, "sandik");
        mesgul = !1;
        let odul = ok && sandikKazan();
        if (!odul) return;
        yazi.active && yazi.setText(durum());
        // elmaslar karttan yukarı uçar; üst kese pencere kapanınca yeni sayıyı gösterir
        sc.sandikOdul(odul.el, odul.buyuk, { x: kart.active ? kart.x : T / 2, y: kart.active ? kart.y - 120 : w / 2 });
        keseYaz(sc.plakaYazi?.[1], P().diamonds ?? 0);
      },
    },
    { g: "mini_ors_arka", odak: 0.86, ad: m("etk.sekme.mini"), alt: m("ana.talimD"), durum: mini ? m("ana.talimN", { n: mini }) : m("etk.yarin"), n: mini, dugme: m("etk.oyna"), git: () => sc.etkinlikler("mini") },
  ]);
}
// --- savaş öncesi: solda yer ve ne beklediği, sağda komutan, altta iki düğme ---
function brifingBilgi(e) {
  if (e.gunluk) return (e.kurallar ?? [e.gunluk]).map((k) => m("daily.k." + k) + ": " + m("daily.k." + k + ".d"));
  if (e.sonsuz) return [m("map.endlessRecord", { n: P().sonsuzRekor ?? 0 }) + " · " + m("endless.r2")];
  let boss = [...new Set(e.waves.flatMap((q) => q.groups.filter((g) => g.boss).map((g) => g.enemy)))],
    adlar = (l) => l.map((u) => m(Te[u].nameKey)).join(", "),
    yeni = boss.length ? m("ana.komutan", { ad: adlar(boss) }) : e.newTowers.length ? m("ana.yeniKule", { ad: e.newTowers.map((u) => m(oe[u].nameKey)).join(", ") }) : e.newEnemies.length ? m("ana.yeniDusman", { ad: adlar(e.newEnemies) }) : "";
  return [m("map.waves", { n: e.waves.length }) + (yeni ? " · " + yeni : ""), ...(e.hava ? [m("hava." + e.hava + ".d")] : [])];
}
function brifingAc(sc, e) {
  sc._pen = "parsomen";
  sc.openModal(() => {
    let PW = 1840,
      PH = 900,
      t = sc.add.container(T / 2, w / 2 + 6),
      yz = (x, y, q, boy, renk, en) => {
        let o = anaYazi(sc, x, y, q, boy, renk, 0.5, en);
        return (t.add(o), o);
      };
    ((t.ustPay = 18), (t.ustGizle = !0));
    (t.add(pe(sc, 0, 0, PW, PH, m(e.nameKey))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    let LX = -440,
      RX = 440,
      GW = 640,
      GH = 382,
      GY = -122,
      hk = haritaKucuk(e),
      gecti = (P().bestStars[e.id] ?? 0) > 0 && !e.sonsuz && !e.gunluk;
    if (M(hk)) {
      let im = sc.add.image(LX, GY, hk),
        o = Math.max(GW / im.width, GH / im.height);
      (im.setScale(o).setCrop((im.width - GW / o) / 2, (im.height - GH / o) / 2, GW / o, GH / o), t.add(im));
    }
    let cr = sc.add.image(LX, 0, "brf_brifing_harita_cercevesi");
    (cr.setScale(GW / 0.879 / cr.width), cr.setY(GY - (0.509 - 0.5) * cr.displayHeight), t.add(cr));
    // solda, resmin altında bir ya da iki satır bilgi
    sc.secMod = "normal";
    let bilgi = sc.add.container(0, 0);
    t.add(bilgi);
    let bilgiCiz = () => {
      bilgi.removeAll(!0);
      let s = sc.secMod === "normal" ? brifingBilgi(e) : [m("mode." + sc.secMod + ".d", ((y) => ({ a: m("tower." + y[0]), b: m("tower." + y[1]) }))(demirYasak(e.id)))],
        y0 = GY + GH / 2 + 50;
      // uzun satır küçülmez, sarılır; blok harita ile düğme arasında ortalanır
      let yaz = s.slice(0, 2).map((q, i) => anaYazi(sc, LX, 0, q, 34, i ? "#bcd6ff" : "#e9e1cc", 0.5).setWordWrapWidth(780).setAlign("center")),
        top = yaz.reduce((a, q) => a + q.height + 4, -4),
        yy = y0 + Math.max(0, (PH / 2 - 176 - y0 - top) / 2);
      for (let q of yaz) (bilgi.add(q.setOrigin(0.5, 0).setY(yy)), (yy += q.height + 4));
    };
    bilgiCiz();
    // kazanılmış bölümde zorluk seçimi: üç madalyon, seçilinin adı altında
    if (gecti) {
      let mk = sc.add.container(0, 0),
        rz = P().rozetler?.[e.id] ?? {};
      t.add(mk);
      let ciz = () => {
        mk.removeAll(!0);
        ["normal", "kahramanca", "demir"].forEach((k, i) => {
          let x = LX + (i - 1) * 150,
            y = GY - GH / 2 + 74,
            sec = sc.secMod === k,
            zem = Disk(sc, x, y, 46),
            fr = sc.add.image(x, 0, "brf_madalyon_kule");
          mk.add(zem);
          mk.add(wt(sc.add.image(x, y, k === "normal" ? "ikon_kilic" : "rozet_" + k), 62));
          (fr.setScale((sec ? 104 : 96) / 0.72 / fr.width), fr.setY(y - (0.538 - 0.5) * fr.displayHeight), mk.add(fr));
          sec || (fr.setTint(0x8a8a8a), mk.list.at(-2).setTint(0x9a9a9a));
          rz[k] && mk.add(muhur(sc, x + 34, y + 32, 15));
          sec && mk.add(anaYazi(sc, LX, y + 84, m("mode." + k), 36, "#f4dc90", 0.5, 420).setStroke("#05070d", 8));
          let zn = sc.add.zone(x, y, 140, 130).setInteractive({ useHandCursor: !0 });
          (zn.on("pointerup", () => {
            (V("ui_tik"), (sc.secMod = k));
            k === "demir" && tk.sec.includes("sur") && tk.sec.splice(tk.sec.indexOf("sur"), 1);
            (ciz(), bilgiCiz(), tkEtiket());
          }),
            mk.add(zn));
        });
      };
      sc.time.delayedCall(0, () => t.active && ciz());
    }
    // sağda komutan: yalnız ekibine katılmış olanlar
    let d = sc.add.container(0, 0),
      ekip = vt.filter(kahramanAcik);
    t.add(d);
    yz(RX, -PH / 2 + 148, m(ekip.length > 1 ? "ana.komutanSec" : "ana.komutanin"), 42, "#f4dc90", 700);
    let kahCiz = () => {
      d.removeAll(!0);
      let ara = Math.min(300, 760 / ekip.length),
        th = !e.gunluk && ekip.length > 1 ? bolumTehdit(e)?.hero : null;
      ekip.forEach((u, i) => {
        let sec = P().hero === u,
          x = RX + (i - (ekip.length - 1) / 2) * ara,
          y = -112,
          R = (sec ? 92 : 76) * (ekip.length > 3 ? 0.74 : ekip.length > 2 ? 0.92 : 1),
          p = Ae(sc, x, y, R, "kahraman_" + u + "_portre", 15255674),
          f = sc.add.image(x, 0, sec ? "brf_kahraman_yuva_secili" : "brf_kahraman_yuva"),
          o = sec ? [0.645, 0.521] : [0.743, 0.494];
        (f.setScale((R * 2 + 4) / o[0] / f.width), f.setY(y - (o[1] - 0.5) * f.displayHeight));
        sec || (p.setAlpha(0.7), f.setAlpha(0.8));
        d.add([p, f, anaYazi(sc, x, y + 166, m(he[u].nameKey).replace(/^(Sir|Sör) /, "").split(" ")[0], 38, sec ? "#f4dc90" : "#b9b29e", 0.5, ara - 12)]);
        if (u === th) d.add(anaYazi(sc, x, y + 206, m("brf.oneri"), 30, "#9fe0a8", 0.5, ara - 8));
        let zn = sc.add.zone(x, y + 20, ara - 6, 300).setInteractive({ useHandCursor: !0 });
        (zn.on("pointerup", () => {
          if (P().hero === u) return;
          (V("ui_tik"), (P().hero = u), j(), kahCiz());
        }),
          d.add(zn));
      });
      d.add(anaYazi(sc, RX, 152, m(he[P().hero].passiveKey + "K"), 34, "#cfe2ff", 0.5, 760));
    };
    kahCiz();
    // altta solda takviye (ikinci zaferden sonra), sağda savaş
    let tk = { sec: [], bedava: !1 },
      tkD = null,
      tkEtiket = () => tkD?.setLabel(tk.sec.length ? m("ana.takviyeN", { n: tk.sec.length }) : m("ana.takviye"));
    if (!e.sonsuz && (P().bestStars[2] ?? 0) > 0) ((tkD = F(sc, LX, PH / 2 - 118, 460, 96, m("ana.takviye"), () => takviyeAc(sc, t, tk, tkEtiket), "stone", {})), t.add(tkD));
    // karşı saldırı kazanılmadan önce hedef değiştirilebilir
    if (e.tur === "secim" && !e.secimsiz && !gecti && !e.gunluk && !((P().bestStars[e.id] ?? 0) > 0)) {
      let dg = () => (delete P().secim[e.id], j(), seferKur(), sc.closeModal(), sc.scene.restart({ secimAc: e.id }));
      (tkD?.setX(LX - 200), t.add(F(sc, tkD ? LX + 210 : LX, PH / 2 - 118, 360, 96, m("secim.degistir"), dg, "stone", {})));
    }
    let basla = () => {
        let l = takviyeOde(sc, tk);
        l && sc.scene.start("Battle", { stageId: e.id, mod: sc.secMod ?? "normal", gunluk: e.gunluk ?? null, etk: e.etk ?? null, kurallar: e.kurallar ?? null, takviye: l, saatli: e.saatli ?? null });
      },
      sb = F(sc, RX, PH / 2 - 126, 620, 128, m("map.play"), basla, "gold", {});
    (t.add(sb), sc.tweens.add({ targets: sb, scale: 1.03, duration: 900, yoyo: !0, repeat: -1, ease: "Sine.InOut", delay: 400 }));
    t.once("destroy", () => sc.tweens.killTweensOf(sb));
    t.add(ds(sc, ...KapatYer(sc, PW, PH), () => sc.closeModal()));
    return [t];
  });
}
// haberci bir takviyeyi bedava yapar: seçilenlerin en pahalısı
function takviyeBedava(tk) {
  let deger = (k) => (TAKVIYE[k].bedel.diamonds ?? 0) * 4 * HZ + (TAKVIYE[k].bedel.treasure ?? 0);
  return tk.bedava && tk.sec.length ? tk.sec.reduce((a, k) => (deger(k) > deger(a) ? k : a)) : null;
}
function takviyeOde(sc, tk) {
  // seçilen takviyelerin bedeli; önce stok (giriş takviminden), yetmezse savaş başlamaz
  let bd = takviyeBedava(tk),
    sv = P(),
    stok = (sv.tkStok ??= {}),
    stoktan = [],
    hz = 0,
    el = 0;
  for (let k of tk.sec) if (k !== bd) (stok[k] ?? 0) > 0 ? stoktan.push(k) : ((hz += TAKVIYE[k].bedel.treasure ?? 0), (el += TAKVIYE[k].bedel.diamonds ?? 0));
  if ((sv.treasure ?? 0) < hz) return (sc.toast(m("emanet.hazineYok", { n: eksikYaz(hz - (sv.treasure ?? 0)) })), null);
  if ((sv.diamonds ?? 0) < el) return (sc.toast(m("emanet.elmasYok", { n: eksikYaz(el - (sv.diamonds ?? 0)) })), null);
  for (let k of stoktan) stok[k]--;
  ((sv.treasure -= hz), (sv.diamonds -= el), tk.sec.length && istat("takviye", tk.sec.length), j());
  return [...tk.sec];
}
// takviye seçimi: savaş penceresinin üstünde dört kart; kapanınca seçim düğmede yazar
function takviyeAc(sc, ana, tk, bitti) {
  let k = sc.add.container(0, 0),
    ic = sc.add.container(0, 0);
  // aynı pencerenin içi değişir: üst üste iki çerçeve olmaz
  let gizli = ana.list.slice(1).filter((o) => o.visible);
  (gizli.forEach((o) => o.setVisible(!1)), ana.add(k), k.add(sc.add.zone(0, 0, 1840, 900).setInteractive()), k.add(anaYazi(sc, 0, -286, m("tk.baslik"), 48, "#f4dc90")), k.add(ic));
  let ciz = () => {
    ic.removeAll(!0);
    let bd = takviyeBedava(tk),
      KW = 250,
      KH = 274,
      kart = (i, sec, ikon, soluk, ad, etki, bik, bedel, bas) => {
        let x = (i - 1.5) * 330,
          y = -74,
          by = y + KH * 0.235;
        if (sec && M("z_isik")) ic.add(sc.add.image(x, y, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setAlpha(0.7).setDisplaySize(KW * 1.5, KH * 1.3));
        ic.add(sc.add.image(x, y, sec ? "brf_takviye_karti_secili" : "brf_takviye_karti").setDisplaySize(KW, KH));
        ic.add(wt(C(sc, x, y - KH * 0.1, ikon, 1), 126).setAlpha(soluk ? 0.35 : 1));
        ic.add(sc.add.nineslice(x, by, "z_fiyat_plakasi", void 0, (KW * 0.74) / 0.7, 86, 40, 40, 28, 28).setScale(0.7));
        let b = anaYazi(sc, x + (bik ? 20 : 0), by, bedel, 36, "#fff1c8", 0.5, KW * 0.6);
        (ic.add(b), bik && ic.add(wt(C(sc, b.x - b.displayWidth / 2 - 24, by, bik, 1), 40)));
        (ic.add(anaYazi(sc, x, y + KH / 2 + 40, ad, 38, "#f4dc90", 0.5, 310)), ic.add(anaYazi(sc, x, y + KH / 2 + 86, etki, 32, "#e9e1cc", 0.5, 310)));
        let zn = sc.add.zone(x, y + 50, 310, KH + 110).setInteractive({ useHandCursor: !0 });
        (zn.on("pointerup", bas), ic.add(zn));
      };
    ["sandik", "sur", "bomba"].forEach((q, i) => {
      let r = TAKVIYE[q],
        sec = tk.sec.includes(q),
        yasak = q === "sur" && sc.secMod === "demir",
        st = P().tkStok?.[q] ?? 0;
      kart(i, sec, r.ikon, yasak, m("tk." + q + ".ad"), m("tk." + q + ".k"), bd === q || st > 0 ? null : r.bedel.treasure ? "ikon_hazine" : "ikon_elmas", bd === q ? m("tk.hediye") : st > 0 ? m("tk.stok", { n: st }) : sayiYaz(r.bedel.treasure || r.bedel.diamonds), () => {
        if (yasak) return sc.toast(m("tk.demirYok"));
        (V("ui_tik"), sec ? tk.sec.splice(tk.sec.indexOf(q), 1) : tk.sec.push(q), ciz());
      });
    });
    kart(3, tk.bedava, "haberci_mektup", !1, m("tk.haberci"), m("tk.haberci.k"), tk.bedava || habercisiz() ? null : "ikon_oynat", tk.bedava ? m("tk.hediyeHazir") : m(habercisiz() ? "reklam.alKisa" : "tk.izleKisa"), async () => {
      if (tk.bedava) return sc.toast(m("tk.bedavaHazir"));
      V("ui_tik");
      if (await reklamIzle(sc, "takviye")) ((tk.bedava = !0), tk.sec.length || sc.toast(m("tk.bedavaSec")), ic.active && ciz());
    });
  };
  ciz();
  let kapat = () => (V("ui_tik"), k.destroy(), gizli.forEach((o) => o.active && o.setVisible(!0)), bitti());
  k.add(F(sc, 0, 450 - 126, 420, 112, m("common.ok"), kapat, "gold", {}));
}
