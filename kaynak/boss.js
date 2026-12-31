// ===== MÜHRÜN BEKÇİSİ: dört kahramanlı boss savaşı (27 Ara). Ölçüler araclar/boss/kukla.py ile aynıdır. =====
// Dünya birimi: arena resmi 3072x2048. Bekçi çukurda belden yukarı durur, yürümez; parçaları eklemlerinden döner (iki kemikli kol).
var BK_SURE = 30, // otomatik savaş (kullanıcı, 31 Ara): kısa sürer, 2x ve hemen tamamla vardır
  BK_GUC = 2, // süre üçte bire indi: düz vuruş bu kadar güçlü, büyüler bu kadar sık; toplam hasar eski ölçüde kalır
  AR_BUYU_SEV = [1, 5, 12], // arena yeteneği kahramanın hangi seviyesinde açılır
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
  BK_YER = { aldric: [1450, 1250], thorgar: [1800, 1550], sarya: [860, 1190], velmora: [650, 1420] },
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

// savaş raporu: kahramanın vurduğu, yediği, engellediği ve yetenek başına yaptığı
var AR_VURUS = 0.7; // arenada saldırılar daha sık
function arIst() {
  return { vur: 0, alinan: 0, engel: 0, kritik: 0, enb: 0, dusme: 0, yet: {} };
}
function arYet(h, id) {
  return (h.ist.yet[id] ??= { n: 0, d: 0 });
}
function arVurdu(h, n, kr, sp) {
  if (!h) return;
  ((h.ist.vur += n), (h.ist.enb = Math.max(h.ist.enb, n)), kr && (h.ist.kritik += 1), sp && (arYet(h, sp).d += n));
}
// "Hemen Tamamla" sürerken çizim ve ses istenmez
var AR_BOS_FX = new Proxy({}, { get: () => () => !0 });

class BekciKahraman {
  constructor(s, id, x, y) {
    let d = he[id],
      sev = Ne(P().heroXp[id] ?? 0);
    ((this.s = s), (this.id = id), (this.def = d), (this.x = this.hx = x), (this.y = this.hy = y));
    this.ev = { x, y };
    this.carp = heroCarpan(id);
    this.guc = (1 + (sev - 1) * 0.06) * (1 + (tac("kahraman") * TAC.kahraman.adim) / 100) * this.carp.guc;
    this.gunun = bekciGunun() === id;
    this.can = this.canT = Math.round(d.hp * (this.guc / this.carp.guc) * this.carp.can * 1.6);
    ((this.sev = sev), (this.ist = arIst()));
    this.buyuKur(0.2);
    ((this.sag = !0), (this.yuz = 1), (this.vurT = Math.random()*0.5), (this.faz = Math.random() * 3), (this.bosT = 0), (this.tek = null));
    this.ky = kiyafet(id);
    this.sanat = this.ky?.art ?? "kahraman_" + id;
    this.olcek = 238 / 153;
    this.golge = Golge(s, x, y, 150, 44, 0.5);
    this.isaret = M("sv_secim") ? s.add.image(x, y, "sv_secim").setDisplaySize(190, 62) : null;
    this.img = Ft(s, this.sanat + "_yuru", "kahraman_" + id, this.olcek);
    this.isaretB = this.isaret && [this.isaret.scaleX, this.isaret.scaleY];
  }
  // arena yetenekleri: ilki baştan, ikincisi 5. seviyede; kahraman sırası gelince kendisi yapar
  buyuKur(k) {
    this.buyuler = [...this.def.spells, { id: "usta_" + this.id, nameKey: "ar.usta." + this.id, cooldown: 62 }].slice(0, AR_BUYU_SEV.filter((n) => this.sev >= n).length).map((sp, i) => {
      let tam = sp.cooldown * k * (this.taraf ? 1 : 1 - (tac("buyu") * TAC.buyu.adim) / 100) * (this.carp.bekleme ?? 1);
      return { sp, i, tam, t: tam * (0.3 + 0.35 * i + Math.random() * 0.2) };
    });
    this.sira = 0;
  }
  buyuAdim(e) {
    for (let b of this.buyuler) if (b.t > 0) b.t -= e;
    if (this.sira > 0) return void (this.sira -= e);
    // takım yeteneklerini sırayla yapar: efektler ve adlar üst üste binmez
    let sr = (this.s.buyuSira ??= [0, 0]),
      tr = this.taraf ?? 0,
      b = !this.tek && this.s.t >= sr[tr] && this.buyuler.find((q) => q.t <= 0);
    if (b && this.s.buyu(this, b)) ((sr[tr] = this.s.t + 0.95), (b.t = b.tam), (this.sira = 1.4), (arYet(this, b.sp.id).n += 1));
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
      d = Math.hypot((this.x - c.x) / (c.rx + 330), (this.y - c.y) / (c.ry + 330));
    return d <= 1;
  }
  darbe(n) {
    if (!this.sag) return;
    let ham = n;
    if (this.s.kalkanT > 0) n *= 0.4;
    n = Math.round(n * (1 - this.def.armor));
    ((this.ist.alinan += Math.min(n, this.can)), (this.ist.engel += ham - n));
    this.can -= n;
    this.s.fx.damageNumber(this.x, this.y - 230, n, !1);
    this.img.setTint(16746632);
    this.s.sonra(110, () => this.img.scene && this.img.clearTint());
    if (this.can > 0) return;
    ((this.can = 0), (this.sag = !1), (this.kalkT = 5), (this.ist.dusme += 1), (this.tek = null));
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
      this.can = Math.min(this.canT, this.can + this.canT * 0.02 * e);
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
          this.buyuAdim(e);
          this.yuz = s.bas.x >= this.x ? 1 : -1;
          this.vurT -= e;
          if (this.vurT <= 0) ((this.vurT = (this.def.rate * AR_VURUS) / ((this.carp.hiz ?? 1) * (s.kizT > 0 ? 1.35 : 1))), this.vur());
          if (!this.tek) {
            let k = this.sanat + "_saldiri";
            (this.sayfa(k), Se(this.img, k, (1 - Math.max(0, this.vurT) / (this.def.rate * AR_VURUS) + ui) % 1));
          }
        } else if (!this.tek) {
          let k = Q(this.sanat + "_bekle") ? this.sanat + "_bekle" : this.sanat + "_yuru";
          ((this.faz += e / (this.ky?.nefes ?? 6)), this.sayfa(k), Se(this.img, k, k.endsWith("bekle") ? this.faz : 0));
        }
        // işaretten kaçan kahraman tehlike geçince yerine döner
        if (!s.bitti && (this.bosT += e) > 0.35 && !s.uyarilar.some((o) => s.icinde(o, this.ev))) this.git(this.ev.x, this.ev.y);
      }
    }
    this.img.setPosition(this.x, this.y).setDepth(this.y);
    this.golge.setPosition(this.x, this.y).setDepth(-800);
    this.isaret?.setPosition(this.x, this.y).setDepth(-799).setVisible(this.sag).setAlpha(0.6);
  }
  vur() {
    let s = this.s,
      kr = Math.random() < (this.id === "sarya" ? 0.25 : 0) + (this.carp.kritik ?? 0),
      n = mt(this.def.damage) * this.vurus * BK_GUC * (kr ? 2 : 1);
    Ie("ses_kahraman_" + this.id + "_saldiri", null, { volume: 0.4, minGapMs: 260, maxLive: 1 });
    if (this.yakin) return void s.sonra(140, () => s.hasar(n, kr, this.x + this.yuz * (130 + Math.random() * 50), this.y - 150 - Math.random() * 60, this));
    let hx = s.bas.x + 40 + Math.random() * 180,
      hy = s.bas.y + 60 + Math.random() * 260;
    s.mermi(this.id === "sarya" ? "ok" : "buyu", this.x + this.yuz * 40, this.y - 165, hx, hy, 0.32, () => s.hasar(n, kr, hx, hy, this));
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
  // savaşın kendi saati: hız düğmesi ve hemen tamamla aynı akışı kullanır
  sonra(ms, cb) {
    this.isler.push({ t: ms / 1000, cb });
  }
  isAdim(e) {
    for (let i of [...this.isler]) if ((i.t -= e) <= 0) (this.isler.splice(this.isler.indexOf(i), 1), i.cb());
  }
  sars(sure, guc) {
    this.atla || this.cameras.main.shake(sure, guc);
  }
  hizVer(n) {
    ((this.speed = n), (this.tweens.timeScale = n), (P().arenaHiz = n), j());
  }
  update(_, dms) {
    if (!this.basladi || this.dur) return;
    let top = Math.min(0.05, dms / 1000) * (this.speed ?? 1);
    for (; top > 0.0001; top -= 0.05) this.adim(Math.min(0.05, top));
  }
  tamamla() {
    if (!this.basladi || this.dur || this.bitti) return;
    let fx = this.fx,
      ses = Ee.muted;
    ((this.atla = !0), (this.fx = AR_BOS_FX), (Ee.muted = !0));
    try {
      for (let i = 0; i < 3000 && !this.bitti; i++) this.adim(0.05);
    } finally {
      ((this.atla = !1), (this.fx = fx), (Ee.muted = ses));
    }
  }
  init(e) {
    this.data0 = e ?? {};
    ((this.isler = []), (this.atla = !1), (this.kizT = 0), (this.muhurT = 0), (this.buyuSira = [0, 0]));
    // aynı sahne yeniden açılınca eski savaşın durumu yükleme sırasında çalışmasın
    ((this.basladi = !1), (this.bitti = !1), (this.dusuyor = !1), (this.dur = !1), (this.yukA = null), (this.kolG = null), (this.kahr = []), (this.uyarilar = []), (this.mermiler = []));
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
      l.push("kahraman_" + id, "kahraman_" + id + "_portre", ...he[id].spells.map((sp, i) => buyuIkon(id, i, sp.id)), "usta_" + id, "efx_usta_" + id);
    }
    l.push("efx_kuzgun_suru", "efx_meteor", "efx_ates", "efx_kraliyet_muhafizi", "efx_kalkan_duvari", "efx_avci_isareti", "efx_yildirim", "efx_buz", "efx_ors_darbesi", "efx_kritik", "ar_isaret_k", "ar_isaret_m", "sv_secim", "sv_boss_cerceve", "sv_boss_dolgu", "isaret_dustu", "brf_kahraman_yuva", "dugme_yuvarlak", "efx_halka", ...Object.keys(zt).filter((k) => /^(ui_|portre_)/.test(k)), "ikon_duraklat", "ikon_hiz", "z_fiyat_plakasi", "z_isik", "brf_baslik_kurdelesi", "vinyet");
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
    let ad = Yazi(this, W / 2, H - 230 * k, G(this.YAZI[0]), { fontFamily: DD, fontStyle: "900", fontSize: Math.round(76 * k) + "px", color: "#f4dc90", stroke: "#1a1206", strokeThickness: 8 * k });
    (ad.width > W * 0.9 && ad.setScale((W * 0.9) / ad.width), ek.push(ad));
    ek.push(Yazi(this, W / 2, H - 164 * k, this.YAZI[1], { ...z(Math.round(34 * k), "#e9e1cc", "800") }));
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
    this.data0.saatli ? stKullan(this.data0.saatli) : ((kay.kul += 1), j());
    this.sev = kay.sev;
    ((this.canT = bekciCan(this.sev)), (this.can = this.canT), (this.sert = Math.pow(1.13, this.sev - 1)));
    ((this.sure = BK_SURE), (this.puan = 0), (this.yikim = 0), (this.sevPuan = 0), (this.evre = 1), (this.kalkanT = 0), (this.sersemT = 0), (this.saldiriT = 1.2), (this.uyarilar = []), (this.mermiler = []), (this.bitti = !1), (this.t = 0), (this.dur = !1));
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
    // dirsek ve bilek kayaları: kol açılınca parçaların kesik uçları ve aralarındaki boşluk görünmez
    for (let y of ["y", "u"]) for (let e of ["dirsek_", "bilek_"]) this.gov[e + y] = this.add.image(0, 0, "bk_eklem_" + y).setDepth(108);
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
    this.hizVer(P().arenaHiz === 2 ? 2 : 1);
    this.poz(0);
    this.basladi = !0;
    this.scene.launch("BekciHud");
    // giriş: bekçi çukurdan kükreyerek yükselir
    this.yukselt(620, 0, 0.1, 1.1, "Cubic.easeInOut", () => {
      this.kukre(0.9);
      for (let y of ["u", "y"]) ((this.kol[y].tut = !1), (this.kol[y].sira = [{ ...BK_BOS[y], s: 0.6, e: "Sine.easeInOut" }]));
    });
    this.sars(1300, 0.004);
    V("tas_kaydirma", { volume: 0.6 });
  }
  // yak: az kişilik dövüşte kamera yaklaşır, kahramanlar büyük görünür
  kameraKur(yak = 1, merkez) {
    // kamera: arena ekranı bütünüyle örter, güvenli bölge her oranda görünür
    let c = this.cameras.main,
      kk = Math.max(T / 3072, w / 2048) * yak,
      vh = w / kk;
    this.kk = kk;
    this.gorunur = { x0: 1536 - T / kk / 2, x1: 1536 + T / kk / 2, y0: 0, y1: 0 };
    let cy = Phaser.Math.Clamp(merkez ?? (vh < 1300 ? 1000 : 1040), vh / 2, 2048 - vh / 2);
    ((this.gorunur.y0 = cy - vh / 2), (this.gorunur.y1 = cy + vh / 2));
    (c.setZoom(kk * q), c.centerOn(1536, cy), c.fadeIn(420, 0, 0, 0));
    this.fx = new Ps(this);
    this.fx.uiScale = 1 / kk;
    // rakamlar arenanın küçültmesine göre büyür: telefonda savaş alanındaki kadar okunur
    let rk = this.fx.rakamYaz.bind(this.fx);
    this.fx.rakamYaz = (t, y, boy, renk, kn, kl) => rk(t, y, Math.round((boy * 1.12) / kk), renk === "#f3dca0" ? "#ffe9b0" : renk, kn, Math.round((kl * 1.2) / kk));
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
  hasar(n, kr, x, y, h, sp) {
    if (this.bitti || this.can <= 0) return;
    n = Math.max(1, Math.round(n * (this.muhurT > 0 ? 1.3 : 1)));
    if (this.dusuyor) return;
    arVurdu(h, Math.min(n, this.can), kr, sp);
    ((this.puan += Math.min(n, this.can)), (this.sevPuan += Math.min(n, this.can)), (this.can = Math.max(0, this.can - n)));
    this.fx.damageNumber(x, y - 40, n, kr);
    kr && this.fx.efx("efx_kritik", x, y, 420, { max: 3, depth: 4900 });
    this.fx.hitSpark(x, y);
    if (this.evre === 1 && this.can > 0 && this.can <= this.canT / 2) this.kiril();
    if (this.can <= 0) this.yikil();
  }
  // Vorgath yıkıldı: süre durur, çukura gömülür ve bir sonraki uyanışla daha güçlü kalkar; savaş süre bitene kadar sürer
  yikil() {
    let kay = bekciKayit();
    ((this.dusuyor = !0), (this.yikim += 1), (kay.sev = this.sev + 1), j());
    (this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
    (this.kukre(1.6), this.sars(1800, 0.009), this.atla || this.cameras.main.flash(300, 210, 150, 255), Ie("ses_boss_kemik_krali_olum", "death", { volume: 0.9 }));
    for (let y of ["u", "y"]) {
      let q = y === "u" ? -1 : 1;
      this.kol[y].sira = [
        { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + q * 300, y: 560, s: 0.6, e: "Cubic.easeOut" },
        { x: 1996 + q * 400, y: 1500, s: 0.4, e: "Bounce.easeOut", yer: 1500 },
        { x: 1996 + q * 330, y: 1215, s: 0.5, e: "Sine.easeInOut", yer: 1200, bit: () => (this.kol[y].tut = !0) },
      ];
    }
    for (let i = 0; i < 7; i++) this.sonra(i * 220, () => (this.fx.explosion(1760 + Math.random() * 460, 700 + Math.random() * 480, 170), V("combo_patlama", { volume: 0.6, minGapMs: 100 })));
    this.yukselt(0, 780, 0.7, 0.9, "Quad.easeIn", () => this.uyan());
  }
  uyan() {
    ((this.sev += 1), (this.canT = this.can = bekciCan(this.sev)), (this.sevPuan = 0), (this.sert = Math.pow(1.13, this.sev - 1)), (this.evre = 1), (this.dusuyor = !1), (this.saldiriT = 1.2), (this.sersemT = 0));
    for (let ad of ["govde", "ust_y", "on_y", "ust_u", "on_u"]) this.gov[ad].setTexture("bk_" + ad).setDisplayOrigin(...(BK_PARCA[ad] ?? [0, 0]).slice(0, 2));
    this.eklemYuz("");
    this.events.emit("uyanis", this.sev);
    this.sars(900, 0.005);
    this.yukselt(780, 0, 0.1, 0.8, "Cubic.easeInOut", () => {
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
    let i = this.add.image(x, y, "ar_isaret_k").setDepth(-700);
    // resimde halkanın gövdesi (alev payı dışında)
    i.setDisplaySize((rx * 2) / 0.934, (ry * 2) / 0.934);
    let o = { tur, i, x, y, rx, ry, sure, t: 0, cb, sx: i.scaleX, sy: i.scaleY };
    this.uyarilar.push(o);
    this.kacis(o);
    V("tas_adim", { volume: 0.5, minGapMs: 300 });
    return o;
  }
  // kahramanlar kendileri kaçar: işaretin içindekilerin bir kısmı son anda kenara koşar
  kacis(o) {
    for (let h of this.kahr) {
      if (!h.sag || !this.icinde(o, h) || Math.random() > 0.45) continue;
      let yon = h.x < o.x ? -1 : 1;
      this.sonra(o.sure * 1000 * 0.36, () => h.sag && !this.bitti && h.git(o.tur === "serit" ? h.x : o.x + yon * (o.rx + 80), o.tur === "serit" ? o.y - o.ry - 60 : h.y));
    }
  }
  icinde(o, h) {
    return Math.hypot((h.x - o.x) / o.rx, (h.y - o.y) / o.ry) < 1;
  }
  ez(o, guc) {
    for (let h of this.kahr) {
      if (!h.sag) continue;
      if (this.icinde(o, h)) h.darbe(guc * BK_VURUS * this.sert);
      else if (o.kacan?.has(h)) this.kusursuz(h);
    }
  }
  // işaretin içindeyken kaçan kahraman
  kusursuz(h) {
    this.fx.ring(h.x, h.y, 110, 9426677, 420, 7);
  }
  // ===== saldırılar =====
  sec() {
    let ay = this.kahr.filter((h) => h.sag);
    if (!ay.length) return;
    let h = ay[Math.floor(Math.random() * ay.length)],
      hz = this.evre === 2 ? 0.78 : 1,
      r = Math.random(),
      ay1 = ay.filter((q) => q.y > 1330 && q.x > 900).length;
    this.saldiriT = (this.evre === 2 ? 2 : 2.6) + (this.sev > 6 ? -0.2 : 0);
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
      this.sars(260, 0.011);
      V("ses_dusman_kemik_dev_saldiri", { volume: 0.9 });
      Ie("kale_darbe", "death", { volume: 0.5 });
      this.krater(p.x, p.y);
      this.ez(o, 118);
    });
    k.sira = [
      { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + sag * 380, y: 590, s: 0.62 * hz, e: "Sine.easeInOut" },
      { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + sag * 400, y: 555, s: 0.45 * hz, e: "Linear" },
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
        bit: () => this.sars(180, 0.006),
      },
      { ...BK_BOS.u, s: 0.6, e: "Sine.easeInOut", el: 1 },
    ];
    this.sonra(1300 * hz, () => V("ses_dusman_kemik_dev_saldiri", { volume: 0.6 }));
  }
  dikenler(ay, hz) {
    this.kukre(1.1 * hz);
    for (let h of ay.slice(0, this.evre === 2 ? 4 : 3))
      this.uyar("daire", h.x, h.y, 165, 80, 1.3 * hz, (o) => {
        if (this.atla) return this.ez(o, 78);
        let d = this.add.image(o.x, o.y + 34, "bk_diken").setOrigin(0.5, 0.94).setDepth(o.y + 40);
        let b = 280 / d.width;
        (d.setScale(b, 0.02), this.tweens.add({ targets: d, scaleY: b, duration: 130, ease: "Back.Out" }), this.tweens.add({ targets: d, scaleY: 0.02, alpha: 0, delay: 900, duration: 260, onComplete: () => d.destroy() }));
        (this.fx.dust(o.x, o.y, !0), V("ses_dusman_kemik_dev_olum", { volume: 0.7, minGapMs: 120 }), this.sars(140, 0.005), this.ez(o, 78));
      });
  }
  atesTopu(h, hz) {
    this.agiz = 0.9;
    let p = { x: h.x, y: h.y };
    this.uyar("daire", p.x, p.y, 185, 90, 1.35 * hz, (o) => {
      (this.fx.flash(p.x, p.y - 30, 11032055, 260, 320), this.fx.burst(p.x, p.y - 20, "parcacik", 22, 11032055, 190, 520, 2.4), this.sars(140, 0.005), V("combo_patlama", { volume: 0.7 }), this.ez(o, 86));
    });
    this.sonra(720 * hz, () => !this.bitti && this.mermi("ates", this.bas.x, this.bas.y + 110, p.x, p.y - 20, 0.63 * hz, () => {}));
  }
  tasYagmuru(ay, hz) {
    this.kukre(1.2 * hz);
    let y = ay.map((h) => [h.x, h.y]);
    for (let i = 0; i < 3; i++) y.push([700 + Math.random() * 1500, 1360 + Math.random() * 300]);
    y.forEach(([x, yy], i) => {
      let p = this.zemin(x, yy),
        s = (1.35 + i * 0.16) * hz;
      this.uyar("daire", p.x, p.y, 170, 82, s, (o) => (this.krater(p.x, p.y, 0.72), this.sars(130, 0.006), V("ses_dusman_kemik_dev_saldiri", { volume: 0.7, minGapMs: 80 }), this.ez(o, 84)));
      this.sonra((s - 0.5) * 1000, () => !this.bitti && this.mermi("tas", p.x + 90, this.gorunur.y0 - 200, p.x, p.y - 80, 0.5, () => {}));
    });
  }
  krater(x, y, o = 1) {
    if (this.atla) return;
    let c = this.add.image(x, y + 6, "bk_krater").setDepth(-720);
    (c.setScale((560 * o) / c.width).setAlpha(0.95), this.tweens.add({ targets: c, alpha: 0, delay: 2600, duration: 1400, onComplete: () => c.destroy() }), this.fx.dust(x, y, !0), this.fx.dust(x + 60, y + 10, !0));
  }
  kukre(s) {
    ((this.agiz = s), Ie("ses_boss_kemik_krali_yetenek", "boss_uyari", { volume: 0.8, minGapMs: 900 }), this.sars(s * 500, 0.003));
  }
  kiril() {
    this.evre = 2;
    ((this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = [])), (this.saldiriT = 1.6));
    for (let y of ["u", "y"]) this.kol[y].sira = [{ x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + (y === "u" ? -420 : 420), y: 760, s: 0.45, e: "Cubic.easeOut" }, { x: BK_KOK.x + BK_OMUZ[y].x * 1.12 + (y === "u" ? -440 : 440), y: 740, s: 0.7, e: "Linear" }, { ...BK_BOS[y], s: 0.7, e: "Sine.easeInOut" }];
    (this.kukre(1.4), this.atla || this.cameras.main.flash(260, 190, 120, 255), this.sars(700, 0.012));
    for (let ad of ["govde", "ust_y", "on_y", "ust_u", "on_u"]) this.gov[ad].setTexture("bk_" + ad + "_k").setDisplayOrigin(...(BK_PARCA[ad] ?? [0, 0]).slice(0, 2));
    this.eklemYuz("_k");
    for (let i = 0; i < 9 && !this.atla; i++) {
      let t = wt(this.add.image(1960 + (Math.random() - 0.5) * 420, 820 + Math.random() * 260, "bk_tas"), 60 + Math.random() * 70).setDepth(2900),
        a = Math.random() * Math.PI * 2;
      this.tweens.add({ targets: t, x: t.x + Math.cos(a) * 520, y: t.y + 260 + Math.random() * 320, angle: 400 * (Math.random() - 0.5), duration: 900, ease: "Quad.In", onComplete: () => t.destroy() });
    }
    (this.fx.burst(1960, 900, "parcacik", 30, 11032055, 460, 800, 3), this.fx.ring(1960, 1200, 620, 11032055, 700, 16), V("ses_dusman_kemik_dev_olum", { volume: 1 }));
    this.events.emit("evre2");
  }
  buyu(h, b) {
    if (!h.sag || this.bitti || this.dusuyor || this.yuk > 60) return !1;
    let id = b.sp.id,
      g = h.vurus * (h.carp.buyuGuc ?? 1);
    if (Q(h.sanat + "_yetenek")) ((h.yuz = this.bas.x > h.x ? 1 : -1), h.oyna(h.sanat + "_yetenek", 0.85));
    Ie("ses_kahraman_" + h.id + "_buyu" + (Jt === "en" ? "_en" : ""), null, { volume: 0.95, minGapMs: 4000, maxLive: 1, detune: 0 });
    let vur = (n, ad, x, y) => {
        for (let i = 0; i < ad; i++) this.sonra(i * 130, () => this.hasar(n * (0.9 + Math.random() * 0.2), i === ad - 1, x + (Math.random() - 0.5) * 160, y + (Math.random() - 0.5) * 120, h, id));
      },
      sersem = (sn) => {
        ((this.sersemT = Math.max(this.sersemT, sn)), this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
        for (let y of ["u", "y"]) this.kol[y].sira = [{ ...BK_BOS[y], y: BK_BOS[y].y + 30, s: 0.4, e: "Quad.easeOut" }];
      },
      EF = "efx_usta_" + h.id,
      bx = this.bas.x + 60,
      by = this.bas.y + 180;
    if (id === "royalGuard") {
      this.kalkanT = 4;
      for (let q of this.kahr) if (q.sag) (this.fx.efx("efx_kraliyet_muhafizi", q.x, q.y, 330, { max: 4 }), this.fx.ring(q.x, q.y, 130, 13081150, 500, 9));
      vur(20 * g, 2, 1900, 1000);
    } else if (id === "shieldWall") {
      // sur Vorgath'ın önüne iner: hamlesi yarıda kalır
      (sersem(1.5), this.fx.efx("efx_kalkan_duvari", 1880, 1330, 760, { max: 1 }), this.sars(220, 0.008), vur(48 * g, 1, 1880, 1050));
    } else if (id === "usta_aldric") (this.fx.efx(EF, 1880, 1290, 1050, { max: 1 }), (this.kalkanT = Math.max(this.kalkanT, 2.5)), this.sonra(380, () => (this.sars(300, 0.012), vur(125 * g, 1, 1890, 1000))));
    else if (id === "usta_sarya") (this.fx.efx(EF, bx, by + 420, 1000, { max: 1 }), this.sonra(480, () => vur(20 * g, 7, bx, by)));
    else if (id === "usta_velmora") (this.fx.efx(EF, 1930, 1290, 1100, { max: 1 }), this.sonra(420, () => (this.sars(300, 0.01), vur(38 * g, 4, 1930, 940))));
    else if (id === "usta_thorgar") (this.fx.efx(EF, 1900, 1330, 1050, { max: 1 }), this.sonra(400, () => (sersem(1.6), this.sars(380, 0.014), vur(115 * g, 1, 1900, 1050))));
    else if (id === "ravenSwarm") (this.fx.efx("efx_kuzgun_suru", bx, by - 50, 900, { max: 1 }), this.sonra(350, () => vur(17 * g, 6, bx, by)));
    else if (id === "huntersMark") {
      ((this.muhurT = 5), this.fx.efx("efx_avci_isareti", bx, by - 60, 620, { max: 1 }), this.fx.ring(bx, by, 260, 14172722, 600, 12), vur(40 * g, 1, bx, by));
    } else if (id === "meteor") (this.fx.efx("efx_meteor", 1930, 960, 1150, { max: 1 }), this.sonra(700, () => (this.sars(260, 0.01), this.fx.explosion(1930, 900, 300), vur(90 * g, 1, 1930, 860))));
    else if (id === "elementStorm")
      ["efx_yildirim", "efx_ates", "efx_buz", "efx_yildirim", "efx_ates"].forEach((k, i) =>
        this.sonra(i * 190, () => {
          let x = 1780 + Math.random() * 340,
            y = 760 + Math.random() * 360;
          (this.fx.efx(k, x, y, 520, { max: 3 }), this.fx.flash(x, y, [9426677, 16751168, 8442111][i % 3], 200, 260), vur(24 * g, 1, x, y));
        }),
      );
    else if (id === "forgeFire") {
      this.kizT = 5;
      for (let q of this.kahr) if (q.sag) ((q.can = Math.min(q.canT, q.can + q.canT * 0.12)), this.fx.efx("efx_ates", q.x, q.y - 30, 300, { max: 4 }), this.fx.ring(q.x, q.y, 140, 16757575, 500, 9));
      vur(26 * g, 1, 1900, 1000);
    } else {
      sersem(1.8);
      (this.fx.efx("efx_ors_darbesi", h.x + h.yuz * 150, h.y, 620, { max: 1 }), this.fx.ring(h.x, h.y, 420, 16757575, 600, 14), this.sars(320, 0.01), V("ses_dusman_kemik_dev_saldiri", { volume: 1 }), vur(64 * g, 1, 1900, 1000));
    }
    this.events.emit("buyu", h, b);
    return !0;
  }
  // ===== kukla =====
  eklemYuz(ek) {
    for (let y of ["y", "u"]) (this.gov["dirsek_" + y].setTexture("bk_eklem_" + y + ek), this.gov["bilek_" + y].setTexture("bk_eklem_" + y));
  }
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
      // dirsek dışa bükülür; el omzun üstüne kalkınca aşağı döner ki üst kol omuz zırhının yanından çıksın (yoksa dirsek havada duruyordu)
      buk = (k.buk = (k.buk ?? 1) + ((dy < -40 ? -1 : 1) - (k.buk ?? 1)) * Math.min(1, (this.pozE ?? 0) * 9)),
      a1 = ba + (y === "u" ? al : -al) * buk,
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
    (this.koy("dirsek_" + y, ex, ey, (R(a1) + R(a2)) / 2, 1.02 * st), this.koy("bilek_" + y, bx, by, R(a2), 0.8 * st));
    let mk = this.yuk > 90;
    for (let ad of ["ust_" + y, "on_" + y, "dirsek_" + y, "bilek_" + y]) mk ? this.gov[ad].mask || this.gov[ad].setMask(this.maske) : this.gov[ad].mask && this.gov[ad].clearMask();
    k.dus && !this.gov[f].mask && this.gov[f].setMask(this.maske);
    let D = k.yer ? k.yer + 20 : 106;
    (this.gov[f].setDepth(D), this.gov["on_" + y].setDepth(D + 1), this.gov["dirsek_" + y].setDepth(D + 1.2), this.gov["bilek_" + y].setDepth(D + 1.1));
    this.golgeKol(y, k);
  }
  golgeKol(y, k) {
    let g = ((this.kolG ??= {})[y] ??= Golge(this, 0, 0, 260, 84, 0.5).setDepth(-710)),
      yer = k.yer ?? Math.max(1500, k.y + 40),
      u = Phaser.Math.Clamp((yer - k.y) / 900, 0, 1);
    g.setPosition(k.x, yer).setScale(1 - u * 0.4).setAlpha((1 - u) * (this.yuk > 5 && !k.yer ? 0 : 1) * (k.dus || k.y < 1300 ? 0 : 1));
  }
  poz(e) {
    this.pozE = e;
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
  adim(e) {
    this.t += e;
    this.isAdim(e);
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
    if (this.kizT > 0) this.kizT -= e;
    if (this.muhurT > 0) this.muhurT -= e;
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
    (this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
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
    this.st = this.data0.saatli ? stPuan(60 + Math.round(50 * Math.min(2, this.yikim + oran))) : null;
    this.kukre(1.1);
    this.sonra(this.atla ? 250 : 1100, () => this.events.emit("sonuc", { yikim: this.yikim, oran, sn, od, tas, rekor, puan, bugun: kay.bugun }));
  }
}

// arena takımı: açılan her kahraman yanına katılır, kilitliler soluk durur ve ne zaman geleceğini söyler
function arTakim(sc, t, x, y, dx, dy, r) {
  BK_SIRA.slice()
    .sort((a, b) => kahramanKatilim(a) - kahramanKatilim(b))
    .forEach((id, i) => {
      let ac = kahramanAcik(id),
        k = sc.add.container(x + dx * i, y + dy * i),
        p = Ae(sc, 0, 0, r, "kahraman_" + id + "_portre", he[id].color);
      k.add(p.setAlpha(ac ? 1 : 0.35));
      if (M("brf_kahraman_yuva")) {
        let f = sc.add.image(0, 0, "brf_kahraman_yuva");
        k.add(f.setScale((r * 2 + 8) / 0.743 / f.width).setAlpha(ac ? 1 : 0.6));
      }
      if (!ac) k.add(wt(C(sc, 0, 0, "ikon_kilit", 1).setOrigin(0.5), r * 0.9));
      let zn = sc.add.zone(0, 0, r * 2.2, r * 2.2).setInteractive({ useHandCursor: !0 }),
        ad = m(he[id].nameKey).replace(/^(Sir|Sör) /, "").split(" ")[0];
      (zn.on("pointerup", () => sc.toast(ac ? ad + "  ·  " + m("ar.sev", { n: Ne(P().heroXp[id] ?? 0) }) : m("ar.katilir", { ad, n: kahramanKatilim(id) }))), k.add(zn), t.add(k));
    });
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
    let sag = Math.min((1690 - 1536) * b.kk + T / 2 - 14, T - 230 - Be),
      G0 = Math.min(760, sag - 30),
      c = this.add.container((this.cx = sag - G0 / 2), 90),
      fr = this.add.image(0, 24, "sv_boss_cerceve");
    ((this.G0 = G0), fr.setScale(G0 / fr.width));
    let iw = G0 * 0.839,
      ih = fr.displayHeight * 0.384,
      x0 = -G0 / 2 + G0 * 0.08,
      yc = 24 - 0.004 * fr.displayHeight;
    this.iz = this.add.image(x0, yc, "ui_dolgu_altin").setOrigin(0, 0.5).setDisplaySize(iw, ih).setAlpha(0.6);
    this.dol = this.add.tileSprite(x0, yc, iw, ih, "sv_boss_dolgu").setOrigin(0, 0.5);
    ((this.dol.tileScaleY = ih / 32), (this.iw = iw));
    let ad = Yazi(this, 0, -36, G(m("bk.kisa")) + "  ·  " + m("bk.sev", { n: b.sev }), { ...rolStil("deger_altin"), stroke: "#120a04", strokeThickness: 4 });
    c.add([this.add.image(x0, yc, "ui_dolgu_mavi").setOrigin(0, 0.5).setDisplaySize(iw, ih).setTint(0x1c1c2a), this.iz, this.dol, fr, this.add.nineslice(0, -36, "z_fiyat_plakasi", void 0, ad.width + 150, 68, 40, 40, 28, 28), ad]);
    Cam(this, c.list.at(-2), c);
    this.sureT = Yazi(this, 0, 92, "", { ...rolStil("deger_altin"), fontSize: "44px", stroke: "#120a04", strokeThickness: 5 });
    c.add([this.add.nineslice(0, 92, "z_fiyat_plakasi", void 0, 210, 66, 40, 40, 28, 28), this.sureT]);
    Cam(this, c.list.at(-2), c);
    hs(this, T - 92 - Be, 80, 126, "ikon_duraklat", () => this.duraklat());
    this.yuvaKur();
    this.altKur();
    b.events.on("evre2", () => this.duyur(m("bk.evre2")));
    b.events.on("uyanis", (n) => (ad.setText(G(m("bk.kisa")) + "  ·  " + m("bk.sev", { n })), this.duyur(m("bk.uyandi", { n }), 2600)));
    b.events.once("sonuc", (s) => this.sonuc(s));
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => (b.events.off("evre2"), b.events.off("uyanis"), b.events.off("sonuc")));
  }
  duyur(t, s = 2400) {
    this.dy?.destroy();
    let c = (this.dy = this.add.container(T / 2, w * 0.79)),
      y = Yazi(this, 0, 0, t, { ...z(38, "#f4e6c0", "900"), align: "center", wordWrap: { width: this.G0 - 150 } });
    (c.add([us(this, y.width + 130, y.height + 74), y]), c.setAlpha(0), c.setPosition(this.cx, 230 + (y.height + 74) / 2));
    (this.tweens.add({ targets: c, alpha: 1, duration: 220 }), this.tweens.add({ targets: c, alpha: 0, delay: s, duration: 300, onComplete: () => c.destroy() }));
  }
  update(_, d) {
    let b = this.b;
    if (!b?.basladi) return;
    let o = b.can / b.canT;
    (this.dol.setSize(Math.max(1, this.iw * o), this.dol.height).setVisible(o > 0), (this.iz.displayWidth += (this.iw * o - this.iz.displayWidth) * Math.min(1, d / 260)), (this.dol.tilePositionX -= d * 0.03));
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
        o = h.can / h.canT;
      y.can.ver(Math.max(0, o)).renk(o < 0.35 ? "kirmizi" : "yesil");
      y.por.setAlpha(h.sag ? 1 : 0.4);
      for (let q of y.yet) {
        // dolarken simge aşağıdan yukarı renklenir, dolunca yuva altın ve ışıklı olur
        let kal = h.sag ? Math.max(0, q.b.t) / q.b.tam : 1,
          hz = kal <= 0;
        if (hz !== q.hz) ((q.hz = hz), q.yv.setTexture(hz ? "ui_yuva_hazir" : "ui_yuva_dolum"));
        let H = q.par.height,
          k = H * Math.min(1, kal);
        q.par.setCrop(0, k, q.par.width, H - k);
      }
    }
  }
  yuvaKur() {
    let b = this.b;
    // portreler: kahraman kendisi savaşır; can çubuğu altta, yetenekleri yanında dolar
    this.yuva = b.kahr.map((h, i) => {
      let x = Be + 92 + i * 196, // çentik ve yuvarlak köşe payı (28 Ara)
        y = w - 118,
        k = this.add.container(x, y),
        por = Ae(this, 0, 0, 62, "kahraman_" + h.id + "_portre", h.def.color),
        f = this.add.image(0, 0, "brf_kahraman_yuva"),
        cz = Cubuk(this, 0, 92, 168, 40, "yesil");
      (f.setScale((62 * 2 + 8) / 0.743 / f.width), f.setY(0.006 * f.displayHeight));
      k.add([por, f, cz]);
      let yet = h.buyuler.map((q, n) => {
        let uc = h.buyuler.length > 2,
          sm = () => wt(C(this, 0, 0, buyuIkon(h.id, q.i, q.sp.id), 1).setOrigin(0.5), 50),
          yv = this.add.image(0, 0, "ui_yuva_dolum").setScale(84 / 208),
          sol = sm().setTint(0x4a5068),
          par = sm(),
          ik = this.add.container(...(uc ? [[50, -60], [78, 0], [50, 60]][n] : [68, n ? 38 : -42]), [yv, sol, par]).setScale(uc ? 0.84 : 1);
        k.add(ik);
        return { b: q, ik, yv, par, hz: !1 };
      });
      // günün kahramanı: portrenin üstünde taç
      if (h.gunun && M("ikon_tac")) k.add([this.add.image(-52, -58, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(16766080).setDisplaySize(130, 130), wt(C(this, -52, -60, "ikon_tac", 1).setOrigin(0.5), 74)]);
      return { h, k, yet, can: cz, por };
    });
    // yetenek yapıldığında adı kahramanın başında görünür, simgesi parlar
    let ses = (h, q) => {
      if (b.atla) return;
      b.fx.floatText(h.x, h.y - 300, m(q.sp.nameKey), h.taraf ? "#ffb29a" : "#ffe39a", 46);
      let ik = this.yuva.find((y) => y.h === h)?.yet.find((y) => y.b === q)?.ik;
      ik && this.tweens.add({ targets: ik, scale: ik.scale * 1.35, yoyo: !0, duration: 180 });
    };
    b.events.on("buyu", ses);
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => b.events.off("buyu", ses));
  }
  // sağ alt: hız ve hemen tamamla
  altKur() {
    let b = this.b,
      y = w - 92,
      ta = F(this, T - Be - 60 - 180, y, 360, 92, m("ar.tamamla"), () => b.tamamla(), "gold", { size: 32 }),
      hz = hs(this, T - Be - 60 - 360 - 128, y, 126, "ikon_hiz", () => (b.hizVer(b.speed === 2 ? 1 : 2), yz.setText(b.speed + "×"))),
      yz = Yazi(this, 40, 40, b.speed + "×", { ...rolStil("deger_altin"), stroke: "#080c24", strokeThickness: 8 });
    hz.add([this.add.image(40, 40, "ui_rozet").setDisplaySize(86, 43), yz]);
    this.alt = [ta, hz];
  }
  // ===== savaş raporu: her kahraman kendi kartında, en çok vuran önde ve ışıklı =====
  raporGorseller() {
    let b = this.b,
      l = ["kahraman_salonu", "kh_kart", "kh_kart_isik", "ikon_kilic", "ikon_kalkan", "ikon_can", ...new Set([...b.kahr, ...(b.rak ?? [])].map((h) => "kh_tam_" + h.id))].filter((k) => zt[k]);
    return (b.yuklenen.push(...l.filter((k) => !b.yuklenen.includes(k) && !this.textures.exists(k))), l);
  }
  raporAc() {
    let b = this.b,
      ist = this.raporGorseller();
    if (ist.some((k) => !this.textures.exists(k))) return void sayfaIste(this, ist, () => this.sys.isActive() && this.raporAc());
    let tk = b.rak ? [b.kahr, b.rak] : [b.kahr],
      sec = 0,
      dis = this.add.container(0, 0).setDepth(200),
      ic = this.add.container(0, 0),
      top = (l, a) => sayiYaz(Math.round(l.reduce((t, h) => t + h.ist[a], 0))),
      zem = this.add.image(T / 2, w / 2, "kahraman_salonu").setInteractive();
    (zem.setScale(Math.max((T + 2 * Ke) / zem.width, w / zem.height)), dis.add([zem, this.add.rectangle(T / 2, w / 2, T + 2 * Ke, w, 0x04081a, 0.45), ic]));
    let kart = (h, x, y, KW, en) => {
      let s = h.ist,
        c = this.add.container(x, y),
        KH = Math.min(764, (KW * 900) / 399),
        u = KH / 812, // yazılar kartla birlikte küçülür
        y0 = KH * 0.066,
        yz = (dx, dy, t, boy, renk, ox = 0.5, gen = 300) => {
          let q = Yazi(this, dx * u, y0 + dy * u, t, z(Math.round(boy * u), renk, "900"), gen * u, ox);
          return (c.add(q), q);
        };
      if (en) c.add(this.add.image(0, 0, "kh_kart_isik").setBlendMode(Phaser.BlendModes.ADD).setDisplaySize(KW * 1.22, KH * 1.13));
      c.add(this.add.rectangle(0, -KH * 0.18, KW * 0.86, KH * 0.5, 0x0a1230, 0.82));
      let isk = this.add.image(0, -KH * 0.2, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(h.taraf ? 0xb03828 : 0x3a6ad0).setAlpha(0.55),
        bo = this.add.image(0, KH * 0.052, "kh_tam_" + h.id).setOrigin(0.5, 1);
      (isk.setDisplaySize(KW * 1.1, KH * 0.5), bo.setScale(Math.min((KH * 0.44) / bo.height, (KW * 0.86) / bo.width)));
      (h.ist.dusme && !h.sag && bo.setTint(0x6c7284), c.add([isk, bo, this.add.image(0, 0, "kh_kart").setDisplaySize(KW, KH)]));
      yz(0, 34, m(h.def.nameKey).replace(/^(Sir|Sör) /, "").split(" ")[0] + "  ·  " + m("ar.sev", { n: h.sev }), 32, "#f4dc90", 0.5, 272);
      let v = yz(24, 88, sayiYaz(Math.round(s.vur)), 60, "#ffffff", 0.5, 230);
      c.add(wt(C(this, v.x - v.displayWidth / 2 - 36 * u, y0 + 86 * u, "ikon_kilic", 1).setOrigin(0.5), 62 * u));
      yz(0, 134, m("ar.enb", { n: sayiYaz(Math.round(s.enb)), k: s.kritik }), 28, "#cdbd92", 0.5, 268);
      [["ikon_can", s.alinan, "#ffb29a", -1], ["ikon_kalkan", s.engel, "#9fd0ff", 1]].forEach(([ik, n, rk, yon]) => {
        let x0 = yon < 0 ? -118 : 26;
        c.add(wt(C(this, x0 * u, y0 + 180 * u, ik, 1).setOrigin(0.5), 42 * u));
        yz(x0 + 30, 180, sayiYaz(Math.round(n)), 34, rk, 0, 90);
      });
      h.buyuler.forEach((q, n) => {
        let x0 = (n - (h.buyuler.length - 1) / 2) * (h.buyuler.length > 2 ? 100 : 140),
          g = s.yet[q.sp.id] ?? { n: 0, d: 0 };
        c.add(wt(C(this, (x0 - 16) * u, y0 + 226 * u, buyuIkon(h.id, q.i, q.sp.id), 1).setOrigin(0.5), 50 * u));
        (yz(x0 + 14, 226, "×" + g.n, 28, "#ffffff", 0, 40), g.d && yz(x0, 264, sayiYaz(Math.round(g.d)), 28, "#ffd27a", 0.5, 100));
      });
      if (en && M("ikon_tac")) c.add(wt(C(this, 0, -KH / 2 - 6 * u, "ikon_tac", 1).setOrigin(0.5), 92 * u));
      return c;
    };
    let ciz = () => {
      ic.removeAll(!0);
      let l = tk[sec],
        n = l.length,
        KW = Math.min(392, (T - 2 * Be - 80) / Math.max(n, 1) - 30),
        iyi = [...l].sort((a, c) => c.ist.vur - a.ist.vur)[0],
        cy = 548;
      if (tk.length > 1) tk.forEach((q, i) => ic.add(F(this, T / 2 + (i ? 1 : -1) * 240, 72, 450, 88, i ? rakipAd(b.data0.rakip) : m("lig.sen"), () => i !== sec && ((sec = i), ciz()), i === sec ? "gold" : "stone", { size: 34 })));
      else ic.add(anaYazi(this, T / 2, 72, m("ar.rapor"), 62, "#f4dc90"));
      l.forEach((h, i) => {
        let k = kart(h, T / 2 + (i - (n - 1) / 2) * (KW + 36), cy, KW, h === iyi && h.ist.vur > 0);
        (ic.add(k), k.setAlpha(0), k.setY(cy + 50), this.tweens.add({ targets: k, alpha: 1, y: cy, delay: i * 70, duration: 260, ease: "Cubic.Out" }));
      });
      let G1 = Math.min(1500, T - 2 * Be - 80);
      ic.add([wt(C(this, T / 2 - G1 / 2 + 30, 1010, "ikon_kilic", 1).setOrigin(0.5), 60), Yazi(this, T / 2 - G1 / 2 + 74, 1010, m("ar.toplam", { v: top(l, "vur"), y: top(l, "alinan") }), z(36, "#ffcf7a", "900"), G1 - 480, 0)]);
      ic.add(F(this, T / 2 + G1 / 2 - 190, 1006, 360, 92, m("ar.kapat"), () => dis.destroy(), "gold", { size: 34 }));
    };
    (ciz(), this.pn?.setVisible(!1), dis.once("destroy", () => this.pn?.scene && this.pn.setVisible(!0)));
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
    c.add([F(this, 0, -50, 480, 100, m("hud.resume"), dv, "gold", { size: 36 }), F(this, 0, 90, 480, 92, m("hud.quit"), () => haritayaGec(this.b), "stone", { size: 32 })]);
  }
  // sonuç sahnesi: resim ekranı doldurur, oyuncunun takımı önünde durur (zaferde silahını kaldırır); bilgi ve düğmeler altta
  // o: { g, oy (üstten kırpma payı), zafer, bas, kahr, boy, sat: [[yazı, boy, renk]], odul: [[ikon, yazı]], dug: [[yazı, iş, tür, ek]], son }
  sahne(o) {
    let ids = o.kahr.map((h) => h.id),
      ist = [o.g, ...ids.flatMap((h) => (o.zafer ? ZAFER_PARCA(h) : ["kh_tam_" + h]))];
    this.b.yuklenen?.push(...ist.filter((q) => !this.b.yuklenen.includes(q) && !this.textures.exists(q)));
    sayfaIste(this, ist, () => this.sys.isActive() && this.sahneKur(o, ids));
  }
  sahneKur(o, ids) {
    let c = (this.pn = this.add.container(0, 0).setDepth(100)),
      TW = T + 2 * Ke,
      z0 = this.add.image(T / 2, 0, o.g).setOrigin(0.5, 0).setInteractive(),
      ol = Math.max(TW / z0.width, w / z0.height),
      dar = T < 1700;
    z0.setScale(ol).setY(-(z0.height * ol - w) * o.oy);
    let kar = this.add.graphics();
    (kar.fillGradientStyle(0x03060f, 0x03060f, 0x03060f, 0x03060f, 0.8, 0.8, 0, 0), kar.fillRect(-Ke, 0, TW, 190));
    (kar.fillGradientStyle(0x03060f, 0x03060f, 0x03060f, 0x03060f, 0, 0, 0.94, 0.94), kar.fillRect(-Ke, w - (dar ? 440 : 330), TW, 180), kar.fillStyle(0x03060f, 0.94), kar.fillRect(-Ke, w - (dar ? 260 : 150), TW, dar ? 260 : 150));
    c.add([z0, kar]);
    let bs = anaYazi(this, T / 2, 84, basHarf(o.bas), 78, o.zafer ? "#ffe39a" : "#c9d6ee", 0.5, T - 2 * Be - 520);
    c.add(bs);
    // takım
    let n = ids.length,
      yer = w - (dar ? 330 : 214),
      BOY = Math.min(o.boy ?? 460, n > 1 ? 440 : 500),
      ara = Math.min((T - 2 * Be - 260) / Math.max(n, 1), BOY * 0.86);
    ids.forEach((h, i) => {
      let x = T / 2 + (i - (n - 1) / 2) * ara,
        k;
      c.add(Golge(this, x, yer - 4, BOY * 0.5, BOY * 0.09, 0.75));
      if (o.zafer) k = zaferKuklasi(this, h, BOY / 1460);
      else ((k = this.add.image(0, 0, "kh_tam_" + h).setOrigin(0.5, 1).setTint(0x8f9bb8)), k.setScale(BOY / k.height));
      (k.setPosition(x, yer + 40).setAlpha(0), c.add(k), this.tweens.add({ targets: k, y: yer, alpha: 1, delay: 160 + i * 110, duration: 420, ease: "Cubic.Out" }));
    });
    // bilgi: geniş ekranda solda, ödül ortada, düğmeler sağda; dar ekranda iki sıra
    let L = Be + 70,
      R0 = T - Be - 60,
      yB = dar ? w - 250 : w - 96,
      yazar = o.sat.map(([t, boy, renk], i) => anaYazi(this, L, yB + (i - (o.sat.length - 1) / 2) * 50, t, boy, renk, 0, dar ? T * 0.5 : T * 0.31));
    c.add(yazar);
    let od = this.add.container(0, 0),
      gx = 0;
    for (let [ik, t] of o.odul) {
      let im = wt(C(this, gx + 34, 0, ik, 1).setOrigin(0.5), 70),
        y = anaYazi(this, gx + 78, 0, t, 42, "#ffd27a", 0);
      (od.add([im, y]), (gx += 78 + y.displayWidth + 46));
    }
    gx -= 46;
    let DW = dar ? Math.min(420, (T - 2 * L - 40) / 2) : Math.min(390, T * 0.17),
      // ödül: yazının sağı ile düğmelerin solu arasında, sığmazsa küçülür
      a0 = L + Math.max(0, ...yazar.map((y) => y.displayWidth)) + 50,
      a1 = dar ? R0 : R0 - o.dug.length * (DW + 34) - 40,
      yk = Math.min(1, (a1 - a0) / Math.max(1, gx));
    od.setScale(yk).setPosition(dar ? R0 - gx * yk : (a0 + a1 - gx * yk) / 2, yB);
    c.add(od);
    let yD = w - 96;
    o.dug.forEach(([t, is, tur, ek], i) => {
      let m0 = o.dug.length,
        x = dar ? T / 2 + (i - (m0 - 1) / 2) * (DW + 40) : R0 - DW / 2 - (m0 - 1 - i) * (DW + 34);
      c.add(F(this, x, yD, DW, 96, t, is, tur, { size: 32, ...ek }));
    });
    c.add(F(this, T - Be - 60 - 120, 86, 240, 80, m("ar.rapor2"), () => this.raporAc(), "stone", { size: 28 }));
    (c.setAlpha(0), this.tweens.add({ targets: c, alpha: 1, duration: 320 }));
    o.zafer && odulSesi(this);
    o.son?.(yazar);
    return c;
  }
  sonuc(s) {
    this.dy?.destroy();
    this.alt.forEach((q) => q.setVisible(!1));
    let hak = bekciHak(),
      reklam = !hak && !(bekciKayit().ek > 0);
    let par = [["ikon_hazine", s.od.treasure], ["ikon_elmas", s.od.diamonds]].filter(([, n]) => n > 0).map(([i, n]) => [i, "+" + sayiYaz(n)]);
    for (let t in s.tas) par.push(["tas_" + t, "+" + s.tas[t] + " " + m("pz." + t)]);
    let yeniden = () => (this.scene.stop(), this.b.scene.restart({})),
      mesgul = !1,
      dug = [[m("end.map"), () => haritayaGec(this.b), hak || reklam ? "stone" : "gold"]];
    if (hak) dug.push([m("bk.tekrar", { n: hak }), yeniden, "gold"]);
    else if (reklam) dug.push([m("bk.ek"), async () => mesgul || ((mesgul = !0), (await bekciEkHak(this)) ? yeniden() : (mesgul = !1)), "gold", { icon: habercisiz() ? null : "ikon_oynat" }]);
    this.sahne({
      g: s.yikim ? "sahne_vorgath_zafer" : "bk_afis",
      oy: s.yikim ? 0.06 : 0.35,
      zafer: !!s.yikim,
      bas: m(s.yikim ? "bk.zafer" : "bk.sonuc"),
      kahr: s.yikim ? this.b.kahr : [],
      boy: 330,
      sat: [
        [m("bk.hasar", { n: sayiYaz(s.puan) }), 50, "#ffe39a"],
        [(s.yikim ? m("bk.yikim", { n: s.yikim }) + "  ·  " : "") + (s.rekor ? m("bk.rekorYeni") : m("bk.kalan", { y: Math.floor(s.oran * 100) })), 32, "#e9e1cc"],
        [this.b.st ? stSatir(this.b.st) : m(s.yikim ? "bk.sonraki" : "bk.ipucu", { n: this.b.sev }), 30, "#9fd0ff"],
      ],
      odul: par,
      dug,
      // ligdeki yeni yeri: geldiğinde aynı satıra yazılır
      son: (y) =>
        Lig.acik() &&
        !this.b.st &&
        Lig.bugun(!0).then(
          (v) => y[2].scene && sigdir(y[2].setScale(1).setText(m("lig.k" + v.kad) + "  ·  " + m("lig.sira", { n: v.sira, k: v.t.length }) + (this.b.itt ? "  ·  " + m("itt.kazandin", { n: this.b.itt }) : "")), T * (T < 1700 ? 0.5 : 0.31)),
          () => {},
        ),
    });
  }
}
// günde bir kez reklamla (Habercisiz'de beklemeden) dördüncü saldırı; elmasla satılmaz
async function bekciEkHak(sc) {
  if (bekciKayit().ek > 0 || !(await reklamIzle(sc, "bekci"))) return !1;
  ((bekciKayit().ek = 1), j());
  return !0;
}
