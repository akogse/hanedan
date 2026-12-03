// Süs ve çerçeve denetimi: yazı denetiminin göremediklerini bulur.
// 1) KENAR: arayüz görseli ekranın (güvenli alanın) dışına taşıyor ya da kesiliyor
// 2) DEGIYOR: farklı gruplardaki iki arayüz görselinin opak pikselleri üst üste biniyor ya da arada 6 pikselden az boşluk var
// 3) KARARTMA: açık bir pencerenin karartma katmanının üstünde kalan, pencereye ait olmayan öğe
// Görsel sınırları dokunun alfa kanalından ölçülür (saydam köşeler sayılmaz).
window.susDenetle = function (keys, secenek = {}) {
  const g = window.__g, out = [];
  const W = g.scale.gameSize.width, H = g.scale.gameSize.height;
  const BOSLUK = secenek.bosluk ?? 6;
  // dokunun alfa ızgarası (64×64), bir kez hesaplanır
  const izgara = (window.__alfa ??= {});
  const alfa = (img) => {
    const k = img.texture.key + "|" + img.frame.name;
    if (izgara[k]) return izgara[k];
    const src = img.frame.source.image, fr = img.frame, N = 64;
    const cv = document.createElement("canvas"); cv.width = N; cv.height = N;
    const cx = cv.getContext("2d");
    try { cx.drawImage(src, fr.cutX, fr.cutY, fr.cutWidth, fr.cutHeight, 0, 0, N, N); } catch (e) { return (izgara[k] = null); }
    const d = cx.getImageData(0, 0, N, N).data, a = new Uint8Array(N * N);
    for (let i = 0; i < N * N; i++) a[i] = d[i * 4 + 3] > 60 ? 1 : 0;
    return (izgara[k] = { N, a });
  };
  const sahneler = (keys || g.scene.getScenes(true).map((s) => s.scene.key)).map((k) => g.scene.getScene(k)).filter((s) => s && s.scene.isActive());
  for (const sc of sahneler) {
    const cam = sc.cameras.main;
    // ekran koordinatı (oyun birimi): kamera görüş alanı + yakınlaştırma
    const ekran = (x, y) => ({ x: cam.x + (x - cam.worldView.x) * cam.zoom, y: cam.y + (y - cam.worldView.y) * cam.zoom });
    const gorseller = [];
    let karartma = null,
      ortu = -1e9;
    const gez = (o, kok, gorunur = true) => {
      if (!o || !o.visible || (o.alpha ?? 1) < 0.25) return;
      if (o.type === "Rectangle" && o.width >= 3000 && (o.fillAlpha ?? 0) >= 0.3 && !o.parentContainer) karartma = karartma && karartma.depth >= o.depth ? karartma : o;
      if ((o.type === "Image" || o.type === "Sprite") && o.texture && o.texture.key !== "__DEFAULT" && o.texture.key !== "__MISSING") {
        const m = o.getWorldTransformMatrix();
        const w0 = o.displayWidth * Math.abs(m.scaleX / (o.scaleX || 1)), h0 = o.displayHeight * Math.abs(m.scaleY / (o.scaleY || 1));
        const sol = m.tx - w0 * o.originX, ust = m.ty - h0 * o.originY;
        const p = ekran(sol, ust), z = cam.zoom;
        // harita dünyası (kamerayla kayan kök) arayüz değildir
        if (!pencereAcik && sc.scene.key === "Map" && !(kok.depth >= 50)) return;
        const r = { o, kok, key: o.texture.key, x: p.x, y: p.y, w: w0 * z, h: h0 * z, flipX: o.flipX, aci: Math.abs(m.rotation) > 0.02 };
        // tam ekran zeminler ve harita dünyası dışarıda; opak tam ekran görsel altındakileri örter
        if (r.w >= W * 0.9 && r.h >= H * 0.9 && (o.alpha ?? 1) > 0.9) ortu = Math.max(ortu, kok.depth ?? 0);
        // kıvılcım, yaprak gibi parçacık efektleri denetim dışı
        if (r.w < W * 0.7 && r.h < H * 0.7 && r.w > 6 && r.h > 6 && !/parcacik|yaprak|kivilcim|isik/.test(r.key)) gorseller.push(r);
      }
      if (o.list) for (const c of o.list) gez(c, kok);
    };
    // pencere açıkken: pencere + üst çubuk gibi sabit arayüz (derinlik ≥ 50) birlikte denetlenir (taç sayaçlara değmesin)
    const pencereAcik = Array.isArray(sc.modal) && sc.modal.length;
    const kokler = pencereAcik ? [...sc.modal, ...sc.children.list.filter((o) => !sc.modal.includes(o) && o.depth >= 50 && o.depth < 300)] : sc.children.list;
    for (const o of kokler) {
      if (secenek.dunyaHaric && sc.scene.key === "Battle") continue;
      gez(o, o);
    }
    for (let i = gorseller.length - 1; i >= 0; i--) if ((gorseller[i].kok.depth ?? 0) < ortu) gorseller.splice(i, 1);
    const opak = (r, x, y) => {
      const A = alfa(r.o);
      if (!A) return x >= r.x && x <= r.x + r.w && y >= r.y && y <= r.y + r.h;
      let u = (x - r.x) / r.w, v = (y - r.y) / r.h;
      if (u < 0 || u >= 1 || v < 0 || v >= 1) return false;
      if (r.flipX) u = 1 - u;
      return A.a[Math.floor(v * A.N) * A.N + Math.floor(u * A.N)] === 1;
    };
    // 1) kenar: opak pikseller ekranın dışında
    if (sc.scene.key !== "Battle")
      for (const r of gorseller) {
        if (r.x >= -2 && r.y >= -2 && r.x + r.w <= W + 2 && r.y + r.h <= H + 2) continue;
        let dis = 0;
        for (let x = r.x; x <= r.x + r.w; x += 4) for (let y = r.y; y <= r.y + r.h; y += 4) if ((x < 0 || y < 0 || x > W || y > H) && opak(r, x, y)) dis++;
        if (dis > 12) out.push(`[${sc.scene.key}] KENAR ${r.key} (${Math.round(r.x)},${Math.round(r.y)} ${Math.round(r.w)}x${Math.round(r.h)}) dışarıda ~${dis * 16}px²`);
      }
    // 2) farklı gruplardaki çerçeve görselleri birbirine değiyor mu
    const cerceve = (k) => /cerceve|dugme|panel|baslik|plaka|serit|halka|yuva|kart|rozet|madalyon|hud_|ust_|cubuk|kurdele|ikon_hiz|ikon_duraklat/.test(k);
    const cf = gorseller.filter((r) => cerceve(r.key) && !r.aci);
    for (let i = 0; i < cf.length; i++)
      for (let j = i + 1; j < cf.length; j++) {
        const a = cf[i], b = cf[j];
        if (a.kok === b.kok) continue;
        const x0 = Math.max(a.x, b.x) - BOSLUK, x1 = Math.min(a.x + a.w, b.x + b.w) + BOSLUK, y0 = Math.max(a.y, b.y) - BOSLUK, y1 = Math.min(a.y + a.h, b.y + b.h) + BOSLUK;
        if (x1 <= x0 || y1 <= y0) continue;
        let bin = 0, yakin = 0;
        for (let x = x0; x <= x1; x += 3)
          for (let y = y0; y <= y1; y += 3) {
            if (!opak(a, x, y)) continue;
            if (opak(b, x, y)) bin++;
            else if (opak(b, x + BOSLUK, y) || opak(b, x - BOSLUK, y) || opak(b, x, y + BOSLUK) || opak(b, x, y - BOSLUK)) yakin++;
          }
        if (bin > 6) out.push(`[${sc.scene.key}] BINIYOR ${a.key} × ${b.key} ~${bin * 9}px²`);
        else if (yakin > 3) out.push(`[${sc.scene.key}] DEGIYOR ${a.key} × ${b.key} (boşluk < ${BOSLUK}px)`);
      }
    // 2b) yazı başka bir öğenin simgesinin/madalyonunun altında ya da üstünde (farklı kap): ad, komşu düğüme biniyor
    const yazilar = [];
    const yg = (o) => {
      if (!o || !o.visible || (o.alpha ?? 1) < 0.25) return;
      if (o.type === "Text" && o.text && o.text.trim() && o.text !== "✓") {
        const b = o.getBounds(), p = ekran(b.x, b.y);
        yazilar.push({ o, t: o.text.replace(/\n/g, " ").slice(0, 30), x: p.x, y: p.y, w: b.width * cam.zoom, h: b.height * cam.zoom });
      }
      if (o.list) for (const c of o.list) yg(c);
    };
    for (const o of kokler) if (!(sc.scene.key === "Map" && !pencereAcik && !(o.depth >= 50)) && (o.depth ?? 0) >= ortu) yg(o);
    const kucukler = gorseller.filter((r) => !r.o.mask && r.w <= 260 && r.h <= 260 && r.w >= 40 && !/parcacik|isik|golge|yildiz|sikke|ikon_hazine|ikon_elmas/.test(r.key));
    for (const t of yazilar)
      for (const r of kucukler) {
        if (r.o.parentContainer === t.o.parentContainer) continue;
        const ix = Math.min(t.x + t.w, r.x + r.w) - Math.max(t.x, r.x), iy = Math.min(t.y + t.h, r.y + r.h) - Math.max(t.y, r.y);
        if (ix <= 4 || iy <= 4) continue;
        let n = 0, top = 0;
        for (let x = Math.max(t.x, r.x); x < Math.min(t.x + t.w, r.x + r.w); x += 3) for (let y = Math.max(t.y, r.y); y < Math.min(t.y + t.h, r.y + r.h); y += 3) (top++, opak(r, x, y) && n++);
        if (n * 9 > t.w * t.h * 0.12) out.push(`[${sc.scene.key}] YAZI-GORSEL "${t.t}" × ${r.key}`);
      }
    // 3) karartmanın üstünde kalan pencere dışı öğeler
    if (karartma && secenek.pencere) {
      const ust = sc.children.list.filter((o) => o !== karartma && o.visible && (o.alpha ?? 1) > 0.25 && (o.depth > karartma.depth || (o.depth === karartma.depth && sc.children.list.indexOf(o) > sc.children.list.indexOf(karartma))));
      for (const o of ust) if (!secenek.pencere(o)) out.push(`[${sc.scene.key}] KARARTMA USTUNDE ${o.type} ${o.texture?.key ?? ""} d=${o.depth}`);
    }
  }
  return out;
};
