window.denetle = function (keys) {
  const g = window.__g, out = [];
  const sahneler = (keys || g.scene.getScenes(true).map(s => s.scene.key)).map(k => g.scene.getScene(k)).filter(s => s && s.scene.isActive());
  for (const sc of sahneler) {
    const cam = sc.cameras.main, yazilar = [];
    const gez = (o, gorunur) => {
      if (!o || !o.visible || (o.alpha !== undefined && o.alpha < 0.08)) return;
      if (o.type === 'Text' && o.text && o.text.trim()) {
        const b = o.getBounds(); let s = 1, p = o;
        while (p) { s *= Math.abs(p.scaleY ?? 1); p = p.parentContainer; }
        const fs = parseFloat(o.style.fontSize) * s;
        // dünya → ekran
        const z = cam.zoom, x = (b.x - cam.scrollX) * z, y = (b.y - cam.scrollY) * z;
        yazilar.push({ t: o.text.replace(/\n/g, ' ').slice(0, 40), x, y, w: b.width * z, h: b.height * z, fs: fs * z, d: o.depth, o });
      }
      if (o.list) for (const c of o.list) gez(c);
    };
    const kok = Array.isArray(sc.modal) && sc.modal.length ? sc.modal : sc.children.list.filter(o => !(sc.world && o === sc.world));
    for (const o of kok) gez(o);
    const W = g.scale.gameSize.width, H = g.scale.gameSize.height;
    for (const a of yazilar) {
      if (a.fs < 27) out.push(`[${sc.scene.key}] KUCUK ${Math.round(a.fs)}px: ${a.t}`);
      if (a.x < -4 || a.y < -4 || a.x + a.w > W + 4 || a.y + a.h > H + 4) out.push(`[${sc.scene.key}] EKRAN DISI: ${a.t} (${Math.round(a.x)},${Math.round(a.y)},${Math.round(a.w)}x${Math.round(a.h)})`);
    }
    for (let i = 0; i < yazilar.length; i++) for (let j = i + 1; j < yazilar.length; j++) {
      const a = yazilar[i], b = yazilar[j];
      if (a.t === b.t && Math.abs(a.x - b.x) < 6 && Math.abs(a.y - b.y) < 6) continue; // gölge kopyası
      const ix = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), iy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
      if (ix <= 2 || iy <= 2) continue;
      // yazı kutusu satır boşluğu içerir: dikeyde %18'den az binme kabul
      const oran = (ix * iy) / Math.min(a.w * a.h, b.w * b.h);
      if (oran > 0.1 && iy > Math.min(a.h, b.h) * 0.22) out.push(`[${sc.scene.key}] CAKISMA %${Math.round(oran * 100)}: "${a.t}" × "${b.t}"`);
    }
  }
  return out;
};
