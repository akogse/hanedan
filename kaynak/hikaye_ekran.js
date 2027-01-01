// Hikâyenin ekranları (metin ve açılma kuralı hikaye.js'de): açılış ve kader filmi, kitaptaki kader/hatıra sayfaları, kamp ateşi.
// Resimler assets/hk_*.webp; gerekince iner, ekran kapanınca bırakılır.
function hikKimlik(p) {
  return Hikaye.M.tr.kader[p.identity] ? p.identity : "commander";
}
function hikSaf() {
  return vt.filter((h) => kahramanAcik(h));
}
function hikMetin(t) {
  return t.replaceAll("{hitap}", m("hik.hitap." + hikKimlik(P())));
}
// kitapta ve kampta açılmış ama okunmamış sayfalar; kimlikler: k<n> kader, a:<kahraman>:<parça> hatıra, c<n> kamp sohbeti
function hikYeni(tur) {
  let p = P();
  if (!p.identity) return [];
  let ok = new Set(p.okunanHik ?? []),
    l = [];
  if (tur !== "kamp") {
    for (let k of Hikaye.kader(p, Ue())) k.acik && l.push("k" + k.n);
    for (let h of hikSaf()) {
      let n = Hikaye.hatira(h, Ne(p.heroXp[h] ?? 0), Ue()).parca.length;
      n && l.push("a:" + h + ":" + n);
    }
    for (let k of Hikaye.karar(p, Ue())) k.acik && l.push("d" + k.n);
  } else for (let c of Hikaye.kamp(p, hikSaf(), Ue())) l.push("c" + c.n);
  return l.filter((x) => !ok.has(x));
}
function hikOkundu(id) {
  let p = P();
  if ((p.okunanHik ??= []).includes(id)) return;
  (p.okunanHik.push(id), j());
}
// hikâye ekranının müziği; dönen işlev ekran kapanınca önceki müziği geri getirir (bu arada başka müzik başladıysa dokunmaz)
function hikayeMuzik(ad) {
  let once = pt;
  It(ad);
  return () => pt === ad && (once && once !== ad ? It(once) : Xs(700));
}
// FİLM: tam ekran tablo, ağır kamera, altta tek cümle. kare: [{ key, metin, bas?, y: [ilk, son] }]
// o.sure: karelerin süresi (yoksa dokunuşla ilerler) · o.bitti: sonunda bir kez · dönen: { kap, son() }
function hikayeFilm(sc, kare, o = {}) {
  let kap = sc.add.container(0, 0).setDepth(o.derinlik ?? 30),
    zemin = sc.add.rectangle(T / 2, w / 2, at + 80, w + 80, 0x04060d, 1).setInteractive(),
    resimler = sc.add.container(0, 0),
    golge = sc.add.graphics(),
    yazilar = sc.add.container(0, 0),
    i = -1,
    simdi = null,
    bitti = !1,
    sus = hikayeMuzik(o.muzik ?? "muzik_hikaye"),
    sayac = null,
    dokun = 0,
    // filmin sesleri filmle biter, sonraki ekrana taşmaz
    sesler = [],
    sesKapat = () => sesler.splice(0).forEach((q) => q?.isPlaying && yt(q, 0, 500, () => (q.stop(), q.emit("complete", q))));
  (golge.fillGradientStyle(0x04060d, 0x04060d, 0x04060d, 0x04060d, 0, 0, 0.94, 0.94), golge.fillRect(-Ke - 20, w * 0.52, at + 40, w * 0.48 + 20));
  kap.add([zemin, resimler, golge, yazilar]);
  let son = () => {
      if (bitti) return;
      ((bitti = !0), sayac?.remove(), sus(), sesKapat(), o.bitti?.());
    },
    kapat = (sure = 500) => {
      // solarken alttaki sayfa hemen dokunulur olsun
      zemin.disableInteractive();
      ((bitti = !0), sayac?.remove(), sus(), sesKapat());
      sc.tweens.add({ targets: kap, alpha: 0, duration: sure, onComplete: () => (sc.tweens.killTweensOf(resimler.list), kap.destroy()) });
    },
    goster = () => {
      if (bitti || !kap.active) return;
      if (i + 1 >= kare.length) return son();
      let k = kare[i + 1];
      // sıradaki tablo inmediyse eldeki kare ekranda kalır, gelince geçilir
      if (!sc.textures.exists(k.key)) return void sayfaIste(sc, [k.key], goster);
      i++;
      if (simdi?.key !== k.key) {
        let im = sc.add.image(T / 2, w / 2, k.key).setAlpha(0),
          s0 = Math.max((at + 8) / im.width, (w + 8) / im.height) * 1.03,
          yer = (s, a) => w / 2 + (0.5 - a) * Math.max(0, im.height * s - w),
          [a0, a1] = k.y ?? [0.15, 0.6],
          eski = simdi?.im,
          yol = { t: 0 };
        im.setScale(s0).setY(yer(s0, a0));
        resimler.add(im);
        sc.tweens.add({ targets: im, alpha: 1, duration: 900, onComplete: () => eski?.active && eski.destroy() });
        sc.tweens.add({
          targets: yol,
          t: 1,
          duration: o.sure ? o.sure + 1600 : 16000,
          ease: "Sine.InOut",
          onUpdate: () => {
            if (!im.active) return;
            let s = s0 * (1 + 0.07 * yol.t);
            im.setScale(s).setY(yer(s, a0 + (a1 - a0) * yol.t));
          },
        });
        simdi = { key: k.key, im };
      }
      for (let y of [...yazilar.list]) sc.tweens.add({ targets: y, alpha: 0, duration: 260, onComplete: () => y.destroy() });
      let boy = k.metin.length > 150 ? 40 : 50,
        t = Yazi(sc, T / 2, w - 84, hikMetin(k.metin), { fontFamily: D, fontStyle: "700", fontSize: boy + "px", color: "#f3e8cc", align: "center", lineSpacing: 8, wordWrap: { width: Math.min(1500, T - 2 * Be - 200), useAdvancedWrap: !0 } })
          .setOrigin(0.5, 1)
          .setShadow(0, 3, "#000000", 10, !1, !0)
          .setAlpha(0);
      dulsuz(t, Math.min(1500, T - 2 * Be - 200)); // son satırda tek kelime kalmaz
      yazilar.add(t);
      if (k.bas) yazilar.add(anaYazi(sc, T / 2, t.y - t.height - 44, k.bas, 56, "#f4dc90").setAlpha(0));
      sc.tweens.add({ targets: [...yazilar.list].slice(k.bas ? -2 : -1), alpha: 1, delay: 350, duration: 700 });
      if (k.ses) sesler.push(Ie(k.ses, null, { volume: k.sesB ?? 0.5, detune: 0 }));
      sayac?.remove();
      if (o.sure) sayac = sc.time.delayedCall(o.sure, goster);
    };
  zemin.on("pointerup", () => {
    // yanlışlıkla çift dokunuş cümleyi okunmadan geçirmesin
    if (sc.time.now - dokun < 450) return;
    ((dokun = sc.time.now), goster());
  });
  goster();
  return { kap, son, kapat };
}
// "O Gece": açılışın dört tablosu; yeni oyuncu ilk açılışta, herkes kitabın ilk sayfasından izler
function acilisKareleri() {
  let ses = [["gok_gurultusu", 0.45], ["muhur_basma", 0.6], [null, 0], ["boss_uyari", 0.45]],
    y = [[0, 0.42], [0.1, 0.7], [0, 0.6], [0, 0.55]];
  return Hikaye.acilis(Ue()).map((metin, i) => ({ key: "hk_acilis_" + (i + 1), metin, y: y[i], ses: ses[i][0], sesB: ses[i][1] }));
}
function acilisiIzle(sc) {
  let k = acilisKareleri(),
    K = k.map((q) => q.key);
  sayfaIste(sc, K, () => {
    let film = hikayeFilm(sc, k, { derinlik: 5000, sure: 5800, muzik: "muzik_o_gece", bitti: () => (film.kapat(700), sc.time.delayedCall(900, () => sayfaBirak(sc, K))) });
  });
}
// kitaptaki tablo: tam ekran ve renkli; dokundukça paragraflar ilerler, sonunda kitaba dönülür
// uzun sayfa metni tam ekranda cümle cümle akar: her kareye en çok iki üç satır düşer
function tabloMetni(t) {
  let out = [];
  for (let par of t.split(/\n+/).filter(Boolean)) {
    let c = "";
    for (let q of par.match(/[^.!?…]+[.!?…]+[”"’)]*\s*|[^.!?…]+$/g) ?? [par]) {
      if (c && (c + q).trim().length > 150) (out.push(c.trim()), (c = ""));
      c += q;
    }
    c.trim() && out.push(c.trim());
  }
  return out.join("\n\n");
}
function tabloAc(sc, o) {
  if (sc.tabloAcik) return;
  sc.tabloAcik = !0;
  sayfaIste(sc, [o.resim], () => {
    let film = hikayeFilm(
      sc,
      o.metin.split("\n\n").map((metin, i) => ({ key: o.resim, metin, bas: i ? null : o.bas, y: o.y ?? [0.05, 0.55] })),
      { derinlik: 5000, bitti: () => (film.kapat(600), (sc.tabloAcik = !1), sc.time.delayedCall(800, () => sayfaBirak(sc, [o.resim]))) },
    );
  });
}
// kitabın sol sayfasındaki gravür. Tablo gerekince iner, gravürü çıkarılınca bırakılır: kitap bütün resimleri aynı anda bellekte tutmaz.
// o: { resim, acik, dokun: false ise tam ekran açılmaz, bas, metin }
function kitapTablo(sc, _, k, A, v, o) {
  let no = (_.sayfaNo = (_.sayfaNo ?? 0) + 1),
    koy = (yavas) => {
      let L = sc.add.image(k, A, vakaEski(sc, o.resim)),
        son = o.acik ? 0.95 : 0.3;
      (L.setScale(v / L.width).setAlpha(yavas ? 0 : son), _.addAt(L, 0));
      yavas && sc.tweens.add({ targets: L, alpha: son, duration: 260 });
      // dokununca tablo renkli ve tam ekran açılır, sayfanın sözleri altından geçer
    };
  // dokunma alanı resimden alttaki "dokun" yazısına kadar bütün sol sayfa sütunudur; resim inmeden de dokunulur
  if (o.acik && o.dokun !== !1) {
    let y0 = A - (v * 9) / 32 - 20,
      zn = sc.add.zone(k, y0, v + 40, (o.altY ?? A + (v * 9) / 32 + 20) - y0).setOrigin(0.5, 0);
    (_.add(zn), zn.setInteractive({ useHandCursor: !0 }).on("pointerup", (q) => q.getDistance() < 24 && tabloAc(sc, o)));
  }
  if (sc.textures.exists(o.resim + "_eski")) koy();
  else sayfaIste(sc, [o.resim], () => _.active && _.sayfaNo === no && (koy(!0), sayfaBirak(sc, [o.resim])));
  if (!o.acik) _.add(C(sc, k, A, "ikon_kilit", 1.6).setAlpha(0.6));
}
// kitap sayfası: solda gravür, altında başlık; sağda metin (vakayiname sayfasıyla aynı ölçüler)
function hikayeSayfa(sc, _, f, h, o) {
  let [k, A] = f(0.295, 0.37),
    v = 1920 * h * 0.33,
    [S, R] = f(0.295, 0.62),
    U = { fontFamily: D, fontStyle: "900", color: "#4a2a10" };
  kitapTablo(sc, _, k, A, v, { ...o, altY: R + 215 * h });
  if (o.acik) _.add(sigdir(Yazi(sc, S, R + 166 * h, m("hik.tablo"), { ...U, fontSize: Math.round(28 * h) + "px", color: "#6a4726" }), 1920 * h * 0.31));
  _.add(sigdir(Yazi(sc, S, R, o.ust, { ...U, fontSize: Math.round(30 * h) + "px", color: "#3e2408" }).setOrigin(0.5), 1920 * h * 0.34));
  _.add(sigdir(Yazi(sc, S, R + 58 * h, o.bas, { ...U, fontFamily: DD, fontSize: Math.round(52 * h) + "px" }).setOrigin(0.5), 1920 * h * 0.31));
  if (M("ayrac")) _.add(cs(sc, S, R + 112 * h, 460 * h));
  let [X] = f(0.7, 0),
    SH = 1080 * h * (o.dugme ? 0.66 - 0.095 * o.dugme.length : 0.66),
    t = null;
  for (let [fs, ara, en] of [[37, 6, 0.31], [35, 3, 0.32], [33, 0, 0.33], [31, -3, 0.335]]) {
    t?.destroy();
    t = Yazi(sc, X, 0, o.metin, { fontFamily: Gs, fontStyle: "700", fontSize: fs + "px", color: "#33200f", lineSpacing: ara, wordWrap: { width: 1920 * en, useAdvancedWrap: !0 } }).setOrigin(0.5, 0).setScale(h);
    if (t.displayHeight <= SH) break;
  }
  (vurgula(t, "#8a1f14", ""), t.setY(f(0, 0.455 - (o.dugme ? 0.0475 * o.dugme.length : 0))[1] - t.displayHeight / 2), _.add(t));
  // karar düğmeleri: ilk dokunuş seçer, ikinci dokunuş onaylar (yanlışlıkla karar verilmez)
  let secili = -1,
    kap = sc.add.container(0, 0),
    ciz = () => {
      kap.removeAll(!0);
      o.dugme.forEach((q, i) => {
        let y = f(0, 0.785 - 0.092 * (o.dugme.length - 1 - i))[1];
        kap.add(F(sc, X, y, 1920 * h * 0.31, 92 * h, i === secili ? m("hik.onayla") : q.ad, () => (i === secili || q.hemen ? q.git() : ((secili = i), ciz())), i === secili ? "gold" : "stone", { size: Math.round(32 * h) }));
      });
    };
  o.dugme && (_.add(kap), ciz());
}
// kitaptaki sayfa kimliği ("k2", "a:sarya") → çizilecek içerik; açık sayfa okunmuş sayılır
// yenile(k, i): kararı yazar; yenile.sc: kitabı açan sahne
function hikayeSayfaBilgi(id, yenile) {
  let p = P(),
    d = Ue(),
    tablo = (k, n) => (zt[k] ? k : vakaKey(n));
  if (id === "z") return { resim: tablo("hk_son_" + p.karar[4], 32), acik: !0, ust: m("hik.sonUst"), bas: m("hik.sonrasi"), metin: Hikaye.sonrasi(p, d).join("\n\n") };
  if (id[0] === "d") {
    let k = Hikaye.karar(p, d)[+id.slice(1)],
      son = k.n === 4,
      s = k.sec[k.secim];
    k.acik && hikOkundu(id);
    return {
      resim: s && son ? tablo("hk_son_" + k.secim, 32) : tablo("hk_karar_" + (k.n + 1), k.bolum),
      acik: k.acik,
      ust: m(son ? "hik.sonUst" : "hik.kararUst", { n: k.n + 1, t: 4 }),
      bas: !k.acik ? "? ? ?" : s ? s.ad : k.bas,
      metin: !k.acik ? m("vaka.kilitli", { n: k.bolum }) : s ? s.sonuc : hikMetin(k.soru),
      dugme: k.acik && !s ? k.sec.map((q, i) => ({ ad: q.ad, git: () => yenile(k, i) })) : null,
    };
  }
  if (id[0] === "k") {
    let k = Hikaye.kader(p, d)[+id.slice(1)],
      kim = hikKimlik(p),
      oz = "hk_kader_" + kim + "_" + k.n;
    k.acik && hikOkundu(id);
    return { resim: zt[oz] ? oz : "hk_kader_" + kim, acik: k.acik, ust: m("hik.kaderUst", { k: m("identity." + kim), n: k.n + 1, t: Hikaye.KADER_BOLUM.length }), bas: k.acik ? k.bas : "? ? ?", metin: k.acik ? hikMetin(k.metin) : m("vaka.kilitli", { n: k.bolum }), dugme: k.n ? null : [{ ad: m("hik.izle"), hemen: 1, git: () => acilisiIzle(yenile.sc) }] };
  }
  let h = id.slice(2),
    var_ = kahramanAcik(h),
    q = Hikaye.hatira(h, var_ ? Ne(p.heroXp[h] ?? 0) : 0, d),
    n = q.parca.length,
    ek = q.kalan ? m(n ? "hik.devami" : "hik.kilitli", { h: m(he[h].nameKey), n: q.kalan }) : "";
  n && hikOkundu("a:" + h + ":" + n);
  return { resim: "hk_hatira_" + h, acik: n > 0, ust: m("hik.hatiraUst", { h: m(he[h].nameKey) }), bas: n ? q.bas : "? ? ?", metin: [...q.parca, ek].filter(Boolean).join("\n\n") };
}
// KAMP ATEŞİ: kahramanlar ateşin başında; sohbetler geçilen bölümlere ve saflardaki kahramanlara göre açılır
// [x, ayak y, boy]: resmin (1536x1024) kesri; herkes kendi oturağında
var KAMP_YER = { sarya: [0.3984, 0.4082, 0.2559], velmora: [0.7031, 0.5605, 0.2715], aldric: [0.151, 0.5781, 0.3438], thorgar: [0.9063, 0.5879, 0.3105] };
function kampAc(sc) {
  let l = Hikaye.kamp(P(), hikSaf(), Ue()),
    kim = hikSaf().filter((h) => zt["hk_oturan_" + h]),
    G = ["hk_kamp", ...kim.map((h) => "hk_oturan_" + h)];
  if (G.some((k) => !sc.textures.exists(k))) return void sayfaIste(sc, G, () => kampAc(sc));
  let yeni = hikYeni("kamp").map((x) => +x.slice(1)),
    no = Math.max(0, yeni.length ? l.findIndex((q) => yeni.includes(q.n)) : l.length - 1);
  sc.agirYeni = G;
  sc.openModal(() => {
    let t = sc.add.container(0, 0),
      im = sc.add.image(T / 2, w / 2, "hk_kamp"),
      s0 = (at + 8) / im.width, // hep tam en: dar ekranda kimse kenardan taşmaz, altta resmin karanlığı sürer
      EN = im.width * s0,
      BOY = im.height * s0,
      ust = -Math.max(0, BOY - w) * 0.36,
      xy = (a, b) => [T / 2 + (a - 0.5) * EN, ust + b * BOY],
      kuk = {},
      satir = 0,
      yazi = sc.add.container(0, 0);
    ((t.tamEkran = !0), (t.ustGizle = !0), t.once("destroy", hikayeMuzik("muzik_kamp")));
    let zemin = sc.add.rectangle(T / 2, w / 2, at + 20, w + 20, 0x04060d, 1).setInteractive();
    im.setScale(s0).setY(ust + BOY / 2);
    t.add([zemin, im]);
    for (let h of [...kim].sort((a, b) => KAMP_YER[a][1] - KAMP_YER[b][1])) {
      let [a, b, oran] = KAMP_YER[h],
        [x, y] = xy(a, b),
        r = sc.add.image(x, y, "hk_oturan_" + h).setOrigin(0.5, 1);
      (r.setScale((oran * BOY) / r.height), t.add(r), (kuk[h] = r));
      sc.tweens.add({ targets: r, scaleY: r.scaleY * 1.008, duration: 1900 + a * 900, yoyo: !0, repeat: -1, ease: "Sine.InOut" });
    }
    let gl = sc.add.graphics();
    (gl.fillGradientStyle(0x04060d, 0x04060d, 0x04060d, 0x04060d, 0, 0, 0.95, 0.95), gl.fillRect(-Ke, w * 0.58, at, w * 0.42 + 2), t.add(gl), t.add(yazi));
    t.add(anaYazi(sc, T / 2, 80, m("hik.kamp"), 60, "#f4dc90"));
    let ciz = () => {
      yazi.removeAll(!0);
      let q = l[no],
        [k, soz] = q.soz[satir];
      for (let h in kuk) kuk[h].setTint(h === k ? 0xffffff : 0xa79fb0);
      yazi.add(anaYazi(sc, T / 2, w - 236, m(he[k].nameKey), 44, "#f4dc90"));
      let tx = Yazi(sc, T / 2, w - 196, hikMetin(soz), { fontFamily: D, fontStyle: "700", fontSize: "42px", color: "#f3e8cc", align: "center", lineSpacing: 6, wordWrap: { width: Math.min(1300, T - 2 * Be - 420), useAdvancedWrap: !0 } })
        .setOrigin(0.5, 0)
        .setShadow(0, 3, "#000000", 10, !1, !0)
        .setAlpha(0);
      (dulsuz(tx, Math.min(1300, T - 2 * Be - 420)), yazi.add(tx), sc.tweens.add({ targets: tx, alpha: 1, duration: 320 }));
      if (l.length > 1) yazi.add(anaYazi(sc, T / 2, w - 34, no + 1 + " / " + l.length, 28, "#b9b29e"));
      satir === q.soz.length - 1 && hikOkundu("c" + q.n);
      (geri?.setVisible(no > 0), ileri?.setVisible(no < l.length - 1));
    };
    let git = (d) => {
        if (!l[no + d]) return;
        ((no += d), (satir = 0), ciz());
      },
      geri = yd(sc, Be + 90, w - 120, 56, "‹", () => git(-1)),
      ileri = yd(sc, T - Be - 90, w - 120, 56, "›", () => git(1));
    t.add([geri, ileri]);
    // dokununca konuşma ilerler; bitince sıradaki sohbete geçer, son sohbette durur
    zemin.on("pointerup", () => (satir < l[no].soz.length - 1 ? (satir++, ciz()) : git(1)));
    t.add(ds(sc, T - Be - 70, 76, () => (sc.closeModal(), krallikAc(sc))));
    ciz();
    return [t];
  });
}
