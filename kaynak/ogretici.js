// ===== ÖĞRETİCİ (30 Ara, kullanıcı): ilk dört bölümde oyuncu YAPARAK öğrenir; her ders bir iş, bir söz, bir ödül. =====
// Adım oyuncunun hareketiyle ilerler, süreyle geçmez. Ders sürerken dalga sayacı bekler. Bitirilen ders bir kez ödül verir.
// Her ders o bölümü KAZANDIRAN savunmayı kurdurur: kuleler yolun aynı parçasını görür, askerler düşmanı tam orada tutar (2 Oca, kullanıcı).
// 1: okçu kur, yükselt, kışla, bayrak · 2: ateş + kışla + kahraman, yükselt, erken çağır · 3: ateş + buz tuzağı, ilk büyü · 4: iki yolun birleştiği yer, şefe hazırlık · harita: eşya giy ve geliştir
var DERS_ODUL = { 1: { elmas: 50 }, 2: { elmas: 50 }, esya: { elmas: 50, tas: "cirak" }, 3: { elmas: 50 }, 4: { elmas: 100, tas: "cirak" } },
  DERS_KONU = { 1: "basics", 2: "burn", 3: "combo", 4: "kavsak" },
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
    menzilde = (a, c, r) => Math.hypot(a.x - c.x, (a.y - c.y) * 1.15) <= r,
    // yolların örnek noktaları; ortak parça iki yol için de sayılır, böylece yolların birleştiği yer kendiliğinden öne geçer
    yolNok = b.paths.flatMap((P) => { let l = []; for (let d = 200; d < P.length - 220; d += 24) l.push({ ...P.at(d), d, son: P.length - d }); return l; }),
    erim = (tur, q) => oe[tur].levels[0].range * yerMenzil(b, tur, q.x, q.y),
    atislar = () => b.towers.filter((t) => t && t.def.id !== "barracks" && t.def.id !== "mine"),
    // atış kulesi: yolun en uzun parçasını gören yuva. Başka kule varsa ikisinin BİRLİKTE gördüğü yol parçası sayılır (ateş ile buz aynı düşmana değsin)
    atisYuvasi = (tur) => {
      let es = atislar(),
        orta = (q) => Math.abs(q.x - b.cameras.main.midPoint.x),
        l = bosYuva().map((q) => {
          let r = erim(tur, q),
            gor = yolNok.filter((p) => menzilde(p, q, r));
          return { ...q, n: es.length ? gor.filter((p) => es.every((t) => menzilde(p, t, t.range))).length + gor.length * 0.1 : gor.length };
        }),
        en = Math.max(...l.map((q) => q.n));
      return l.filter((q) => q.n >= en * (es.length ? 0.95 : 0.85)).sort((a, c) => orta(a) - orta(c))[0]?.i ?? 0;
    },
    // askerin düşmanı tutacağı nokta ne kadar iyi: kaç kule orayı menzilinin içinden vuruyor, kulelere ne kadar yakın
    // önündeki kulenin gövdesi askeri örtüyorsa o nokta olmaz: oyuncu askerlerinin dövüştüğünü görmeli
    ortulu = (p, ek) => [...b.towers.filter(Boolean).map((t) => [t.x, t.y, t.def.id === "barracks" ? 150 : 270]), ...(ek ?? [])].some(([x, y, h]) => Math.abs(p.x - x) < 105 && y > p.y - 12 && y - h < p.y),
    tutPuan = (p, ek) => {
      let es = atislar();
      // kapıya yakın yerde tutmak geçtir: sızan düşmana ikinci bir şans kalmalı
      return (ortulu(p, ek) ? -40 : 0) - Math.max(0, 900 - p.son) / 40 + es.reduce((t, q) => t + (menzilde(p, q, q.range * 0.85) ? 10 : 0) - Math.hypot(p.x - q.x, p.y - q.y) / 100, 0);
    },
    enIyi = (l) => l.reduce((a, c) => (!a || c.puan > a.puan ? c : a), null),
    // kışla: askerleri (bayrak dikilmeden de) kulelerin vurduğu yolda duran yuva; bayrak öğretilecekse menzilinin içindeki en iyi nokta sayılır
    kislaYuvasi = (bayrakli) =>
      enIyi(
        bosYuva().map((q) => {
          let r = erim("barracks", q),
            bu = [[q.x, q.y, 150]],
            v = b.defaultRally(q.x, q.y, r),
            yn = yolNok.find((p) => Math.hypot(p.x - v.x, p.y - v.y) < 30),
            kend = menzilde(v, q, r) && yn ? tutPuan({ ...v, son: yn.son }, bu) : -99,
            iyi = enIyi(yolNok.filter((p) => menzilde(p, q, r * 0.95)).map((p) => ({ puan: tutPuan(p, bu) })))?.puan ?? -99;
          return { i: q.i, puan: bayrakli ? iyi + kend * 0.05 : kend };
        }),
      )?.i ?? 0,
    // bayrağın dikileceği yer: kışlanın menzilinde, kulelerin en iyi vurduğu yol noktası
    bayrakNoktasi = () => {
      let t = kule("barracks");
      return t && enIyi(yolNok.filter((p) => menzilde(p, t, t.range * 0.95)).map((p) => ({ x: p.x, y: p.y, puan: tutPuan(p) })));
    },
    iyiYuva = (tur, bayrakli) => (tur === "barracks" ? kislaYuvasi(bayrakli) : atisYuvasi(tur)),
    kur = (tur, metin, bayrakli) => {
      let i = null;
      return {
        text: m(metin),
        waitFor: "built:" + tur,
        atla: () => !!kule(tur),
        on: () => ((i = iyiYuva(tur, bayrakli)), dersAltin(h, kuleBedel(oe[tur].levels[0].cost, b.heroId))),
        highlight: () => h.tutSecenek(tur) ?? (bos(i) ? yer(i) : yer((i = iyiYuva(tur, bayrakli)))),
      };
    },
    // el işaretini Hud kendisi borunun üstüne koyar; oyuncu dalgayı çoktan çağırdıysa adım geçilir
    cagir = (metin, sira = 0) => ({ text: m(metin), waitFor: "waveStarted", atla: () => b.waves.index >= sira }),
    dalga = { gizli: !0, waitFor: "waveCleared" },
    // inşaat sürerken kulenin menüsünde Yükselt yoktur: bitmesi beklenir
    insaat = (tur) => ({ gizli: !0, bekle: () => !(kule(tur)?.insaT > 0) }),
    yukselt = (metin, tur) => {
      let hedef = () => [kule(tur), ...atislar()].find((q) => q && q.level === 1 && !(q.insaT > 0));
      return {
        text: m(metin),
        waitFor: "upgraded",
        atla: () => !hedef(),
        on: () => dersAltin(h, kuleBedel(hedef().def.levels[1].cost, b.heroId)),
        highlight: () => {
          let t = hedef();
          return h.tutSecenek("upgrade") ?? (t ? { x: t.x, y: t.y - 60 } : null);
        },
      };
    },
    bayrak = (metin) => ({
      text: m(metin),
      waitFor: "rallySet",
      atla: () => !kule("barracks"),
      highlight: () => {
        let t = kule("barracks");
        if (!t) return null;
        return b.state === "rally" ? bayrakNoktasi() : (h.tutSecenek("rally") ?? { x: t.x, y: t.y - 40 });
      },
    });
  if (n === 1) {
    let i0 = null;
    return [
      { text: m("ders.1.yer"), waitFor: "buildMenu", atla: () => !!kule("archer"), on: () => (i0 = iyiYuva("archer")), highlight: () => yer(i0) },
      kur("archer", "ders.1.okcu"),
      insaat("archer"),
      yukselt("ders.1.yukselt", "archer"),
      kur("barracks", "ders.1.kisla", !0),
      bayrak("ders.1.bayrak"),
      cagir("ders.1.cagir"),
      dalga,
      cagir("ders.1.devam", 1),
    ];
  }
  if (n === 2)
    return [
      kur("fire", "ders.2.ates"),
      kur("barracks", "ders.2.kisla"),
      {
        gosteri: !0,
        text: m("ders.2.kahraman"),
        waitFor: "kahraman",
        atla: () => !b.hero.alive,
        on: () => ((P().tutorialDone.hero = !1), h.showHeroHint(m("ders.2.kahraman"))),
        // askerlerin az gerisi: kahraman ile askerler aynı düşmanı tutar
        hedef: () => kule("barracks")?.rally ?? null,
      },
      cagir("ders.1.cagir"),
      dalga,
      yukselt("ders.2.yukselt", "fire"),
      cagir("ders.2.erken", 1),
    ];
  if (n === 3)
    return [
      kur("fire", "ders.3.ates"),
      kur("frost", "ders.3.buz"),
      kur("barracks", "ders.3.kisla"),
      cagir("ders.3.cagir"),
      { gizli: !0, waitFor: "dusmanGeldi" },
      { serbest: !0, text: m("ders.3.buyu"), waitFor: "spellCast", atla: () => !b.spellUnlocked(0) || !b.hero.alive, on: () => (b.hero.spellCd[0] = 0), highlight: () => {
        if (b.state === "spell") {
          let d = b.enemies.filter((q) => q.alive).sort((x, y) => y.dist - x.dist)[0];
          return d ? { x: d.x, y: d.y } : null;
        }
        return h.spellBtns?.[0] ? { hud: 1, x: h.spellBtns[0].c.x, y: h.spellBtns[0].c.y } : null;
      } },
      dalga,
      yukselt("ders.3.yukselt", "fire"),
    ];
  return [
    kur("fire", "ders.4.ates"),
    kur("frost", "ders.4.buz"),
    kur("barracks", "ders.4.kisla"),
    cagir("ders.1.cagir"),
    dalga,
    yukselt("ders.4.yukselt", "fire"),
    kur("archer", "ders.4.okcu"),
    cagir("ders.4.cagir", 1),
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
  if (n === 3) P().tutorialDone.spell = !0;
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
