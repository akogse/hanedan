// ===== VORGATH LİGİ: 50 kişilik haftalık ligler, günlük sıralama ve rakip (27 Ara). =====
// Sunucu: Firebase'in kartsız planı (yalnız anonim giriş + Firestore, işlev yok). Bir ligin bütün tablosu TEK belgedir:
// tabloyu görmek 1 okuma, saldırı sonucu 1 yazma. Her oyuncu yalnız kendi satırını değiştirebilir (sunucu/lig.rules).
// Oyuncu adı serbest yazı değildir: iki sözcükten kurulur (uygunsuz ad ve denetim derdi olmaz), herkes kendi dilinde görür.
var LIG_KISI = 50,
  LIG_ADLAR = {
    tr: [["Demir", "Kara", "Kızıl", "Altın", "Gümüş", "Yalnız", "Amansız", "Buzul", "Fırtına", "Gölge", "Kadim", "Asi", "Şafak", "Gece", "Alev", "Taş", "Vahşi", "Kutsal", "Ebedi", "Suskun", "Yiğit", "Lanetli", "Çelik", "Kuzey"], ["Kurt", "Şahin", "Aslan", "Ejder", "Kuzgun", "Kılıç", "Kalkan", "Pençe", "Balta", "Kartal", "Ayı", "Boğa", "Mızrak", "Taç", "Avcı", "Muhafız", "Şövalye", "Yılan", "Panter", "Çekiç", "Bekçi", "Reis", "Sancak", "Yıldız"]],
    en: [["Iron", "Black", "Crimson", "Golden", "Silver", "Lone", "Relentless", "Glacier", "Storm", "Shadow", "Ancient", "Rebel", "Dawn", "Night", "Flame", "Stone", "Savage", "Holy", "Eternal", "Silent", "Valiant", "Cursed", "Steel", "Northern"], ["Wolf", "Falcon", "Lion", "Dragon", "Raven", "Sword", "Shield", "Claw", "Axe", "Eagle", "Bear", "Bull", "Spear", "Crown", "Hunter", "Guardian", "Knight", "Serpent", "Panther", "Hammer", "Warden", "Chief", "Banner", "Star"]],
  },
  // günlük sıra ödülü: [son sıra, elmas, örs taşı]
  LIG_ODUL = [[1, 60, "kral"], [3, 40, "kral"], [10, 20, "usta"], [25, 10, "cirak"], [50, 0, null]],
  LIG_CIK = 10;

// bütün dünyada tek gün sınırı: UTC. Vorgath'ın saldırı hakları da bununla yenilenir
function ligGun(t = Date.now()) {
  return Math.floor(t / 864e5);
}
function ligHafta(g = ligGun()) {
  return Math.floor((g + 3) / 7); // pazartesi başlar
}
function ligKalanDk() {
  return Math.ceil(((ligGun() + 1) * 864e5 - Date.now()) / 6e4);
}
function ligAd(u) {
  let d = LIG_ADLAR[Jt === "tr" ? "tr" : "en"];
  return d[0][u.a % d[0].length] + " " + d[1][u.b % d[1].length];
}
function ligOdulBul(sira) {
  return LIG_ODUL.find(([s]) => sira <= s) ?? LIG_ODUL[LIG_ODUL.length - 1];
}

var Lig = (() => {
  let AY = () => window.__FB ?? window.HK_ORTAM?.fb ?? (typeof FB_AYAR === "undefined" ? null : FB_AYAR),
    kasa = null,
    onbellek = null,
    kuyruk = Promise.resolve();
  let acik = () => !!AY()?.proje,
    durum = () => (P().lig ??= { kad: 0, hafta: 0, id: null, a: Math.floor(Math.random() * 24), b: Math.floor(Math.random() * 24), g: {}, sonGun: 0, rakip: null, gorulen: null }),
    // yaz/oku: Firestore'un tip sarmalı
    sar = (v) => (typeof v === "string" ? { stringValue: v } : typeof v === "number" ? { integerValue: String(Math.round(v)) } : { mapValue: { fields: Object.fromEntries(Object.entries(v).map(([k, q]) => [k, sar(q)])) } }),
    ac = (v) => ("stringValue" in v ? v.stringValue : "integerValue" in v ? +v.integerValue : "doubleValue" in v ? +v.doubleValue : Object.fromEntries(Object.entries(v.mapValue?.fields ?? {}).map(([k, q]) => [k, ac(q)])));
  async function anahtar() {
    kasa ??= JSON.parse(localStorage.getItem("hk-lig") ?? "null");
    if (kasa && kasa.son > Date.now() + 6e4) return kasa;
    let A = AY(),
      r = kasa
        ? await fetch((A.jeton ?? "https://securetoken.googleapis.com") + "/v1/token?key=" + A.anahtar, { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: "grant_type=refresh_token&refresh_token=" + encodeURIComponent(kasa.yenile) })
        : await fetch((A.giris ?? "https://identitytoolkit.googleapis.com") + "/v1/accounts:signUp?key=" + A.anahtar, { method: "POST", headers: { "Content-Type": "application/json" }, body: '{"returnSecureToken":true}' });
    if (!r.ok) throw Error("giris " + r.status);
    let d = await r.json();
    kasa = { uid: d.localId ?? d.user_id, jeton: d.idToken ?? d.id_token, yenile: d.refreshToken ?? d.refresh_token, son: Date.now() + (d.expiresIn ?? d.expires_in) * 1000 };
    localStorage.setItem("hk-lig", JSON.stringify(kasa));
    return kasa;
  }
  async function ist(yontem, yol, govde) {
    let k = await anahtar(),
      A = AY(),
      r = await fetch((A.kok ?? "https://firestore.googleapis.com") + "/v1/projects/" + A.proje + "/databases/(default)/documents" + (yol[0] === ":" ? yol : "/" + yol), { method: yontem, headers: { Authorization: "Bearer " + k.jeton, "Content-Type": "application/json" }, body: govde && JSON.stringify(govde) });
    if (r.status === 404) return null;
    if (!r.ok) throw Error("lig " + r.status);
    return r.json();
  }
  // Apple kimliği bu hesaba bağlanır; Apple hesabı daha önce başka kimliğe bağlandıysa o hesaba geçilir
  async function appleBagla(jeton, saglayici = "apple.com") {
    let A = AY(),
      dene = async (bagla) => {
        let r = await fetch((A.giris ?? "https://identitytoolkit.googleapis.com") + "/v1/accounts:signInWithIdp?key=" + A.anahtar, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ postBody: "id_token=" + encodeURIComponent(jeton) + "&providerId=" + saglayici, requestUri: "http://localhost", returnSecureToken: !0, returnIdpCredential: !0, ...(bagla ? { idToken: bagla } : {}) }),
        });
        return r.json();
      },
      d = await dene((await anahtar()).jeton);
    if (!d.localId || !d.idToken) d = await dene();
    if (!d.localId || !d.idToken) throw Error(saglayici + " " + (d.error?.message ?? d.errorMessage ?? ""));
    if (d.localId !== kasa.uid) onbellek = null;
    kasa = { uid: d.localId, jeton: d.idToken, yenile: d.refreshToken, son: Date.now() + (d.expiresIn ?? 3600) * 1000 };
    localStorage.setItem("hk-lig", JSON.stringify(kasa));
    return kasa.uid;
  }
  let kimlikIst = async (yol, g) => {
    let A = AY(),
      r = await fetch((A.giris ?? "https://identitytoolkit.googleapis.com") + yol + "?key=" + A.anahtar, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ ...g, idToken: (await anahtar()).jeton }) });
    if (!r.ok) throw Error("kimlik " + r.status);
  };
  // Apple'ın kuralı: hesap silinince uygulamanın Apple izni de geri alınır
  let appleIptal = (kod) => kimlikIst("/v2/accounts:revokeToken", { providerId: "apple.com", tokenType: "CODE", token: kod });
  async function hesapSil() {
    (await kimlikIst("/v1/accounts:delete", {}), localStorage.removeItem("hk-lig"), (kasa = null), (onbellek = null));
  }
  let belge = (d) => (d ? ac({ mapValue: { fields: d.fields ?? {} } }) : null),
    satir = () => {
      let l = durum();
      return { a: l.a, b: l.b, h: P().hero, w: kralGucu().toplam, g: l.g, t: takimOzet(), k: duelloKayit().kupa, e: stKayit().p };
    },
    yazSatir = async (id) => ist("PATCH", "lig/" + id + "?updateMask.fieldPaths=" + encodeURIComponent("u.`" + (await anahtar()).uid + "`"), { fields: { u: { mapValue: { fields: { [(await anahtar()).uid]: sar(satir()) } } } } });
  // güç kuşağı yalnız en alt ligde ayrılır; üst ligleri yükselme zaten eşitler
  let kusak = () => (durum().kad ? 0 : kralGucu().toplam < 1500 ? 0 : kralGucu().toplam < 5000 ? 1 : 2);
  // bu haftanın ligi: açık grubu bul, doluysa yenisini aç, satırını yaz
  async function katil() {
    let l = durum(),
      h = ligHafta();
    if (l.hafta === h && l.id) return l.id;
    let on = h + "-" + l.kad + "-" + kusak(),
      n = belge(await ist("GET", "kapi/" + on))?.n ?? 0,
      dolu = async () => Object.keys(belge(await ist("GET", "lig/" + on + "-" + n))?.u ?? {}).length >= LIG_KISI;
    if (await dolu()) {
      n++;
      await ist("PATCH", "kapi/" + on, { fields: { n: sar(n) } });
    }
    ((l.hafta = h), (l.id = on + "-" + n), (l.g = {}), (l.rakip = null), (l.gorulen = null));
    await yazSatir(l.id);
    (j(), (onbellek = null));
    return l.id;
  }
  async function tablo(id, taze) {
    if (!taze && onbellek?.id === id && Date.now() - onbellek.t < 9e4) return onbellek.d;
    let u = belge(await ist("GET", "lig/" + id))?.u ?? {},
      d = Object.entries(u).map(([uid, x]) => ({ uid, ...x, g: x.g ?? {} }));
    onbellek = { id, t: Date.now(), d };
    return d;
  }
  let gi = (g) => String((g + 3) % 7),
    sirala = (d, puan) => d.map((x) => ({ ...x, p: puan(x) })).sort((x, y) => y.p - x.p || (x.uid < y.uid ? -1 : 1)),
    gunluk = (d, g) => sirala(d, (x) => x.g[gi(g)] ?? 0),
    haftalik = (d) => sirala(d, (x) => Object.values(x.g).reduce((a, n) => a + n, 0));
  // saldırı bitti: günün toplamı yazılır. Ağ yoksa toplam kayıtta durur, bir sonraki açılışta gider
  function puanYaz(toplam) {
    if (!acik()) return Promise.resolve();
    let l = durum();
    ((l.bekleyen = { g: ligGun(), p: toplam }), j());
    return gonder();
  }
  function gonder() {
    return (kuyruk = kuyruk
      .then(async () => {
        let l = durum(),
          b = l.bekleyen;
        if (!b || b.g !== ligGun()) return void (l.bekleyen = null);
        await katil();
        l.g[gi(b.g)] = b.p;
        await yazSatir(l.id);
        (l.bekleyen === b && (l.bekleyen = null), (l.sonGun = b.g), (l.sonId = l.id), j(), (onbellek = null));
      })
      .catch(() => {}));
  }
  // bugünkü görünüm: tablo, sıram, rakibim, dünün şampiyonu, beni geçenler
  async function bugun(taze) {
    await gonder();
    let id = await katil(),
      ben = (await anahtar()).uid,
      l = durum(),
      g = ligGun(),
      d = await tablo(id, taze);
    // tabloda kendi satırım yoksa (yazılamamış ya da silinmiş) önce yazılır
    if (!d.some((x) => x.uid === ben)) (await yazSatir(id), (d = await tablo(id, !0)));
    let t = gunluk(d, g),
      sira = t.findIndex((x) => x.uid === ben) + 1;
    // rakip: gücü en yakın, bugün eşleşilmemiş oyuncu; gün boyu değişmez
    if (l.rakip?.g !== g || !t.some((x) => x.uid === l.rakip.uid)) {
      let w = kralGucu().toplam,
        ad = t.filter((x) => x.uid !== ben && x.uid !== l.rakip?.uid).sort((x, y) => Math.abs(x.w - w) - Math.abs(y.w - w));
      l.rakip = ad.length ? { g, uid: ad[g % Math.min(3, ad.length)].uid } : null;
    }
    let gecen = l.gorulen?.g === g ? t.slice(0, Math.max(0, sira - 1)).filter((x) => l.gorulen.alt.includes(x.uid)) : [];
    l.gorulen = { g, alt: t.slice(sira).map((x) => x.uid) };
    j();
    let dun = ligHafta(g - 1) === ligHafta(g) ? gunluk(d, g - 1)[0] : null;
    return { kad: l.kad, ben, sira, t, h: haftalik(d), rakip: t.find((x) => x.uid === l.rakip?.uid) ?? null, gecen, sampiyon: dun?.p > 0 ? dun : null };
  }
  // biten günün (ve haftanın) hesabı: ödül bir kez verilir
  async function hesap() {
    let l = durum(),
      g = ligGun(),
      s = null;
    if (!acik() || !l.sonGun || l.sonGun >= g || !l.sonId) return null;
    let ben = (await anahtar()).uid,
      d = await tablo(l.sonId, !0),
      t = gunluk(d, l.sonGun),
      sira = t.findIndex((x) => x.uid === ben) + 1;
    if (sira) {
      let [, elmas, tas] = ligOdulBul(sira),
        r = l.rakip?.g === l.sonGun ? t.find((x) => x.uid === l.rakip.uid) : null,
        benP = t[sira - 1].p,
        yendi = !!r && benP > r.p;
      s = { sira, kisi: t.length, p: benP, elmas: elmas + (yendi ? 15 : 0), hazine: hzOdul(30), tas, rakip: r, yendi, haftaSon: null };
      if (ligHafta(l.sonGun) < ligHafta(g)) {
        let hs = haftalik(d).findIndex((x) => x.uid === ben) + 1,
          yon = hs <= LIG_CIK && l.kad < 4 ? 1 : hs > d.length - LIG_CIK && d.length >= 30 && l.kad > 0 ? -1 : 0;
        // haftanın Şan sıralaması (savaş saatleri)
        let ss = sirala(d, (x) => x.e ?? 0),
          sn = ss.findIndex((x) => x.uid === ben),
          so = ss[sn].p > 0 ? ST_ODUL.find(([n]) => sn < n)?.[1] : 0;
        if (so) ((P().diamonds = (P().diamonds ?? 0) + so), duyuruSira.push([ke.scene.getScene("Map"), { ikon: "etk_i_san", ust: "st.sonUst", ad: "st.sonAd", d: "st.sonD", odul: [["ikon_yildiz", sn + 1 + ".", "#f4dc90"], ["ikon_elmas", "+" + so, "#9fd0ff"]] }]), duyuruSira.length === 1 && basarimGoster());
        ((s.haftaSon = { sira: hs, yon, kad: l.kad + yon }), (l.kad += yon));
      }
      ((P().diamonds = (P().diamonds ?? 0) + s.elmas), (P().treasure = (P().treasure ?? 0) + s.hazine), tas && tasEkle(tas));
    }
    ((l.sonGun = 0), (l.sonId = null), (onbellek = null), j());
    return s;
  }
  // savaş saatlerinin haftalık Şan sıralaması
  async function san() {
    await gonder();
    let id = await katil(),
      ben = (await anahtar()).uid;
    await yazSatir(id);
    return { ben, l: sirala(await tablo(id, !0), (x) => x.e ?? 0) };
  }
  // ----- düello: rakip listesi ligdeki satırlardan gelir (ek okuma yok); sonuç rakibin posta kutusuna yazılır -----
  async function rakipler() {
    let kay = duelloKayit();
    if (!acik()) return null;
    await gonder();
    let id = await katil(),
      ben = (await anahtar()).uid,
      d = (await tablo(id)).filter((x) => x.uid !== ben && x.t);
    if (!kay.liste) {
      let gu = kralGucu().toplam;
      kay.liste = d
        .sort((x, y) => Math.abs(x.w - gu) - Math.abs(y.w - gu))
        .slice(0, 9)
        .sort(() => Math.random() - 0.5)
        .slice(0, 3)
        .map((x) => ({ uid: x.uid }));
      j();
    }
    return kay.liste.map((q) => d.find((x) => x.uid === q.uid)).filter(Boolean);
  }
  function duelloYaz(r, galip) {
    if (!acik()) return;
    kuyruk = kuyruk
      .then(async () => {
        await katil();
        await yazSatir(durum().id);
        onbellek = null;
        if (!r.uid) return;
        let ben = (await anahtar()).uid,
          { a, b, h, w, t, k } = satir();
        await ist("PATCH", "posta/" + r.uid + "?updateMask.fieldPaths=" + encodeURIComponent("p.`" + ben + "`"), { fields: { p: { mapValue: { fields: { [ben]: sar({ a, b, h, w, t, k, y: galip ? 1 : 0, z: Math.floor(Date.now() / 1000) }) } } } } });
      })
      .catch(() => {});
  }
  // bana saldıranlar: kutu okunur, boşaltılır; yenildiysem kupam düşer. İntikam listesi kayıtta durur
  async function posta() {
    if (!acik()) return [];
    let ben = (await anahtar()).uid,
      p = belge(await ist("GET", "posta/" + ben))?.p ?? {},
      l = Object.entries(p).map(([uid, x]) => ({ uid, ...x }));
    if (!l.length) return [];
    await ist("PATCH", "posta/" + ben, { fields: { p: { mapValue: { fields: {} } } } });
    let kay = duelloKayit();
    for (let x of l) if (x.y) kay.kupa = Math.max(0, kay.kupa - 8);
    kay.intikam = [...l.filter((x) => x.y), ...(kay.intikam ?? []).filter((q) => !l.some((x) => x.uid === q.uid))].slice(0, 6);
    j();
    return l;
  }
  // 60 günü geçen haftanın lig ve savaş tabloları silinir. Sunucuda işlev yok: haftada bir, oyuncunun telefonu eski bir haftayı temizler
  async function temizle() {
    let l = durum(),
      h = ligHafta() - 10;
    if (!acik() || l.temiz === h) return;
    ((l.temiz = h), j());
    let on = [];
    for (let k = 0; k < 5; k++) for (let g = 0; g < (k ? 1 : 3); g++) on.push(["lig/", h + "-" + k + "-" + g]);
    for (let b = 0; b < 2; b++) on.push(["savas/", "s" + h + "-" + b]);
    for (let [yer, ad] of on) {
      let n = belge(await ist("GET", "kapi/" + ad))?.n ?? 0;
      // son belgeden başa doğru: yarıda kalırsa sayaç durur, sonraki oyuncu sürdürür
      let ilk = await ist("GET", yer + ad + "-0");
      if (!ilk && !n) continue;
      for (let i = n; i >= Math.max(0, n - 20); i--) await ist("DELETE", yer + ad + "-" + i);
      if (n > 20) await ist("PATCH", "kapi/" + ad, { fields: { n: sar(n - 21) } });
      else if (n) await ist("DELETE", "kapi/" + ad);
    }
  }
  return { temizle, san, acik, bugun, hesap, puanYaz, gonder, rakipler, duelloYaz, posta, ist, sar, belge, satir, uid: async () => (await anahtar()).uid, appleBagla, appleIptal, hesapSil };
})();

// ===== Lig penceresi =====
function ligPanel(sc) {
  sc.openModal(() => {
    let PW = 1640,
      PH = 980,
      t = sc.add.container(T / 2, w / 2 + 20);
    (t.add(pe(sc, 0, 0, PW, PH, m("lig.k" + (P().lig?.kad ?? 0)))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    let bek = Yazi(sc, 0, 0, m("lig.bekle"), z(36, "#d9d0b8", "800"));
    t.add(bek);
    Lig.bugun(!0).then(
      (v) => t.active && (bek.destroy(), ligCiz(sc, t, v, PW, PH)),
      () => t.active && bek.setText(m("lig.yok")),
    );
    return [t, ds(sc, ...KapatYer(sc, PW, PH, T / 2, w / 2 + 20), () => sc.closeModal())];
  });
}
function ligCiz(sc, t, v, PW, PH) {
  let SX = -PW / 2 + 90,
    LW = 930,
    UST = -PH / 2 + 150,
    SH = 58,
    KOL = 10,
    hafta = !1,
    sayfa = Math.floor(Math.max(0, v.sira - 1) / KOL),
    ic = sc.add.container(0, 0),
    yz = (x, y, s, st, ox = 0, en) => {
      let q = Yazi(sc, x, y, s, st, 0, ox);
      return (en && sigdir(q, en), ic.add(q), q);
    };
  t.add(ic);
  let ciz = () => {
    ic.removeAll(!0);
    let l = hafta ? v.h : v.t,
      say = Math.max(1, Math.ceil(l.length / KOL));
    sayfa = Phaser.Math.Clamp(sayfa, 0, say - 1);
    [[!1, "lig.gun"], [!0, "lig.hafta"]].forEach(([k, ad], i) => ic.add(F(sc, SX + 150 + i * 320, UST - 6, 300, 68, m(ad), () => (V("ui_tik"), (hafta = k), (sayfa = Math.floor(Math.max(0, (k ? v.h : v.t).findIndex((x) => x.uid === v.ben)) / KOL)), ciz()), hafta === k ? "gold" : "stone", { size: 28 })));
    M("lig_arma" + v.kad) && ic.add(wt(sc.add.image(SX + LW - 120, UST - 18, "lig_arma" + v.kad), 132));
    l.slice(sayfa * KOL, sayfa * KOL + KOL).forEach((x, i) => {
      let s = sayfa * KOL + i + 1,
        y = UST + 82 + i * SH,
        ben = x.uid === v.ben,
        rk = x.uid === v.rakip?.uid,
        g = sc.add.graphics();
      (g.fillStyle(ben ? 13081150 : 16777215, ben ? 0.26 : i % 2 ? 0.035 : 0.08), g.fillRoundedRect(SX, y - SH / 2 + 3, LW, SH - 6, 10), ic.add(g));
      yz(SX + 52, y, String(s), z(34, s === 1 ? "#ffd560" : s <= 3 ? "#e8d7a8" : "#cfc6ae", "900"), 0.5);
      if (he[x.h]) ic.add(Ae(sc, SX + 128, y, 22, "kahraman_" + x.h + "_portre", he[x.h].color));
      yz(SX + 172, y, ligAd(x) + (ben ? "  ·  " + m("lig.sen") : rk ? "  ·  " + m("lig.rakip") : ""), z(32, ben ? "#ffe39a" : rk ? "#ff9a7a" : "#e9e1cc", ben || rk ? "900" : "800"), 0, 520);
      yz(SX + LW - 26, y, x.p ? sayiYaz(x.p) : "—", z(34, x.p ? "#f4dc90" : "#8d8778", "900"), 1);
    });
    if (say > 1) {
      let y = UST + 82 + KOL * SH + 8;
      yz(SX + LW / 2, y, sayfa + 1 + " / " + say, z(28, "#c9c2ae", "800"), 0.5);
      [-1, 1].forEach((d) => {
        let ok = sc.add.image(SX + LW / 2 + d * 100, y, "ikon_oynat").setDisplaySize(40, 46).setFlipX(d < 0),
          zn = sc.add.zone(SX + LW / 2 + d * 100, y, 110, 90).setInteractive({ useHandCursor: !0 });
        (zn.on("pointerup", () => (V("ui_tik"), (sayfa = (sayfa + d + say) % say), ciz())), ic.add([ok, zn]));
      });
    }
    // sağ sütun: rakip, sıranın ödülü, kalan süre
    let CX = PW / 2 - 90 - 235,
      kut = (y, h) => ic.add(us(sc, 480, h).setPosition(CX, y)),
      ben = v.t[v.sira - 1];
    kut(UST + 208, 396);
    yz(CX, UST + 76, G(m("lig.rakipBas")), { ...z(30, "#f4dc90", "900") }, 0.5, 400);
    if (v.rakip) {
      let on = ben.p > v.rakip.p;
      [[ben, -106, m("lig.sen")], [v.rakip, 106, ligAd(v.rakip)]].forEach(([x, dx, ad]) => {
        ic.add(Ae(sc, CX + dx, UST + 168, 50, "kahraman_" + x.h + "_portre", he[x.h]?.color ?? 5260872));
        if (M("brf_kahraman_yuva")) {
          let f = sc.add.image(CX + dx, UST + 168, "brf_kahraman_yuva");
          (f.setScale((50 * 2 + 8) / 0.743 / f.width), ic.add(f));
        }
        (yz(CX + dx, UST + 251, ad, z(28, "#e9e1cc", "800"), 0.5, 158), yz(CX + dx, UST + 289, sayiYaz(x.p), z(34, (dx < 0) === on ? "#ffd560" : "#cfc6ae", "900"), 0.5));
      });
      yz(CX, UST + 168, "VS", { ...z(40, "#ff9a7a", "900") }, 0.5);
      yz(CX, UST + 331, m(on ? "lig.ondesin" : ben.p === v.rakip.p ? "lig.esit" : "lig.geridesin", { n: sayiYaz(Math.abs(v.rakip.p - ben.p) + 1) }), z(26, on ? "#a8e08a" : "#ffb29a", "800"), 0.5, 366);
    } else yz(CX, UST + 220, m("lig.rakipYok"), { ...z(28, "#d9d0b8", "800"), align: "center", wordWrap: { width: 380 } }, 0.5);
    kut(UST + 556, 284);
    let [, el, tas] = ligOdulBul(v.sira);
    yz(CX, UST + 474, m("lig.odulBas", { n: v.sira }), z(30, "#f4dc90", "900"), 0.5, 410);
    let par = [["ikon_hazine", "+" + sayiYaz(hzOdul(30))]];
    (el && par.push(["ikon_elmas", "+" + el]), tas && par.push(["tas_" + tas, "+1"]));
    par.forEach(([ik, s], i) => {
      let x = CX + (i - (par.length - 1) / 2) * 138;
      (ic.add(wt(C(sc, x, UST + 534, ik, 1).setOrigin(0.5), 62)), yz(x, UST + 590, s, z(30, "#ffd27a", "900"), 0.5));
    });
    yz(CX, UST + 638, m("lig.sure", { t: sureYaz(ligKalanDk()) }), z(27, "#d9d0b8", "800"), 0.5, 410);
    yz(SX + LW / 2, UST + 82 + KOL * SH + 62, m(v.kad < 4 ? "lig.yuksel" : "lig.zirve", { n: LIG_CIK }), z(27, "#cfc6ae", "700"), 0.5, LW - 20);
  };
  ciz();
}
// dünün sonucu: haritaya girince bir kez
function ligSonuc(sc, s) {
  sc.openModal(() => {
    let PW = 1040,
      arma = s.haftaSon && M("lig_arma" + s.haftaSon.kad),
      PH = s.haftaSon ? 760 + (arma ? 170 : 0) : 660,
      t = sc.add.container(T / 2, w / 2 + 20),
      y = -PH / 2 + (arma ? 330 : 160),
      sat = (x, st, ara) => {
        let q = Yazi(sc, 0, y, x, st, PW - 140);
        (t.add(q), (y += ara));
      };
    (t.add(pe(sc, 0, 0, PW, PH, m("lig.sonucBas"))), t.add(sc.add.zone(0, 0, PW, PH).setInteractive()));
    arma && t.add(wt(sc.add.image(0, -PH / 2 + 206, "lig_arma" + s.haftaSon.kad), 180));
    sat(m("lig.sira", { n: s.sira, k: s.kisi }), z(58, "#ffd560", "900"), 66);
    sat(m("bk.hasar", { n: sayiYaz(s.p) }), z(32, "#e9e1cc", "800"), 58);
    if (s.rakip) sat(m(s.yendi ? "lig.yendin" : "lig.yenildin", { ad: ligAd(s.rakip) }), z(34, s.yendi ? "#a8e08a" : "#ffb29a", "900"), 62);
    if (s.haftaSon) sat(m(s.haftaSon.yon > 0 ? "lig.ciktin" : s.haftaSon.yon < 0 ? "lig.dustun" : "lig.kaldin", { l: m("lig.k" + s.haftaSon.kad) }), z(36, "#f4dc90", "900"), 66);
    let par = [["ikon_hazine", "+" + sayiYaz(s.hazine)]];
    (s.elmas && par.push(["ikon_elmas", "+" + s.elmas]), s.tas && par.push(["tas_" + s.tas, "+1 " + m("pz." + s.tas)]));
    par.forEach(([ik, x], i) => {
      let px = (i - (par.length - 1) / 2) * 260;
      (t.add(wt(C(sc, px, y + 30, ik, 1).setOrigin(0.5), 84)), t.add(Yazi(sc, px, y + 100, x, z(32, "#ffd27a", "900"))));
    });
    t.add(F(sc, 0, PH / 2 - 100, 440, 92, m("lig.devam"), () => (sc.closeModal(), sc.etkinlikler("bekci")), "gold", { size: 34 }));
    return [t, ds(sc, ...KapatYer(sc, PW, PH, T / 2, w / 2 + 20), () => sc.closeModal())];
  });
  odulSesi(sc);
}
