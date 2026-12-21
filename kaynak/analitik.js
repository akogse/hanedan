// N136 Kol C / N134-5: isimsiz oyun sayaçları (bölüm başlangıç/bitiş/bırakma, oturum süresi, ilk 10 dk hunisi).
// YALNIZ CİHAZDA tutulur (localStorage "hk-analitik"); hiçbir adrese gönderilmez. Kimlik, tarih-saat, kişisel veri yok.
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
    savas = null;
  const sessiz = (f) =>
      function (...a) {
        try {
          return f.apply(this, a);
        } catch {}
      },
    bos = () => ({ v: 1, oturum: 0, toplamSn: 0, oturumlar: [], bolum: {}, huni: {}, eski: !1, acik: null }),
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
      if (++yazilmayan >= 10) yaz();
    });
  return {
    bagla: sessiz((game) => {
      if (bagli || !game) return;
      bagli = !0;
      yukle();
      sonAn = Date.now();
      if (!sahneBagla(game)) game.events.once("ready", sessiz(() => sahneBagla(game)));
      document.addEventListener("visibilitychange", sessiz(gorunurluk));
      window.addEventListener("pagehide", yaz);
      setInterval(() => tik(game), TIK_MS);
      yaz();
    }),
    // okuma: kopya döner (hata ayıklama ve ileride destek iletisine özet eklemek için)
    ozet: sessiz(() => veri && JSON.parse(JSON.stringify(veri))),
  };
})();
