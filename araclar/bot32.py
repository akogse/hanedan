"""N143 denge: kozmetiksiz 'iyi' bot sefer bölümlerini gerçek kale canıyla oynar (son direniş yok).
Bot araclar/denge_ab.js 'iyi' ile aynı kurar/yükseltir, ek olarak dal alır. Büyü ve kahraman yönlendirmesi YOK.
Kullanım: python -u araclar/bot32.py [1,2,...]   (çıkış 0 = hepsi geçildi)"""
import functools, http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')

JS = """async (sid) => {
  const g = window.__game, B = g.scene.getScene('Battle'), P0 = Object.getPrototypeOf(B);
  g.loop.wake(); g.scene.getScenes(true).forEach(x => x.scene.key !== 'Arka' && g.scene.stop(x.scene.key));
  await new Promise(r => setTimeout(r, 300));
  localStorage.clear(); it('tr'); const s = P();
  window.__taban ??= JSON.stringify(s); for (const k of Object.keys(s)) delete s[k]; Object.assign(s, JSON.parse(window.__taban));
  Object.assign(s, { lang: 'tr', identity: 'commander', kingdom: 'Test', sefer: 2, hero: 'velmora', mapSeen: 40 });
  s.bestStars = {}; for (let i = 1; i < sid; i++) s.bestStars[i] = 3;
  s.secim = { 3: 1, 7: 3, 11: 5, 19: 9, 23: 11, 27: 13 };
  s.rehber = { ilk: 1, z1: 1, z2: 1, z3: 1, z8: 1, hz: 1, el: 1 }; s.seenTowers = Object.keys(oe); s.seenEnemies = Object.keys(Te);
  s.tutorialDone = { basics: 1, hero: 1, spell: 1, rally: 1, branch: 1, combo: 1, burn: 1, mine: 1, flying: 1, fusion: 1 };
  s.perdeGor = { 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 1 }; j(); seferKur();
  let t = 12345; Math.random = () => ((t = (t * 1664525 + 1013904223) >>> 0) / 4294967296);
  Object.getPrototypeOf(g.scene.getScene('Hud')).modal = () => Promise.resolve();
  const create = P0.create; let hazir = false;
  P0.create = function (...a) { create.apply(this, a); g.loop.sleep(); hazir = true; };
  g.scene.start('Battle', { stageId: sid });
  for (let i = 0; i < 900 && !hazir; i++) await new Promise(r => setTimeout(r, 100));
  P0.create = create;
  if (!hazir) return { hata: 'savaş açılmadı' };
  const sc = g.scene.getScene('Battle'); sc.ikinciSans = true;
  const kap = sc.stage.buildSpots.map((s, i) => { let n = 0; for (const P of sc.paths) for (let k = 0; k < P.pts.length; k += 3) { const q = P.pts[k]; if ((q.x - s.x) ** 2 + ((q.y - s.y) * 1.15) ** 2 < 90000) n++; } return { i, n }; }).sort((a, b) => b.n - a.n);
  const maden = new Set(sc.stage.mineSpots), sira = kap.filter(k => !maden.has(k.i)).map(k => k.i);
  const tur = ['archer', 'fire', 'frost', 'ballista', 'archer', 'storm', 'alchemist', 'archer', 'fire', 'rune'].filter(t => sc.availableTowers().includes(t));
  let ti = 0, step = 0, kazandi = null;
  // dal bedelleri araclar/bolum_simulasyonu.js ile aynı
  const DAL = { sniper: 190, arrowRain: 180, guards: 190, berserkers: 190, hellCatapult: 230, flameBreath: 220, iceSeal: 200, blizzard: 210, piercingSpear: 240, hook: 230, mint: 200, treasureGuard: 210, chainLightning: 250, thunder: 250, griffinRiders: 220, eagleFlock: 210, plague: 220, acid: 220, warRune: 240, quakeRune: 240 };
  const hamle = () => {
    const bos = sira.filter(i => !sc.towers[i]);
    if (bos.length && (sc.towers.filter(Boolean).length < Math.ceil(sira.length * 0.5) || Math.random() < 0.5)) {
      const t = tur[ti % tur.length], c = oe[t].levels[0].cost; if (sc.gold >= c) { sc.gold -= c; sc.placeTower(bos[0], t, 1); ti++; return; }
    }
    let en = null; for (const t of sc.towers) if (t && t.level < 3 && t.def.id !== 'mine' && (!en || t.level < en.level)) en = t;
    if (en) { const c = en.def.levels[en.level].cost; if (sc.gold >= c) { sc.gold -= c; en.upgrade(); } return; }
    for (const t of sc.towers) if (t && t.level === 3 && !t.branch) { const d = t.def.branches?.[0], c = d && DAL[d.id]; if (c && sc.gold >= c) { sc.gold -= c; t.takeBranch(d.id); return; } }
  };
  const bitti = () => sc.waves.index + 1 >= sc.waves.total && !sc.waves.spawning && !sc.enemies.length && step > 200;
  try {
    while (step < 40000 && !sc.ended && sc.castleHp > 0 && !bitti()) {
      if (step % 10 === 0) hamle();
      if (!sc.waves.spawning && !sc.enemies.length && sc.waves.index + 1 < sc.waves.total) sc.startNextWave();
      sc.time.now = 1e7 + step * 50; sc.paused = false; sc.speed = 1 / (window.OYUN_TEMPO || 1); sc.update(1e7 + step * 50, 50); step++;
    }
  } catch (e) { return { hata: e.message }; }
  return { gecti: sc.castleHp > 0 && (sc.victory === true || bitti() || (sc.ended && sc.waves.index + 1 >= sc.waves.total)), kale: sc.castleHp + '/' + sc.castleMax, dalga: (sc.waves.index + 1) + '/' + sc.waves.total, sure: Math.round(step / 20), kule: sc.towers.filter(Boolean).length + '/' + sc.stage.buildSpots.length };
}"""

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Srv(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass

def main():
    ids = [int(x) for x in sys.argv[1].split(',')] if len(sys.argv) > 1 else list(range(1, 33))
    srv = Srv(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    kalan, hata = [], []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        pg = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block').new_page()
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(kayit)))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        for sid in ids:
            r = pg.evaluate(JS, sid)
            # HATA paneli: oku, say, kaldır (bir sonraki bölümün sayımı temiz başlasın)
            panel = pg.evaluate("()=>{const d=document.getElementById('hataKutu'), t=d?.textContent||''; d?.remove(); return t}")
            print(sid, json.dumps(r, ensure_ascii=False), panel.replace(chr(10), ' | '), flush=True)
            if not r.get('gecti'): kalan.append(sid)
            if panel: hata.append(panel.replace(chr(10), ' | ')[:400])
        br.close()
    srv.shutdown()
    print(f'geçilen {len(ids) - len(kalan)}/{len(ids)}; kalan {kalan}; hata {len(hata)} {sorted(set(hata))[:5]}')
    sys.exit(1 if kalan or hata else 0)

if __name__ == '__main__':
    main()
