  // N302 TAM TELEMETRI (yalniz olcum; oyun mantigi/denge DEGISMEZ: yalniz okuma + saran kayit kancalari). bot32 JS govdesine /*TELE*/ yerine eklenir.
  // Kancalar sayfa basina bir kez sarilir (prototip isareti __w_*); kayit window.__TEL.on iken yapilir, kapaliyken dogrudan asil metot cagrilir.
  const TEL = st.telemetri ? (() => {
    const W = window, r1 = v => Math.round(v * 10) / 10, kh = (x, y) => Math.round(x / 40) + ',' + Math.round(y / 40);
    const T = {
      meta: { sid, zorK: st.zorK || 1, tohum: st.tohum || 0, plan: st.plan, etiket: st.etiket || null, yuvaSayisi: sc.stage.buildSpots.length, yuvalar: sc.stage.buildSpots.map(q => [Math.round(q.x), Math.round(q.y)]), mineSpots: sc.stage.mineSpots || [], kaleMax: sc.castleMax, dalgaToplam: sc.waves.total, harita: sc.stage.tablo?.img || null, kahraman: h,
        dalgaTanim: sc.stage.waves.map(w => w.groups.map(g => g.enemy + 'x' + g.count + (g.boss ? '!' : ''))), yolUz: sc.paths.map(p => Math.round(p.length)), yolNokta: sc.paths.map(p => p.pts.filter((_, i) => i % 3 === 0).map(q => [Math.round(q.x), Math.round(q.y)])) },
      kale: [], kaleDarbe: [], dalga: [], eko: { olaylar: [], dalgaGelir: {}, killGelir: 0, digerGelir: 0, harcama: 0 }, kule: {}, kaynak: {}, dusman: {}, isi: { konum: {}, hava: {}, olum: {}, korumasiz: {}, yogun: {}, kacakYol: {}, hasarKonum: {} },
      buyu: [], bomba: [], erken: [], kahramanHasar: 0, nabiz: [],
    };
    const O = W.__TEL = { on: true, cur: null, T, step: 0, pend: [], son: sc.gold };
    const wrap = (obj, ad, mk) => { if (!obj || obj['__w_' + ad] || typeof obj[ad] !== 'function') return; const o = obj[ad]; obj[ad] = mk(o); obj['__w_' + ad] = 1; };
    const kyn = k => (T.kaynak[k] ??= { hasar: 0, olum: 0, fazla: 0, vurus: 0 });
    const dus = tur => (T.dusman[tur] ??= { dogan: 0, olum: 0, kacak: 0, kaleHasar: 0, yasamSn: 0, yasamN: 0, kapiSn: 0, kapiN: 0, olumDalga: {}, kacakDalga: {} });
    const wi = () => sc.waves.index + 1;
    const kd = t => (T.kule[t.spot] ??= { spot: t.spot, x: Math.round(t.x), y: Math.round(t.y), ilkSn: null, gecmis: [], hasar: 0, hasarTur: {}, oldurme: 0, oldurmeTur: {}, ates: 0, aktifSn: 0, bosSn: 0, insaSn: 0, fazla: 0, altin: 0, satildi: 0 });
    O.ates = t => { kd(t).ates++; };
    O.vur = (e, d, over, oldu, dot) => {
      const key = O.cur ? O.cur.k : (dot ? 'etki' : 'diger'), k = kyn(key); k.hasar += d; k.fazla += over; k.vurus++; if (oldu) { k.olum++; e.__son = key; }
      if (O.cur && O.cur.t) { const q = kd(O.cur.t); q.hasar += d; q.fazla += over; q.hasarTur[e.def.id] = (q.hasarTur[e.def.id] || 0) + d; }
      if (key === 'kahraman') T.kahramanHasar += d;
      const c = kh(e.x, e.y); T.isi.hasarKonum[c] = (T.isi.hasarKonum[c] || 0) + d;
    };
    O.dogdu = e => { e.__dg = O.step; e.__hucre = new Set(); dus(e.def.id).dogan++; };
    O.oldu = (e, gelir, snap) => {
      const tur = e.def.id, D = dus(tur); D.olum++; D.olumDalga[wi()] = (D.olumDalga[wi()] || 0) + 1; if (e.__dg != null) { D.yasamSn += (O.step - e.__dg) * 0.05; D.yasamN++; }
      T.eko.killGelir += gelir; (T.eko.dalgaGelir[wi()] ??= { kill: 0 }).kill += gelir;
      const c = kh(e.x, e.y); T.isi.olum[c] = (T.isi.olum[c] || 0) + 1;
      sc.towers.forEach((t, i) => { if (t && (t.oldurme || 0) > (snap[i] || 0)) { const q = kd(t); q.oldurme++; q.oldurmeTur[tur] = (q.oldurmeTur[tur] || 0) + 1; } });
    };
    O.sizdi = (e, hasar) => {
      const tur = e.def.id, D = dus(tur); D.kacak++; D.kaleHasar += hasar; D.kacakDalga[wi()] = (D.kacakDalga[wi()] || 0) + 1;
      if (e.__dg != null) { D.kapiSn += (O.step - e.__dg) * 0.05; D.kapiN++; }
      T.kaleDarbe.push({ w: wi(), sn: r1(O.step * 0.05), tur, hasar, hp: Math.round(sc.castleHp), yol: e.pathIndex });
      if (e.__hucre) for (const c of e.__hucre) T.isi.kacakYol[c] = (T.isi.kacakYol[c] || 0) + 1;
    };
    // --- kancalar (bir kez) ---
    const C = Object.getPrototypeOf(sc.combat), P0_ = Object.getPrototypeOf(sc);
    wrap(C, 'apply', o => function (e, t, s, a) {
      const X = W.__TEL; if (!X || !X.on || !e || !e.alive) return o.call(this, e, t, s, a);
      const hp0 = e.hp + (e.shieldHp > 0 ? e.shieldHp : 0), r = o.call(this, e, t, s, a);
      X.vur(e, Math.min(Math.max(t, 0), hp0), !e.alive ? Math.max(0, t - hp0) : 0, !e.alive, !!a); return r;
    });
    wrap(P0_, 'enemyKilled', o => function (e) {
      const X = W.__TEL; if (!X || !X.on) return o.call(this, e);
      const g0 = this.gold, snap = this.towers.map(t => (t ? t.oldurme || 0 : 0)), r = o.call(this, e); X.oldu(e, this.gold - g0, snap); return r;
    });
    wrap(P0_, 'enemyReachedCastle', o => function (e) {
      const X = W.__TEL; if (!X || !X.on) return o.call(this, e);
      const h0 = this.castleHp, r = o.call(this, e); X.sizdi(e, h0 - this.castleHp); return r;
    });
    wrap(P0_, 'spawnEnemy', o => function () {
      const X = W.__TEL, e = o.apply(this, arguments); if (X && X.on && e && e.def) X.dogdu(e); return e;
    });
    wrap(P0_, 'startNextWave', o => function () {
      const X = W.__TEL; if (!X || !X.on) return o.apply(this, arguments);
      const g0 = this.gold, cd0 = this.waves.countdown || 0, w0 = this.waves.index, canli = this.enemies.filter(e => e.alive).length, r = o.apply(this, arguments);
      X.T.erken.push({ w: this.waves.index + 1, sn: r1(X.step * 0.05), altin0: Math.round(g0), altin1: Math.round(this.gold), kazanc: Math.round(this.gold - g0), kalanGeriSayimSn: r1(cd0), canliOnce: canli, ilerledi: this.waves.index !== w0 }); return r;
    });
    wrap(P0_, 'placeTower', o => function (i, x) {
      const X = W.__TEL, r = o.apply(this, arguments); if (X && X.on) { const t = this.towers[i]; if (t) { const q = kd(t); if (q.ilkSn == null) q.ilkSn = r1(X.step * 0.05); q.gecmis.push({ sn: r1(X.step * 0.05), w: wi(), tur: x, lv: t.level }); X.pend.push(q); } } return r;
    });
    wrap(P0_, 'addProjectile', o => function (p) {
      const X = W.__TEL; if (X && X.on && X.cur && p && typeof p.onHit === 'function') { const c = X.cur, f = p.onHit; p.onHit = function () { const q = X.cur; X.cur = c; try { return f.apply(this, arguments); } finally { X.cur = q; } }; }
      return o.apply(this, arguments);
    });
    wrap(P0_, 'castSpell', o => function (i, x, y) {
      const X = W.__TEL; if (!X || !X.on) return o.apply(this, arguments);
      const id = this.hero?.def?.spells?.[i]?.id || ('b' + i), p = X.cur; X.cur = { k: 'buyu:' + id };
      X.T.buyu.push({ sn: r1(X.step * 0.05), w: wi(), id, x: Math.round(x), y: Math.round(y), dusman: this.enemies.filter(e => e.alive && Math.hypot(e.x - x, e.y - y) < 200).length });
      try { return o.apply(this, arguments); } finally { X.cur = p; }
    });
    const tm = sc.time;
    if (!tm.__telw) { const o = tm.delayedCall; tm.delayedCall = function (d, cb, a, sc_) {
      const X = W.__TEL; if (!X || !X.on || !X.cur || typeof cb !== 'function') return o.call(this, d, cb, a, sc_);
      const c = X.cur; return o.call(this, d, function () { const q = X.cur; X.cur = c; try { return cb.apply(sc_, arguments); } finally { X.cur = q; } }, a, sc_);
    }; tm.__telw = 1; }
    // kule sinifi / kahraman / asker kancalari: ilk gorulunce
    const sarTower = t => {
      const p = Object.getPrototypeOf(t);
      wrap(p, 'fire', o => function (e) { const X = W.__TEL; if (!X || !X.on) return o.call(this, e); const q = X.cur; X.cur = { k: 'kule:' + this.spot, t: this }; X.ates(this); try { return o.call(this, e); } finally { X.cur = q; } });
      wrap(p, 'upgrade', o => function () { const X = W.__TEL; const l0 = this.level, r = o.apply(this, arguments); if (X && X.on) { const q = kd(this); q.gecmis.push({ sn: r1(X.step * 0.05), w: wi(), tur: this.def.id, lv: this.level, yukselt: 1 }); X.pend.push(q); } return r; });
      wrap(p, 'takeBranch', o => function (b) { const X = W.__TEL, r = o.apply(this, arguments); if (X && X.on) { const q = kd(this); q.gecmis.push({ sn: r1(X.step * 0.05), w: wi(), tur: this.def.id, lv: this.level, dal: b }); X.pend.push(q); } return r; });
    };
    const sarKisi = (o_, k) => { if (!o_) return; const p = Object.getPrototypeOf(o_); wrap(p, 'update', o => function () { const X = W.__TEL; if (!X || !X.on || X.cur) return o.apply(this, arguments); X.cur = { k }; try { return o.apply(this, arguments); } finally { X.cur = null; } }); };
    O.sar = () => { for (const t of sc.towers) if (t) sarTower(t); sarKisi(sc.hero, 'kahraman'); for (const q of (sc.towers.filter(t => t && t.soldiers).flatMap(t => t.soldiers))) { sarKisi(q, 'asker'); break; } };
    // --- adim: her bot adiminda (0,05 sn) cagrilir ---
    let sW = -1, sGold = sc.gold, enAz = sc.castleHp;
    const dalgaKayit = () => { const q = { w: wi(), basSn: r1(O.step * 0.05), basHp: Math.round(sc.castleHp), basAltin: Math.round(sc.gold), bitSn: null, bitHp: null, bitAltin: null, kule: 0, harcama: 0, sizan: 0, kaleKayip: 0 }; T.dalga.push(q); return q; };
    let dq = dalgaKayit(); sW = sc.waves.index;
    O.g0 = () => { O.gA = sc.gold; O.pend.length = 0; };
    O.g1 = () => { const h = O.gA - sc.gold; if (h > 0.5) { T.eko.harcama += h; dq.harcama += h; const n = O.pend.length || 1; for (const q of O.pend) q.altin += h / n; T.eko.olaylar.push({ sn: r1(O.step * 0.05), w: wi(), harcama: Math.round(h), n: O.pend.length }); } O.son = sc.gold; O.pend.length = 0; };
    O.adim = step => {
      O.step = step;
      const g = sc.gold, d = g - O.son; if (d > 0.01) { const diger = d; T.eko.digerGelir += diger; } O.son = g;
      if (sc.waves.index !== sW) { dq.bitSn ??= r1(step * 0.05); dq.bitHp ??= Math.round(sc.castleHp); dq.bitAltin ??= Math.round(sc.gold); sW = sc.waves.index; dq = dalgaKayit(); }
      if (dq.bitSn == null && !sc.waves.spawning && !sc.enemies.some(e => e.alive) && step > 40) { dq.bitSn = r1(step * 0.05); dq.bitHp = Math.round(sc.castleHp); dq.bitAltin = Math.round(sc.gold); }
      if (sc.castleHp < enAz) { dq.kaleKayip += enAz - sc.castleHp; enAz = sc.castleHp; }
      if (step % 20 === 0) T.kale.push([r1(step * 0.05), Math.round(sc.castleHp), wi(), Math.round(sc.gold)]);
      if (step % 10 !== 0) return;
      O.sar();
      const es = sc.enemies.filter(e => e.alive), kl = sc.towers.filter(Boolean);
      for (const t of kl) { const q = kd(t); if (t.insaT > 0) { q.insaSn += 0.5; continue; } const R = t.range || 0; if (!R || t.def.id === 'mine') continue; q[es.some(e => (e.x - t.x) ** 2 + ((e.y - t.y) * 1.15) ** 2 < R * R) ? 'aktifSn' : 'bosSn'] += 0.5; }
      const sav = kl.filter(t => t.def.id !== 'mine' && t.def.id !== 'barracks' && t.range > 0 && !(t.insaT > 0));
      const yog = {};
      for (const e of es) {
        const c = kh(e.x, e.y); (e.flying ? T.isi.hava : T.isi.konum)[c] = ((e.flying ? T.isi.hava : T.isi.konum)[c] || 0) + 1; yog[c] = (yog[c] || 0) + 1; e.__hucre?.add(c);
        if (!e.flying && !sav.some(t => (e.x - t.x) ** 2 + ((e.y - t.y) * 1.15) ** 2 < t.range * t.range)) T.isi.korumasiz[c] = (T.isi.korumasiz[c] || 0) + 0.5;
      }
      for (const c in yog) if (yog[c] > (T.isi.yogun[c] || 0)) T.isi.yogun[c] = yog[c];
      if (step % 100 === 0) T.nabiz.push({ sn: r1(step * 0.05), w: wi(), hp: Math.round(sc.castleHp), altin: Math.round(sc.gold), kule: kl.length, dusman: es.length });
    };
    O.bitir = () => {
      O.on = false; dq.bitSn ??= r1(O.step * 0.05); dq.bitHp ??= Math.round(sc.castleHp); dq.bitAltin ??= Math.round(sc.gold);
      for (const q of T.dalga) { q.sure = r1((q.bitSn ?? 0) - q.basSn); q.harcama = Math.round(q.harcama); q.kaleKayip = Math.round(q.kaleKayip); }
      const sizPer = {}; for (const e of T.kaleDarbe) sizPer[e.w] = (sizPer[e.w] || 0) + 1; for (const q of T.dalga) q.sizan = sizPer[q.w] || 0;
      T.sonuc = { sn: r1(O.step * 0.05), kale: Math.round(sc.castleHp), kaleMax: sc.castleMax, dalga: wi(), altin: Math.round(sc.gold), kuleSayisi: sc.towers.filter(Boolean).length, heroHasarToplam: Math.round(T.kahramanHasar) };
      T.hero = { id: h, hp: sc.hero ? Math.round(sc.hero.hp) : 0, canli: !!(sc.hero && sc.hero.alive) };
      for (const k of Object.values(T.kule)) { k.hasar = Math.round(k.hasar); k.fazla = Math.round(k.fazla); k.altin = Math.round(k.altin); for (const a in k.hasarTur) k.hasarTur[a] = Math.round(k.hasarTur[a]); }
      for (const k of Object.values(T.kaynak)) { k.hasar = Math.round(k.hasar); k.fazla = Math.round(k.fazla); }
      T.eko.killGelir = Math.round(T.eko.killGelir); T.eko.digerGelir = Math.round(T.eko.digerGelir); T.eko.harcama = Math.round(T.eko.harcama);
      for (const D of Object.values(T.dusman)) { D.yasamOrt = D.yasamN ? r1(D.yasamSn / D.yasamN) : null; D.kapiOrt = D.kapiN ? r1(D.kapiSn / D.kapiN) : null; delete D.yasamSn; delete D.yasamN; delete D.kapiSn; delete D.kapiN; }
      return T;
    };
    return O;
  })() : null;
