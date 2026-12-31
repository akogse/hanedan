// ===== İTTİFAK SAVAŞI: 30 kişilik ittifaklar, haftalık savaş, savaş sandığı (27 Ara). =====
// Bir ittifak TEK belgedir (ittifak/{id}); her üye yalnız kendi satırını yazar. Savaş eşleşmesi sunucu işlevi olmadan
// kurulur: o haftanın ilk boş yerine (savas/{hafta}-{band}-{n}) ikinci gelen ittifak oturur. Sohbet yok, serbest yazı yok.
var ITT_KISI = 30,
  ITT_UCRET = 100,
  ITT_ARMA = 8,
  ITT_AD = {
    tr: ["Sancak", "Taç", "Kalkan", "Lejyon", "Muhafızlar", "Yemin", "Hisar", "Ordu", "Birlik", "Konsey", "Akıncılar", "Kardeşlik"],
    en: ["Banner", "Crown", "Shield", "Legion", "Guardians", "Oath", "Bastion", "Host", "Union", "Council", "Raiders", "Brotherhood"],
  },
  ITT_RENK = [8232104, 12858429, 4168528, 6965392, 9067066, 3368652, 5147450, 3387046],
  ITT_ODUL = { galip: { elmas: 150, hz: 160, tas: "kral" }, yenik: { elmas: 50, hz: 70, tas: "cirak" } };

function ittAd(d) {
  let q = Jt === "tr" ? "tr" : "en",
    s = LIG_ADLAR[q][0];
  return s[d.a % s.length] + " " + ITT_AD[q][d.b % ITT_AD[q].length];
}
function ittKalanDk() {
  return Math.ceil((((ligHafta() + 1) * 7 - 3) * 864e5 - Date.now()) / 6e4);
}
// savaş puanı: güç farkı değil emek kazandırır; yeni oyuncunun saldırısı da ittifakına yarar
function ittBekciPuan(yikilan) {
  return Math.round(20 + 30 * Math.min(2, yikilan));
}
function ittToplam(d, h) {
  return Object.values(d?.u ?? {}).reduce((a, x) => a + (x.v === h ? x.p : x.pv === h ? x.pp : 0), 0);
}

var Ittifak = (() => {
  let kay = () => (P().ittifak ??= { id: null, v: 0, p: 0, pv: 0, pp: 0, slot: null, eski: null }),
    kuyruk = Promise.resolve(),
    son = null;
  // hafta döndüyse biten haftanın puanı ayrılır; ödülü sonuc() dağıtır
  function yenile() {
    let k = kay(),
      h = ligHafta();
    if (k.v === h) return k;
    if (k.id && k.p > 0 && k.slot?.h === k.v) k.eski = { v: k.v, p: k.p, slot: k.slot.id, id: k.id };
    ((k.pv = k.v), (k.pp = k.p), (k.v = h), (k.p = 0), (k.slot = null), j());
    return k;
  }
  let oku = async (id) => {
      let d = Lig.belge(await Lig.ist("GET", "ittifak/" + id));
      return d && { id, ...d, u: d.u ?? {} };
    },
    im = (n) => ligHafta() * 100 + (n < ITT_KISI ? n : 0),
    maske = (l) => "?" + l.map((x) => "updateMask.fieldPaths=" + encodeURIComponent(x)).join("&"),
    satir = () => {
      let k = yenile(),
        l = Lig.satir();
      return { a: l.a, b: l.b, h: l.h, w: l.w, k: l.k, v: k.v, p: k.p, pv: k.pv, pp: k.pp };
    };
  // kendi satırını yazar; üye sayısı arada değiştiyse kural reddeder, belge yeniden okunup denenir
  async function yaz(id, katilim) {
    let ben = await Lig.uid();
    for (let i = 0; i < 4; i++) {
      let d = await oku(id);
      if (!d) return null;
      let ic = d.u[ben];
      if (!ic && !katilim) return null;
      let u = { ...d.u, [ben]: satir() },
        f = { u: { [ben]: u[ben] } },
        mk = ["u.`" + ben + "`", "s"];
      // iki haftadır savaşmayan üyenin yeri açılır (sahipsiz ittifak kalmaz)
      let bos = Object.keys(d.u).length >= 20 && Object.keys(d.u).find((x) => x !== ben && d.u[x].v < ligHafta() - 2);
      if (bos) (delete u[bos], (f.cik = bos), mk.push("u.`" + bos + "`", "cik"));
      let n = Object.keys(u).length;
      if (n > ITT_KISI) return null;
      f.s = im(n);
      try {
        await Lig.ist("PATCH", "ittifak/" + id + maske(mk), { fields: Lig.sar(f).mapValue.fields });
        return (son = { ...d, u, s: f.s });
      } catch (e) {
        if (i === 3) throw e;
        await new Promise((r) => setTimeout(r, 200 + Math.random() * 500));
      }
    }
  }
  let sirayla = (f) => {
    let r = kuyruk.then(f);
    kuyruk = r.catch(() => {});
    return r;
  };
  function puan(n) {
    if (!Lig.acik() || !kay().id) return 0;
    let k = yenile();
    ((k.p += n), j());
    gonder();
    return n;
  }
  function gonder() {
    let k = kay();
    if (!Lig.acik() || !k.id) return Promise.resolve();
    return sirayla(() => yaz(k.id)).catch(() => {});
  }
  // katılınabilecek ittifaklar: yeri olanlar, en kalabalık önce (yeni oyuncu yaşayan ittifaka gider)
  async function ara() {
    let h = ligHafta(),
      r = await Lig.ist("POST", ":runQuery", {
        structuredQuery: {
          from: [{ collectionId: "ittifak" }],
          where: { compositeFilter: { op: "AND", filters: [["GREATER_THAN", (h - 1) * 100], ["LESS_THAN", h * 100 + ITT_KISI]].map(([op, v]) => ({ fieldFilter: { field: { fieldPath: "s" }, op, value: { integerValue: String(v) } } })) } },
          orderBy: [{ field: { fieldPath: "s" }, direction: "DESCENDING" }],
          limit: 8,
        },
      });
    return (r ?? [])
      .filter((x) => x.document)
      .map((x) => ({ id: x.document.name.split("/").pop(), ...Lig.belge(x.document) }))
      .filter((d) => { let n = Object.keys(d.u ?? {}).length; return n > 0 && n < ITT_KISI; });
  }
  function basla(id) {
    let k = kay();
    (yenile(), (k.id = id), (k.p = 0), (k.pv = 0), (k.pp = 0), (k.slot = null), (k.eski = null), j());
  }
  let katil = (id) =>
    sirayla(async () => {
      basla(id);
      let d = await yaz(id, !0).catch(() => null);
      d || ((kay().id = null), j());
      return d;
    });
  let kur = (a, b, c) =>
    sirayla(async () => {
      let ben = await Lig.uid(),
        id = Array.from(crypto.getRandomValues(new Uint8Array(12)), (x) => (x % 36).toString(36)).join("");
      basla(id);
      let d = { a, b, c, f: ligGun(), s: im(1), u: { [ben]: satir() } };
      try {
        await Lig.ist("PATCH", "ittifak/" + id + "?currentDocument.exists=false", { fields: Lig.sar(d).mapValue.fields });
        return (son = { id, ...d });
      } catch (e) {
        ((kay().id = null), j());
        return null;
      }
    });
  let ayril = () =>
    sirayla(async () => {
      let k = kay(),
        ben = await Lig.uid();
      for (let i = 0; i < 4; i++) {
        let d = await oku(k.id);
        if (!d?.u[ben]) break;
        try {
          await Lig.ist("PATCH", "ittifak/" + k.id + maske(["u.`" + ben + "`", "s"]), { fields: Lig.sar({ s: im(Object.keys(d.u).length - 1) }).mapValue.fields });
          if (Object.keys(d.u).length === 1) await Lig.ist("DELETE", "ittifak/" + k.id).catch(() => {});
          break;
        } catch (e) {
          if (i === 3) throw e;
        }
      }
      ((k.id = null), (k.slot = null), (k.p = 0), (k.eski = null), (son = null), j());
    });
  // bu haftanın savaşı: boş yere otur ya da yeni yer aç
  async function esles(d) {
    let k = yenile(),
      h = ligHafta();
    if (k.slot?.h === h) return k.slot.id;
    let bul = (id) => ((k.slot = { h, id }), j(), id);
    if (d.sv?.h === h) return bul(d.sv.id);
    let on = "s" + h + "-" + (Object.keys(d.u).length < 8 ? 0 : 1),
      n = Lig.belge(await Lig.ist("GET", "kapi/" + on))?.n ?? 0,
      id = null;
    for (let i = 0; i < 8 && !id; i++) {
      let ad = on + "-" + n,
        r = await Lig.ist("GET", "savas/" + ad),
        q = Lig.belge(r);
      if (q && (q.a === d.id || q.b === d.id)) id = ad;
      else if (q?.b) (n++, await Lig.ist("PATCH", "kapi/" + on, { fields: { n: Lig.sar(n) } }).catch(() => {}));
      else
        await Lig.ist("PATCH", "savas/" + ad + (q ? "?updateMask.fieldPaths=b&currentDocument.updateTime=" + encodeURIComponent(r.updateTime) : "?currentDocument.exists=false"), { fields: { [q ? "b" : "a"]: Lig.sar(d.id) } }).then(
          () => (id = ad),
          () => {},
        );
    }
    if (!id) return null;
    try {
      await Lig.ist("PATCH", "ittifak/" + d.id + maske(["sv"]), { fields: Lig.sar({ sv: { h, id } }).mapValue.fields });
    } catch (e) {
      // aynı anda başka bir üye yer bulmuş: onunki geçerli
      let t = await oku(d.id);
      if (t?.sv?.h === h) id = t.sv.id;
    }
    return bul(id);
  }
  async function rakip(slot, ben) {
    let q = slot && Lig.belge(await Lig.ist("GET", "savas/" + slot)),
      r = q && (q.a === ben ? q.b : q.a);
    return r ? await oku(r) : null;
  }
  // rakip ittifak gelene kadar karşıda paralı ordu durur: hafta ilerledikçe, üye başına düşen emek kadar büyür
  function parali(d, h, tam) {
    // hafta ortasında kurulan ittifaktan geçmiş günlerin emeği istenmez
    let bas = h * 7 - 3,
      gun = (tam ? bas + 6 : ligGun()) - Math.min(bas + 6, Math.max(bas, d.f ?? 0)) + 1;
    return Math.round(Math.max(1, Object.values(d.u).filter((x) => x.v === h || x.pv === h).length) * 60 * gun);
  }
  async function bugun() {
    await gonder();
    let k = yenile();
    if (!k.id) return null;
    let ben = await Lig.uid(),
      d = son?.id === k.id ? son : await oku(k.id);
    if (!d?.u[ben]) return ((k.id = null), j(), null);
    let h = ligHafta(),
      r = await rakip(await esles(d), d.id);
    return { d, r, ben, biz: ittToplam(d, h), onlar: r ? ittToplam(r, h) : parali(d, h) };
  }
  async function sonuc() {
    if (!Lig.acik()) return null;
    let k = yenile(),
      e = k.eski;
    if (!e) return null;
    let d = await oku(e.id),
      r = await rakip(e.slot, e.id),
      ben = await Lig.uid();
    if (!d?.u[ben]) return ((k.eski = null), j(), null);
    let biz = ittToplam(d, e.v),
      onlar = r ? ittToplam(r, e.v) : parali(d, e.v, !0),
      galip = biz >= onlar,
      o = ITT_ODUL[galip ? "galip" : "yenik"],
      yildiz = Object.entries(d.u).map(([uid, x]) => ({ uid, ...x, t: x.v === e.v ? x.p : x.pv === e.v ? x.pp : 0 })).sort((a, b) => b.t - a.t)[0],
      od = { elmas: o.elmas + (yildiz.uid === ben ? 50 : 0), hazine: hzOdul(o.hz), tas: o.tas };
    ((P().diamonds = (P().diamonds ?? 0) + od.elmas), (P().treasure = (P().treasure ?? 0) + od.hazine), tasEkle(od.tas), (k.eski = null), j());
    return { d, r, biz, onlar, galip, yildiz, ben, od, p: e.p };
  }
  return { kay, puan, gonder, ara, katil, kur, ayril, bugun, sonuc };
})();

function ittArma(sc, x, y, c, r) {
  let k = "itt_arma" + (c % ITT_ARMA);
  if (M(k)) return wt(sc.add.image(x, y, k), r * 2.2);
  return wt(sc.add.image(x, y, "ikon_kalkan").setTint(ITT_RENK[c % ITT_ARMA]), r * 2);
}
// Etkinlikler > İttifak
function ittifakSayfa(sc, t, PW, PH) {
  let ic = sc.add.container(0, 0),
    UST = -PH / 2 + 170,
    yz = (x, y, s, st, ox = 0.5, en) => {
      let q = Yazi(sc, x, y, s, st, 0, ox);
      return (en && sigdir(q, en), ic.add(q), q);
    },
    bekle = () => (ic.removeAll(!0), yz(0, 0, m("lig.bekle"), z(36, "#d9d0b8", "800"))),
    canli = () => t.active,
    olmadi = () => canli() && (ic.removeAll(!0), yz(0, 0, m("lig.yok"), { ...z(34, "#d9d0b8", "800"), align: "center", wordWrap: { width: PW - 400 } })),
    satirZemin = (x, y, gn, yk, vur) => {
      ic.add(Satir(sc, x, y, gn, yk, vur));
    },
    mesgul = !1,
    is = (f) => () => {
      if (mesgul) return;
      ((mesgul = !0), V("ui_tik"), bekle());
      f().then(
        () => ((mesgul = !1), canli() && ana()),
        () => ((mesgul = !1), olmadi()),
      );
    };
  t.add(ic);
  let ana = () => {
    bekle();
    if (!Ittifak.kay().id) return void Ittifak.ara().then((l) => canli() && liste(l), olmadi);
    Ittifak.bugun().then((v) => canli() && (v ? savas(v) : Ittifak.ara().then((l) => canli() && liste(l), olmadi)), olmadi);
  };
  // ittifakı olmayan: yaşayan ittifaklar, altta kendi ittifakını kurma
  let liste = (l) => {
    ic.removeAll(!0);
    yz(0, UST + 26, m(l.length ? "itt.sec" : "itt.ilk"), z(34, "#ffcf7a", "900"), 0.5, PW - 300);
    let GN = PW - 300,
      SX = -GN / 2;
    l.slice(0, 4).forEach((d, i) => {
      let y = UST + 112 + i * 108,
        n = Object.keys(d.u).length;
      satirZemin(SX, y, GN, 98);
      ic.add(ittArma(sc, SX + 66, y, d.c, 40));
      yz(SX + 130, y - 21, ittAd(d), z(38, "#f4dc90", "900"), 0, 560);
      yz(SX + 130, y + 19, m("itt.uye", { n, k: ITT_KISI }) + "   ·   " + m("itt.puan", { n: sayiYaz(ittToplam(d, ligHafta())) }), z(28, "#d9d0b8", "800"), 0, 620);
      ic.add(F(sc, SX + GN - 150, y, 250, 78, m("itt.katil"), is(() => Ittifak.katil(d.id).then((r) => r || sc.toast(m("itt.dolu")))), "gold", { size: 30 }));
    });
    // diyarda henüz ittifak yok: savaşın nasıl işlediği üç adımda
    if (!l.length) {
      for (let i = 0; i < ITT_ARMA; i++) ic.add(ittArma(sc, (i - 3.5) * 168, UST + 136, i, 62));
      ["itt.adim1", "itt.adim2", "itt.adim3"].forEach((k, i) => {
        let y = UST + 270 + i * 82;
        satirZemin(SX, y, GN, 72);
        yz(SX + 54, y, String(i + 1), z(40, "#ffcf7a", "900"));
        yz(SX + 104, y, m(k), z(32, "#e9e1cc", "800"), 0, GN - 150);
      });
    }
    let uc = l.length ? ITT_UCRET : 0;
    ic.add(F(sc, 0, PH / 2 - 116, 560, 88, uc ? m("itt.kurUcret", { n: uc }) : m("itt.kur"), () => (V("ui_tik"), (P().diamonds ?? 0) < uc ? sc.toast(m("itt.elmasYok")) : kurus(uc)), l.length ? "stone" : "gold", { size: 32 }));
  };
  let kurus = (uc) => {
    let a = Math.floor(Math.random() * 24),
      b = Math.floor(Math.random() * 12),
      c = Math.floor(Math.random() * ITT_ARMA),
      ciz = () => {
        ic.removeAll(!0);
        yz(0, UST + 30, m("itt.armaSec"), z(34, "#ffcf7a", "900"));
        for (let i = 0; i < ITT_ARMA; i++) {
          let x = ((i % 4) - 1.5) * 250,
            y = UST + 140 + Math.floor(i / 4) * 170;
          if (i === c) {
            ic.add(wt(sc.add.image(x, y, "z_isik").setBlendMode(Phaser.BlendModes.ADD).setTint(16763972), 240));
          }
          let zn = sc.add.zone(x, y, 190, 164).setInteractive({ useHandCursor: !0 });
          (zn.on("pointerup", () => (V("ui_tik"), (c = i), ciz())), ic.add([ittArma(sc, x, y, i, 70), zn]));
        }
        yz(0, UST + 440, ittAd({ a, b }), z(50, "#ffe39a", "900"), 0.5, 620);
        ic.add(F(sc, 500, UST + 440, 280, 78, m("itt.baskaAd"), () => (V("ui_tik"), (a = Math.floor(Math.random() * 24)), (b = Math.floor(Math.random() * 12)), ciz()), "stone", { size: 28 }));
        ic.add(F(sc, -200, PH / 2 - 116, 340, 88, m("itt.vazgec"), () => (V("ui_tik"), ana()), "stone", { size: 32 }));
        ic.add(F(sc, 200, PH / 2 - 116, 340, 88, m("itt.kurTamam"), is(() => Ittifak.kur(a, b, c).then((r) => (r ? ((P().diamonds -= uc), j(), sc.plakaYenile?.()) : sc.toast(m("lig.yok"))))), "gold", { size: 32 }));
      };
    ciz();
  };
  let sayfa = 0;
  let savas = (v) => {
    let h = ligHafta(),
      top = (d) => Object.entries(d.u).map(([uid, x]) => ({ uid, ...x, t: x.v === h ? x.p : 0 })).sort((x, y) => y.t - x.t || y.w - x.w),
      l = top(v.d),
      KOL = 5,
      ciz = () => {
        ic.removeAll(!0);
        // iki ittifak karşı karşıya: arma, ad, puan; aralarında güç dengesi
        let RY = UST + 84,
          GN = 620,
          oran = v.biz + v.onlar ? Phaser.Math.Clamp(v.biz / (v.biz + v.onlar), 0.06, 0.94) : 0.5;
        if (M("itt_savas")) {
          let yer = sc.add.container(0, 0),
            koy = () => {
              if (!yer.scene) return;
              // iki ordugâh ve ortadaki sancak: resmin orta kuşağı
              let q = sc.add.image(0, 0, "itt_savas"),
                gn = PW - 176,
                ol = gn / q.width,
                ky = q.height * 0.3,
                kh = 196 / ol;
              (q.setScale(ol).setCrop(0, ky, q.width, kh).setY(RY + 18 + (q.height / 2 - ky - kh / 2) * ol).setTint(9211020), yer.add(q));
            };
          (ic.add(yer), sayfaIste(sc, ["itt_savas"], koy));
        }
        ic.add(ittArma(sc, -PW / 2 + 196, RY + 4, v.d.c, 62));
        ic.add(v.r ? ittArma(sc, PW / 2 - 270, RY + 4, v.r.c, 62) : wt(sc.add.image(PW / 2 - 270, RY + 4, "ikon_kalkan").setTint(9079434), 116));
        let kn = (st) => ({ ...st, stroke: "#0a0912", strokeThickness: 6 });
        yz(-PW / 2 + 280, RY - 34, ittAd(v.d), kn(z(38, "#9fd0ff", "900")), 0, 400);
        yz(PW / 2 - 352, RY - 34, v.r ? ittAd(v.r) : m("itt.parali"), kn(z(38, "#ff9a8a", "900")), 1, 290);
        yz(-PW / 2 + 280, RY + 18, sayiYaz(v.biz), kn(z(50, "#ffe39a", "900")), 0);
        yz(PW / 2 - 352, RY + 18, sayiYaz(v.onlar), kn(z(50, "#ffe39a", "900")), 1);
        yz(0, RY - 30, m("itt.kalan", { t: sureYaz(ittKalanDk()) }), kn(z(27, "#d9d0b8", "800")), 0.5, 380);
        // güç dengesi: mavi biz, kırmızı rakip; ikisi tek çerçevede
        let dg = Cubuk(sc, 0, RY + 80, GN, 60, "mavi").ver(oran),
          kz = sc.add.image((GN - 96) / 2, 0.5, "ui_dolgu_kirmizi").setOrigin(1, 0.5);
        (dg.add(kz.setDisplaySize((GN - 96) * (1 - oran), 27.6)), ic.add(dg));
        yz(0, RY + 22, m(v.biz > v.onlar ? "itt.onde" : v.biz === v.onlar ? "itt.esit" : "itt.geride", { n: sayiYaz(Math.abs(v.biz - v.onlar)) }), kn(z(30, v.biz >= v.onlar ? "#a8e08a" : "#ffb29a", "900")), 0.5, 420);
        // sol: üyeler ve emekleri
        let SX = -PW / 2 + 110,
          LW = 830,
          LY = RY + 152,
          say = Math.max(1, Math.ceil(l.length / KOL));
        sayfa = Phaser.Math.Clamp(sayfa, 0, say - 1);
        l.slice(sayfa * KOL, sayfa * KOL + KOL).forEach((x, i) => {
          let y = LY + i * 66,
            ben = x.uid === v.ben;
          satirZemin(SX, y, LW, 60, ben);
          yz(SX + 44, y, String(sayfa * KOL + i + 1), z(32, "#cfc6ae", "900"));
          if (he[x.h]) ic.add(Ae(sc, SX + 112, y, 22, "kahraman_" + x.h + "_portre", he[x.h].color));
          yz(SX + 154, y, ligAd(x) + (ben ? "  ·  " + m("lig.sen") : ""), z(31, ben ? "#ffe39a" : "#e9e1cc", "800"), 0, 450);
          yz(SX + LW - 24, y, x.t ? sayiYaz(x.t) : "—", z(33, x.t ? "#f4dc90" : "#8d8778", "900"), 1);
        });
        let AY = PH / 2 - 104;
        yz(SX, AY, m("itt.uye", { n: l.length, k: ITT_KISI }), z(28, "#d9d0b8", "800"), 0);
        if (say > 1) {
          yz(SX + LW / 2, AY, sayfa + 1 + " / " + say, z(28, "#c9c2ae", "800"));
          [-1, 1].forEach((d) => {
            let zn = sc.add.zone(SX + LW / 2 + d * 100, AY, 110, 90).setInteractive({ useHandCursor: !0 });
            (zn.on("pointerup", () => (V("ui_tik"), (sayfa = (sayfa + d + say) % say), ciz())), ic.add([sc.add.image(SX + LW / 2 + d * 100, AY, "ikon_oynat").setDisplaySize(40, 46).setFlipX(d < 0), zn]));
          });
        }
        let ay = !1,
          ab = F(sc, SX + LW - 110, AY, 220, 66, m("itt.ayril"), () => {
            if (!ay) return ((ay = !0), V("ui_tik"), sc.toast(m("itt.ayrilSor")));
            is(() => Ittifak.ayril())();
          }, "stone", { size: 26 });
        ic.add(ab);
        // sağ: puan nasıl kazanılır, zaferin ödülü
        let CX = PW / 2 - 110 - 330,
          DW = 660;
        [["bekci", "itt.vorgath"], ["duello", "itt.duello"]].forEach(([k, ad], i) => {
          let y = LY + 12 + i * 98;
          satirZemin(CX - DW / 2, y, DW, 88);
          yz(CX - DW / 2 + 44, y, m(ad), { ...z(25, "#e9e1cc", "800"), wordWrap: { width: 350 }, lineSpacing: -4 }, 0);
          ic.add(F(sc, CX + DW / 2 - 132, y, 230, 70, m("du.saldir"), () => (V("ui_tik"), sc.closeModal(), sc.etkinlikler(k)), "gold", { size: 28 }));
        });
        let oy = LY + 222;
        yz(CX, oy, m("itt.odul"), z(29, "#f4dc90", "900"), 0.5, DW);
        let o = ITT_ODUL.galip;
        [["ikon_hazine", "+" + sayiYaz(hzOdul(o.hz))], ["ikon_elmas", "+" + o.elmas], ["tas_" + o.tas, "+1"]].forEach(([ik, s], i) => {
          let sn = M("itt_sandik"),
            x = sn ? CX + [-128, 84, 250][i] : CX + (i - 1) * 190;
          i || !sn || ic.add(wt(sc.add.image(CX - DW / 2 + 62, oy + 66, "itt_sandik"), 98));
          (ic.add(wt(C(sc, x - 44, oy + 66, ik, 1).setOrigin(0.5), 64)), yz(x, oy + 66, s, z(31, "#ffd27a", "900"), 0));
        });
        yz(CX, oy + 132, m("itt.yildiz"), z(25, "#cfc6ae", "800"), 0.5, DW);
      };
    // kendi satırının olduğu sayfa açılır
    sayfa = Math.floor(l.findIndex((x) => x.uid === v.ben) / KOL);
    ciz();
  };
  ana();
}
// biten savaşın sonucu: haritaya girince bir kez
function ittSonuc(sc, s) {
  // kazanılan savaş: gün doğumu sahnesi, altın kalkanda ittifakın arması
  if (s.galip && !sc.textures.exists("sahne_ittifak_zafer")) return void sayfaIste(sc, ["sahne_ittifak_zafer"], () => sc.sys.isActive() && ittSonuc(sc, s));
  if (s.galip) return ittZafer(sc, s);
  sc.openModal(() => {
    let PW = 1100,
      PH = 780,
      t = sc.add.container(T / 2, w / 2 + 20),
      yz = (x, y, a, st, en) => t.add(Yazi(sc, x, y, a, st, en ?? PW - 160));
    (t.add(pe(sc, 0, 0, PW, PH, m(s.galip ? "itt.zafer" : "itt.bitti"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    t.add(ittArma(sc, -300, -130, s.d.c, 80));
    t.add(s.r ? ittArma(sc, 300, -130, s.r.c, 80) : wt(sc.add.image(300, -130, "ikon_kalkan").setTint(9079434), 150));
    (yz(-300, -20, ittAd(s.d), z(32, "#9fd0ff", "900"), 360), yz(300, -20, s.r ? ittAd(s.r) : m("itt.parali"), z(32, "#ff9a8a", "900"), 360));
    yz(0, -130, sayiYaz(s.biz) + " : " + sayiYaz(s.onlar), z(54, s.galip ? "#ffe39a" : "#d9d0b8", "900"), 380);
    yz(0, 44, m(s.yildiz.uid === s.ben ? "itt.yildizSen" : "itt.yildizO", { ad: ligAd(s.yildiz), n: sayiYaz(s.yildiz.t) }), z(29, "#e9e1cc", "800"));
    [["ikon_hazine", "+" + sayiYaz(s.od.hazine)], ["ikon_elmas", "+" + s.od.elmas], ["tas_" + s.od.tas, "+1 " + m("pz." + s.od.tas)]].forEach(([ik, a], i) => {
      let x = (i - 1) * 280;
      (t.add(wt(C(sc, x, 122, ik, 1).setOrigin(0.5), 84)), yz(x, 192, a, z(30, "#ffd27a", "900"), 260));
    });
    t.add(F(sc, 0, PH / 2 - 98, 380, 90, m("itt.yeni"), () => (sc.closeModal(), sc.etkinlikler("ittifak")), "gold", { size: 34 }));
    return [t];
  });
}
function ittZafer(sc, s) {
  sc.agirYeni = ["sahne_ittifak_zafer"];
  sc.openModal(() => {
    let t = sc.add.container(0, 0),
      TW = T + 2 * Ke,
      z0 = sc.add.image(T / 2, 0, "sahne_ittifak_zafer").setOrigin(0.5, 0).setInteractive(),
      ol = Math.max(TW / z0.width, w / z0.height),
      oy = -(z0.height * ol - w) * 0.24,
      kar = sc.add.graphics(),
      yz = (x, y, a, boy, renk, en) => t.add(anaYazi(sc, x, y, a, boy, renk, 0.5, en ?? T - 2 * Be - 200));
    ((t.tamEkran = !0), (t.ustGizle = !0));
    z0.setScale(ol).setY(oy);
    (kar.fillGradientStyle(0x03060f, 0x03060f, 0x03060f, 0x03060f, 0.8, 0.8, 0, 0), kar.fillRect(-Ke, 0, TW, 190), kar.fillGradientStyle(0x03060f, 0x03060f, 0x03060f, 0x03060f, 0, 0, 0.92, 0.92), kar.fillRect(-Ke, w - 460, TW, 200), kar.fillStyle(0x03060f, 0.92), kar.fillRect(-Ke, w - 260, TW, 260));
    t.add([z0, kar]);
    yz(T / 2, 78, basHarf(m("itt.zafer")), 76, "#ffe39a");
    // resimdeki kalkanın ortası: genişliğin yarısı, yüksekliğin %35,4'ü
    let ar = ittArma(sc, T / 2, oy + z0.height * ol * 0.354, s.d.c, 78 * ol),
      a0 = ar.scale;
    (t.add(ar), ar.setScale(a0 * 1.8).setAlpha(0), sc.tweens.add({ targets: ar, scale: a0, alpha: 1, delay: 420, duration: 420, ease: "Cubic.In", onComplete: () => sc.sys.isActive() && (sc.cameras.main.shake(180, 0.004), V("muhur", { volume: 0.7 })) }));
    let Y = w - 330;
    yz(T / 2, Y, ittAd(s.d) + "   " + sayiYaz(s.biz) + " : " + sayiYaz(s.onlar) + "   " + (s.r ? ittAd(s.r) : m("itt.parali")), 46, "#fff1c8");
    yz(T / 2, Y + 62, m(s.yildiz.uid === s.ben ? "itt.yildizSen" : "itt.yildizO", { ad: ligAd(s.yildiz), n: sayiYaz(s.yildiz.t) }), 32, "#9fd0ff");
    let od = [["ikon_hazine", "+" + sayiYaz(s.od.hazine)], ["ikon_elmas", "+" + s.od.elmas], ["tas_" + s.od.tas, "+1 " + m("pz." + s.od.tas)]].map(([ik, a]) => {
        let k = sc.add.container(0, Y + 142),
          y = anaYazi(sc, 78, 0, a, 40, "#ffd27a", 0);
        return (k.add([wt(C(sc, 34, 0, ik, 1).setOrigin(0.5), 72), y]), (k.gen = 78 + y.displayWidth), k);
      }),
      top = od.reduce((a, k) => a + k.gen, 56 * (od.length - 1)),
      x = T / 2 - top / 2;
    for (let k of od) (k.setX(x), (x += k.gen + 56), t.add(k));
    t.add(F(sc, T / 2, w - 86, 420, 96, m("itt.yeni"), () => (sc.closeModal(), sc.etkinlikler("ittifak")), "gold", { size: 34 }));
    odulSesi(sc);
    return [t];
  });
}
