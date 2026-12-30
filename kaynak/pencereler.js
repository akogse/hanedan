// ===== SADE PENCERELER (30 Ara, kullanıcı onayı): kahraman geliştirme ve Krallık Gücü =====
// Kahraman salonda durur; sağda aynı anda tek iş: Güçlendir, Yetenekler, Rünler, Büyüler.
// pencerenin zemini ile altın çerçevesi arasına sahne resmi koyar; resim gelince belirir. alt: resmin alt kenarı çerçeveye oturur
function pencereSahnesi(sc, pan, PW, PH, k) {
  let kur = (yavas) => {
    if (!pan.active) return;
    pan.sahne?.destroy();
    let iw = PW + 24 - 84,
      ih = PH + 24 - 84,
      im = sc.add.image(0, 0, k),
      o = Math.max(iw / im.width, ih / im.height),
      gw = iw / o,
      gh = ih / o,
      cx = (im.width - gw) / 2,
      cy = im.height - gh;
    im.setScale(o).setCrop(cx, cy, gw, gh).setY((im.height / 2 - cy - gh / 2) * o);
    let cer = pan.list.find((q) => q.list);
    (cer.addAt(im, Math.max(1, cer.list.findIndex((q) => q.texture?.key === "brf_zemin") + 1)), (pan.sahne = im));
    yavas && (im.setAlpha(0), sc.tweens.add({ targets: im, alpha: 1, duration: 200 }));
  };
  sc.textures.exists(k) ? kur() : sayfaIste(sc, [k], () => (pan.active ? kur(!0) : sayfaBirak(sc, [k])));
}
// altın çubuk: doluluk 0–1
function altinCubuk(sc, kap, x, y, W, oran) {
  let f = sc.add.image(x, y, "z_xp_cerceve");
  f.setScale(W / f.width);
  let iw = W * 0.859,
    ih = f.displayHeight * 0.413,
    d = sc.add.tileSprite(x - iw / 2, y, Math.max(2, iw * Phaser.Math.Clamp(oran, 0, 1)), ih, "z_xp_dolgu").setOrigin(0, 0.5);
  ((d.tileScaleY = ih / 32), kap.add([d, f]));
}
// fiyat yazılı düğme: yazı, simge ve sayı birlikte ortalı
function bedelDugme(sc, kap, x, y, W, H, yazi, ikon, bedel, is, tur = "gold") {
  let d = F(sc, x, y, W, H, "", is, tur, {}),
    boy = H >= 120 ? 48 : 38,
    a = anaYazi(sc, 0, y - 1, yazi, boy, "#fff1c8", 0),
    i = ikon ? wt(C(sc, 0, y - 1, ikon, 1), boy * 1.15) : null,
    b = bedel === null ? null : anaYazi(sc, 0, y - 1, String(bedel), boy, tur === "gold" ? "#fff1c8" : "#cfe2ff", 0),
    top = a.width + (i ? boy * 1.15 + 22 : 0) + (b ? b.width + 12 : 0),
    k = Math.min(1, (W * 0.7) / top),
    x0 = x - (top * k) / 2;
  a.setScale(k).setX(x0);
  x0 += a.width * k + 22 * k;
  if (i) (i.setScale(i.scale * k).setX(x0 + (boy * 1.15 * k) / 2), (x0 += (boy * 1.15 + 12) * k));
  b?.setScale(k).setX(x0);
  kap.add([d, a, i, b].filter(Boolean));
  return d;
}
// seviyenin içindeki ilerleme (0–1)
function seviyeOrani(xp) {
  let t = 1,
    s = 60,
    a = xp;
  while (a >= s && t < SEVIYE_SON) ((a -= s), t++, (s = Math.round(s * (t > YUMUSAK_SEVIYE ? YUMUSAK_ARTIS : 1.35))));
  return t >= SEVIYE_SON ? 1 : a / s;
}
function kahramanPenceresi(sc, h, sek = 0) {
  let TAM = "kh_tam_" + h,
    gor = ["kahraman_salonu", TAM];
  if (!sc.textures.exists(TAM)) return void sayfaIste(sc, [TAM], () => sc.sys.isActive() && kahramanPenceresi(sc, h, sek));
  sc.agirYeni = [...gor, "run_atolyesi", ...DALLAR.map((d) => "yetenek_kart_" + d)];
  ((sc._ambTur = "toz"), (sc._pen = "tas"));
  sc.openModal(() => {
    let PW = 1760,
      PH = 880,
      t = sc.add.container(T / 2, w / 2 + 10),
      i = he[h],
      pan = pe(sc, 0, 0, PW, PH, m(i.nameKey).replace(/^(Sir|Sör) /, "").split(" ")[0]);
    ((t.ustPay = 18), (t.ustGizle = !0), (t.olcu = [PW + 40, PH / 2 + 104, PH / 2 + 24]));
    (t.add(pan), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    // kahraman salonda, ışığın altındaki kaidede durur
    let kh = sc.add.image(-452, 214, TAM).setOrigin(0.5, 1);
    (kh.setScale(575 / kh.height), t.add(kh));
    let RX = 250,
      ic = sc.add.container(0, 0),
      sekler = ["gucl", "yet", "run", "buyu"].map((k, q) => {
        let b = F(sc, RX - 58 + (q - 1.5) * 240, -PH / 2 + 128, 230, 80, m("kp." + k), () => q === sek || (V("ui_tik"), ciz(q)), "stone", {});
        return (t.add(b), b);
      });
    t.add(ic);
    let ciz = (q = sek) => {
      if (q !== sek || !pan.sahne) pencereSahnesi(sc, pan, PW, PH, q === 2 ? "run_atolyesi" : "kahraman_salonu");
      sek = q;
      kh.setVisible(q !== 2);
      ic.removeAll(!0);
      sekler.forEach((b, n) => b.setAlpha(n === q ? 1 : 0.62).setScale(n === q ? 1.05 : 0.95));
      [gucCiz, yetCiz, runCiz, buyuCiz][q]();
    };
    const yz = (x, y, q, boy, renk, en) => {
      let o = anaYazi(sc, x, y, q, boy, renk, 0.5, en);
      return (ic.add(o), o);
    };
    const gucCiz = () => {
      let sv = P(),
        y = heroYildiz(h),
        xp = sv.heroXp[h] ?? 0,
        lv = Ne(xp),
        EX = egitimXp(lv),
        EG = yuvarlak((40 * HZ * EX) / 50);
      yz(RX, -186, m("kp.seviye", { n: lv }), 58, "#f4dc90", 700);
      altinCubuk(sc, ic, RX, -112, 660, seviyeOrani(xp));
      yz(RX, -52, m("gel.guc", { n: Math.round(heroCarpan(h).guc * 100) }) + " · " + m("kp.sonraki"), 34, "#cfe2ff", 820);
      bedelDugme(sc, ic, RX, 66, 680, 128, m("egit.dugme"), "ikon_hazine", sayiYaz(EG), () => {
        if ((sv.treasure ?? 0) < EG) return void (V("ui_tik"), sc.toast(m("egit.yok") + " (" + sayiYaz(sv.treasure ?? 0) + ")"));
        ((sv.treasure -= EG), (sv.heroXp[h] = xp + EX), j(), odulSesi(sc));
        let lv1 = Ne(sv.heroXp[h]);
        (sc.toast(m("egit.oldu", { n: sayiYaz(EX) }) + (lv1 > lv ? "  ·  " + m("hero.level", { n: lv1 }) + "  ·  " + m("gel.puanGeldi") : "")), sc.plakaYenile(), ciz());
      });
      for (let q = 0; q < 5; q++) ic.add(wt(C(sc, RX + (q - 2) * 86, 172, q < y ? "ikon_yildiz_hud" : "ikon_yildiz_bos", 1), 70).setAlpha(q < y ? 1 : 0.6));
      yz(RX, 226, m(y >= 5 ? "kp.y5" : y >= 3 ? "kp.y3" : "kp.y1"), 32, "#e9e1cc", 820);
      if (y >= 5) return;
      let bd = YILDIZ_BEDEL[y],
        kl = yildizKilidi(y);
      if (kl) return void bedelDugme(sc, ic, RX, 312, 640, 108, m("kp.yildizAl"), "ikon_kilit", m("gel.yildizKilit", { n: kl }), () => (V("ui_tik"), sc.toast(m("gel.yildizKilitli", { y: y + 1, n: kl }))), "stone");
      bedelDugme(sc, ic, RX, 312, 640, 108, m("kp.yildizAl"), "ikon_elmas", sayiYaz(bd), () => {
        if ((sv.diamonds ?? 0) < bd) return void (V("ui_tik"), sc.toast(m("emanet.elmasYok", { n: eksikYaz(bd - (sv.diamonds ?? 0)) })));
        (((sv.heroYildiz ??= {})[h] = y + 1), (sv.diamonds -= bd), j(), Ie("seviye_atlama", "muhur"), sc.toast(m("gel.yildizOldu", { n: y + 1 }) + (y + 1 === 3 ? " · " + m("gel.y3") : y + 1 === 5 ? " · " + m("gel.y5") : "")), sc.plakaYenile(), ciz());
      }, (sv.diamonds ?? 0) >= bd ? "gold" : "stone");
    };
    const yetCiz = () => {
      let sv = P(),
        ag = heroAgac(h),
        pk = agacPuan(h),
        KW = 296,
        KH = 540;
      yz(RX + 34, -212, pk > 0 ? m("kp.puan", { n: pk }) : m("kp.puanYok"), 36, pk > 0 ? "#9fe0a8" : "#cfe2ff", 900);
      DALLAR.forEach((d, q) => {
        let c = sc.add.container(RX + 34 + (q - 1) * 306, 86),
          n = ag[d];
        ic.add(c);
        c.add(sc.add.rectangle(0, 0, KW - 18, KH - 18, 0x0b1430, 1));
        let IW = KW - 22,
          IH = 262,
          koy = () => {
            if (!c.active) return;
            let im = sc.add.image(0, 0, "yetenek_kart_" + d),
              o = IW / im.width,
              gh = IH / o,
              cy = im.height * { saldiri: 0.2, savunma: 0.15, buyu: 0.08 }[d];
            (im.setScale(o).setCrop(0, cy, im.width, gh).setY(-KH / 2 + 11 + IH / 2 + (im.height / 2 - cy - gh / 2) * o), c.addAt(im, 1));
          };
        sc.textures.exists("yetenek_kart_" + d) ? koy() : sayfaIste(sc, ["yetenek_kart_" + d], koy);
        c.add(sc.add.nineslice(0, 0, "panel_kucuk", void 0, KW / 0.36, KH / 0.36, 154, 154, 154, 154).setScale(0.36));
        c.add(anaYazi(sc, 0, 34, m("gel.dal." + d), 40, "#f4dc90", 0.5, KW - 70));
        c.add(anaYazi(sc, 0, 78, m("kp.dal." + d), 28, "#e9e1cc", 0.5, KW - 92));
        // üç basamak taşı ve ustalık yıldızı: dolu olan parlar
        for (let s = 0; s < 4; s++) c.add(wt(sc.add.image((s - 1.5) * 53, 132, s === 3 ? (n > 3 ? "yetenek_usta_dolu" : "yetenek_usta_bos") : n > s ? "yetenek_tas_dolu" : "yetenek_tas_bos"), s === 3 ? 56 : 50));
        c.add(
          F(sc, 0, 212, KW - 70, 82, n >= 4 ? m("kp.tamam") : m("kp.artir"), () => {
            if (n >= 4) return;
            if (pk < 1) return void (V("ui_tik"), sc.toast(m("kp.puanYok")));
            (((sv.agac ??= {})[h] = { ...ag, [d]: n + 1 }), j(), Ie("seviye_atlama", "upgrade", { volume: 0.7 }), ciz());
          }, n < 4 && pk > 0 ? "gold" : "stone", {}),
        );
      });
      if (ag.saldiri + ag.savunma + ag.buyu > 0) {
        let g = anaYazi(sc, -470, 346, m("kp.sifirla", { n: 100 }), 32, "#cfe2ff", 0.5, 420),
          zn = sc.add.zone(-470, 346, 420, 84).setInteractive({ useHandCursor: !0 });
        (ic.add([g, zn]),
          zn.on("pointerup", () => {
            // elmas harcar: ilk dokunuş sorar, ikincisi yapar
            if (!g.emin) return ((g.emin = !0), V("ui_tik"), void g.setText(m("kp.sifirlaEmin")).setColor("#ffd560"));
            if ((sv.diamonds ?? 0) < 100) return void sc.toast(m("emanet.elmasYok", { n: eksikYaz(100 - (sv.diamonds ?? 0)) }));
            ((sv.diamonds -= 100), ((sv.agac ??= {})[h] = { saldiri: 0, savunma: 0, buyu: 0 }), j(), sc.plakaYenile(), ciz());
          }));
      }
    };
    const runCiz = () => {
      let sv = P(),
        hd = "h:" + h,
        tak = ((sv.runTak ??= {})[hd] ??= []),
        n = runYuvaSay(hd);
      yz(RX + 40, -190, m("kp.runD"), 34, "#cfe2ff", 900);
      for (let q = 0; q < 3; q++) {
        let x = RX + 62 + (q - 1) * 292,
          y = 0,
          r = tak[q],
          acik = q < n;
        ic.add(wt(C(sc, x, y, "run_yuvasi", 1), 236).setAlpha(acik ? 1 : 0.5));
        if (r) (ic.add(wt(C(sc, x, y, runGorsel(r.t, r.s), 1), 160)), yz(x, 164, m("run." + r.t) + " " + ROMA[r.s], 40, "#f4dc90", 280), yz(x, 212, m("run." + r.t + ".d", { p: (+(RUN_ETKI[r.t] * r.s).toFixed(1)).toLocaleString(Ue()) }), 30, "#e9e1cc", 280));
        else if (acik) (yz(x, 164, m("kp.runTak"), 38, "#f4dc90", 280), yz(x, 212, m("kp.runSende", { n: (sv.runler ?? []).length }), 30, "#e9e1cc", 280));
        else (ic.add(wt(C(sc, x, y, "ikon_kilit", 1), 92)), yz(x, 164, m(q === 1 ? "gel.yuvaY3" : "gel.yuvaY5"), 32, "#bdb5a0", 280));
        if (!acik) continue;
        let zn = sc.add.zone(x, 70, 310, 400).setInteractive({ useHandCursor: !0 });
        (ic.add(zn),
          zn.on("pointerup", () => {
            V("ui_tik");
            if (r) return void ((tak[q] = null), (sv.runler ??= []).push(r), j(), ciz());
            sc.runSec((s) => ((tak[q] = s), j(), ciz()));
          }));
      }
      n && tak.some(Boolean) && yz(RX + 62, 296, m("kp.runCikar"), 30, "#bdb5a0", 900);
    };
    const buyuCiz = () => {
      let y = heroYildiz(h);
      i.spells.forEach((l, d) => {
        let acik = (P().bestStars[l.unlockStage - 1] ?? 0) > 0 || l.unlockStage <= 1,
          Y = -92 + d * 260,
          ust = d === ULT_IDX[h] && y >= 5,
          bk = buyuIkon(h, d, l.id),
          c = us(sc, 940, 236, !1).setPosition(RX + 6, Y);
        ic.add(c);
        c.addAt(sc.add.rectangle(0, 0, 916, 212, 0x0b1430, 0.82), 0);
        let bi = wt(C(sc, -350, 0, bk, 1), 150);
        (acik || bi.setTint(0x59606e), c.add(bi));
        acik || c.add(wt(C(sc, -350, 0, "ikon_kilit", 1), 64));
        c.add(anaYazi(sc, -240, -52, ust ? m("ust." + h).replace("!", "") : m(l.nameKey), 42, acik ? "#f4dc90" : "#a39c88", 0, 640));
        c.add(anaYazi(sc, -240, 2, m(l.descKey), 32, "#e9e1cc", 0, 640));
        c.add(anaYazi(sc, -240, 52, !acik ? m("spell.unlockAt", { n: l.unlockStage }) : d === ULT_IDX[h] && y < 5 ? m("gel.ust5") : ust ? m("gel.ustAcik") : m("gel.hazir"), 30, acik ? "#9fd0ff" : "#ffb98a", 0, 640));
      });
    };
    ciz(sek);
    t.add(ds(sc, ...KapatYer(sc, PW, PH), () => sc.heroPanel()));
    return [t];
  });
}
// --- Krallık Gücü: bugünkü unvan, sıradaki unvan, kalan yol ve gücün artırılacağı üç yer ---
function gucPenceresi(sc) {
  let sv = P(),
    g = kralGucu().toplam,
    ui = unvanNo(g);
  // her yeni unvan bir kez elmas getirir
  if (ui > (sv.unvanOdul ?? 0)) {
    let kaz = (ui - (sv.unvanOdul ?? 0)) * UNVAN_ELMAS;
    ((sv.unvanOdul = ui), (sv.diamonds += kaz), j(), sc.time.delayedCall(500, () => sc.toast(m("unvan.odul", { u: m("unvan." + ui), n: kaz }))), sc.plakaYenile?.());
  }
  sc.openModal(() => {
    let PW = 1640,
      PH = 880,
      t = sc.add.container(T / 2, w / 2 + 10),
      son = UNVAN[ui + 1],
      yz = (x, y, q, boy, renk, en) => {
        let o = anaYazi(sc, x, y, q, boy, renk, 0.5, en);
        return (t.add(o), o);
      };
    ((t.ustPay = 18), (t.ustGizle = !0));
    (t.add(pe(sc, 0, 0, PW, PH, m("guc.baslik"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    let arma = (x, y, n, boy, sonuk) => {
      let a = sc.add.image(x, y, "unvan_arma_" + n);
      (a.setScale(boy / a.height), sonuk && a.setTint(0x3a4258), t.add(a));
      return a;
    };
    // bugün
    if (M("z_isik")) t.add(sc.add.image(son ? -560 : 0, -166, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setAlpha(0.55).setTint(0xffd98a).setDisplaySize(440, 440));
    if (son) {
      (arma(-560, -170, ui, 290), yz(-560, 14, m("unvan." + ui), 46, "#f4dc90", 360));
      (arma(560, -170, ui + 1, 250).setAlpha(0.92), yz(560, 14, m("unvan." + (ui + 1)), 42, "#cfe2ff", 360));
      yz(0, -236, sayiYaz(g), 96, "#ffe6a0", 600);
      altinCubuk(sc, t, 0, -138, 700, (g - UNVAN[ui]) / (son - UNVAN[ui]));
      yz(0, -62, m("kp.kalan", { u: m("unvan." + (ui + 1)), n: eksikYaz(son - g) }), 36, "#e9e1cc", 740);
      yz(0, -10, m("kp.odul", { e: UNVAN_ELMAS }), 36, "#9fd0ff", 740);
    } else (arma(0, -186, ui, 300), yz(0, 4, m("unvan." + ui) + " · " + sayiYaz(g), 52, "#ffe6a0", 900));
    // on unvanın yolu: kazanılan parlak, sıradakiler gölge
    UNVAN.forEach((_, k) => arma((k - 4.5) * 142, 124, k, k === ui ? 128 : 100, k > ui));
    yz(0, 226, m("kp.artir2"), 38, "#f4dc90", 800);
    [
      ["ana.kahramanlar", () => sc.heroPanel()],
      ["map.crownTree", () => sc.tacAgaci()],
      ["gan.canta", () => sc.cantaPanel()],
    ].forEach(([k, is], q) => t.add(F(sc, (q - 1) * 440, 320, 372, 100, m(k), () => (V("ui_tik"), sc.closeModal(), is()), "gold", {})));
    t.add(ds(sc, ...KapatYer(sc, PW, PH), () => sc.closeModal()));
    return [t];
  });
}
// --- Şan Salonu, rünler: üstte kuleler, altta seçili kulenin üç yuvası ve rün kesesi ---
function runSayfasi(sc, ic, PW, PH, ciz) {
  let sv = P(),
    env = sv.runler ?? [],
    kl = Object.keys(oe).filter((k) => oe[k].implemented && k !== "mine" && (oe[k].unlockStage ?? 1) <= enUzakBolum() + 1),
    sec = (sc.runKule = kl.includes(sc.runKule) ? sc.runKule : kl[0]),
    tak = ((sv.runTak ??= {})[sec] ??= []),
    n = runYuvaSay(sec),
    ara = Math.min(178, (PW - 200) / kl.length),
    yz = (x, y, q, boy, renk, en) => {
      let o = anaYazi(sc, x, y, q, boy, renk, 0.5, en);
      return (ic.add(o), o);
    };
  kl.forEach((k, i) => {
    let x = (i - (kl.length - 1) / 2) * ara,
      y = -PH / 2 + 236,
      s = k === sec,
      dolu = (sv.runTak?.[k] ?? []).filter(Boolean).length;
    if (s && M("z_isik")) ic.add(sc.add.image(x, y, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(0x9fc4ff).setDisplaySize(250, 250));
    ic.add(wt(C(sc, x, y, ii[k], 1), s ? 138 : 106).setAlpha(s ? 1 : 0.62));
    dolu && ic.add(bildirimMuhru(sc, x + 48, y - 48, 19, dolu));
    let zn = sc.add.zone(x, y, ara - 6, 160).setInteractive({ useHandCursor: !0 });
    (ic.add(zn), zn.on("pointerup", () => (V("ui_tik"), (sc.runKule = k), ciz())));
  });
  // sol: seçili kulenin yuvaları
  let LX = -PW / 4 + 6,
    RX = PW / 4 - 6;
  yz(LX, -84, m(oe[sec].nameKey), 42, "#f4dc90", 700);
  for (let q = 0; q < 3; q++) {
    let x = LX + (q - 1) * 236,
      y = 72,
      r = tak[q],
      acik = q < n;
    ic.add(wt(C(sc, x, y, "run_yuvasi", 1), 186).setAlpha(acik ? 1 : 0.5));
    if (r) (ic.add(wt(C(sc, x, y, runGorsel(r.t, r.s), 1), 126)), yz(x, 192, m("run." + r.t) + " " + ROMA[r.s], 34, "#f4dc90", 224), yz(x, 234, runNotu(sec, r.t) ? m(runNotu(sec, r.t)) : m("run." + r.t + ".d", { p: (+(RUN_ETKI[r.t] * r.s).toFixed(1)).toLocaleString(Ue()) }), 28, runNotu(sec, r.t) ? "#ffb98a" : "#e9e1cc", 224));
    else if (acik) yz(x, 192, m("kp.runTak"), 32, "#f4dc90", 224);
    else (ic.add(wt(C(sc, x, y, "ikon_kilit", 1), 72)), yz(x, 192, m(q === 1 ? "usta.yuva3" : "usta.yuva4"), 28, "#bdb5a0", 224));
    if (!acik) continue;
    let zn = sc.add.zone(x, 100, 224, 330).setInteractive({ useHandCursor: !0 });
    (ic.add(zn),
      zn.on("pointerup", () => {
        V("ui_tik");
        if (r) return void ((tak[q] = null), (sv.runler ??= []).push(r), j(), ciz());
        sc.runSec((s) => ((tak[q] = s), j(), ciz()));
      }));
  }
  // sağ: kese. Aynı rünlerden üçü birleşir
  yz(RX, -84, m("kp.kese"), 42, "#f4dc90", 700);
  let grup = {};
  for (let q of env) (grup[q.t + ":" + q.s] ??= { t: q.t, s: q.s, n: 0 }).n++;
  let gl = Object.values(grup).sort((a, b) => (b.n >= 3) - (a.n >= 3) || b.s - a.s || RUN_TUR.indexOf(a.t) - RUN_TUR.indexOf(b.t)),
    fazla = Math.max(0, gl.length - 8);
  gl = gl.slice(0, 8);
  if (!gl.length) return void yz(RX, 60, m("kp.keseBos"), 34, "#cfe2ff", 640).setWordWrapWidth(620).setAlign("center");
  gl.forEach((g, k) => {
    let x = RX + ((k % 4) - (Math.min(4, gl.length - Math.floor(k / 4) * 4) - 1) / 2) * 184,
      y = 50 + Math.floor(k / 4) * 190,
      bir = g.n >= 3 && g.s < 10;
    ic.add(wt(C(sc, x, y, runGorsel(g.t, g.s), 1), 118));
    ic.add(anaYazi(sc, x + 44, y + 40, "×" + g.n, 36, "#fff1c8").setStroke("#05070d", 7));
    if (!bir) return void yz(x, y + 86, m("run." + g.t) + " " + ROMA[g.s], 28, "#e9e1cc", 176);
    let bd = runBirlesBedel(g.s);
    ic.add(
      F(sc, x, y + 92, 176, 66, bd ? sayiYaz(bd) : m("run.birles"), () => {
        if ((sv.diamonds ?? 0) < bd) return void sc.toast(m("emanet.elmasYok", { n: eksikYaz(bd - (sv.diamonds ?? 0)) }));
        let say = 0;
        sv.runler = sv.runler.filter((q) => (q.t === g.t && q.s === g.s && say < 3 ? (say++, !1) : !0));
        (sv.runler.push({ t: g.t, s: g.s + 1 }), (sv.diamonds -= bd), j(), odulSesi(sc), sc.toast(m("run.birlesti", { ad: m("run." + g.t), s: g.s + 1 })), sc.plakaYenile(), ciz());
      }, "gold", { icon: bd ? "ikon_elmas" : void 0 }),
    );
  });
  yz(RX, -34, fazla ? m("kp.dahaRun", { n: fazla }) : m("kp.birles"), 28, "#cfe2ff", 740);
}
// --- Şan Salonu, ustalık: her kule vitrininde durur; kademesi armasıyla köşesinde ---
function ustaSayfasi(sc, ic, PW, PH) {
  let kl = Object.keys(oe).filter((k) => oe[k].implemented && k !== "mine"),
    sv = P(),
    ust = Math.ceil(kl.length / 2),
    yz = (x, y, q, boy, renk, en) => {
      let o = anaYazi(sc, x, y, q, boy, renk, 0.5, en);
      return (ic.add(o), o);
    };
  yz(0, -PH / 2 + 176, m("kp.usta"), 32, "#cfe2ff", PW - 260);
  kl.forEach((k, q) => {
    let sat = q < ust ? 0 : 1,
      say = sat ? kl.length - ust : ust,
      x = ((sat ? q - ust : q) - (say - 1) / 2) * 316,
      y = -100 + sat * 284,
      n = sv.ustalik?.[k] ?? 0,
      kd = ustaKademe(k),
      son = USTA_ESIK[kd] ?? null,
      vt0 = sc.add.image(x, y + 34, "kule_vitrini"),
      ku = C(sc, x, y + 28, ii[k], 1).setOrigin(0.5, 1);
    (vt0.setScale(206 / vt0.width), ku.setScale(Math.min(168 / ku.height, 160 / ku.width)));
    ic.add([vt0, ku]);
    kd && ic.add(wt(C(sc, x + 92, y - 78, "usta_" + USTA_AD[kd], 1), 84));
    yz(x, y + 112, m(oe[k].nameKey), 30, "#f4dc90", 306);
    yz(x, y + 148, son ? n.toLocaleString(Ue()) + " / " + son.toLocaleString(Ue()) : m("usta." + USTA_AD[kd]), 28, kd ? "#9fd0ff" : "#e9e1cc", 306);
  });
}
// --- Ayarlar: üç anahtar, iki düğme; az kullanılanlar altta küçük bağlantı ---
function ayarPenceresi(sc) {
  ((sc._ambTur = "mum"), (sc._pen = "deri"));
  sc.openModal(() => {
    let hsp = Lig.acik(),
      PW = 1400,
      PH = hsp ? 860 : 740,
      U = -PH / 2,
      t = sc.add.container(T / 2, w / 2 + 10);
    (t.add(pe(sc, 0, 0, PW, PH, m("settings.title"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    ["music", "sfx", "haptik"].forEach((k, q) => t.add(sesAnahtari(sc, (q - 1) * 400, U + 232, k)));
    t.add(F(sc, -335, U + 410, 440, 108, m("hud.language"), () => (it(Ue() === "tr" ? "en" : "tr"), (P().lang = Ue()), j(), sc.scene.restart()), "blue", {}));
    t.add(F(sc, 285, U + 410, 460, 108, m("destek.dugme"), () => destekAc(), "blue", {}));
    if (hsp) t.add(F(sc, 0, U + 540, 620, 108, m(Hesap.bagli() ? "hesap.dugmeBagli" : "hesap.dugme"), () => hesapAc(sc), "gold", {}));
    let Y = PH / 2 - 176,
      bag = (x, yazi, renk, is) => {
        let o = anaYazi(sc, x, Y, yazi, 32, renk, 0.5, 520),
          zn = sc.add.zone(x, Y, 440, 88).setInteractive({ useHandCursor: !0 });
        (zn.on("pointerup", () => (V("ui_tik"), is(o))), t.add([o, zn]));
      };
    bag(-300, m("mg.gizlilik"), "#9fd0ff", () => window.open("https://akogse.github.io/hanedan/gizlilik.html", "_blank"));
    // ilk dokunuş sorar, ikincisi siler
    bag(300, m("settings.reset"), "#ffb08f", (o) => {
      if (!o.emin) return ((o.emin = !0), void o.setText(m("settings.resetConfirm")).setColor("#ff8f7a"));
      (Zs(), sc.scene.start(...acilisHedef()));
    });
    t.add(anaYazi(sc, 0, PH / 2 - 98, DESTEK_EPOSTA + "  ·  " + m("opening.bilgi.3", { v: SURUM }), 28, "#a9a490", 0.5, PW - 300));
    t.add(ds(sc, ...KapatYer(sc, PW, PH), () => sc.closeModal()));
    return [t];
  });
}
