// ===== MÜHRÜN BEKÇİSİ: dört kahramanlı boss savaşı (27 Ara). Ölçüler araclar/boss/kukla.py ile aynıdır. =====
// Dünya birimi: arena resmi 3072x2048. Bekçi çukurda belden yukarı durur, yürümez; parçaları eklemlerinden döner (iki kemikli kol).
var BK_SURE = 90,
  BK_HAK = 3, // günde üç saldırı (kullanıcı, 27 Ara); günlük puan üçünün toplam hasarı
  BK_ACILIS = 1, // kullanıcı (27 Ara): ilk bölümden sonra herkese açık; az hasar az ödül demektir
  BK_CAN = 5200, // 1. seviye canı; her seviye %28 artar
  BK_VURUS = 2, // bekçinin darbesi: ölçümde (araclar/boss/bot.py) kaçan oyuncu belirgin öne geçsin diye
  BK_KOK = { x: 1998, y: 1262, o: 1.12 },
  BK_CUKUR = { x: 1996, y: 1140, rx: 450, ry: 175 },
  // parça: [dönme noktası (parça resminde), alt eklem]
  BK_PARCA = {
    ust_y: [81, 38, 70, 232], on_y: [94, 26, 78, 252], yum_y: [120, 26], ust_u: [74, 32, 78, 216], on_u: [91, 22, 94, 236], yum_u: [99, 24], el: [164, 26],
  },
  BK_OMUZ = { y: { x: 275, y: -440 }, u: { x: -298, y: -410 } },
  BK_BOS = { u: { x: 1600, y: 1470 }, y: { x: 2330, y: 1480 } },
  BK_YER = { aldric: [1450, 1250], thorgar: [1425, 1530], sarya: [860, 1190], velmora: [650, 1420] },
  BK_SIRA = ["aldric", "sarya", "velmora", "thorgar"];

function bekciAcik() {
  return (P().bestStars?.[BK_ACILIS] ?? 0) > 0;
}
function bekciKayit() {
  let b = (P().bekci ??= { sev: 1, rekor: 0, gun: "", kul: 0 });
  if (b.gun !== ligGun()) ((b.gun = ligGun()), (b.kul = 0), (b.bugun = 0), (b.ek = 0));
  return b;
}
function bekciHak() {
  let b = bekciKayit();
  return Math.max(0, BK_HAK + (b.ek ?? 0) - b.kul);
}
// günün kahramanı: her gün sıradaki kahraman %50 fazla vurur (herkes için aynı); saflarda yoksa seçili kahraman
function bekciGunun() {
  let id = BK_SIRA[ligGun() % 4];
  return kahramanAcik(id) ? id : P().hero;
}
function bekciCan(sev) {
  return Math.round(BK_CAN * Math.pow(1.28, sev - 1));
}
// hasar eşikleri: canın %30'u, %60'ı ve tamamı
function bekciSandik(oran) {
  return oran >= 1 ? 3 : oran >= 0.6 ? 2 : oran >= 0.3 ? 1 : 0;
}
// ilk sandığa kadar hazine verilen hasarla orantılıdır: yeni oyuncu da eli boş dönmez
function bekciOdul(k, oran) {
  return { treasure: [yuvarlak(Math.round((hzOdul(40) * oran) / 0.3)), hzOdul(40), hzOdul(80), hzOdul(150)][k], diamonds: [0, 5, 15, 40][k] };
}

class BekciKahraman {
  constructor(s, id, x, y) {
    let d = he[id],
      sev = Ne(P().heroXp[id] ?? 0);
    ((this.s = s), (this.id = id), (this.def = d), (this.x = this.hx = x), (this.y = this.hy = y));
    this.carp = heroCarpan(id);
    this.guc = (1 + (sev - 1) * 0.06) * (1 + (tac("kahraman") * TAC.kahraman.adim) / 100) * this.carp.guc;
    this.gunun = bekciGunun() === id;
    this.can = this.canT = Math.round(d.hp * (this.guc / this.carp.guc) * this.carp.can * 1.6);
    ((this.sag = !0), (this.yuz = 1), (this.vurT = Math.random()), (this.faz = Math.random() * 3), (this.buyuT = 6), (this.bosT = 0), (this.tek = null));
    this.ky = kiyafet(id);
    this.sanat = this.ky?.art ?? "kahraman_" + id;
    this.olcek = 238 / 153;
    this.golge = s.add.ellipse(x, y, 150, 44, 0, 0.34);
    this.isaret = M("sv_secim") ? s.add.image(x, y, "sv_secim").setDisplaySize(190, 62) : null;
    this.img = Ft(s, this.sanat + "_yuru", "kahraman_" + id, this.olcek);
    this.isaretB = this.isaret && [this.isaret.scaleX, this.isaret.scaleY];
  }
  // hasar gücü: günün kahramanı %50 fazla vurur (canı değişmez)
  get vurus() {
    return this.guc * (this.gunun ? 1.5 : 1);
  }
  get yakin() {
    return !this.def.ranged;
  }
  git(x, y) {
    let p = this.s.zemin(x, y);
    ((this.hx = p.x), (this.hy = p.y), (this.bosT = 0));
    Ie("ses_kahraman_" + this.id + "_emir" + (Jt === "en" ? "_en" : ""), null, { volume: 0.8, minGapMs: 2500, maxLive: 1, detune: 0 });
  }
  oyna(k, sure, tut) {
    if (Q(k)) this.tek = { k, t: 0, sure, tut };
  }
  sayfa(k) {
    be(this.img, k, "kahraman_" + this.id, this.olcek);
    this.img.scaleX = this.yuz * Math.abs(this.img.scaleY);
  }
  // yakın dövüşçü çukurun kenarında ya da yere inmiş yumruğun yanında vurabilir
  menzilde() {
    if (!this.yakin) return !0;
    let c = BK_CUKUR,
      d = Math.hypot((this.x - c.x) / (c.rx + 330), (this.y - c.y) / (c.ry + 270));
    return d <= 1;
  }
  darbe(n) {
    if (!this.sag) return;
    if (this.s.kalkanT > 0) n *= 0.4;
    n = Math.round(n * (1 - this.def.armor));
    this.can -= n;
    this.s.fx.damageNumber(this.x, this.y - 230, n, !1);
    this.img.setTint(16746632);
    this.s.time.delayedCall(110, () => this.img.scene && this.img.clearTint());
    if (this.can > 0) return;
    ((this.can = 0), (this.sag = !1), (this.kalkT = 12), (this.tek = null));
    Ie("ses_kahraman_" + this.id + "_olum", "death", { volume: 0.9 });
    this.s.fx.dust(this.x, this.y, !0);
    if (Q(this.sanat + "_olum")) this.oyna(this.sanat + "_olum", 0.9, !0);
    else {
      this.img.setVisible(!1);
      if (M("isaret_dustu")) this.dustu = wt(this.s.add.image(this.x, this.y - 20, "isaret_dustu").setOrigin(0.5, 1), 170).setDepth(this.y);
    }
  }
  kalk() {
    ((this.sag = !0), (this.can = Math.round(this.canT * 0.6)), (this.tek = null), this.dustu?.destroy(), (this.dustu = null), this.img.setVisible(!0));
    if (Q(this.sanat + "_kalk")) this.oyna(this.sanat + "_kalk", 0.7);
    this.s.fx.ring(this.x, this.y, 120, 15255674, 500, 8);
  }
  update(e) {
    let s = this.s;
    if (this.tek) {
      let t = this.tek;
      t.t += e;
      let f = et[t.k].frames;
      (this.sayfa(t.k), this.img.setFrame(Math.min(f - 1, Math.floor((t.t / t.sure) * f))));
      if (t.t >= t.sure && !t.tut) this.tek = null;
    }
    if (!this.sag) {
      if ((this.kalkT -= e) <= 0) this.kalk();
    } else {
      if (this.buyuT > 0) this.buyuT -= e;
      this.can = Math.min(this.canT, this.can + this.canT * 0.008 * e);
      let dx = this.hx - this.x,
        dy = this.hy - this.y,
        u = Math.hypot(dx, dy);
      if (u > 8) {
        // tehlikeden kaçış hissi: arenada koşar (savaş alanındakinden hızlı)
        let ad = Math.min(u, this.def.speed * 3.1 * e);
        ((this.x += (dx / u) * ad), (this.y += (dy / u) * ad));
        if (Math.abs(dx) > 4) this.yuz = Math.sign(dx);
        let k = this.sanat + "_yuru",
          dik = Math.abs(dy) > Math.abs(dx) * 1.15 && this.sanat + "_yuru" + (dy > 0 ? "_on" : "_arka");
        if (dik && Q(dik)) k = dik;
        ((this.tek = null), (this.faz += ad / (hi * this.olcek * 1.15)), this.sayfa(k), Se(this.img, k, this.faz));
      } else {
        if (this.menzilde() && !s.bitti && !s.dusuyor && s.yuk < 60) {
          this.yuz = s.bas.x >= this.x ? 1 : -1;
          this.vurT -= e;
          if (this.vurT <= 0) ((this.vurT = this.def.rate / (this.carp.hiz ?? 1)), this.vur());
          if (!this.tek) {
            let k = this.sanat + "_saldiri";
            (this.sayfa(k), Se(this.img, k, (1 - Math.max(0, this.vurT) / this.def.rate + ui) % 1));
          }
        } else if (!this.tek) {
          let k = Q(this.sanat + "_bekle") ? this.sanat + "_bekle" : this.sanat + "_yuru";
          ((this.faz += e / (this.ky?.nefes ?? 6)), this.sayfa(k), Se(this.img, k, k.endsWith("bekle") ? this.faz : 0));
          // emir yoksa ve tehlike geçtiyse yakın dövüşçü kendi çukur kenarına döner
          if (!s.bitti && this.yakin && (this.bosT += e) > 1.6 && !s.uyarilar.length) {
            let y = BK_YER[this.id];
            this.git(y[0], y[1]);
          }
        }
      }
    }
    this.img.setPosition(this.x, this.y).setDepth(this.y);
    this.golge.setPosition(this.x, this.y).setDepth(-800);
    if (this.isaret) {
      let sec = s.secili === this;
      this.isaret.setPosition(this.x, this.y).setDepth(-799).setVisible(this.sag).setAlpha(sec ? 1 : 0.45).setScale(this.isaretB[0] * (sec ? 1.18 : 1), this.isaretB[1] * (sec ? 1.18 : 1));
    }
  }
  vur() {
    let s = this.s,
      kr = Math.random() < (this.id === "sarya" ? 0.25 : 0) + (this.carp.kritik ?? 0),
      n = mt(this.def.damage) * this.vurus * (kr ? 2 : 1);
    Ie("ses_kahraman_" + this.id + "_saldiri", null, { volume: 0.4, minGapMs: 260, maxLive: 1 });
    if (this.yakin) return void s.time.delayedCall(140, () => s.hasar(n, kr, this.x + this.yuz * (130 + Math.random() * 50), this.y - 150 - Math.random() * 60));
    let hx = s.bas.x + 40 + Math.random() * 180,
      hy = s.bas.y + 60 + Math.random() * 260;
    s.mermi(this.id === "sarya" ? "ok" : "buyu", this.x + this.yuz * 40, this.y - 165, hx, hy, 0.32, () => s.hasar(n, kr, hx, hy));
  }
}

class Bekci extends Phaser.Scene {
  constructor(k = "Bekci") {
    super(k);
  }
  // Taht Düellosu aynı sahneyi kendi afişi, yazısı ve üst çubuğuyla kullanır
  get HUD() {
    return "BekciHud";
  }
  get AFIS() {
    return "bk_afis";
  }
  get YAZI() {
    return [m("bk.ad"), m("bk.alt")];
  }
  init(e) {
    this.data0 = e ?? {};
    // aynı sahne yeniden açılınca eski savaşın durumu yükleme sırasında çalışmasın
    ((this.basladi = !1), (this.bitti = !1), (this.dusuyor = !1), (this.dur = !1), (this.yukA = null), (this.kolG = null), (this.surukle = null), (this.kahr = []), (this.uyarilar = []), (this.mermiler = []));
  }
  preload() {
    this.cameras.main.setBackgroundColor("#05060c");
    geriYukle(this, [this.AFIS, "yuk_cubuk", "yuk_cubuk_dolgu"]);
  }
  dosyalar() {
    let l = Object.keys(zt).filter((k) => k.startsWith("bk_"));
    for (let id of BK_SIRA) {
      let ky = kiyafet(id)?.art;
      for (let sn of [ky, "kahraman_" + id]) if (sn) l.push(...["_yuru", "_yuru_on", "_yuru_arka", "_bekle", "_saldiri", "_yetenek", "_olum", "_kalk"].map((q) => sn + q).filter((k) => k in et));
      l.push("kahraman_" + id, "kahraman_" + id + "_portre", buyuIkon(id, 0, he[id].spells[0].id));
    }
    l.push("efx_kuzgun_suru", "efx_meteor", "efx_ates", "efx_kraliyet_muhafizi", "sv_secim", "sv_boss_cerceve", "sv_boss_dolgu", "isaret_dustu", "brf_kahraman_yuva", "dugme_yuvarlak", "ikon_duraklat", "z_fiyat_plakasi", "z_isik", "brf_baslik_kurdelesi", "vinyet");
    return [...new Set(l)].filter((k) => k in zt || k in et);
  }
  create() {
    // afiş: savaş dosyaları inerken bekçi ve dört kahraman görünür
    let W = this.scale.width,
      H = this.scale.height,
      k = H / w,
      af = this.add.image(W / 2, H / 2, this.AFIS),
      ek = [af];
    af.setScale(Math.max(W / af.width, H / af.height));
    this.tweens.add({ targets: af, scale: af.scale * 1.05, duration: 6000 });
    let g = this.add.graphics();
    (g.fillGradientStyle(0, 0, 0, 0, 0, 0, 0.88, 0.88), g.fillRect(0, H * 0.62, W, H * 0.38), ek.push(g));
    let ad = this.add.text(W / 2, H - 230 * k, G(this.YAZI[0]), { fontFamily: DD, fontStyle: "900", fontSize: Math.round(76 * k) + "px", color: "#f4dc90", stroke: "#1a1206", strokeThickness: 8 * k }).setOrigin(0.5);
    (ad.width > W * 0.9 && ad.setScale((W * 0.9) / ad.width), ek.push(ad));
    ek.push(this.add.text(W / 2, H - 164 * k, this.YAZI[1], { ...z(Math.round(34 * k), "#e9e1cc", "800") }).setOrigin(0.5));
    let BW = 820 * k,
      BY = H - 84 * k,
      dl = null;
    if (this.textures.exists("yuk_cubuk")) {
      let fr = this.add.image(W / 2, BY, "yuk_cubuk").setDisplaySize(BW, (BW * 125) / 1400),
        fw = BW * (0.903 - 0.0975);
      dl = this.add.image(W / 2 - BW / 2 + BW * 0.0975, BY, "yuk_cubuk_dolgu").setOrigin(0, 0.5).setDisplaySize(fw, fr.displayHeight * 0.289);
      fr.setDepth(1);
      ek.push(fr, dl);
    }
    let dol = (n) => dl && dl.setCrop(0, 0, dl.frame.width * Math.max(0.01, n), dl.frame.height);
    dol(0);
    (It("muzik_boss"), Ie("boss_giris", "boss_uyari", { volume: 0.8 }));
    this.yuklenen = this.dosyalar().filter((q) => !this.textures.exists(q));
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => (this.scene.stop(this.HUD), sayfaBirak(this, [...this.yuklenen, this.AFIS])));
    let t0 = this.time.now,
      bit = () =>
        this.time.delayedCall(Math.max(0, 1800 - (this.time.now - t0)), () => {
          this.cameras.main.fadeOut(260, 0, 0, 0);
          this.time.delayedCall(280, () => {
            for (let q of ek) (this.tweens.killTweensOf(q), q.destroy());
            this.kur();
          });
        });
    if (!this.yuklenen.length) return bit();
    for (let q of this.yuklenen) kuyrukla(this, q);
    (this.load.on("progress", dol), this.load.once("complete", bit), this.load.start());
  }
  kur() {
    let kay = bekciKayit();
    ((kay.kul += 1), j());
    this.sev = kay.sev;
    ((this.canT = bekciCan(this.sev)), (this.can = this.canT), (this.sert = Math.pow(1.13, this.sev - 1)));
    ((this.sure = BK_SURE), (this.puan = 0), (this.yikim = 0), (this.sevPuan = 0), (this.evre = 1), (this.kalkanT = 0), (this.sersemT = 0), (this.saldiriT = 3.2), (this.uyarilar = []), (this.mermiler = []), (this.bitti = !1), (this.t = 0), (this.dur = !1));
    this.kameraKur();
    this.add.image(0, 0, "bk_arena").setOrigin(0).setDisplaySize(3072, 2048).setDepth(-2000);
    this.on = this.add.image(1560, 1120, "bk_on").setOrigin(0).setDepth(103);
    this.gov = {};
    let ekle = (ad, d, ox = 0, oy = 0) => {
      let i = this.add.image(0, 0, "bk_" + ad).setDepth(d);
      return (i.setDisplayOrigin(ox, oy), (this.gov[ad] = i));
    };
    (ekle("kalca", 100), ekle("govde", 102), ekle("kafa", 104, 150, 270));
    for (let y of ["y", "u"]) (ekle("ust_" + y, 101, ...BK_PARCA["ust_" + y]), ekle("on_" + y, 107, ...BK_PARCA["on_" + y]), ekle("yum_" + y, 106, ...BK_PARCA["yum_" + y]));
    ekle("el", 106, ...BK_PARCA.el).setVisible(!1);
    // çukur maskesi: ön taş kenarın altına inen gövde görünmez (yükselirken ve gömülürken)
    let mg = this.make.graphics({}, !1),
      nk = [{ x: 0, y: -3000 }, { x: 3072, y: -3000 }, { x: 3072, y: 1130 }];
    for (let a = 0; a <= 24; a++) nk.push({ x: 1996 + Math.cos((a / 24) * Math.PI) * 382, y: 1130 + Math.sin((a / 24) * Math.PI) * 106 });
    (nk.push({ x: 0, y: 1130 }), mg.fillStyle(16777215), mg.fillPoints(nk, !0));
    this.maske = mg.createGeometryMask();
    for (let ad of ["kalca", "govde", "kafa"]) this.gov[ad].setMask(this.maske);
    this.kol = {};
    for (let y of ["u", "y"]) {
      // giriş: elleriyle çukurun kenarına tutunur, kendini yukarı çeker
      let kn = { x: 1996 + (y === "u" ? -330 : 330), y: 1215 };
      this.kol[y] = { ...kn, sira: [], el: !1, tut: !0, yer: 1200 };
    }
    ((this.bas = { x: 1840, y: 640 }), (this.egil = 0), (this.agiz = 0));
    // göğsündeki ruh ateşi nefes alır
    this.ates = this.add.image(1960, 910, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(11032055).setDepth(105).setAlpha(0.3);
    this.ates.setScale(420 / this.ates.width);
    this.kahr = BK_SIRA.filter((id) => kahramanAcik(id)).map((id) => new BekciKahraman(this, id, ...Object.values(this.zemin(...BK_YER[id]))));
    this.secili = this.kahr[0];
    this.girdi();
    this.poz(0);
    this.basladi = !0;
    this.scene.launch("BekciHud");
    // giriş: bekçi çukurdan kükreyerek yükselir
    this.yukselt(620, 0, 0.35, 1.5, "Cubic.easeInOut", () => {
      this.kukre(0.9);
      for (let y of ["u", "y"]) ((this.kol[y].tut = !1), (this.kol[y].sira = [{ ...BK_BOS[y], s: 0.6, e: "Sine.easeInOut" }]));
    });
    this.cameras.main.shake(1300, 0.004);
    V("tas_kaydirma", { volume: 0.6 });
  }
  kameraKur() {
    // kamera: arena ekranı bütünüyle örter, güvenli bölge her oranda görünür
    let c = this.cameras.main,
      kk = Math.max(T / 3072, w / 2048),
      vh = w / kk;
    this.kk = kk;
    this.gorunur = { x0: 1536 - T / kk / 2, x1: 1536 + T / kk / 2, y0: 0, y1: 0 };
    let cy = Phaser.Math.Clamp(vh < 1300 ? 1000 : 1040, vh / 2, 2048 - vh / 2);
    ((this.gorunur.y0 = cy - vh / 2), (this.gorunur.y1 = cy + vh / 2));
    (c.setZoom(kk * q), c.centerOn(1536, cy), c.fadeIn(420, 0, 0, 0));
    this.fx = new Ps(this);
    this.fx.uiScale = 1 / kk;
    // rakamlar arenanın küçültmesine göre büyür: telefonda savaş alanındaki kadar okunur
    let rk = this.fx.rakamYaz.bind(this.fx);
    this.fx.rakamYaz = (t, y, boy, renk, kn, kl) => rk(t, y, Math.round((boy * 1.12) / kk), renk === "#f3dca0" ? "#ffe9b0" : renk, kn, Math.round((kl * 1.2) / kk));
    this.speed = 1;
  }
  yukselt(a, b, bekle, s, ease, cb) {
    this.yuk = a;
    this.yukA = { a, b, t: -bekle, s, f: Phaser.Tweens.Builders.GetEaseFunction(ease), cb };
  }
  // kahramanın basabileceği yer: arena zemini, ekranın içi, çukurun dışı
  zemin(x, y) {
    let g = this.gorunur,
      c = BK_CUKUR;
    ((x = Phaser.Math.Clamp(x, Math.max(330, g.x0 + 110), Math.min(2740, g.x1 - 110))), (y = Phaser.Math.Clamp(y, 1010, Math.min(1760, g.y1 - 70))));
    // sol alttaki portrelerin arkasına kahraman gitmez
    if (x < 1536 + (60 + 182 * 4 - T / 2) / this.kk) y = Math.min(y, Math.max(1240, g.y1 - 250 / this.kk));
    let dx = (x - c.x) / (c.rx + 70),
      dy = (y - c.y) / (c.ry + 80),
      d = Math.hypot(dx, dy);
    if (d < 1) {
      let ac = d < 0.01 ? 2.4 : Math.atan2(Math.max(dy, 0.15), dx);
      ((x = c.x + Math.cos(ac) * (c.rx + 70)), (y = c.y + Math.sin(ac) * (c.ry + 80)));
    }
    return { x, y };
  }
  girdi() {
    let iz = M("sv_secim") ? this.add.image(0, 0, "sv_secim").setDisplaySize(230, 76).setDepth(-798).setVisible(!1) : null;
    this.input.on("pointerdown", (e) => {
      if (this.bitti || this.dur || this.hudUstu?.(e)) return;
      let en = null,
        d0 = 190;
      for (let h of this.kahr) {
        let d = Math.hypot(e.worldX - h.x, (e.worldY - (h.y - 110)) * 0.8);
        if (h.sag && d < d0) ((d0 = d), (en = h));
      }
      if (en) (Ie("ses_kahraman_" + en.id + "_secim" + (Jt === "en" ? "_en" : ""), null, { volume: 0.7, minGapMs: 2500, maxLive: 1, detune: 0 }), (this.secili = en));
      this.surukle = { h: this.secili, yeni: !!en, x: e.x, y: e.y };
    });
    this.input.on("pointermove", (e) => {
      let S = this.surukle;
      if (!S || !e.isDown || (S.yeni && Math.hypot(e.x - S.x, e.y - S.y) < 26 && !S.oynadi)) return;
      S.oynadi = !0;
      let p = this.zemin(e.worldX, e.worldY);
      iz?.setPosition(p.x, p.y).setVisible(!0);
      // parmak sürüklenirken kahraman hemen peşinden koşar: kaçış gecikmesin
      if (S.h.sag) ((S.h.hx = p.x), (S.h.hy = p.y), (S.h.bosT = 0));
    });
    this.input.on("pointerup", (e) => {
      let S = this.surukle;
      ((this.surukle = null), iz?.setVisible(!1));
      if (!S || this.bitti || (S.yeni && !S.oynadi) || !S.h.sag) return;
      (S.h.git(e.worldX, e.worldY), this.fx.ring(S.h.hx, S.h.hy, 90, 15255674, 380, 6));
    });
  }
  hasar(n, kr, x, y) {
    if (this.bitti || this.can <= 0) return;
    n = Math.max(1, Math.round(n));
    if (this.dusuyor) return;
    ((this.puan += Math.min(n, this.can)), (this.sevPuan += Math.min(n, this.can)), (this.can = Math.max(0, this.can - n)));
    this.fx.damageNumber(x, y - 40, n, kr);
    this.fx.hitSpark(x, y);
    if (this.evre === 1 && this.can > 0 && this.can <= this.canT / 2) this.kiril();
    if (this.can <= 0) this.yikil();
  }
  // Vorgath yıkıldı: süre durur, çukura gömülür ve bir sonraki uyanışla daha güçlü kalkar; savaş süre bitene kadar sürer
  yikil() {
    let kay = bekciKayit();
    ((this.dusuyor = !0), (this.yikim += 1), (kay.sev = this.sev + 1), j());
    (this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
    (this.kukre(1.6), this.cameras.main.shake(1800, 0.009), this.cameras.main.flash(300, 210, 150, 255), Ie("ses_boss_kemik_krali_olum", "death", { volume: 0.9 }));
    for (let y of ["u", "y"]) {
      let q = y === "u" ? -1 : 1;
      this.kol[y].sira = [
        { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + q * 300, y: 560, s: 0.6, e: "Cubic.easeOut" },
        { x: 1996 + q * 400, y: 1500, s: 0.4, e: "Bounce.easeOut", yer: 1500 },
        { x: 1996 + q * 330, y: 1215, s: 0.5, e: "Sine.easeInOut", yer: 1200, bit: () => (this.kol[y].tut = !0) },
      ];
    }
    for (let i = 0; i < 7; i++) this.time.delayedCall(i * 220, () => (this.fx.explosion(1760 + Math.random() * 460, 700 + Math.random() * 480, 170), V("combo_patlama", { volume: 0.6, minGapMs: 100 })));
    this.yukselt(0, 780, 1.1, 1.3, "Quad.easeIn", () => this.uyan());
  }
  uyan() {
    ((this.sev += 1), (this.canT = this.can = bekciCan(this.sev)), (this.sevPuan = 0), (this.sert = Math.pow(1.13, this.sev - 1)), (this.evre = 1), (this.dusuyor = !1), (this.saldiriT = 2.6), (this.sersemT = 0));
    for (let ad of ["govde", "ust_y", "on_y", "ust_u", "on_u"]) this.gov[ad].setTexture("bk_" + ad).setDisplayOrigin(...(BK_PARCA[ad] ?? [0, 0]).slice(0, 2));
    this.events.emit("uyanis", this.sev);
    this.cameras.main.shake(900, 0.005);
    this.yukselt(780, 0, 0.25, 1.1, "Cubic.easeInOut", () => {
      this.kukre(0.9);
      for (let y of ["u", "y"]) ((this.kol[y].tut = !1), (this.kol[y].sira = [{ ...BK_BOS[y], s: 0.5, e: "Sine.easeInOut" }]));
    });
  }
  mermi(tur, x0, y0, x1, y1, sure, cb) {
    let i = tur === "ates" ? wt(this.add.image(x0, y0, "bk_ates"), 210) : tur === "tas" ? wt(this.add.image(x0, y0, "bk_tas"), 260) : tur === "ok" ? this.add.image(x0, y0, M("mermi_ok") ? "mermi_ok" : "kivilcim") : this.add.image(x0, y0, "parcacik").setTint(16754000).setBlendMode(Phaser.BlendModes.ADD).setScale(5);
    if (tur === "ok") wt(i, 120);
    i.setDepth(3000);
    let a = Math.atan2(y1 - y0, x1 - x0);
    if (tur === "ates") i.setOrigin(0.18, 0.55).setRotation(a - Math.PI);
    else if (tur === "ok") i.setRotation(a);
    this.mermiler.push({ i, x0, y0, x1, y1, sure, t: 0, cb, tur });
  }
  // yerdeki kırmızı uyarı: süre dolunca cb çalışır; içinde kalan kahraman hasar alır
  uyar(tur, x, y, rx, ry, sure, cb) {
    let i = this.add.image(x, y, tur === "serit" ? "bk_serit" : "bk_isaret").setDepth(-700);
    let ko = tur === "serit" ? [0.95, 0.63] : [0.94, 0.72]; // resimde halkanın gövdesi (alev payı dışında)
    i.setDisplaySize((rx * 2) / ko[0], (ry * 2) / ko[1]);
    let o = { tur, i, x, y, rx, ry, sure, t: 0, cb, sx: i.scaleX, sy: i.scaleY };
    this.uyarilar.push(o);
    V("tas_adim", { volume: 0.5, minGapMs: 300 });
    return o;
  }
  icinde(o, h) {
    return o.tur === "serit" ? Math.abs(h.x - o.x) < o.rx && Math.abs(h.y - o.y) < o.ry : Math.hypot((h.x - o.x) / o.rx, (h.y - o.y) / o.ry) < 1;
  }
  ez(o, guc) {
    for (let h of this.kahr) {
      if (!h.sag) continue;
      if (this.icinde(o, h)) h.darbe(guc * BK_VURUS * this.sert);
      else if (o.kacan?.has(h)) this.kusursuz(h);
    }
  }
  // işaretin içindeyken son anda kaçan kahramanın büyüsü hızlanır: beceri hasara döner
  kusursuz(h) {
    h.buyuT = Math.max(0, h.buyuT - 3);
    (this.fx.ring(h.x, h.y, 110, 9426677, 420, 7), this.fx.floatText(h.x, h.y - 250, m("bk.kusursuz"), "#a8f0c0", 44));
  }
  // ===== saldırılar =====
  sec() {
    let ay = this.kahr.filter((h) => h.sag);
    if (!ay.length) return;
    let h = ay[Math.floor(Math.random() * ay.length)],
      hz = this.evre === 2 ? 0.78 : 1,
      r = Math.random(),
      ay1 = ay.filter((q) => q.y > 1330 && q.x > 900).length;
    this.saldiriT = (this.evre === 2 ? 2.7 : 3.7) + (this.sev > 6 ? -0.3 : 0);
    if (this.evre === 2 && r < 0.24) return this.tasYagmuru(ay, hz);
    if (r < 0.42) return this.dikenler(ay, hz);
    if (r < 0.62 && ay1 >= 2) return this.supur(hz);
    if (h.x < 980) return this.atesTopu(h, hz);
    this.yumruk(h, hz);
  }
  yumruk(h, hz) {
    let y = h.x < 2000 ? "u" : "y",
      k = this.kol[y],
      p = { x: h.x, y: Math.max(1330, h.y) },
      sag = y === "u" ? -1 : 1;
    if (k.sira.length) return;
    this.uyar("daire", p.x, p.y, 235, 112, 1.25 * hz, (o) => {
      this.cameras.main.shake(260, 0.011);
      V("ses_dusman_kemik_dev_saldiri", { volume: 0.9 });
      Ie("kale_darbe", "death", { volume: 0.5 });
      this.krater(p.x, p.y);
      this.ez(o, 118);
    });
    k.sira = [
      { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + sag * 330, y: 470, s: 0.62 * hz, e: "Sine.easeInOut" },
      { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + sag * 350, y: 440, s: 0.45 * hz, e: "Linear" },
      { x: p.x, y: p.y - 40, s: 0.18 * hz, e: "Cubic.easeIn", yer: p.y },
      { x: p.x, y: p.y - 40, s: 0.55, e: "Linear", yer: p.y },
      { ...BK_BOS[y], s: 0.65, e: "Sine.easeInOut" },
    ];
  }
  supur(hz) {
    let k = this.kol.u;
    if (k.sira.length) return this.dikenler(this.kahr.filter((h) => h.sag), hz);
    let Y = 1530,
      vurulan = new Set(),
      o = this.uyar("serit", 1500, Y, 700, 118, 1.35 * hz, () => {});
    k.sira = [
      { x: 1010, y: 1180, s: 0.9 * hz, e: "Sine.easeInOut", el: 1 },
      { x: 960, y: 1240, s: 0.45 * hz, e: "Linear", el: 1 },
      {
        x: 2120, y: Y - 30, s: 0.62, e: "Sine.easeIn", el: 1, yer: Y + 60, y0: Y - 40,
        her: () => {
          if (Math.random() < 0.5) this.fx.dust(k.x, Y + 10, !1);
          for (let h of this.kahr) if (h.sag && !vurulan.has(h) && Math.abs(h.x - k.x) < 150 && Math.abs(h.y - Y) < o.ry) (vurulan.add(h), h.darbe(92 * BK_VURUS * this.sert), (h.hx = Math.min(2650, h.x + 160)));
        },
        bit: () => this.cameras.main.shake(180, 0.006),
      },
      { ...BK_BOS.u, s: 0.6, e: "Sine.easeInOut", el: 1 },
    ];
    this.time.delayedCall(1300 * hz, () => V("ses_dusman_kemik_dev_saldiri", { volume: 0.6 }));
  }
  dikenler(ay, hz) {
    this.kukre(1.1 * hz);
    for (let h of ay.slice(0, this.evre === 2 ? 4 : 3))
      this.uyar("daire", h.x, h.y, 165, 80, 1.3 * hz, (o) => {
        let d = this.add.image(o.x, o.y + 34, "bk_diken").setOrigin(0.5, 0.94).setDepth(o.y + 40);
        let b = 280 / d.width;
        (d.setScale(b, 0.02), this.tweens.add({ targets: d, scaleY: b, duration: 130, ease: "Back.Out" }), this.tweens.add({ targets: d, scaleY: 0.02, alpha: 0, delay: 900, duration: 260, onComplete: () => d.destroy() }));
        (this.fx.dust(o.x, o.y, !0), V("ses_dusman_kemik_dev_olum", { volume: 0.7, minGapMs: 120 }), this.cameras.main.shake(140, 0.005), this.ez(o, 78));
      });
  }
  atesTopu(h, hz) {
    this.agiz = 0.9;
    let p = { x: h.x, y: h.y };
    this.uyar("daire", p.x, p.y, 185, 90, 1.35 * hz, (o) => {
      (this.fx.flash(p.x, p.y - 30, 11032055, 260, 320), this.fx.burst(p.x, p.y - 20, "parcacik", 22, 11032055, 190, 520, 2.4), this.cameras.main.shake(140, 0.005), V("combo_patlama", { volume: 0.7 }), this.ez(o, 86));
    });
    this.time.delayedCall(720 * hz, () => !this.bitti && this.mermi("ates", this.bas.x, this.bas.y + 110, p.x, p.y - 20, 0.63 * hz, () => {}));
  }
  tasYagmuru(ay, hz) {
    this.kukre(1.2 * hz);
    let y = ay.map((h) => [h.x, h.y]);
    for (let i = 0; i < 3; i++) y.push([700 + Math.random() * 1500, 1360 + Math.random() * 300]);
    y.forEach(([x, yy], i) => {
      let p = this.zemin(x, yy),
        s = (1.35 + i * 0.16) * hz;
      this.uyar("daire", p.x, p.y, 170, 82, s, (o) => (this.krater(p.x, p.y, 0.72), this.cameras.main.shake(130, 0.006), V("ses_dusman_kemik_dev_saldiri", { volume: 0.7, minGapMs: 80 }), this.ez(o, 84)));
      this.time.delayedCall((s - 0.5) * 1000, () => !this.bitti && this.mermi("tas", p.x + 90, this.gorunur.y0 - 200, p.x, p.y - 80, 0.5, () => {}));
    });
  }
  krater(x, y, o = 1) {
    let c = this.add.image(x, y + 6, "bk_krater").setDepth(-720);
    (c.setScale((560 * o) / c.width).setAlpha(0.95), this.tweens.add({ targets: c, alpha: 0, delay: 2600, duration: 1400, onComplete: () => c.destroy() }), this.fx.dust(x, y, !0), this.fx.dust(x + 60, y + 10, !0));
  }
  kukre(s) {
    ((this.agiz = s), Ie("ses_boss_kemik_krali_yetenek", "boss_uyari", { volume: 0.8, minGapMs: 900 }), this.cameras.main.shake(s * 500, 0.003));
  }
  kiril() {
    this.evre = 2;
    ((this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = [])), (this.saldiriT = 2.4));
    for (let y of ["u", "y"]) this.kol[y].sira = [{ x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + (y === "u" ? -420 : 420), y: 760, s: 0.45, e: "Cubic.easeOut" }, { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + (y === "u" ? -440 : 440), y: 740, s: 0.7, e: "Linear" }, { ...BK_BOS[y], s: 0.7, e: "Sine.easeInOut" }];
    (this.kukre(1.4), this.cameras.main.flash(260, 190, 120, 255), this.cameras.main.shake(700, 0.012));
    for (let ad of ["govde", "ust_y", "on_y", "ust_u", "on_u"]) this.gov[ad].setTexture("bk_" + ad + "_k").setDisplayOrigin(...(BK_PARCA[ad] ?? [0, 0]).slice(0, 2));
    for (let i = 0; i < 9; i++) {
      let t = wt(this.add.image(1960 + (Math.random() - 0.5) * 420, 820 + Math.random() * 260, "bk_tas"), 60 + Math.random() * 70).setDepth(2900),
        a = Math.random() * Math.PI * 2;
      this.tweens.add({ targets: t, x: t.x + Math.cos(a) * 520, y: t.y + 260 + Math.random() * 320, angle: 400 * (Math.random() - 0.5), duration: 900, ease: "Quad.In", onComplete: () => t.destroy() });
    }
    (this.fx.burst(1960, 900, "parcacik", 30, 11032055, 460, 800, 3), this.fx.ring(1960, 1200, 620, 11032055, 700, 16), V("ses_dusman_kemik_dev_olum", { volume: 1 }));
    this.events.emit("evre2");
  }
  buyu(h) {
    if (!h.sag || h.buyuT > 0 || this.bitti || this.dusuyor || this.yuk > 60) return;
    let sp = h.def.spells[0],
      g = h.vurus * (h.carp.buyuGuc ?? 1);
    h.buyuT = h.buyuTam = sp.cooldown * 0.45 * (1 - (tac("buyu") * TAC.buyu.adim) / 100) * (h.carp.bekleme ?? 1);
    if (Q(h.sanat + "_yetenek")) ((h.yuz = this.bas.x > h.x ? 1 : -1), h.oyna(h.sanat + "_yetenek", 0.85));
    Ie("ses_kahraman_" + h.id + "_buyu" + (Jt === "en" ? "_en" : ""), null, { volume: 0.95, minGapMs: 1200, maxLive: 1, detune: 0 });
    let vur = (n, ad, x, y) => {
      for (let i = 0; i < ad; i++) this.time.delayedCall(i * 160, () => this.hasar(n * (0.9 + Math.random() * 0.2), i === ad - 1, x + (Math.random() - 0.5) * 160, y + (Math.random() - 0.5) * 120));
    };
    if (h.id === "aldric") {
      this.kalkanT = 7;
      for (let q of this.kahr) if (q.sag) (this.fx.efx("efx_kraliyet_muhafizi", q.x, q.y, 330, { max: 4 }), this.fx.ring(q.x, q.y, 130, 13081150, 500, 9));
      vur(16 * g, 2, 1900, 1000);
    } else if (h.id === "sarya") (this.fx.efx("efx_kuzgun_suru", this.bas.x + 60, this.bas.y + 130, 900, { max: 1 }), this.time.delayedCall(350, () => vur(17 * g, 6, this.bas.x + 60, this.bas.y + 180)));
    else if (h.id === "velmora") (this.fx.efx("efx_meteor", 1930, 960, 1150, { max: 1 }), this.time.delayedCall(700, () => (this.cameras.main.shake(260, 0.01), this.fx.explosion(1930, 900, 300), vur(80 * g, 1, 1930, 860))));
    else {
      ((this.sersemT = 2.6), this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
      for (let y of ["u", "y"]) this.kol[y].sira = [{ ...BK_BOS[y], y: BK_BOS[y].y + 30, s: 0.4, e: "Quad.easeOut" }];
      (this.fx.ring(h.x, h.y, 420, 16757575, 600, 14), this.fx.ring(1960, 1200, 560, 16757575, 700, 14), this.cameras.main.shake(320, 0.01), V("ses_dusman_kemik_dev_saldiri", { volume: 1 }), vur(60 * g, 1, 1900, 1000));
    }
    this.events.emit("buyu", h);
  }
  // ===== kukla =====
  koy(ad, lx, ly, r, o, yuk = 0) {
    let i = this.gov[ad],
      K = BK_KOK;
    i.setPosition(K.x + lx * K.o, K.y + (ly + yuk) * K.o).setRotation(r).setScale(K.o * o);
  }
  kolPoz(y) {
    let k = this.kol[y],
      K = BK_KOK,
      om = { x: BK_OMUZ[y].x + this.egil, y: BK_OMUZ[y].y + this.nefes + (this.yuk ?? 0) },
      h = { x: (k.x - K.x) / K.o, y: (k.y - K.y) / K.o },
      dx = h.x - om.x,
      dy = h.y - om.y,
      d = Math.hypot(dx, dy),
      st = Phaser.Math.Clamp(d / 625, 0.92, 1.42),
      l1 = 247 * st,
      l2 = (272 + 122) * st;
    d = Phaser.Math.Clamp(d, Math.abs(l1 - l2) + 6, l1 + l2 - 3);
    let ba = Math.atan2(dy, dx),
      al = Math.acos(Phaser.Math.Clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)),
      // dirsek hep dışa bükülür
      a1 = ba + (y === "u" ? al : -al),
      ex = om.x + Math.cos(a1) * l1,
      ey = om.y + Math.sin(a1) * l1,
      a2 = Math.atan2(om.y + Math.sin(ba) * d - ey, om.x + Math.cos(ba) * d - ex),
      bx = ex + Math.cos(a2) * 272 * st,
      by = ey + Math.sin(a2) * 272 * st,
      R = (a) => a - Math.PI / 2,
      f = k.el ? "el" : "yum_" + y;
    (this.koy("ust_" + y, om.x, om.y, R(a1), 1.3 * st), this.koy("on_" + y, ex, ey, R(a2), 1.2 * st));
    if (y === "u") (this.gov.el.setVisible(!!k.el), this.gov.yum_u.setVisible(!k.el));
    this.koy(f, bx, by, R(a2) * (k.yer ? 0.45 : 1), 1.22 * st);
    let mk = this.yuk > 90;
    for (let ad of ["ust_" + y, "on_" + y]) mk ? this.gov[ad].mask || this.gov[ad].setMask(this.maske) : this.gov[ad].mask && this.gov[ad].clearMask();
    k.dus && !this.gov[f].mask && this.gov[f].setMask(this.maske);
    let D = k.yer ? k.yer + 20 : 106;
    (this.gov[f].setDepth(D), this.gov["on_" + y].setDepth(D + 1));
    this.golgeKol(y, k);
  }
  golgeKol(y, k) {
    let g = ((this.kolG ??= {})[y] ??= this.add.ellipse(0, 0, 260, 84, 0, 0.32).setDepth(-710)),
      yer = k.yer ?? Math.max(1500, k.y + 40),
      u = Phaser.Math.Clamp((yer - k.y) / 900, 0, 1);
    g.setPosition(k.x, yer).setScale(1 - u * 0.4).setAlpha((1 - u) * (this.yuk > 5 && !k.yer ? 0 : 1) * (k.dus || k.y < 1300 ? 0 : 1));
  }
  poz(e) {
    let he0 = this.secili ?? { x: 1200 },
      ort = this.kahr?.length ? this.kahr.reduce((a, h) => a + h.x, 0) / this.kahr.length : 1200;
    this.nefes = Math.sin(this.t * 1.7) * 6 + (this.sersemT > 0 ? 26 : 0);
    let eg = Phaser.Math.Clamp((ort - 1500) / 16, -34, 26) + (this.kol.u.yer ? -26 : 0) + (this.kol.y.yer ? 20 : 0);
    this.egil += (eg - this.egil) * Math.min(1, e * 4);
    let n = this.nefes;
    this.koy("kalca", -228 + this.egil * 0.25, -210, 0, 1.07, this.yuk);
    this.koy("govde", -450 + this.egil, -688 + n, 0, 1.13, this.yuk);
    // kafa seçili kahramana döner gibi hafif eğilir; kükrerken ağzı açılır
    let ac = this.agiz > 0,
      bx = -278 + 165 + this.egil * 1.25,
      by = -748 + 297 + n * 1.25,
      kr = Phaser.Math.Clamp((he0.y - 1300) / 2600, -0.06, 0.09) + (ac ? -0.05 + Math.sin(this.t * 38) * 0.012 : 0) + (this.sersemT > 0 ? Math.sin(this.t * 5) * 0.09 : 0),
      kt = "bk_kafa" + (ac ? "_ac" : "") + (this.evre === 2 ? "_k" : "");
    if (this.gov.kafa.texture.key !== kt) this.gov.kafa.setTexture(kt).setDisplayOrigin(150, 270);
    this.koy("kafa", bx, by, kr, 1.1, this.yuk);
    this.bas = { x: BK_KOK.x + (bx - 40) * 1.12, y: BK_KOK.y + (by - 130) * 1.12 };
    (this.kolPoz("u"), this.kolPoz("y"));
    this.ates.setPosition(BK_KOK.x + (this.egil - 20) * 1.12, 905 + n + this.yuk * 1.12).setVisible(this.yuk < 200).setAlpha((this.evre === 2 ? 0.55 : 0.3) + Math.sin(this.t * 3.1) * 0.1);
  }
  kolAdim(k, e) {
    let a = k.sira[0];
    if (!a) return void ((k.yer = null), (k.el = !1));
    if (a.t === void 0) ((a.t = 0), (a.x0 = k.x), (a.y00 = a.y0 ?? k.y), (k.yer = a.yer ?? null), (k.el = !!a.el));
    a.t += e;
    let p = Math.min(1, a.t / a.s),
      f = Phaser.Tweens.Builders.GetEaseFunction(a.e)(p);
    ((k.x = a.x0 + (a.x - a.x0) * f), (k.y = a.y00 + (a.y - a.y00) * f), a.her?.());
    if (p >= 1) (a.bit?.(), k.sira.shift());
  }
  update(_, dms) {
    if (!this.basladi || this.dur) return;
    let e = Math.min(0.05, dms / 1000);
    this.t += e;
    if (!this.bitti) {
      if (this.yuk <= 0 && !this.dusuyor) {
        this.sure -= e;
        if (this.sersemT > 0) this.sersemT -= e;
        else if ((this.saldiriT -= e) <= 0) this.sec();
      }
      if (this.sure <= 0) ((this.sure = 0), this.bitir());
    }
    if (this.yukA) {
      let a = this.yukA,
        p = Phaser.Math.Clamp((a.t += e) / a.s, 0, 1);
      this.yuk = a.a + (a.b - a.a) * a.f(p);
      if (p >= 1) ((this.yukA = null), a.cb?.());
    }
    if (this.kalkanT > 0) this.kalkanT -= e;
    if (this.agiz > 0) this.agiz -= e;
    for (let y of ["u", "y"]) {
      let k = this.kol[y];
      if (k.tut) continue;
      if (!k.sira.length) {
        let b = BK_BOS[y],
          fz = y === "u" ? 0 : 1.6;
        ((k.x += (b.x + this.egil * 0.6 + Math.sin(this.t * 1.3 + fz) * 14 - k.x) * Math.min(1, e * 6)), (k.y += (b.y + Math.sin(this.t * 1.7 + fz) * 9 - k.y) * Math.min(1, e * 6)));
      }
      this.kolAdim(k, e);
    }
    this.uyariAdim(e);
    this.mermiAdim(e);
    for (let h of this.kahr) h.update(e);
    this.poz(e);
  }
  // süre doldu: yıkımların ve son uyanışta verilen hasarın ödülü birlikte gelir
  uyariAdim(e) {
    for (let o of [...this.uyarilar]) {
      o.t += e;
      let p = Math.min(1, o.t / o.sure),
        b = o.tur === "serit" ? 1 : 0.72 + 0.28 * Math.min(1, p * 4);
      o.i.setScale(o.sx * b, o.sy * b).setAlpha(0.55 + 0.45 * Math.abs(Math.sin(o.t * (5 + p * 12))));
      if (p > 0.3 && p < 1) for (let h of [...this.kahr, ...(this.rak ?? [])]) if (h.sag && this.icinde(o, h)) (o.kacan ??= new Set()).add(h);
      if (p >= 1) (this.uyarilar.splice(this.uyarilar.indexOf(o), 1), o.i.destroy(), o.cb(o));
    }
  }
  mermiAdim(e) {
    for (let u of [...this.mermiler]) {
      u.t += e;
      let p = Math.min(1, u.t / u.sure);
      (u.i.setPosition(u.x0 + (u.x1 - u.x0) * p, u.y0 + (u.y1 - u.y0) * p - (u.tur === "ok" ? Math.sin(p * Math.PI) * 40 : 0)), u.tur === "tas" && (u.i.rotation += e * 2));
      if (p >= 1) (this.mermiler.splice(this.mermiler.indexOf(u), 1), u.i.destroy(), u.cb());
    }
  }
  bitir() {
    if (this.bitti) return;
    this.bitti = !0;
    (this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []), (this.surukle = null));
    let kay = bekciKayit(),
      oran = this.sevPuan / this.canT,
      sn = bekciSandik(oran),
      od = bekciOdul(sn, oran),
      tam = bekciOdul(3, 1);
    for (let a in od) od[a] += this.yikim * tam[a];
    for (let a in od) P()[a] = (P()[a] ?? 0) + od[a];
    let tas = {};
    for (let i = 0; i < this.yikim; i++) {
      let t = (this.sev - 1 - i) % 5 === 0 ? "usta" : "cirak";
      ((tas[t] = (tas[t] ?? 0) + 1), tasEkle(t));
    }
    let puan = Math.round(this.puan),
      rekor = puan > (kay.rekor ?? 0);
    if (rekor) kay.rekor = puan;
    kay.bugun = Math.round((kay.bugun ?? 0) + puan);
    for (let h of this.kahr) P().heroXp[h.id] = (P().heroXp[h.id] ?? 0) + Math.round(20 + 60 * Math.min(2, this.yikim + oran));
    (istat("bekci"), j());
    Lig.puanYaz(kay.bugun);
    this.itt = Ittifak.puan(ittBekciPuan(this.yikim + oran));
    this.kukre(1.1);
    this.time.delayedCall(1100, () => this.events.emit("sonuc", { yikim: this.yikim, oran, sn, od, tas, rekor, puan, bugun: kay.bugun }));
  }
}

class BekciHud extends Phaser.Scene {
  constructor(k = "BekciHud") {
    super(k);
  }
  create() {
    Ge(this);
    let b = (this.b = this.scene.get("Bekci"));
    this.add.image(0, 0, "vinyet").setOrigin(0).setDisplaySize(T, w).setAlpha(0.55).setDepth(-10);
    // boss çubuğu bekçinin tacına değmez: sağ ucu kafanın solunda biter
    let sag = Math.min((1690 - 1536) * b.kk + T / 2 - 14, T - 230),
      G0 = Math.min(760, sag - 30),
      c = this.add.container((this.cx = sag - G0 / 2), 74),
      fr = this.add.image(0, 24, "sv_boss_cerceve");
    ((this.G0 = G0), fr.setScale(G0 / fr.width));
    let iw = G0 * 0.839,
      ih = fr.displayHeight * 0.384,
      x0 = -G0 / 2 + G0 * 0.08,
      yc = 24 - 0.004 * fr.displayHeight;
    this.iz = this.add.rectangle(x0, yc, iw, ih, 15909238, 0.55).setOrigin(0, 0.5);
    this.dol = this.add.tileSprite(x0, yc, iw, ih, "sv_boss_dolgu").setOrigin(0, 0.5);
    ((this.dol.tileScaleY = ih / 32), (this.iw = iw));
    let ad = this.add.text(0, -36, G(m("bk.kisa")) + "  ·  " + m("bk.sev", { n: b.sev }), { ...rolStil("deger_altin"), stroke: "#120a04", strokeThickness: 4 }).setOrigin(0.5);
    c.add([this.add.rectangle(x0, yc, iw, ih, 1311753).setOrigin(0, 0.5), this.iz, this.dol, fr, this.add.nineslice(0, -36, "z_fiyat_plakasi", void 0, ad.width + 150, 68, 40, 40, 28, 28), ad]);
    this.sureT = this.add.text(0, 92, "", { ...rolStil("deger_altin"), fontSize: "44px", stroke: "#120a04", strokeThickness: 5 }).setOrigin(0.5);
    c.add([this.add.nineslice(0, 92, "z_fiyat_plakasi", void 0, 210, 66, 40, 40, 28, 28), this.sureT]);
    hs(this, T - 92, 80, 126, "ikon_duraklat", () => this.duraklat());
    this.yuvaKur();
    // parmak bu bölgelerdeyken arenaya emir gitmez
    b.hudUstu = (e) => {
      let p = this.cameras.main.getWorldPoint(e.x, e.y);
      return (p.y > w - 225 && p.x < 20 + 182 * b.kahr.length) || (p.y < 160 && p.x > T - 180);
    };
    b.events.on("evre2", () => this.duyur(m("bk.evre2")));
    b.events.on("uyanis", (n) => (ad.setText(G(m("bk.kisa")) + "  ·  " + m("bk.sev", { n })), this.duyur(m("bk.uyandi", { n }), 2600)));
    b.events.once("sonuc", (s) => this.sonuc(s));
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => (b.events.off("evre2"), b.events.off("uyanis"), b.events.off("sonuc")));
    if (!(P().bekciOgren > 1)) ((P().bekciOgren = (P().bekciOgren ?? 0) + 1), j(), this.time.delayedCall(1700, () => this.duyur(m("bk.ogren1"), 4200)), this.time.delayedCall(6200, () => this.duyur(m("bk.ogren2"), 4200)));
  }
  duyur(t, s = 2400) {
    this.dy?.destroy();
    let c = (this.dy = this.add.container(T / 2, w * 0.79)),
      y = this.add.text(0, 0, t, { ...z(38, "#f4e6c0", "900"), align: "center", wordWrap: { width: this.G0 - 150 } }).setOrigin(0.5);
    (c.add([us(this, y.width + 130, y.height + 74), y]), c.setAlpha(0), c.setPosition(this.cx, 214 + (y.height + 74) / 2));
    (this.tweens.add({ targets: c, alpha: 1, duration: 220 }), this.tweens.add({ targets: c, alpha: 0, delay: s, duration: 300, onComplete: () => c.destroy() }));
  }
  update(_, d) {
    let b = this.b;
    if (!b?.basladi) return;
    let o = b.can / b.canT;
    (this.dol.setSize(Math.max(1, this.iw * o), this.dol.height).setVisible(o > 0), (this.iz.width += (this.iw * o - this.iz.width) * Math.min(1, d / 260)), (this.dol.tilePositionX -= d * 0.03));
    this.sureYaz(b.sure);
    this.yuvaAdim();
  }
  sureYaz(sn) {
    let s = Math.ceil(sn),
      yz = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
    if (this.sureT.text !== yz) (this.sureT.setText(yz), this.sureT.setColor(s <= 15 ? "#ff8a6a" : "#f4dc90"));
  }
  yuvaAdim() {
    for (let y of this.yuva) {
      let h = y.h,
        c = y.cd;
      y.can.width = 116 * Math.max(0, h.can / h.canT);
      y.can.fillColor = h.can / h.canT < 0.35 ? 14172722 : 6992200;
      y.por.setAlpha(h.sag ? 1 : 0.4);
      c.clear();
      let kal = h.sag ? Math.max(0, h.buyuT) : h.kalkT;
      if (kal > 0) (c.fillStyle(0, 0.62), c.slice(0, 0, 62, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * Math.min(1, kal / (h.sag ? (h.buyuTam ?? 6) : 12)), !1), c.fillPath());
      let t = kal > 0 ? String(Math.ceil(kal)) : "";
      if (y.yaz.text !== t) (y.yaz.setText(t), y.isk.setVisible(!t), y.ik.setAlpha(t ? 0.55 : 1), !t && this.tweens.add({ targets: y.ik, scale: 1.25, yoyo: !0, duration: 200 }));
    }
  }
  yuvaKur() {
    let b = this.b;
    // portreler: dokununca büyü; can çubuğu altında
    this.yuva = b.kahr.map((h, i) => {
      let x = 100 + i * 182,
        y = w - 118,
        k = this.add.container(x, y),
        por = Ae(this, 0, 0, 62, "kahraman_" + h.id + "_portre", h.def.color),
        f = this.add.image(0, 0, "brf_kahraman_yuva");
      (f.setScale((62 * 2 + 8) / 0.743 / f.width), f.setY(0.006 * f.displayHeight));
      let isk = this.add.image(0, 0, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(16766080);
      isk.setScale(150 / isk.width);
      let ik = this.add.container(56, -52, [isk, this.add.circle(0, 0, 40, 14200904), this.add.circle(0, 0, 36, 858168), wt(C(this, 0, 0, buyuIkon(h.id, 0, h.def.spells[0].id), 1).setOrigin(0.5), 70)]),
        cd = this.add.graphics(),
        yaz = this.add.text(0, 0, "", { ...Z(46) }).setOrigin(0.5),
        cz = [this.add.rectangle(-60, 90, 120, 16, 1311753).setOrigin(0, 0.5).setStrokeStyle(3, 9072444), this.add.rectangle(-58, 90, 116, 11, 6992200).setOrigin(0, 0.5)],
        zn = this.add.zone(0, 0, 172, 190).setInteractive({ useHandCursor: !0 });
      (zn.on("pointerdown", () => ((b.secili = h), b.buyu(h))), k.add([por, f, ik, cd, yaz, ...cz, zn]));
      // günün kahramanı: portrenin üstünde taç
      if (h.gunun && M("ikon_tac")) k.add([this.add.image(-52, -58, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(16766080).setDisplaySize(130, 130), wt(C(this, -52, -60, "ikon_tac", 1).setOrigin(0.5), 74)]);
      return { h, k, cd, yaz, can: cz[1], por, ik, isk };
    });
  }
  pencere(bas, PW, PH) {
    let c = (this.pn = this.add.container(T / 2, w / 2 + 20).setDepth(100)),
      k = Tt(this, 0.6);
    (k.setPosition(-T / 2 - 1500, -w / 2 - 800), c.add([k, pe(this, 0, 0, PW, PH, bas)]));
    return c;
  }
  duraklat() {
    if (this.pn?.active || this.b.bitti) return;
    this.b.dur = !0;
    (this.b.tweens.pauseAll(), (this.b.time.paused = !0));
    let c = this.pencere(m("hud.paused"), 760, 460),
      dv = () => (c.destroy(), this.b.tweens.resumeAll(), (this.b.time.paused = !1), (this.b.dur = !1));
    c.add([F(this, 0, -50, 480, 100, m("hud.resume"), dv, "gold", { size: 36 }), F(this, 0, 90, 480, 92, m("hud.quit"), () => this.b.scene.start("Map"), "stone", { size: 32 })]);
  }
  sonuc(s) {
    (this.dy?.destroy(), odulSesi(this));
    let hak = bekciHak(),
      reklam = !hak && !(bekciKayit().ek > 0),
      c = this.pencere(m(s.yikim ? "bk.zafer" : "bk.sonuc"), 1040, 740),
      y = (t, yy, st) => c.add(sigdir(this.add.text(0, yy, t, st).setOrigin(0.5), 900));
    c.add(wt(this.add.image(0, -205, "bk_madalyon"), 200));
    y(m("bk.hasar", { n: sayiYaz(s.puan) }), -74, z(46, "#f4dc90", "900"));
    y((s.yikim ? m("bk.yikim", { n: s.yikim }) + "  ·  " : "") + m("bk.kalan", { y: Math.floor(s.oran * 100) }), -18, z(32, "#e9e1cc", "800"));
    y(m("bk.bugun", { n: sayiYaz(s.bugun) }) + "  ·  " + (s.rekor ? m("bk.rekorYeni") : m("bk.rekor", { n: sayiYaz(bekciKayit().rekor) })), 32, z(32, s.rekor ? "#ffcf7a" : "#d9d0b8", "800"));
    let par = [["ikon_hazine", s.od.treasure], ["ikon_elmas", s.od.diamonds]].filter(([, n]) => n > 0).map(([i, n]) => [i, "+" + sayiYaz(n)]);
    for (let t in s.tas) par.push(["tas_" + t, "+" + s.tas[t] + " " + m("pz." + t)]);
    let ks = par.map(([i, t]) => {
        let k = this.add.container(0, 112),
          tx = this.add.text(0, 0, t, z(38, "#ffd27a", "900")).setOrigin(0, 0.5),
          v = M(i) ? wt(C(this, 32, 0, i, 1).setOrigin(0.5), 64) : null;
        (v && k.add(v), tx.setX(v ? 74 : 0), k.add(tx), (k.gen = (v ? 74 : 0) + tx.width));
        return k;
      }),
      top = ks.reduce((a, k) => a + k.gen, 0) + 50 * (ks.length - 1),
      ol = Math.min(1, 900 / Math.max(1, top)),
      x = (-top * ol) / 2;
    for (let k of ks) (k.setX(x).setScale(ol), (x += (k.gen + 50) * ol), c.add(k));
    let alt = sigdir(this.add.text(0, 180, m(s.yikim ? "bk.sonraki" : "bk.ipucu", { n: this.b.sev }), z(30, "#e9e1cc", "800")).setOrigin(0.5), 820);
    c.add(alt);
    // ligdeki yeni yeri: geldiğinde aynı satıra yazılır
    Lig.acik() && Lig.bugun(!0).then((v) => alt.scene && sigdir(alt.setScale(1).setText(m("lig.k" + v.kad) + "  ·  " + m("lig.sira", { n: v.sira, k: v.t.length }) + (this.b.itt ? "  ·  " + m("itt.kazandin", { n: this.b.itt }) : "")).setColor("#ffd560"), 820), () => {});
    let iki = hak || reklam,
      yeniden = () => (this.scene.stop(), this.b.scene.restart());
    c.add(F(this, iki ? -215 : 0, 266, 380, 92, m("end.map"), () => this.b.scene.start("Map"), iki ? "stone" : "gold", { size: 32 }));
    if (hak) c.add(F(this, 215, 266, 380, 92, m("bk.tekrar", { n: hak }), yeniden, "gold", { size: 32 }));
    else if (reklam) {
      let mesgul = !1;
      c.add(F(this, 215, 266, 400, 92, m("bk.ek"), async () => mesgul || ((mesgul = !0), (await bekciEkHak(this)) ? yeniden() : (mesgul = !1)), "gold", { size: 32, icon: habercisiz() ? null : "ikon_oynat" }));
    }
    (c.setScale(0.9).setAlpha(0), this.tweens.add({ targets: c, scale: Math.min(1, (T - 60) / 1080), alpha: 1, duration: 260, ease: "Back.Out" }));
  }
}
// günde bir kez reklamla (Habercisiz'de beklemeden) dördüncü saldırı; elmasla satılmaz
async function bekciEkHak(sc) {
  if (bekciKayit().ek > 0 || !(await reklamIzle(sc, "bekci"))) return !1;
  ((bekciKayit().ek = 1), j());
  return !0;
}
