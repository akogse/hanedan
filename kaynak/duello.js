// ===== TAHT DÜELLOSU: dört kahramana karşı başka bir oyuncunun dört kahramanı (27 Ara). =====
// Rakip çevrimiçi değildir: ligdeki satırında duran takım özetiyle (can, güç) kurulur, onu oyun yönetir. Altyapı Bekci sahnesidir.
var DU_SURE = 26, // otomatik savaş (31 Ara)
  // canlar dövüş başında iki takımın gerçek vuruş gücüne göre ölçeklenir: seviye, eşya, ünvan ne olursa olsun teke tek ~9, dörde dört ~15 sn.
  // İki tarafa aynı çarpan uygulanır, yani kimin daha güçlü olduğu değişmez.
  DU_HEDEF = [0, 8, 8.5, 9, 9.5],
  DU_KRITIK = 0.18,
  DU_HAK = 5,
  DU_YER = { aldric: [1240, 1330], thorgar: [1120, 1570], sarya: [800, 1190], velmora: [720, 1470] };

function duelloKayit() {
  let d = (P().duello ??= { kupa: 0, gun: 0, kul: 0, galip: 0 });
  if (d.gun !== ligGun()) ((d.gun = ligGun()), (d.kul = 0), (d.liste = null));
  return d;
}
function duelloHak() {
  return Math.max(0, DU_HAK - duelloKayit().kul);
}
// takım özeti: ligdeki satıra yazılır; "aldric:416,100|sarya:..." (can, güç x100)
function takimOzet() {
  return BK_SIRA.filter(kahramanAcik)
    .map((id) => {
      let c = heroCarpan(id),
        g = (1 + (Ne(P().heroXp[id] ?? 0) - 1) * 0.06) * (1 + (tac("kahraman") * TAC.kahraman.adim) / 100);
      return id + ":" + Math.round(he[id].hp * g * c.can * 1.6) + "," + Math.round(g * c.guc * 100) + "," + Ne(P().heroXp[id] ?? 0);
    })
    .join("|");
}
function takimAc(s) {
  let o = {};
  for (let p of String(s ?? "").split("|")) {
    let [id, v] = p.split(":"),
      [c, g, l] = (v ?? "").split(",").map(Number);
    if (he[id] && c > 0 && g > 0) o[id] = { can: Math.min(c, 5e6), guc: Math.min(g / 100, 5e4), sev: Phaser.Math.Clamp(l || 1, 1, SEVIYE_SON) };
  }
  return o;
}
// ligde yeterli oyuncu yokken karşına Taht Muhafızları çıkar: gerçek oyuncu gibi gösterilmez, adı bellidir
function duelloMuhafiz(i) {
  let k = [0.7, 0.85, 1][i % 3],
    t = takimAc(takimOzet());
  return { muhafiz: i % 3, uid: null, h: BK_SIRA[(ligGun() + i) % 4], w: Math.round(kralGucu().toplam * k), k: Math.max(0, duelloKayit().kupa + [-20, 0, 25][i % 3]), t: Object.entries(t).map(([id, q]) => id + ":" + Math.round(q.can * k) + "," + Math.round(q.guc * k * 100) + "," + q.sev).join("|") };
}
function rakipAd(r) {
  return r.uid ? ligAd(r) : m("du.muhafiz" + (r.muhafiz ?? 0));
}

class DuelloKahraman extends BekciKahraman {
  constructor(s, id, x, y, taraf, veri) {
    super(s, id, x, y);
    ((this.taraf = taraf), (this.gunun = !1));
    if (veri) this.sev = veri.sev;
    if (veri) ((this.guc = veri.guc), (this.carp = { hiz: 1, kritik: 0.05, bekleme: 1, buyuGuc: 1 }), (this.canT = veri.can));
    ((this.yuz = taraf ? -1 : 1), (this.emirT = 0), (this.sersem = 0), (this.muhur = 0));
    this.buyuKur(0.24);
    if (this.isaret) {
      let hk = taraf ? "du_halka_k" : "du_halka_m";
      M(hk) && this.isaret.setTexture(hk).setDisplaySize(212, 74);
      this.isaretB = [this.isaret.scaleX, this.isaret.scaleY];
    }
    this.br = Cubuk(s, 0, 0, 190, 46, taraf ? "kirmizi" : "yesil");
  }
  get menzil() {
    return this.yakin ? 190 : 780;
  }
  git(x, y) {
    super.git(x, y);
    this.emirT = 0.9;
  }
  hedefSec() {
    let en = null,
      d0 = 1 / 0;
    for (let q of this.s.takim(1 - this.taraf)) {
      if (!q.sag) continue;
      let d = Math.hypot(q.x - this.x, (q.y - this.y) * 1.5);
      if (d < d0) ((d0 = d), (en = q));
    }
    ((this.hedef = en), (this.uzak = d0));
  }
  darbe(n, vuran, kr, sp) {
    if (!this.sag || this.s.bitti) return;
    if (this.muhur > 0) n *= 1.35;
    // savaş uzadıkça iki taraf da daha sert vurur: denk takımlar da kilitlenmez
    n *= 1 + Math.max(0, this.s.t - 11) * 0.2;
    let ham = n;
    if (this.s.kal[this.taraf] > 0) n *= 0.5;
    n = Math.max(1, Math.round(n * (1 - this.def.armor * 0.7)));
    ((this.ist.alinan += Math.min(n, this.can)), (this.ist.engel += Math.max(0, ham - n)));
    arVurdu(vuran, Math.min(n, this.can), kr, sp);
    this.can -= n;
    this.s.fx.damageNumber(this.x, this.y - 230, n, !!kr, !0);
    kr && (this.s.sars(150, 0.007), this.s.fx.ring(this.x, this.y - 90, 150, 16757575, 420, 8));
    this.img.setTint(16746632);
    this.s.sonra(90, () => this.img.scene && this.img.clearTint());
    if (this.can > 0) return;
    ((this.can = 0), (this.sag = !1), (this.kalkT = 0), (this.ist.dusme = 1), (this.tek = null));
    (Ie("ses_kahraman_" + this.id + "_olum", "death", { volume: 0.9 }), this.s.fx.dust(this.x, this.y, !0));
    if (Q(this.sanat + "_olum")) this.oyna(this.sanat + "_olum", 0.9, !0);
    else this.img.setVisible(!1);
    this.s.dustu(this);
  }
  update(e) {
    let s = this.s;
    if (this.tek) {
      let t = this.tek,
        f = et[t.k].frames;
      ((t.t += e), this.sayfa(t.k), this.img.setFrame(Math.min(f - 1, Math.floor((t.t / t.sure) * f))));
      if (t.t >= t.sure && !t.tut) this.tek = null;
    }
    if (this.sag && s.basladiT <= 0 && !s.bitti) {
      if (this.muhur > 0) this.muhur -= e;
      if (this.sersem > 0) this.sersem -= e;
      else {
        this.hedefSec();
        let q = this.hedef,
          emir = Math.hypot(this.hx - this.x, this.hy - this.y) > 10 && this.emirT > 0;
        if (!emir && this.emirT > 0) this.emirT -= e;
        // emir yokken hedefe yürür; uzak menzilli, dibine girenden geri çekilir
        if (!emir && this.emirT <= 0 && q) {
          let ax = this.x,
            ay = this.y,
            yon = Math.sign(q.x - this.x) || 1;
          if (this.yakin) this.uzak > this.menzil * 0.95 && ((ax = q.x - yon * 135), (ay = q.y + (q.yakin ? 0 : this.id === "thorgar" ? 60 : -40)));
          else if (this.uzak > this.menzil) ((ax = this.x + (q.x - this.x) * 0.4), (ay = this.y + (q.y - this.y) * 0.4));
          else if (q.yakin && this.uzak < 270) ((ax = this.x - yon * 240), (ay = this.y + (this.y > 1350 ? -120 : 120)));
          let p = s.zemin(ax, ay);
          ((this.hx = p.x), (this.hy = p.y));
        }
        let dx = this.hx - this.x,
          dy = this.hy - this.y,
          u = Math.hypot(dx, dy);
        if (u > 10) {
          let ad = Math.min(u, this.def.speed * (emir ? 3.6 : 3.4) * e),
            k = this.sanat + "_yuru",
            dik = Math.abs(dy) > Math.abs(dx) * 1.15 && this.sanat + "_yuru" + (dy > 0 ? "_on" : "_arka");
          ((this.x += (dx / u) * ad), (this.y += (dy / u) * ad));
          if (Math.abs(dx) > 4) this.yuz = Math.sign(dx);
          if (dik && Q(dik)) k = dik;
          ((this.tek = null), (this.faz += ad / (hi * this.olcek * 1.15)), this.sayfa(k), Se(this.img, k, this.faz));
        } else if (q) {
          this.yuz = q.x >= this.x ? 1 : -1;
          this.vurT -= e;
          if (this.uzak <= this.menzil * 1.12) {
            if (this.vurT <= 0) ((this.vurT = (this.def.rate * AR_VURUS) / ((this.carp.hiz ?? 1) * (s.kiz[this.taraf] > 0 ? 1.35 : 1))), this.vur());
            if (!this.tek) {
              let k = this.sanat + "_saldiri";
              (this.sayfa(k), Se(this.img, k, (1 - Math.max(0, this.vurT) / (this.def.rate * AR_VURUS) + ui) % 1));
            }
          }
        }
        if (!emir && q && this.uzak < 1000) this.buyuAdim(e);
      }
    } else if (!this.tek && this.sag) {
      let k = Q(this.sanat + "_bekle") ? this.sanat + "_bekle" : this.sanat + "_yuru";
      ((this.faz += e / 6), this.sayfa(k), Se(this.img, k, k.endsWith("bekle") ? this.faz : 0));
    }
    this.img.setPosition(this.x, this.y).setDepth(this.y);
    this.golge.setPosition(this.x, this.y).setDepth(-800);
    this.isaret?.setPosition(this.x, this.y).setDepth(-799).setVisible(this.sag).setAlpha(0.85);
    let by = this.y - 262;
    this.br.setPosition(this.x, by).setDepth(2800).setVisible(this.sag);
    this.br.ver(Math.max(0, this.can / this.canT));
  }
  vur() {
    let s = this.s,
      q = this.hedef,
      // anlık şans: kritik 2,2–3,2 kat vurur; canı azalan kahraman son gücüyle daha sık kritik yakalar
      kr = Math.random() < DU_KRITIK + (this.id === "sarya" ? 0.12 : 0) + (this.carp.kritik ?? 0) + (this.can < this.canT * 0.35 ? 0.2 : 0),
      n = mt(this.def.damage) * this.guc * (0.85 + Math.random() * 0.3) * (kr ? 2.2 + Math.random() : 1);
    Ie("ses_kahraman_" + this.id + "_saldiri", null, { volume: 0.35, minGapMs: 260, maxLive: 1 });
    if (this.yakin) return void s.sonra(140, () => q.sag && Math.hypot(q.x - this.x, q.y - this.y) < 330 && (s.fx.hitSpark(q.x, q.y - 120), q.darbe(n, this, kr)));
    s.mermi(this.id === "sarya" ? "ok" : "buyu", this.x + this.yuz * 40, this.y - 165, q.x, q.y - 120, 0.3, () => q.darbe(n, this, kr));
  }
}

class Duello extends Bekci {
  constructor() {
    super("Duello");
  }
  get HUD() {
    return "DuelloHud";
  }
  get AFIS() {
    return M("du_afis") ? "du_afis" : "bk_afis";
  }
  get YAZI() {
    return [m("du.ad"), m("du.alt", { ad: rakipAd(this.data0.rakip) })];
  }
  dosyalar() {
    return super.dosyalar().filter((k) => !k.startsWith("bk_") || ["bk_isaret", "bk_krater", "bk_arena"].includes(k)).concat(Object.keys(zt).filter((k) => k.startsWith("du_")));
  }
  takim(t) {
    return t ? this.rak : this.kahr;
  }
  kur() {
    let kay = duelloKayit();
    this.data0.saatli ? stKullan(this.data0.saatli) : ((kay.kul += 1), j());
    ((this.sure = DU_SURE), (this.kal = [0, 0]), (this.kiz = [0, 0]), (this.basladiT = 1.1), (this.t = 0), (this.yuk = 0));
    let kn = Math.max(BK_SIRA.filter(kahramanAcik).length, Object.keys(takimAc(this.data0.rakip.t)).length);
    this.kameraKur([1, 1.6, 1.35, 1.15][kn] ?? 1, kn < 4 ? 1000 + (4 - kn) * 75 : void 0);
    let ar = M("du_arena") ? "du_arena" : "bk_arena";
    this.add.image(0, 0, ar).setOrigin(0).setDisplaySize(3072, 2048).setDepth(-2000);
    this.cukur = ar === "bk_arena";
    this.kahr = BK_SIRA.filter(kahramanAcik).map((id) => new DuelloKahraman(this, id, ...Object.values(this.zemin(...DU_YER[id])), 0));
    let rt = takimAc(this.data0.rakip.t);
    this.rak = BK_SIRA.filter((id) => rt[id]).map((id) => new DuelloKahraman(this, id, ...Object.values(this.zemin(3072 - DU_YER[id][0], DU_YER[id][1])), 1, rt[id]));
    this.canOlcekle();
    this.secili = this.kahr[0];
    this.bas = { x: 1536, y: 1000 };
    this.hizVer(P().arenaHiz === 2 ? 2 : 1);
    this.basladi = !0;
    this.scene.launch("DuelloHud");
    V("bolum_baslangic", { volume: 0.8 });
  }
  // savaşın boyu: iki takımın birbirini bitirme süresinin ortası hedefe çekilir
  canOlcekle() {
    let sn = (a, b) => {
        let zirh = b.reduce((q, h) => q + h.def.armor * 0.7, 0) / b.length,
          guc = a.reduce((q, h) => q + (((h.def.damage[0] + h.def.damage[1]) / 2) * h.guc * (h.carp.hiz ?? 1) * (1 + 1.7 * (DU_KRITIK + (h.id === "sarya" ? 0.12 : 0) + (h.carp.kritik ?? 0)))) / (h.def.rate * AR_VURUS), 0);
        return b.reduce((q, h) => q + h.canT, 0) / Math.max(1, guc * (1 - zirh));
      },
      k = DU_HEDEF[Math.min(4, Math.max(this.kahr.length, this.rak.length))] / Math.sqrt(sn(this.kahr, this.rak) * sn(this.rak, this.kahr));
    // vuruşlar tek haneli kalmasın: hasar da can da aynı oranda büyütülür
    for (let h of [...this.kahr, ...this.rak]) ((h.guc *= 10), (h.can = h.canT = Math.max(1, Math.round(h.canT * k * 10))));
  }
  // kaçışı büyü işareti kendisi yönetir (isaret)
  kacis() {}
  zemin(x, y) {
    if (this.cukur) return super.zemin(x, y);
    let g = this.gorunur;
    ((x = Phaser.Math.Clamp(x, Math.max(330, g.x0 + 110), Math.min(2740, g.x1 - 110))), (y = Phaser.Math.Clamp(y, 1040, Math.min(1760, g.y1 - 70))));
    if (x < 1536 + (60 + 182 * 4 - T / 2) / this.kk) y = Math.min(y, Math.max(1240, g.y1 - 250 / this.kk));
    return { x, y };
  }
  oran(t) {
    let l = this.takim(t);
    return l.reduce((a, h) => a + Math.max(0, h.can), 0) / Math.max(1, l.reduce((a, h) => a + h.canT, 0));
  }
  dustu(h) {
    if (!this.takim(h.taraf).some((q) => q.sag)) this.bitir(h.taraf === 1);
  }
  // büyüler yere işaretle iner: iki takımın kahramanları da kaçmayı dener
  buyu(h, b) {
    if (!h.sag || this.bitti || this.basladiT > 0 || h.sersem > 0) return !1;
    let id = b.sp.id,
      g = h.guc * (h.carp.buyuGuc ?? 1),
      kr = this.takim(1 - h.taraf).filter((q) => q.sag);
    // en kalabalık nokta
    let hd = kr.map((q) => [q, kr.filter((r) => Math.hypot(r.x - q.x, (r.y - q.y) * 2) < 260).length]).sort((a, c) => c[1] - a[1])[0]?.[0];
    if (!hd) return !1;
    if (Q(h.sanat + "_yetenek")) ((h.yuz = hd.x > h.x ? 1 : -1), h.oyna(h.sanat + "_yetenek", 0.7));
    Ie("ses_kahraman_" + h.id + "_buyu" + (Jt === "en" ? "_en" : ""), null, { volume: h.taraf ? 0.5 : 0.95, minGapMs: 4000, maxLive: 1, detune: 0 });
    let isaret = (x, y, rx, s, cb) => {
        let o = this.uyar("daire", x, y, rx, rx * 0.48, s, cb);
        if (!h.taraf) o.i.setTint(9422591);
        for (let q of kr) if (q.sag && this.icinde(o, q) && Math.random() < 0.3) this.sonra(s * 350, () => q.sag && q.git(q.x + (q.x < x ? -1 : 1) * (rx + 90), q.y));
        return o;
      },
      vur = (o, n, ek) => {
        for (let q of this.takim(1 - h.taraf)) {
          if (!q.sag) continue;
          if (this.icinde(o, q)) (q.darbe(n, h, !1, id), ek?.(q));
          else if (o.kacan?.has(q) && !q.taraf) this.kusursuz(q);
        }
      },
      bizim = this.takim(h.taraf).filter((q) => q.sag);
    if (id.startsWith("usta_")) {
      // usta vuruşu: en kalabalık yere iner; Aldric takımını korur, Thorgar sersemletir
      let EF = "efx_usta_" + h.id,
        [gc, rx, ek] = { aldric: [80, 270], sarya: [78, 290], velmora: [92, 250], thorgar: [70, 280, (q) => (q.sersem = 1.3)] }[h.id];
      if (h.id === "aldric") this.kal[h.taraf] = Math.max(this.kal[h.taraf], 2);
      this.sonra(250, () => this.fx.efx(EF, hd.x, hd.y, 760, { max: 2 }));
      isaret(hd.x, hd.y, rx, 0.75, (o) => (this.sars(260, 0.01), vur(o, gc * g, ek)));
    } else if (id === "royalGuard") {
      this.kal[h.taraf] = 3.5;
      for (let q of bizim) (this.fx.efx("efx_kraliyet_muhafizi", q.x, q.y, 330, { max: 8 }), this.fx.ring(q.x, q.y, 130, h.taraf ? 14172722 : 13081150, 500, 9));
    } else if (id === "shieldWall")
      isaret(hd.x, hd.y, 260, 0.55, (o) => (this.fx.efx("efx_kalkan_duvari", o.x, o.y, 560, { max: 2 }), this.sars(180, 0.006), vur(o, 34 * g, (q) => (q.sersem = 1.1))));
    else if (id === "ravenSwarm") isaret(hd.x, hd.y, 250, 0.75, (o) => (this.fx.efx("efx_kuzgun_suru", o.x, o.y - 60, 620, { max: 2 }), vur(o, 58 * g)));
    else if (id === "huntersMark") {
      // en zayıf rakibi mühürler: takım ona daha sert vurur
      let z0 = kr.reduce((a, q) => (q.can < a.can ? q : a));
      (this.fx.efx("efx_avci_isareti", z0.x, z0.y - 120, 340, { max: 2 }), (z0.muhur = 5), z0.darbe(38 * g, h, !1, id));
    } else if (id === "meteor")
      isaret(hd.x, hd.y, 240, 0.95, (o) => (this.fx.efx("efx_meteor", o.x, o.y, 760, { max: 2 }), this.sonra(200, () => this.fx.explosion(o.x, o.y, 200)), this.sars(200, 0.007), vur(o, 84 * g)));
    else if (id === "elementStorm")
      ["efx_yildirim", "efx_ates", "efx_buz", "efx_yildirim"].forEach((k, i) =>
        this.sonra(i * 220, () => {
          let c = this.takim(1 - h.taraf).filter((q) => q.sag),
            q = c[Math.floor(Math.random() * c.length)];
          q && (this.fx.efx(k, q.x, q.y - 60, 420, { max: 4 }), q.darbe(30 * g, h, !1, id));
        }),
      );
    else if (id === "forgeFire") {
      this.kiz[h.taraf] = 5;
      for (let q of bizim) ((q.can = Math.min(q.canT, q.can + q.canT * 0.08)), this.fx.efx("efx_ates", q.x, q.y - 30, 280, { max: 8 }), this.fx.ring(q.x, q.y, 130, 16757575, 500, 9));
    } else
      isaret(h.x, h.y, 300, 0.45, (o) => (this.fx.efx("efx_ors_darbesi", o.x, o.y, 620, { max: 2 }), this.fx.ring(o.x, o.y, 320, 16757575, 500, 12), this.sars(220, 0.008), V("ses_dusman_kemik_dev_saldiri", { volume: 0.8 }), vur(o, 42 * g, (q) => (q.sersem = 1.2))));
    this.events.emit("buyu", h, b);
    return !0;
  }
  adim(e) {
    this.t += e;
    this.isAdim(e);
    if (this.basladiT > 0) this.basladiT -= e;
    else if (!this.bitti && (this.sure -= e) <= 0) ((this.sure = 0), this.bitir(this.oran(0) > this.oran(1)));
    for (let i of [0, 1]) (this.kal[i] > 0 && (this.kal[i] -= e), this.kiz[i] > 0 && (this.kiz[i] -= e));
    this.uyariAdim(e);
    this.mermiAdim(e);
    let hep = [...this.kahr, ...this.rak];
    for (let h of hep) h.update(e);
    // ayakta duran iki kahraman üst üste binmez: aralarında bir gövdelik yer açılır (arena yassı göründüğü için dikey fark iki kat sayılır)
    for (let i = 0; i < hep.length; i++)
      for (let k = i + 1; k < hep.length; k++) {
        let a = hep[i],
          c = hep[k];
        if (!a.sag || !c.sag) continue;
        let dx = c.x - a.x || 0.1,
          dy = (c.y - a.y) * 2 || (i % 2 ? 1 : -1),
          u = Math.hypot(dx, dy);
        if (u >= 170) continue;
        let it = ((170 - u) / 2) * Math.min(1, e * 7);
        for (let [q, y] of [[a, -1], [c, 1]]) {
          let p = this.zemin(q.x + (y * dx * it) / u, q.y + ((y * dy) / 2 / u) * it * 1.6);
          ((q.x = p.x), (q.y = p.y));
        }
      }
  }
  bitir(galip) {
    if (this.bitti) return;
    this.bitti = !0;
    (this.uyarilar.forEach((o) => o.i.destroy()), (this.uyarilar = []));
    let kay = duelloKayit(),
      r = this.data0.rakip,
      // kupa: güçlü rakibi yenmek çok, zayıfı yenmek az kazandırır
      fark = Phaser.Math.Clamp(((r.k ?? 0) - kay.kupa) / 12, -10, 10),
      dk = galip ? Math.round(20 + fark) : -Math.round(Math.min(kay.kupa, 10 - fark / 2)),
      od = galip ? { treasure: hzOdul(25), diamonds: kay.galip % 3 === 2 ? 10 : 5 } : { treasure: hzOdul(6), diamonds: 0 };
    ((kay.kupa = Math.max(0, kay.kupa + dk)), galip && (kay.galip += 1));
    for (let a in od) P()[a] = (P()[a] ?? 0) + od[a];
    for (let h of this.kahr) P().heroXp[h.id] = (P().heroXp[h.id] ?? 0) + (galip ? 40 : 15);
    (r.uid ? (kay.liste = kay.liste?.filter((q) => q.uid !== r.uid)) : (kay.muh = (kay.muh ?? 0) + 1), istat("duello"), j());
    Lig.duelloYaz(r, galip, dk);
    this.itt = Ittifak.puan(galip ? 30 : 10);
    this.st = this.data0.saatli ? stPuan(galip ? 50 + 10 * this.data0.tur : 20) : null;
    for (let h of this.takim(galip ? 0 : 1)) if (h.sag && Q(h.sanat + "_yetenek")) h.oyna(h.sanat + "_yetenek", 1);
    V(galip ? "zafer" : "boss_uyari", { volume: 0.8 });
    this.sonra(this.atla ? 250 : 1300, () => this.events.emit("sonuc", { galip, dk, od, kupa: kay.kupa, rakip: r }));
  }
}

class DuelloHud extends BekciHud {
  constructor() {
    super("DuelloHud");
  }
  create() {
    Ge(this);
    let b = (this.b = this.scene.get("Duello"));
    this.add.image(0, 0, "vinyet").setOrigin(0).setDisplaySize(T, w).setAlpha(0.5).setDepth(-10);
    // üstte iki takımın toplam canı karşılıklı, ortada süre
    let G0 = Math.min(560, T / 2 - 268 - Be);
    ((this.G0 = G0 + 60), (this.cx = T / 2));
    this.cub = [0, 1].map((t) => {
      let yon = t ? 1 : -1,
        c = this.add.container(T / 2 + yon * (G0 / 2 + 105), 74),
        fr = this.add.image(0, 20, "sv_boss_cerceve").setFlipX(!!t);
      fr.setScale(G0 / fr.width);
      let iw = G0 * 0.839,
        ih = fr.displayHeight * 0.384,
        x0 = t ? G0 / 2 - G0 * 0.08 : -G0 / 2 + G0 * 0.08,
        dol = this.add.image(x0, 20, "ui_dolgu_" + (t ? "kirmizi" : "mavi")).setOrigin(t ? 1 : 0, 0.5).setDisplaySize(iw, ih),
        ad = Yazi(this, 0, -34, t ? rakipAd(b.data0.rakip) : m("lig.sen"), { ...rolStil("deger_altin"), stroke: "#120a04", strokeThickness: 4 }, G0 - 60);
      c.add([this.add.image(x0, 20, "ui_dolgu_mavi").setOrigin(t ? 1 : 0, 0.5).setDisplaySize(iw, ih).setTint(0x1c1c2a), dol, fr, ad]);
      return { dol, iw, t };
    });
    let sureLv = this.add.nineslice(T / 2, 78, "z_fiyat_plakasi", void 0, 180, 70, 40, 40, 28, 28);
    this.sureT = Yazi(this, T / 2, 78, "", { ...rolStil("deger_altin"), fontSize: "46px", stroke: "#120a04", strokeThickness: 5 });
    Cam(this, sureLv);
    hs(this, T - 76 - Be, 80, 112, "ikon_duraklat", () => this.duraklat());
    this.yuvaKur();
    this.altKur();
    b.events.once("sonuc", (s) => this.sonuc(s));
    this.events.once(Phaser.Scenes.Events.SHUTDOWN, () => b.events.off("sonuc"));
    this.duyur(m("du.basla", { ad: rakipAd(b.data0.rakip) }), 1700);
  }
  update(_, d) {
    let b = this.b;
    if (!b?.basladi) return;
    for (let c of this.cub) c.dol.displayWidth += (c.iw * b.oran(c.t) - c.dol.displayWidth) * Math.min(1, d / 140);
    this.sureYaz(b.sure);
    this.yuvaAdim();
  }
  sonuc(s) {
    this.dy?.destroy();
    this.alt.forEach((q) => q.setVisible(!1));
    let st = this.b.st,
      hak = st ? (stDurum("aksam").oyna ? stHak("aksam") : 0) : duelloHak(),
      PH = this.b.itt || st ? 800 : 740,
      ust = -PH / 2,
      alt = PH / 2 - 112,
      c = this.pencere(m(s.galip ? "du.galip" : "du.maglup"), 1000, PH),
      y = (t, yy, st) => c.add(Yazi(this, 0, yy, t, st, 860));
    let am = s.galip ? "du_zafer" : "du_yenilgi";
    if (M(am)) {
      // armanın arkasında yumuşak ışık: koyu zeminde kaybolmaz
      let isk = this.add.image(0, ust + 236, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(s.galip ? 16763972 : 9474252).setAlpha(0.6);
      c.add([isk.setScale(380 / isk.width), wt(this.add.image(0, ust + 236, am), 232)]);
    }
    y(rakipAd(s.rakip), ust + 386, z(38, "#e9e1cc", "900"));
    y(m("du.kupa", { n: s.kupa }) + (s.dk ? "  (" + (s.dk > 0 ? "+" : "−") + Math.abs(s.dk) + ")" : ""), ust + 444, z(42, s.galip ? "#a8e08a" : "#ffb29a", "900"));
    let par = [["ikon_hazine", s.od.treasure], ["ikon_elmas", s.od.diamonds]].filter(([, n]) => n > 0);
    par.forEach(([i, n], k) => {
      let x = (k - (par.length - 1) / 2) * 250;
      c.add([wt(C(this, x - 46, ust + 522, i, 1).setOrigin(0.5), 66), Yazi(this, x, ust + 522, "+" + sayiYaz(n), z(36, "#ffd27a", "900"), 0, 0)]);
    });
    (st || this.b.itt) && y(st ? stSatir(st) : m("itt.kazandin", { n: this.b.itt }), ust + 586, z(28, "#9fd0ff", "800"));
    c.add([F(this, hak ? -215 : 0, alt, 380, 92, m("end.map"), () => haritayaGec(this.b), hak ? "stone" : "gold", { size: 32 })]);
    c.add(F(this, 316, ust + 180, 240, 80, m("ar.rapor2"), () => this.raporAc(), "stone", { size: 28 }));
    if (hak) c.add(F(this, 215, alt, 400, 92, m(st ? "st.tur" : "du.yeni", { n: hak }), () => (st ? stDuello(this.b) : haritayaGec(this.b, { duello: !0 })), "gold", { size: 32 }));
    (c.setScale(0.9).setAlpha(0), this.tweens.add({ targets: c, scale: Math.min(1, (T - 60) / 1040), alpha: 1, duration: 260, ease: "Back.Out" }));
    s.galip && odulSesi(this);
  }
}
// Etkinlikler > Düello: üç rakip kartı, kupa ve kalan hak; saldırıya uğradıysan intikam kartı başa geçer
function duelloSayfa(sc, t, PW, PH) {
  let kay = duelloKayit(),
    hak = duelloHak(),
    ic = sc.add.container(0, 0),
    KW = 500,
    KH = 520;
  t.add(ic);
  t.add(Yazi(sc, -PW / 2 + 130, -PH / 2 + 190, m("du.kupa", { n: kay.kupa }) + "   ·   " + m("du.hak", { n: hak }), z(36, "#ffcf7a", "900"), 700, 0));
  t.add(Yazi(sc, 150, -PH / 2 + 190, m("ar.takimin"), z(32, "#e9e1cc", "800"), 220, 1));
  arTakim(sc, t, 215, -PH / 2 + 190, 116, 0, 36);
  let ciz = (l) => {
    ic.removeAll(!0);
    l.forEach((r, i) => {
      let c = sc.add.container((i - 1) * (KW + 24), 66);
      ic.add(c);
      c.add(us(sc, KW, KH));
      c.add(Ae(sc, 0, -KH / 2 + 134, 72, "kahraman_" + r.h + "_portre", he[r.h]?.color ?? 5260872));
      if (M("brf_kahraman_yuva")) {
        let f = sc.add.image(0, -KH / 2 + 134, "brf_kahraman_yuva");
        c.add(f.setScale((72 * 2 + 8) / 0.743 / f.width));
      }
      if (r.int && M("du_intikam")) c.add(wt(sc.add.image(74, -KH / 2 + 176, "du_intikam"), 104));
      c.add(Yazi(sc, 0, -KH / 2 + 250, rakipAd(r), { ...z(38, r.int ? "#ff9a7a" : "#f4dc90", "900") }, KW - 110));
      c.add(Yazi(sc, 0, -KH / 2 + 300, m("du.guc", { n: sayiYaz(r.w) }), z(31, "#e9e1cc", "800")));
      c.add(Yazi(sc, 0, -KH / 2 + 342, m("du.kupa", { n: r.k ?? 0 }), z(31, "#e9e1cc", "800")));
      c.add(F(sc, 0, KH / 2 - 98, 330, 88, m(r.int ? "du.intikam" : "du.saldir"), () => (hak ? (V("ui_tik"), r.int && ((kay.intikam = kay.intikam.filter((q) => q.uid !== r.uid)), j()), sc.closeModal(), sc.scene.start("Duello", { rakip: r })) : sc.toast(m("du.yarin"))), hak ? "gold" : "stone", { size: 34 }));
    });
  };
  let doldur = (l) => {
    let bas = (kay.intikam ?? []).slice(0, 1).map((x) => ({ ...x, int: !0 })),
      o = [...bas, ...l.filter((x) => !bas.some((q) => q.uid === x.uid))].slice(0, 3);
    for (let i = 0; o.length < 3; i++) o.push(duelloMuhafiz((kay.muh ?? 0) + i));
    return o;
  };
  if (!Lig.acik()) return void ciz(doldur([]));
  Lig.rakipler().then(
    (l) => t.active && ciz(doldur(l ?? [])),
    () => t.active && ciz(doldur([])),
  );
}
