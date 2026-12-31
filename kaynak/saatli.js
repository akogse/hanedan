// ===== SAVAŞ SAATLERİ: günün belli saatlerinde açılan üç etkinlik (31 Ara, kullanıcı isteği). =====
// Saatler oyuncunun kendi saatidir. Katılan hem kendi haftalık Şan puanını hem ittifakının savaş puanını artırır;
// Şan sıralaması aynı ligdeki oyuncularla yapılır (ligdeki satırın "e" alanı, yeni okuma yok).
var ST = {
    ogle: { bas: 12, bit: 14, hak: 1, g: "etk_ogle" },
    aksam: { bas: 19, bit: 21, hak: 3, g: "etk_aksam" },
    gece: { bas: 21, bit: 23, hak: 1, g: "etk_gece" },
  },
  // haftalık eşikler: sıralamada geride kalan da emeğinin karşılığını alır
  ST_ESIK = [[200, 20], [500, 30], [900, 50], [1400, 100]],
  // hafta sonu Şan sırası: [son sıra, elmas]
  ST_ODUL = [[1, 200], [3, 120], [10, 60], [25, 25]];

function stKayit() {
  let k = (P().saatli ??= { h: 0, p: 0, esik: 0, gun: "", n: {} });
  if (k.h !== ligHafta()) ((k.h = ligHafta()), (k.p = 0), (k.esik = 0));
  if (k.gun !== gunTarih()) ((k.gun = gunTarih()), (k.n = {}));
  return k;
}
function stHak(id) {
  return Math.max(0, ST[id].hak - (stKayit().n[id] ?? 0));
}
// açık mı, kaç dakika sonra açılır ya da kapanır
function stDurum(id, d = new Date()) {
  let e = ST[id],
    dk = d.getHours() * 60 + d.getMinutes(),
    acik = dk >= e.bas * 60 && dk < e.bit * 60,
    hak = stHak(id);
  return { acik, hak, oyna: acik && hak > 0, kal: acik ? e.bit * 60 - dk : (e.bas * 60 - dk + 1440) % 1440 };
}
function stKilit(id) {
  return id === "gece" ? (akinAcik() ? null : m("akin.locked")) : bekciAcik() ? null : m("bk.kilit");
}
function stHazir() {
  return Object.keys(ST).filter((id) => !stKilit(id) && stDurum(id).oyna).length;
}
// arena kartındaki tek satır: şimdi açık olan ya da sıradaki savaş
function stOzet() {
  let l = Object.keys(ST).map((id) => ({ id, ...stDurum(id) })),
    a = l.find((x) => x.oyna);
  if (a) return m("st.simdi", { ad: m("st." + a.id) });
  let s = l.filter((x) => !x.acik).sort((x, y) => x.kal - y.kal)[0];
  return m("st.siradaki", { ad: m("st." + s.id), t: sureYaz(s.kal) });
}
function stKullan(id) {
  let k = stKayit();
  ((k.n[id] = (k.n[id] ?? 0) + 1), j());
}
// biten etkinlik: n Şan puanı oyuncuya, onda altısı ittifakına
function stPuan(n) {
  let k = stKayit();
  k.p += n;
  let yeni = [];
  while (k.esik < ST_ESIK.length && k.p >= ST_ESIK[k.esik][0]) (yeni.push(ST_ESIK[k.esik]), (P().diamonds = (P().diamonds ?? 0) + ST_ESIK[k.esik][1]), (k.esik += 1));
  j();
  Lig.puanYaz(bekciKayit().bugun ?? 0);
  let itt = Ittifak.puan(Math.round(n * 0.6));
  for (let [p, el] of yeni) duyuruSira.push([ke.scene.getScene("Map"), { ikon: "etk_i_san", ust: "st.esikUst", ad: "st.esikAd", d: "st.esikD", odul: [["etk_i_san", String(p), "#f4dc90"], ["ikon_elmas", "+" + el, "#9fd0ff"]] }]);
  stBildirimKur();
  return { n, itt };
}
function stSatir(s) {
  return m("st.kazandin", { n: s.n }) + (s.itt ? "  ·  " + m("itt.kazandin", { n: s.itt }) : "");
}
// telefon bildirimi: ilk etkinliğini oynayan oyuncuya izin sorulur; sonra her gün üç saatte bir haber gider
async function stBildirimKur() {
  let L = window.Capacitor?.isNativePlatform?.() && window.Capacitor.Plugins?.LocalNotifications;
  if (!L || P().stBildirim === Jt) return;
  try {
    if ((await L.requestPermissions()).display !== "granted") return;
    await L.schedule({ notifications: Object.keys(ST).map((id, i) => ({ id: 101 + i, title: m("st." + id), body: m("st." + id + ".haber"), schedule: { on: { hour: ST[id].bas, minute: 0 }, repeats: !0 } })) });
    ((P().stBildirim = Jt), j());
  } catch (e) {
    console.warn("bildirim", e);
  }
}
async function stGir(sc, id) {
  if (id === "ogle") return void sc.scene.start("Bekci", { saatli: id });
  if (id === "aksam") return void stDuello(sc);
  let ak = akin(),
    st = ce.find((q) => q.id === ak.bolum);
  sc.stagePanel({ ...st, gunluk: "akin", etk: "akin", kurallar: ["akin"], waves: akinDalgalari(st.waves), bossName: null, saatli: id });
}
// turnuva: üç tur, her turda daha güçlü rakip
function stDuello(sc) {
  let tur = stKayit().n.aksam ?? 0,
    git = (l) => sc.sys.isActive() && sc.scene.start("Duello", { saatli: "aksam", tur, rakip: (l ?? []).sort((a, b) => a.w - b.w)[tur] ?? duelloMuhafiz(tur) });
  Lig.acik() ? Lig.rakipler().then(git, () => git()) : git();
}
// Arena kartlarının altında: şimdi açık olan ya da sıradaki savaş ve tek düğme
function stArenaSerit(sc, t, y) {
  let GN = Math.min(1500, T - 2 * Be - 120),
    n = stHazir();
  t.add(us(sc, GN, 130).setPosition(T / 2, y));
  t.add([wt(C(sc, T / 2 - GN / 2 + 86, y, "etk_i_" + (Object.keys(ST).find((id) => stDurum(id).oyna) ?? "kapali"), 1).setOrigin(0.5), 104), Yazi(sc, T / 2 - GN / 2 + 156, y, m("st.ad"), z(40, "#f4dc90", "900"), 340, 0), Yazi(sc, T / 2 - GN / 2 + 520, y, stOzet(), z(36, n ? "#a8e08a" : "#9fd0ff", "800"), GN - 520 - 380, 0)]);
  t.add(F(sc, T / 2 + GN / 2 - 190, y, 290, 86, m(n ? "st.katil" : "ana.gir"), () => (V("ui_tik"), sc.closeModal(), saatliAc(sc)), n ? "gold" : "blue", { size: 32 }));
}
function saatliAc(sc) {
  let sa = (n) => String(n).padStart(2, "0") + ":00";
  kartSayfa(
    sc,
    m("st.ad"),
    Object.entries(ST).map(([id, e]) => {
      let d = stDurum(id),
        kl = stKilit(id);
      return {
        g: e.g, odak: e.odak, ad: m("st." + id), alt: sa(e.bas) + " – " + sa(e.bit), kilit: kl, n: !kl && d.oyna ? 1 : 0,
        durum: d.acik ? (d.hak ? m("st.acik", { t: sureYaz(d.kal) }) : m("st.katildin")) : m("st.sonra", { t: sureYaz(d.kal) }),
        dugme: d.oyna ? m("st.katil") : d.acik ? m("st.bitti") : m("st.bekle"), sonuk: !d.oyna,
        git: () => stGir(sc, id), neden: d.oyna ? null : m(d.acik ? "st.yarin" : "st.saati", { s: sa(e.bas) }),
      };
    }),
    { boy: 176, ciz: (t, y) => stSerit(sc, t, y) },
  );
}
// kartların altında: bu haftanın Şan puanı, eşikler ve sıralama düğmesi
function stSerit(sc, t, y) {
  let k = stKayit(),
    SN = ST_ESIK[ST_ESIK.length - 1][0],
    GN = Math.min(1500, T - 2 * Be - 120),
    X0 = T / 2 - GN / 2,
    CX = X0 + 410,
    CG = GN - 410 - (Lig.acik() ? 420 : 90);
  t.add(us(sc, GN, 176).setPosition(T / 2, y));
  t.add([wt(C(sc, X0 + 92, y, "etk_i_san", 1).setOrigin(0.5), 112), Yazi(sc, X0 + 160, y - 26, sayiYaz(k.p), z(46, "#ffe39a", "900"), 0, 0), Yazi(sc, X0 + 160, y + 26, m("st.hafta"), z(30, "#e9e1cc", "800"), 200, 0)]);
  t.add([sc.add.rectangle(CX, y - 20, CG, 18, 1311753).setOrigin(0, 0.5).setStrokeStyle(3, 9072444), sc.add.rectangle(CX, y - 20, Math.max(2, CG * Math.min(1, k.p / SN)), 14, 14200904).setOrigin(0, 0.5)]);
  ST_ESIK.forEach(([p, el], i) => {
    let x = CX + (CG * p) / SN,
      al = k.esik > i;
    t.add([wt(C(sc, x, y - 20, "ikon_elmas", 1).setOrigin(0.5), 48).setAlpha(al ? 0.45 : 1), al ? wt(C(sc, x, y + 30, "ikon_tamam", 1).setOrigin(0.5), 40) : Yazi(sc, x, y + 30, "+" + el, z(28, "#9fd0ff", "900"), 150)]);
  });
  Lig.acik() && t.add(F(sc, X0 + GN - 180, y, 280, 84, m("st.siralama"), () => (V("ui_tik"), stSiralama(sc)), "blue", { size: 32 }));
}
function stSiralama(sc) {
  if (!sc.textures.exists("etk_kursu")) return void sayfaIste(sc, ["etk_kursu"], () => sc.sys.isActive() && stSiralama(sc));
  sc.openModal(() => {
    let PW = 1740,
      PH = 920,
      t = sc.add.container(T / 2, w / 2 + 20),
      bek = Yazi(sc, 330, 0, m("lig.bekle"), z(36, "#d9d0b8", "800"));
    t.add([pe(sc, 0, 0, PW, PH, m("st.siraBaslik")), sc.add.zone(0, 0, PW, PH).setInteractive()]);
    // solda ilk üçün kürsüsü, sağda sıralama
    let KX = -PW / 2 + 430,
      KW = 700,
      KY = 120;
    (t.add(sc.add.image(KX, KY, "etk_kursu").setDisplaySize(KW, (KW * 599) / 1000)), t.add(bek));
    Lig.san().then(
      ({ l, ben }) => {
        if (!t.active) return;
        bek.destroy();
        [[0, 0, -36, 74], [1, -252, 0, 56], [2, 252, 14, 56]].forEach(([i, dx, dy, r]) => {
          let x = l[i];
          if (!x || !(x.p > 0) || !he[x.h]) return;
          let py = KY + dy - r - 12;
          t.add(Ae(sc, KX + dx, py, r, "kahraman_" + x.h + "_portre", he[x.h].color));
          if (M("brf_kahraman_yuva")) {
            let f = sc.add.image(KX + dx, py, "brf_kahraman_yuva");
            t.add(f.setScale((r * 2 + 8) / 0.743 / f.width));
          }
          t.add([Yazi(sc, KX + dx, py - r - 84, ligAd(x), z(32, x.uid === ben ? "#ffe39a" : "#e9e1cc", "900"), i ? 190 : 260), Yazi(sc, KX + dx, py - r - 46, sayiYaz(x.p), z(34, "#f4dc90", "900"))]);
        });
        let b = l.findIndex((x) => x.uid === ben),
          gor = l.slice(0, 7),
          SX = -10,
          LW = PW / 2 - 80 - SX;
        if (b >= 7) gor = [...l.slice(0, 6), l[b]];
        gor.forEach((x, i) => {
          let s = l.indexOf(x) + 1,
            y = -PH / 2 + 222 + i * 78,
            o = ST_ODUL.find(([n]) => s <= n)?.[1],
            sen = x.uid === ben,
            g = sc.add.graphics();
          (g.fillStyle(sen ? 13081150 : 1582648, sen ? 0.3 : 0.55), g.fillRoundedRect(SX, y - 34, LW, 68, 14), t.add(g));
          t.add(s <= 3 && M("madalya_" + s) ? wt(sc.add.image(SX + 46, y, "madalya_" + s), 60) : Yazi(sc, SX + 46, y, String(s), z(34, "#cfc6ae", "900")));
          he[x.h] && t.add(Ae(sc, SX + 114, y, 26, "kahraman_" + x.h + "_portre", he[x.h].color));
          t.add([Yazi(sc, SX + 160, y, ligAd(x) + (sen ? "  ·  " + m("lig.sen") : ""), z(33, sen ? "#ffe39a" : "#e9e1cc", "800"), 330, 0), Yazi(sc, SX + 590, y, sayiYaz(x.p), z(36, "#f4dc90", "900"), 0, 1)]);
          o && x.p > 0 && t.add([wt(C(sc, SX + 650, y, "ikon_elmas", 1).setOrigin(0.5), 46), Yazi(sc, SX + 680, y, "+" + o, z(32, "#9fd0ff", "900"), 0, 0)]);
        });
        t.add(Yazi(sc, SX + LW / 2, PH / 2 - 112, m("st.siraAlt"), z(30, "#d9d0b8", "800"), LW));
      },
      () => t.active && bek.setText(m("lig.yok")),
    );
    return [t, ds(sc, ...KapatYer(sc, PW, PH, T / 2, w / 2 + 20), () => sc.closeModal())];
  });
}
