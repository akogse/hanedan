// ===== ÖĞRETİCİ (30 Ara, kullanıcı): ilk dört bölümde oyuncu YAPARAK öğrenir; her ders bir iş, bir söz, bir ödül. =====
// Adım oyuncunun hareketiyle ilerler, süreyle geçmez. Ders sürerken dalga sayacı bekler. Bitirilen ders bir kez ödül verir.
// 1: kule kur, yükselt · 2: kahramanı yürüt, erken çağır · 3: ilk büyü, asker bayrağı · 4: elementleri birleştir · harita: eşya giy ve geliştir
var DERS_ODUL = { 1: { elmas: 50 }, 2: { elmas: 50 }, esya: { elmas: 50, tas: "cirak" }, 3: { elmas: 50 }, 4: { elmas: 100, tas: "cirak" } },
  DERS_KONU = { 1: "basics", 2: "burn", 3: "spell", 4: "combo" },
  HESAP_ODUL = 200;

function dersVar(b) {
  let n = b.stage.id;
  if (n > 4 || b.gunluk || b.stage.sonsuz || b.mod !== "normal") return !1;
  return !(P().ders ?? {})[n] && !((P().bestStars?.[n] ?? 0) > 0) && !P().tutorialDone[DERS_KONU[n]];
}
// adım: { text, waitFor, highlight, atla (iş zaten yapılmışsa true), on (adım açılırken), gizli (kutu yok, yalnız olay beklenir) }
function dersAdimlari(h, n) {
  let b = h.b,
    yer = (i) => ({ x: b.stage.buildSpots[i].x, y: b.stage.buildSpots[i].y }),
    bos = (i) => !b.towers[i],
    kule = (tur) => b.towers.find((t) => t?.def.id === tur),
    bosYuva = () => b.stage.buildSpots.map((q, i) => ({ x: q.x, y: q.y, i })).filter((q) => bos(q.i) && !b.stage.mineSpots.includes(q.i)),
    // yolun bir noktadan vurulabilen uzunluğu (menzil elipsi: dikey 1.15)
    menzilde = (a, c, r) => Math.hypot(a.x - c.x, (a.y - c.y) * 1.15) <= r,
    yolBoyu = (q, r) => b.paths.reduce((n, y) => { for (let d = 0; d < y.length; d += 24) menzilde(y.at(d), q, r) && n++; return n; }, 0),
    // ilk kule: yolu uzun gören yuvalardan haritanın ortasına en yakını (düşman kapıya varmadan vurulur)
    atisYuvasi = (tur) => {
      let l = bosYuva().map((q) => ({ ...q, n: yolBoyu(q, oe[tur].levels[0].range) })),
        en = Math.max(...l.map((q) => q.n)),
        orta = (q) => Math.abs(q.x - b.cameras.main.midPoint.x);
      return l.filter((q) => q.n >= en * 0.8).sort((a, c) => orta(a) - orta(c))[0]?.i ?? 0;
    },
    // kışla: askerin duracağı yer atış kulesinin menzilinin içinde ve kuleye en yakın olsun ki asker tutarken kule vursun.
    // Kule yoksa, çevresine en çok atış kulesi kurulabilecek yer.
    kislaYuvasi = () => {
      let atis = b.towers.filter((t) => t && t.def.id !== "barracks"),
        en = null;
      for (let q of bosYuva()) {
        let r = b.defaultRally(q.x, q.y, oe.barracks.levels[0].range),
          uz = (c) => Math.hypot(r.x - c.x, (r.y - c.y) * 1.15),
          puan = atis.length ? Math.min(...atis.map((t) => uz(t) + (uz(t) > t.range * 0.9 ? 1e4 : 0))) : -b.stage.buildSpots.filter((c, i) => i !== q.i && uz(c) < 260).length * 100 + uz(q);
        if (!en || puan < en.puan) en = { puan, i: q.i };
      }
      return en?.i ?? 0;
    },
    // yan yana çalışan kuleler (ateş + buz): yola ve eşine en yakın boş yuva
    iyiYuva = (tur, yanIndeki) => {
      if (tur === "barracks") return kislaYuvasi();
      if (!yanIndeki) return atisYuvasi(tur);
      let en = null;
      b.stage.buildSpots.forEach((q, i) => {
        if (!bos(i) || b.stage.mineSpots.includes(i)) return;
        let d = Math.min(...b.paths.map((p) => p.nearest(q.x, q.y).dist)) + Math.hypot(q.x - yanIndeki.x, q.y - yanIndeki.y) * 0.8;
        if (!en || d < en.d) en = { d, i };
      });
      return en ? en.i : 0;
    },
    kur = (tur, metin, yan) => {
      let i = null;
      return {
        text: m(metin),
        waitFor: "built:" + tur,
        atla: () => !!kule(tur),
        on: () => ((i = iyiYuva(tur, yan?.())), dersAltin(h, kuleBedel(oe[tur].levels[0].cost, b.heroId))),
        highlight: () => h.tutSecenek(tur) ?? (bos(i) ? yer(i) : yer((i = iyiYuva(tur, yan?.())))),
      };
    },
    // el işaretini Hud kendisi borunun üstüne koyar; oyuncu dalgayı çoktan çağırdıysa adım geçilir
    cagir = (metin, sira = 0) => ({ text: m(metin), waitFor: "waveStarted", atla: () => b.waves.index >= sira }),
    dalga = { gizli: !0, waitFor: "waveCleared" },
    yukselt = (metin) => ({
      text: m(metin),
      waitFor: "upgraded",
      atla: () => !b.towers.some((t) => t && t.level === 1),
      on: () => {
        let t = b.towers.find((q) => q && q.level === 1);
        t && dersAltin(h, kuleBedel(t.def.levels[1].cost, b.heroId));
      },
      highlight: () => {
        let s = h.tutSecenek("upgrade"),
          t = b.towers.find((q) => q && q.level === 1);
        return s ?? (t ? { x: t.x, y: t.y - 60 } : null);
      },
    });
  if (n === 1) {
    let i0 = null;
    return [
      { text: m("ders.1.yer"), waitFor: "buildMenu", atla: () => !!kule("archer"), on: () => (i0 = iyiYuva("archer")), highlight: () => yer(i0) },
      kur("archer", "ders.1.okcu"),
      kur("barracks", "ders.1.kisla"),
      cagir("ders.1.cagir"),
      dalga,
      yukselt("ders.1.yukselt"),
      cagir("ders.1.devam", 1),
    ];
  }
  if (n === 2)
    return [
      { gosteri: !0, text: m("ders.2.kahraman"), waitFor: "kahraman", atla: () => !b.hero.alive, on: () => ((P().tutorialDone.hero = !1), h.showHeroHint(m("ders.2.kahraman"))) },
      kur("fire", "ders.2.ates"),
      cagir("ders.1.cagir"),
      dalga,
      cagir("ders.2.erken", 1),
    ];
  if (n === 3)
    return [
      kur("barracks", "ders.3.kisla"),
      {
        text: m("ders.3.bayrak"),
        waitFor: "rallySet",
        highlight: () => {
          if (b.state === "rally") {
            let t = kule("barracks"),
              q = b.paths[0].nearest(t.x, t.y),
              a = b.paths[0].at(Math.max(40, q.d - 90));
            return { x: a.x, y: a.y };
          }
          let t = kule("barracks");
          return h.tutSecenek("rally") ?? (t ? { x: t.x, y: t.y - 40 } : null);
        },
      },
      cagir("ders.1.cagir"),
      { gizli: !0, waitFor: "dusmanGeldi" },
      { serbest: !0, text: m("ders.3.buyu"), waitFor: "spellCast", atla: () => !b.spellUnlocked(0) || !b.hero.alive, on: () => (b.hero.spellCd[0] = 0), highlight: () => {
        if (b.state === "spell") {
          let d = b.enemies.filter((q) => q.alive).sort((x, y) => y.dist - x.dist)[0];
          return d ? { x: d.x, y: d.y } : null;
        }
        return h.spellBtns?.[0] ? { hud: 1, x: h.spellBtns[0].c.x, y: h.spellBtns[0].c.y } : null;
      } },
    ];
  return [
    kur("fire", "ders.4.ates"),
    kur("frost", "ders.4.buz", () => kule("fire")),
    cagir("ders.4.cagir"),
  ];
}
// ders için gereken altın eksikse kral tamamlar (oyuncu "param yok" diye takılmasın)
function dersAltin(h, gerek) {
  let b = h.b,
    ek = Math.ceil(gerek - b.gold);
  if (ek <= 0) return;
  ((b.gold += ek), h.toast(m("ders.altin", { n: ek })));
}
function dersBitir(h, n, bitti) {
  ((P().ders ??= {})[n] = 1);
  P().tutorialDone[DERS_KONU[n]] = !0;
  if (bitti) dersOdulVer(h, n);
}
function dersOdulVer(sc, n) {
  let o = DERS_ODUL[n],
    t = P(),
    k = (t.dersOdul ??= {});
  if (!o || k[n]) return;
  ((k[n] = 1), (t.diamonds = (t.diamonds ?? 0) + o.elmas), o.tas && tasEkle(o.tas), j(), sc.plakaYenile?.());
  basarimDuyur(sc, {
    ust: "ders.tamam",
    ad: "ders." + n + ".ad",
    d: "ders." + n + ".d",
    ikon: "ikon_elmas",
    odul: [["ikon_elmas", "+" + o.elmas, "#9fd0ff"], ...(o.tas ? [["tas_" + o.tas, "+1", "#f4dc90"]] : [])],
  });
}
// hesap bağlama ödülü: cihazda bir kez, bağlandıktan sonra
function hesapOdulVer(sc) {
  let t = P();
  if (t.hesapOdul || !Hesap.bagli()) return;
  ((t.hesapOdul = 1), (t.diamonds = (t.diamonds ?? 0) + HESAP_ODUL), j(), sc.plakaYenile?.());
  basarimDuyur(sc, { ust: "ders.tamam", ad: "hesap.guvende", d: "hesap.odulD", ikon: "ikon_elmas", odul: [["ikon_elmas", "+" + HESAP_ODUL, "#9fd0ff"]] });
}
// haritadaki eşya dersi (ikinci zaferden sonra): çanta açılır, el önce Kuşan'ı sonra Geliştir'i gösterir
function esyaDersi() {
  return !!P().esyaDers && !(P().ders ?? {}).esya;
}
function esyaDersAc(sc) {
  let t = P(),
    g = canta().slice().sort((a, b) => b.q - a.q)[0];
  if (!g || (t.ders ?? {}).esya) return;
  // ilk geliştirmenin bedeli hazineden eksikse kral tamamlar
  let bd = ganimetBedel(g),
    ek = bd ? bd.treasure - bd.toz - (t.treasure ?? 0) : 0;
  if (ek > 0) ((t.treasure = (t.treasure ?? 0) + ek), sc.plakaYenile?.());
  ((t.esyaDers = 1), j(), sc.cantaPanel(g.h));
}
function esyaEli(sc, kap, x, y) {
  if (!esyaDersi() || !M("sv_el")) return;
  let el = sc.add.image(x + 8, y - 34, "sv_el").setOrigin(0.344, 0.99).setDisplaySize(64, 133);
  // düğmelerden sonra eklenir ki altında kalmasın
  sc.time.delayedCall(0, () => el.active && kap.active && (kap.add(el), sc.tweens.add({ targets: el, y: y - 14, duration: 420, yoyo: !0, repeat: -1, ease: "Sine.InOut" })));
}
function esyaDersBitir(sc) {
  ((P().ders ??= {}).esya = 1);
  dersOdulVer(sc, "esya");
}
