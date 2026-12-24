// N136 Kol C / N134-5: isimsiz oyun sayaçları (bölüm başlangıç/bitiş/bırakma, oturum süresi, ilk 10 dk hunisi).
// YALNIZ CİHAZDA tutulur (localStorage "hk-analitik"); hiçbir adrese gönderilmez. Kimlik, saat, kişisel veri yok (yalnız gün numarası).
// Gelir ölçümleri (N138): etkin günler (D1/D7/D30), satın alma adetleri (oyun kaydından salt okunur), reklam sayıları.
// Oyuna dokunmaz: Battle sahnesinin create / end / shutdown olaylarını dinler. Her hata sessizce yutulur.
// derle.py bu dosyayı oyun.js'nin önüne ekler; oyun.js tek satırla bağlar: Analitik.bagla(game).
var Analitik = (() => {
  const ANAHTAR = "hk-analitik",
    KAYIT = "hanedan-kusatmasi-save-v1",
    HUNI_SN = 600,
    OTURUM_ARA_MS = 5 * 60e3,
    TIK_MS = 1000;
  let veri = null,
    bagli = !1,
    sonAn = 0,
    gizliAn = 0,
    yazilmayan = 0,
    savas = null,
    yerli = !1;
  const gunNo = (ms = Date.now()) => Math.floor((ms - new Date(ms).getTimezoneOffset() * 6e4) / 864e5),
    sessiz = (f) =>
      function (...a) {
        try {
          return f.apply(this, a);
        } catch {}
      },
    bos = () => ({ v: 1, oturum: 0, toplamSn: 0, oturumlar: [], bolum: {}, huni: {}, eski: !1, acik: null }),
    gelirBos = () => ({ ilkGun: gunNo(), gunler: [], alim: {}, ilkAlimGunu: null, sonAlim: 0, odullu: {}, habercisiz: !1, yerli: !1, teklif: null, grup: null }),
    bugun = () => {
      const g = veri.gelir,
        n = gunNo() - g.ilkGun;
      // geri alınmış saat eksi gün yazmasın
      if (n >= 0 && !g.gunler.includes(n) && g.gunler.length < 400) g.gunler.push(n);
    },
    // oyun kaydından yalnız okur: yeni satın almalar (magaza.alim) ve Habercisiz Krallık bayrağı (magaza.reklamsiz)
    kayitOku = sessiz(() => {
      const k = JSON.parse(localStorage.getItem(KAYIT)),
        g = veri.gelir;
      let son = g.sonAlim;
      for (const a of k?.magaza?.alim ?? []) {
        if (!(a.t > g.sonAlim)) continue;
        g.alim[a.k] = (g.alim[a.k] || 0) + 1;
        g.ilkAlimGunu ??= Math.max(0, gunNo(a.t) - g.ilkGun);
        son = Math.max(son, a.t);
      }
      g.sonAlim = son;
      g.habercisiz = !!k?.magaza?.reklamsiz;
      // N142 ana bağlı teklif: gösterildi mi, süresi içinde alındı mı; A/B grubu
      if (k?.teklif) g.teklif = { goster: !!k.teklif.gosterildi, al: !!k.teklif.alindi };
      g.grup = k?.ab ?? null;
    }),
    reklam = (yer, ok) => {
      const r = (veri.gelir.odullu[yer || "?"] ??= { basla: 0, izle: 0 });
      r.basla++;
      if (ok) r.izle++;
      yaz();
    },
    // ödüllü reklam: oyunun reklamIzle işlevi sarılır (sonucu değiştirmez)
    reklamSar = sessiz(() => {
      if (typeof reklamIzle !== "function") return;
      const asil = reklamIzle;
      reklamIzle = function (sc, yer) {
        // Habercisiz Krallık sahibinde reklam oynamaz: izleme sayılmaz
        const bedava = typeof habercisiz === "function" && habercisiz();
        return asil.apply(this, arguments).then((ok) => {
          if (!bedava) sessiz(reklam)(yer, ok);
          return ok;
        });
      };
    }),
    yaz = sessiz(() => {
      yazilmayan = 0;
      if (veri) localStorage.setItem(ANAHTAR, JSON.stringify(veri));
    }),
    bolum = (k) => (veri.bolum[k] ??= { basla: 0, devam: 0, zafer: 0, yenilgi: 0, birak: 0, sn: 0, birakDalga: {} }),
    // huni: ilk 10 dakikalık oyun içinde her adıma ilk varış (saniye). Ölçümden önce kaydı olan oyuncuda tutulmaz.
    adim = (ad) => {
      if (veri.eski || veri.huni[ad] !== undefined || veri.toplamSn > HUNI_SN) return;
      veri.huni[ad] = Math.round(veri.toplamSn);
    },
    // yarım kalan savaş: çıkış, yeniden başlatma ya da uygulamanın kapatılması
    birakildi = () => {
      const a = veri.acik;
      if (!a) return;
      const b = bolum(a.k);
      b.birak++;
      b.birakDalga[a.dalga] = (b.birakDalga[a.dalga] || 0) + 1;
      veri.acik = null;
    },
    yeniOturum = () => {
      veri.oturum++;
      veri.oturumlar.push(0);
      if (veri.oturumlar.length > 50) veri.oturumlar.shift();
    },
    yukle = () => {
      let v = null;
      try {
        v = JSON.parse(localStorage.getItem(ANAHTAR));
      } catch {}
      if (v && v.v === 1 && v.bolum && v.huni && Array.isArray(v.oturumlar)) veri = v;
      else {
        veri = bos();
        veri.eski = !!localStorage.getItem(KAYIT);
      }
      veri.gelir = { ...gelirBos(), ...veri.gelir };
      veri.gelir.yerli = yerli;
      bugun();
      kayitOku();
      birakildi();
      yeniOturum();
      adim("acilis");
    },
    dalgaNo = (s) => Math.max(0, (s?.waves?.index ?? -1) + 1),
    say = () => {
      const an = Date.now(),
        gecen = an - sonAn;
      sonAn = an;
      // askıdan dönüşte biriken boşluk süreye yazılmaz
      if (!veri || document.hidden || gecen <= 0 || gecen > 5 * TIK_MS) return;
      bugun();
      const sn = gecen / 1000;
      veri.toplamSn += sn;
      veri.oturumlar[veri.oturumlar.length - 1] += sn;
      if (veri.acik && savas) {
        bolum(veri.acik.k).sn += sn;
        veri.acik.dalga = dalgaNo(savas);
      }
      if (veri.toplamSn >= 300) adim("dk5");
      // 10. dakika: huninin kapandığı an (HUNI_SN sınırı aşılmadan yazılır)
      if (veri.toplamSn >= HUNI_SN - 2) adim("dk10");
    },
    gorunurluk = () => {
      if (document.hidden) {
        say();
        kayitOku();
        gizliAn = Date.now();
        yaz();
        return;
      }
      sonAn = Date.now();
      if (gizliAn && sonAn - gizliAn >= OTURUM_ARA_MS) yeniOturum();
      gizliAn = 0;
    },
    savasBasladi = (s) => {
      savas = s;
      birakildi();
      const id = s.stage?.id ?? "?",
        k = String(id) + (s.mod && s.mod !== "normal" ? ":" + s.mod : ""),
        b = bolum(k);
      if (s.init0?.resume) b.devam++;
      else b.basla++;
      veri.acik = { k, dalga: dalgaNo(s) };
      if (id === 1 || id === 2 || id === 3) adim("b" + id + "_basla");
      yaz();
    },
    savasBitti = (sonuc) => {
      const a = veri.acik;
      if (!a) return;
      say();
      bolum(a.k)[sonuc?.victory ? "zafer" : "yenilgi"]++;
      veri.acik = null;
      const id = sonuc?.stageId;
      if (id === 1 || id === 2 || id === 3) adim("b" + id + (sonuc.victory ? "_zafer" : "_yenilgi"));
      yaz();
    },
    savasKapandi = () => {
      if (veri.acik) {
        veri.acik.dalga = dalgaNo(savas);
        birakildi();
        yaz();
      }
      savas = null;
    },
    sahneBagla = (game) => {
      const s = game.scene.getScene("Battle");
      if (!s) return !1;
      s.events.on("create", sessiz(() => savasBasladi(s)));
      s.events.on("end", sessiz(savasBitti));
      s.events.on("shutdown", sessiz(savasKapandi));
      return !0;
    },
    tik = sessiz((game) => {
      say();
      for (const [sahne, ad] of [["Intro", "intro"], ["Map", "harita"]]) if (game.scene.isActive(sahne)) adim(ad);
      if (++yazilmayan >= 10) {
        kayitOku();
        yaz();
      }
    });
  return {
    bagla: sessiz((game) => {
      if (bagli || !game) return;
      bagli = !0;
      yerli = !!window.Capacitor?.isNativePlatform?.();
      yukle();
      reklamSar();
      sonAn = Date.now();
      if (!sahneBagla(game)) game.events.once("ready", sessiz(() => sahneBagla(game)));
      document.addEventListener("visibilitychange", sessiz(gorunurluk));
      window.addEventListener("pagehide", yaz);
      setInterval(() => tik(game), TIK_MS);
      yaz();
    }),
    // Panel hesabı (saf işlev; bkz. notlar/olcum.md). ozetler: cihazlardan alınmış ozet() çıktıları.
    // secenek: bugun (gün no), reklamGeliri (USD, AdMob panosundan), net (mağaza payı sonrası oran), fiyat (ürün -> USD)
    panel(ozetler, { bugun: b = gunNo(), reklamGeliri = 0, net = 0.85, fiyat = {} } = {}) {
      const L = ozetler.filter((o) => o?.gelir),
        oran = (a, c) => (c ? a / c : null),
        tutunma = (n) => {
          // ölçümden önce oynayanlar kohorta girmez; n. günü henüz bitmemiş cihaz sayılmaz
          const u = L.filter((o) => !o.eski && b - o.gelir.ilkGun > n);
          return oran(u.filter((o) => o.gelir.gunler.includes(n)).length, u.length);
        };
      let iap = 0,
        odeyen = 0,
        gun = 0,
        tumGun = 0,
        basla = 0,
        izle = 0,
        izleyen = 0,
        gorebilen = 0,
        sahip = 0;
      for (const o of L) {
        const g = o.gelir,
          a = Object.entries(g.alim),
          r = Object.values(g.odullu);
        const pas = g.habercisiz || g.alim.reklamsiz > 0,
          izledi = r.some((x) => x.izle);
        if (pas) sahip++;
        // sahip olanın günleri izleme oranlarını düşürmesin: yalnız izlemişse sayılır
        if (!pas || izledi) ((gorebilen++), (gun += g.gunler.length));
        tumGun += g.gunler.length;
        if (a.length) odeyen++;
        for (const [k, n] of a) iap += (fiyat[k] ?? 0) * n;
        for (const x of r) ((basla += x.basla), (izle += x.izle));
        if (izledi) izleyen++;
      }
      // N142: teklifi gören cihazlar içinde alanlar; A/B grubuna göre ayrı
      const teklifOran = (l) => {
          const g = l.filter((o) => o.gelir.teklif?.goster);
          return oran(g.filter((o) => o.gelir.teklif.al).length, g.length);
        },
        teklifDonusum = teklifOran(L),
        teklifGrup = { a: teklifOran(L.filter((o) => o.gelir.grup === "a")), b: teklifOran(L.filter((o) => o.gelir.grup === "b")) };
      const d = { d1: tutunma(1), d7: tutunma(7), d30: tutunma(30) },
        arpdau = oran(iap * net + reklamGeliri, tumGun);
      // LTV30: ARPDAU x ilk 30 günde beklenen etkin gün (D0-D1-D7-D30 arası doğrusal)
      let ltv30 = null;
      if (arpdau !== null && d.d1 !== null && d.d7 !== null && d.d30 !== null) {
        const nokta = [[0, 1], [1, d.d1], [7, d.d7], [30, d.d30]];
        let toplam = 1;
        for (let i = 1; i < nokta.length; i++) {
          const [x0, y0] = nokta[i - 1],
            [x1, y1] = nokta[i];
          for (let x = x0 + 1; x <= x1; x++) toplam += y0 + ((y1 - y0) * (x - x0)) / (x1 - x0);
        }
        ltv30 = arpdau * toplam;
      }
      return { cihaz: L.length, ...d, odemeOrani: oran(odeyen, L.length), arpdau, ltv30, reklamTamamlama: oran(izle, basla), reklamIzleyenOrani: oran(izleyen, gorebilen), odulluGunBasina: oran(izle, gun), habercisizDonusum: oran(sahip, L.length), teklifDonusum, teklifGrup };
    },
    // okuma: kopya döner (hata ayıklama ve ileride destek iletisine özet eklemek için)
    ozet: sessiz(() => veri && JSON.parse(JSON.stringify(veri))),
  };
})();
