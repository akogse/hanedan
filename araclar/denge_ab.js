// Denge karşılaştırması (14 Ara): aynı bölümü ESKİ yolla (tek tablo kapalı) ve YENİ tek tablo yoluyla, aynı tohumlu rastgelelik ve
// aynı botla oynatır. Yeni yollar kısaldığı için düşman kuleler önünde daha az kalır; bu araç farkı ölçer.
//   node araclar/denge_ab.js "9,10,17" [eski|yeni|ikisi] [strateji]
// yerel sunucu: python3 -m http.server 8765 (depo kökünde)
// Bot: kule yerlerini yol kapsamasına göre sıralar, altın yettikçe sırayla kurar (tür sırası dengeli), yuvaların yarısı dolunca
// en düşük seviyeli kuleyi yükseltir. Strateji "zayif": kapsaması en düşük yerlerden başlar (ilk deneme gibi).
const { chromium } = require('playwright');
const ids = process.argv[2].split(',').map(Number), kip = process.argv[3] || 'ikisi', strat = process.argv[4] || 'iyi', hpK = +(process.argv[5] || 1);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: 640, height: 300 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.addInitScript(() => { Object.defineProperty(window, 'Phaser', { configurable: true, set(v) { this._P = v; const G = v.Game; v.Game = function (...a) { const g = new G(...a); window.__g = g; return g }; v.Game.prototype = G.prototype; }, get() { return this._P } }); });
  await p.goto('http://localhost:8765/index.html');
  for (let i = 0; i < 160; i++) { await p.waitForTimeout(500); if (await p.evaluate(() => !!window.__g && !window.__g.scene.isActive('Boot') && window.__g.scene.getScenes(true).length > 0)) break; }
  await p.waitForTimeout(1500);
  for (const sid of ids) for (const eski of kip === 'ikisi' ? [true, false] : [kip === 'eski']) {
    const ad = await p.evaluate(([sid, eski]) => {
      localStorage.clear(); it('tr'); let s = P(); s.lang = 'tr'; s.identity = 'commander'; s.kingdom = 'Test'; s.sefer = 2; s.bestStars = {}; for (let i = 1; i < sid; i++) s.bestStars[i] = 3;
      s.secim = { 3: 1, 7: 3, 11: 5, 19: 9, 23: 11, 27: 13 }; s.hero = 'velmora'; s.mapSeen = 40; s.rehber = { ilk: 1, z1: 1, z2: 1, z3: 1, z8: 1, hz: 1, el: 1 }; s.seenTowers = Object.keys(oe); s.seenEnemies = Object.keys(Te);
      s.tutorialDone = { basics: 1, hero: 1, spell: 1, rally: 1, branch: 1, combo: 1, burn: 1, mine: 1, flying: 1, fusion: 1 }; s.perdeGor = { 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1 }; j(); seferKur();
      const st = ce.find(c => c.id === sid), key = haritaTam(st);
      window.__sakli = window.__sakli || {};
      if (eski && TABLO[key]) { window.__sakli[key] = TABLO[key]; delete TABLO[key]; }
      if (!eski && window.__sakli[key]) TABLO[key] = window.__sakli[key];
      // tohumlu rastgelelik: iki koşu aynı zarları atar
      let t = 12345; Math.random = () => ((t = (t * 1664525 + 1013904223) >>> 0) / 4294967296);
      const g = window.__g; g.scene.getScenes(true).forEach(x => g.scene.stop(x.scene.key));
      const H = g.scene.getScene('Hud'); Object.getPrototypeOf(H).modal = function () { return Promise.resolve(); };
      g.scene.start('Battle', { stageId: sid }); return key;
    }, [sid, eski]);
    for (let i = 0; i < 60; i++) { await p.waitForTimeout(1000); if (await p.evaluate(() => { const b = window.__g.scene.getScene('Battle'); return !!(b && b.sys.isActive() && b.towers && b.hero); })) break; }
    await p.waitForTimeout(500);
    const r = await p.evaluate(([strat, HPK]) => {
      const sc = window.__g.scene.getScene('Battle'); sc.ikinciSans = true; sc.hud.ikinciSansSor = (f) => f(false);
      const lst = { yol: 0 }; sc.paths.forEach(q => lst.yol += q.length); lst.yol = Math.round(lst.yol / sc.paths.length);
      const kap = sc.stage.buildSpots.map((s, i) => { let n = 0; for (const P of sc.paths) for (let k = 0; k < P.pts.length; k += 3) { const q = P.pts[k]; const dx = q.x - s.x, dy = (q.y - s.y) * 1.15; if (dx * dx + dy * dy < 300 * 300) n++; } return { i, n }; });
      kap.sort((a, b) => strat === 'zayif' ? a.n - b.n : b.n - a.n);
      const mine = new Set(sc.stage.mineSpots);
      const sira = kap.filter(k => !mine.has(k.i)).map(k => k.i);
      const tur = ['archer', 'fire', 'frost', 'ballista', 'archer', 'storm', 'alchemist', 'archer', 'fire', 'rune'].filter(t => sc.availableTowers().includes(t));
      // kale yıkılmaz (ölçüm sonuna kadar sürer); sızan düşmanın kalan canı / doğan toplam can = sızma oranı
      sc.castleMax = sc.castleHp = 99999;
      let ti = 0, step = 0, dt = 50, sizan = 0, sizanCan = 0, dogan = 0, kaleZarar = 0;
      const er = sc.enemyReachedCastle.bind(sc); sc.enemyReachedCastle = (e) => (sizan++, sizanCan += Math.max(0, e.hp), kaleZarar += e.def.castleDamage ?? 1, er(e));
      const sp = sc.spawnEnemy.bind(sc); sc.spawnEnemy = (...a) => { const d = sp(...a); if (d) { d.hp *= HPK; d.maxHp *= HPK; dogan += d.maxHp; } return d; };
      const fiyat = (t) => oe[t].levels[0].cost;
      const hamle = () => {
        const kurulu = sc.towers.filter(Boolean).length;
        const bos = sira.filter(i => !sc.towers[i]);
        if (bos.length && (kurulu < Math.ceil(sira.length * 0.5) || Math.random() < 0.5)) {
          const t = tur[ti % tur.length]; if (sc.gold >= fiyat(t)) { sc.gold -= fiyat(t); sc.placeTower(bos[0], t, 1); ti++; return; }
        }
        let en = null; for (const t of sc.towers) if (t && t.level < 3 && t.def.id !== 'mine' && (!en || t.level < en.level)) en = t;
        if (en) { const c = en.def.levels[en.level].cost; if (sc.gold >= c) { sc.gold -= c; en.upgrade(); } }
      };
      sc.paused = false;
      while (step < 30000 && !sc.ended && !(sc.waves.index + 1 >= sc.waves.total && !sc.waves.spawning && !sc.enemies.length && step > 200)) {
        if (step % 10 === 0) hamle();
        if (!sc.waves.spawning && !sc.enemies.length && sc.waves.index + 1 < sc.waves.total) { try { sc.startNextWave(); } catch (e) { } }
        sc.paused = false; sc.speed = 1 / (window.OYUN_TEMPO || 1); sc.update(0, dt); step++;
      }
      return { kaleZarar, kaleCan: sc.stage.castleHp, oran: +(sizanCan / Math.max(1, dogan)).toFixed(4), dalga: (sc.waves.index + 1) + '/' + sc.waves.total, sizan, sure: Math.round(step * dt / 1000), yol: lst.yol, kule: sc.towers.filter(Boolean).length + '/' + sc.stage.buildSpots.length };
    }, [strat, hpK]);
    console.log(sid, ad, eski ? 'ESKİ' : 'YENİ', strat, JSON.stringify(r));
  }
  console.log('hatalar', errs.length ? [...new Set(errs)].slice(0, 5).join(' | ') : 'yok');
  await b.close();
})();
