// ===== HESAP VE BULUT KAYIT (27 Ara): iPhone'da Apple, Android'de Google (28 Ara) ile giriş isteğe bağlı; bağlı hesabın kaydı kayit/{uid} belgesinde durur. =====
// Kimlik anonim Firebase hesabıdır (lig.js); Apple'a bağlanınca aynı hesap başka telefonda da açılır.
// n = kaydın sürüm numarası: yalnız bir artarak yazılır, iki telefon birbirinin ilerlemesini sessizce ezemez.
var Hesap = (() => {
  let K = "hanedan-kusatmasi-save-v1",
    D = "hk-bulut",
    ARALIK = 18e4,
    zm = null,
    mesgul = !1,
    oku = () => JSON.parse(localStorage.getItem(D) ?? "null") ?? { bagli: !1, n: 0, son: "", z: 0 },
    yaz = (d) => localStorage.setItem(D, JSON.stringify(d)),
    eklenti = () => window.__FB?.apple ?? (window.Capacitor?.getPlatform?.() === "ios" ? window.Capacitor.Plugins?.SignInWithApple : null),
    // Android: araclar/android_hazirla.sh'in yazdığı GoogleGiris parçası; istemci = Firebase'in "Web client ID" değeri (gizli değildir)
    gIstemci = () => window.__FB?.istemci ?? window.HK_ORTAM?.fb?.google,
    gEklenti = () => window.__FB?.google ?? (window.Capacitor?.getPlatform?.() === "android" && gIstemci() ? window.Capacitor.Plugins?.GoogleGiris : null),
    google = () => !!gEklenti();
  let acik = () => Lig.acik() && !!(eklenti() || gEklenti()),
    bagli = () => Lig.acik() && oku().bagli,
    // yarım savaşın anlık görüntüsü buluta gitmez: yalnız ilerleme
    paket = () => JSON.stringify({ ...P(), snapshot: null }),
    ozet = (s) => {
      let h = 5381;
      for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0;
      return h + ":" + s.length;
    },
    yildizSay = () => Object.entries(P().bestStars ?? {}).reduce((a, [k, v]) => a + (+k < 99 ? v : 0), 0);
  async function uzak() {
    return Lig.belge(await Lig.ist("GET", "kayit/" + (await Lig.uid())));
  }
  async function gonder(uz) {
    let d = oku(),
      v = paket(),
      z = Math.floor(Date.now() / 1000);
    if (!d.bagli || (ozet(v) === d.son && !uz)) return !0;
    let n = (uz ?? d).n + 1;
    await Lig.ist("PATCH", "kayit/" + (await Lig.uid()), { fields: Lig.sar({ v, n, z, w: kralGucu().toplam, y: yildizSay(), e: P().diamonds ?? 0 }).mapValue.fields });
    yaz({ bagli: !0, n, son: ozet(v), z });
    return !0;
  }
  // kayıt değiştikçe çağrılır; yazmalar üç dakikada bir toplanır, uygulama arkaya geçerken bekletilmez
  function iste(hemen) {
    if (!bagli() || mesgul) return;
    if (hemen) return (clearTimeout(zm), (zm = null), void gonder().catch(() => {}));
    zm ??= setTimeout(() => ((zm = null), gonder().catch(() => {})), ARALIK);
  }
  document.addEventListener("visibilitychange", () => document.hidden && iste(!0));
  function uygula(uz) {
    mesgul = !0;
    let kv = JSON.parse(uz.v);
    kv.lang = P().lang;
    // eldeki kayıt silinmez: yanlış seçim destekle geri alınabilir
    localStorage.setItem(K + "-onceki", localStorage.getItem(K) ?? "");
    localStorage.setItem(K, JSON.stringify(kv));
    yaz({ bagli: !0, n: uz.n, son: ozet(JSON.stringify({ ...kv, snapshot: null })), z: uz.z });
    location.reload();
  }
  // açılışta: başka telefonda ilerlenmişse o kayıt gelir; iki yanda da ilerleme varsa oyuncu seçer
  async function esitle(sc) {
    if (!bagli()) return;
    let d = oku(),
      uz = await uzak();
    if (!uz) return void (await gonder({ n: 0 }));
    if (uz.n <= d.n) return void (await gonder());
    if (ozet(paket()) === d.son) return uygula(uz);
    hesapSec(sc, uz);
  }
  async function appleKimlik() {
    let r = await eklenti().authorize({ clientId: "com.dynastysiege", redirectURI: "https://localhost", scopes: "" });
    return r.response;
  }
  // oyuncu pencereyi kapatırsa null; başka her aksaklık hata olarak çıkar
  async function kimlikAl() {
    if (google()) {
      let r = await gEklenti().giris({ istemci: gIstemci() });
      return r.iptal ? null : { jeton: r.jeton, saglayici: "google.com" };
    }
    let c = await appleKimlik().catch(() => null);
    return c && { jeton: c.identityToken, saglayici: "apple.com", kod: c.authorizationCode };
  }
  // "yok": vazgeçti · "yeni": bu telefonun kaydı hesaba yedeklendi · kayıt: hesapta zaten ilerleme var
  async function baglan() {
    let c = await kimlikAl();
    if (!c) return "yok";
    await Lig.appleBagla(c.jeton, c.saglayici);
    yaz({ ...oku(), bagli: !0, n: 0, son: "" });
    let uz = await uzak();
    if (!uz) return (await gonder({ n: 0 }), "yeni");
    if (!Object.keys(P().bestStars ?? {}).length) return uygula(uz);
    return uz;
  }
  // hesap ve sunucudaki bütün veriler silinir; telefondaki ilerleme kalır
  async function sil() {
    let l = P().lig,
      ben = await Lig.uid();
    if (oku().bagli) {
      let c = await kimlikAl();
      if (!c) return !1;
      (await Lig.appleBagla(c.jeton, c.saglayici), c.kod && (await Lig.appleIptal(c.kod).catch(() => {})));
    }
    if (P().ittifak?.id) await Ittifak.ayril();
    if (l?.id && l.hafta === ligHafta()) await Lig.ist("PATCH", "lig/" + l.id + "?updateMask.fieldPaths=" + encodeURIComponent("u.`" + ben + "`"), { fields: {} });
    (await Lig.ist("DELETE", "posta/" + ben), await Lig.ist("DELETE", "kayit/" + ben), await Lig.hesapSil());
    (localStorage.removeItem(D), (P().lig = null), (P().ittifak = null), P().duello && ((P().duello.liste = null), (P().duello.intikam = [])), j());
    return !0;
  }
  return { kilitli: () => mesgul, google, acik, bagli, iste, esitle, baglan, sil, uygula, gonder, zaman: () => oku().z, yildizSay };
})();

function hesapZaman(z) {
  let d = Math.max(0, Math.floor(Date.now() / 6e4 - z / 60));
  return d < 1 ? m("hesap.simdi") : m("hesap.once", { t: sureYaz(d) });
}
// Marka düğmesinin kendisine dokunulmaz (Apple ve Google kuralı); oyunun zambaklı altın çerçevesinin (dugme_ana) camına oturur, kenarda çerçevenin mavi camı görünür (28 Ara)
const MARKA = { W: 640, H: 122, R: 38 };
function markaCerceve(sc, c, zn) {
  // çerçevenin cam yuvası: genişliğinin 0.180-0.820, yüksekliğinin 0.225-0.805'i
  let W = (MARKA.W + 14) / 0.64,
    H = (MARKA.H + 14) / 0.58,
    koy = () => {
      if (!c.active) return;
      (c.addAt(sc.add.image(0, -0.015 * H, "dugme_ana").setDisplaySize(W, H), 0), sc.tweens.add({ targets: c, alpha: 1, scale: 1, duration: 420, ease: "Cubic.Out" }));
    },
    olc = (v) => c.active && sc.tweens.add({ targets: c, scale: v, duration: 110, ease: "Sine.Out" });
  c.setAlpha(0).setScale(0.96);
  sc.textures.exists("dugme_ana") ? koy() : sayfaIste(sc, ["dugme_ana"], koy);
  (zn.on("pointerdown", () => olc(0.97)), zn.on("pointerup", () => olc(1)), zn.on("pointerout", () => olc(1)));
}
// Apple'ın düğme kuralı: beyaz zemin, siyah logo ve yazı; oyunun süslü düğmesi kullanılamaz
function appleDugme(sc, x, y, cb) {
  let c = sc.add.container(x, y),
    g = sc.add.graphics(),
    t = Yazi(sc, 0, 0, "\uF8FF " + m("hesap.apple"), { fontFamily: '-apple-system, "SF Pro Text", Helvetica, sans-serif', fontSize: "46px", fontStyle: "600", color: "#000000", marka: 1 }).setShadow(0, 0, "#000", 0, !1, !1),
    { W, H, R } = MARKA;
  (g.fillStyle(16777215), g.fillRoundedRect(-W / 2, -H / 2, W, H, R));
  let zn = sc.add.zone(0, 0, W + 40, H + 20).setInteractive({ useHandCursor: !0 });
  return (zn.on("pointerup", cb), c.add([g, t, zn]), markaCerceve(sc, c, zn), c);
}
// Google'ın düğme kuralı, koyu tema: #131314 zemin, #8e918f ince çerçeve, #e3e3e3 Roboto yazı, solda Google'ın kendi renkli G resmi
function googleDugme(sc, x, y, cb) {
  let c = sc.add.container(x, y),
    g = sc.add.graphics(),
    t = Yazi(sc, 40, 0, m("hesap.google"), { fontFamily: "Roboto, Arial, sans-serif", fontSize: "46px", fontStyle: "500", color: "#e3e3e3", marka: 1 }).setShadow(0, 0, "#000", 0, !1, !1),
    { W, H, R } = MARKA,
    lg = sc.add.image(40 - t.width / 2 - 52, 0, "google_g").setDisplaySize(60, 60);
  (g.fillStyle(0x131314), g.fillRoundedRect(-W / 2, -H / 2, W, H, R), g.lineStyle(3, 0x8e918f), g.strokeRoundedRect(-W / 2, -H / 2, W, H, R));
  let zn = sc.add.zone(0, 0, W + 40, H + 20).setInteractive({ useHandCursor: !0 });
  return (zn.on("pointerup", cb), c.add([g, lg, t, zn]), markaCerceve(sc, c, zn), c);
}
function hesapAc(sc, neden) {
  sc.openModal(() => {
    let PW = 1240,
      b = Hesap.bagli(),
      PH = b ? 700 : 800,
      t = sc.add.container(T / 2, w / 2 + 20),
      ic = sc.add.container(0, 0),
      yz = (y, s, st) => {
        let q = Yazi(sc, 0, y, s, { ...st, align: "center", wordWrap: { width: PW - 220 }, lineSpacing: 6 });
        return (ic.add(q), q);
      },
      is = !1;
    (t.add(pe(sc, 0, 0, PW, PH, m("hesap.baslik"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()), t.add(ic));
    let mesaj = (s) => (ic.removeAll(!0), yz(0, s, z(38, "#e9e1cc", "800"))),
      ciz = () => {
        ic.removeAll(!0);
        if (b) {
          yz(-110, m("hesap.guvende"), z(44, "#a8e08a", "900"));
          yz(-30, m("hesap.sonYedek", { t: hesapZaman(Hesap.zaman()) }), z(32, "#e9e1cc", "800"));
        } else {
          yz(-178, m(neden ? "hesap.neden." + neden : "hesap.aciklama"), z(36, "#e9e1cc", "800"));
          // bağlama hediyesi: simge ve yazı yan yana, düğmenin hemen üstünde
          if (!P().hesapOdul) {
            let h = yz(-66, m("hesap.odul", { n: HESAP_ODUL }), z(36, "#9fd0ff", "900"));
            (h.setX(28), M("ikon_elmas") && ic.add(wt(C(sc, 28 - h.width / 2 - 40, -66, "ikon_elmas", 1), 52)));
          }
          Hesap.acik() &&
            ic.add(
              (Hesap.google() ? googleDugme : appleDugme)(sc, 0, 50, async () => {
                if (is) return;
                ((is = !0), V("ui_tik"), mesaj(m("hesap.bekle")));
                try {
                  let r = await Hesap.baglan();
                  hesapOdulVer(sc);
                  if (!t.active) return;
                  if (r === "yok") ((is = !1), ciz());
                  else if (r === "yeni") (sc.closeModal(), hesapAc(sc)); // pencere yeni içeriğine göre boylanır
                  else if (r) (sc.closeModal(), hesapSec(sc, r));
                } catch (e) {
                  t.active && ((is = !1), mesaj(m("lig.yok")));
                }
              }),
            );
        }
        let sor = !1,
          sl = F(sc, -230, PH / 2 - 112, 420, 84, m("hesap.sil"), async () => {
            if (is) return;
            if (!sor) return ((sor = !0), V("ui_tik"), sl.setLabel(m("hesap.silSor")), void sc.toast(m("hesap.silNot")));
            ((is = !0), mesaj(m("hesap.bekle")));
            try {
              let ok = await Hesap.sil();
              if (!t.active) return;
              if (!ok) return ((is = !1), ciz());
              (sc.closeModal(), sc.toast(m("hesap.silindi")));
            } catch (e) {
              t.active && ((is = !1), mesaj(m("lig.yok")));
            }
          }, "red", { size: 26 });
        // öneri penceresinde yalnız bağlama ve "Sonra"; silme ayarlardan açılan pencerede
        neden && !b && sl.setVisible(!1);
        ic.add([sl, F(sc, neden && !b ? 0 : 230, PH / 2 - 112, 420, 84, m(b ? "common.close" : "hesap.sonra"), () => (V("ui_tik"), sc.closeModal()), "stone", { size: 30 })]);
      };
    ciz();
    return [t];
  });
}
// iki ilerleme yan yana: oyuncu birini seçer
function hesapSec(sc, uz) {
  sc.openModal(() => {
    let PW = 1300,
      PH = 800,
      t = sc.add.container(T / 2, w / 2 + 20),
      sec = !1;
    (t.add(pe(sc, 0, 0, PW, PH, m("hesap.secBas"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    t.add(Yazi(sc, 0, -PH / 2 + 160, m("hesap.secAlt"), z(32, "#d9d0b8", "800"), PW - 200));
    [
      ["hesap.telefon", kralGucu().toplam, Hesap.yildizSay(), P().diamonds ?? 0, m("hesap.simdi"), () => Hesap.gonder(uz).then(() => sc.closeModal())],
      ["hesap.bulut", uz.w, uz.y, uz.e, hesapZaman(uz.z), async () => Hesap.uygula(uz)],
    ].forEach(([ad, g, y, e, s, f], i) => {
      let c = sc.add.container((i ? 1 : -1) * 280, 70),
        yz = (yy, a, st) => c.add(Yazi(sc, 0, yy, a, st, 420));
      (t.add(c), c.add(us(sc, 520, 500)));
      (yz(-170, m(ad), z(38, "#f4dc90", "900")), yz(-104, m("du.guc", { n: sayiYaz(g) }), z(34, "#e9e1cc", "800")), yz(-54, m("hesap.yildiz", { n: y }), z(34, "#e9e1cc", "800")), yz(-4, m("hesap.elmas", { n: sayiYaz(e) }), z(34, "#e9e1cc", "800")), yz(50, s, z(28, "#c9c2ae", "800")));
      c.add(F(sc, 0, 150, 360, 88, m("hesap.surdur"), () => {
        if (sec) return;
        ((sec = !0), V("ui_tik"));
        f().catch(() => ((sec = !1), sc.toast(m("lig.yok"))));
      }, "gold", { size: 32 }));
    });
    return [t];
  });
}
