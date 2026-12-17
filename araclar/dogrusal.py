# N99: sıfır kayıtla 1→32 doğrusal oyun; her kart/pencere/öğretici adımında görüntü ve eksik doku (__MISSING) denetimi.
# Kullanım: python araclar/dogrusal.py [chromium|webkit] [tr|en] [ilk-son]
import os, sys, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOTOR = sys.argv[1] if len(sys.argv) > 1 else 'chromium'
DIL = sys.argv[2] if len(sys.argv) > 2 else 'tr'
ILK, SON = map(int, (sys.argv[3] if len(sys.argv) > 3 else '1-32').split('-'))
CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'gecit', f'dogrusal_{MOTOR}_{DIL}')

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True

# bir adım: açık kart/öğretici varsa adını döndürür; yoksa savaşı ilerletir
ADIM = r"""() => {
  const g = window.__game, b = g.scene.getScene('Battle'), h = g.scene.getScene('Hud');
  const dugmeler = []; const gez = (o) => { if (!o.visible) return; if (o.zone && o.zone.input) dugmeler.push(o); o.list && o.list.forEach(gez); };
  h.children.list.forEach((o) => o.depth >= 100 && gez(o));
  const metin = []; const oku = (o) => { if (!o.visible) return; if (o.type === 'Text' && o.text) metin.push(o.text); o.list && o.list.forEach(oku); };
  if (h.modal && (h.modal.length ?? h.modal) && dugmeler.length) { h.children.list.forEach((o) => o.depth >= 100 && oku(o)); return { kart: 'pencere:' + metin.join(' ').slice(0, 50) }; }
  if (h.tut && h.tut.box) { oku(h.tut.box); return { kart: 'ogretici:' + metin.join(' ').slice(0, 50) }; }
  if (b.waves && !b.ended) {
    b.gold = Math.max(b.gold, 5000); b.castleHp = b.maxCastleHp = 99999;
    const T = Object.keys(oe).filter((k) => (oe[k].unlockStage ?? 1) <= b.stage.id);
    b.stage.buildSpots.forEach((s, i) => { if (!b.towers[i] && T.length) try { b.placeTower(i, T[i % T.length], 1, void 0, !0); } catch (e) {} });
    // oyuncu gibi: kurulu kuleyi sonradan yükseltir (görsel yükleme yolu da denensin)
    if (b.stage.id > 4) { const k = b.towers.find((t) => t && t.level < 2); if (k) try { k.upgrade(); } catch (e) {} }
    if (!b.waves.spawning) b.startNextWave();
  }
  return { bitti: !!b.ended, dalga: b.waves?.index };
}"""
KAPAT = r"""() => {
  const h = window.__game.scene.getScene('Hud');
  const d = []; const gez = (o) => { if (!o.visible) return; if (o.zone && o.zone.input) d.push(o); o.list && o.list.forEach(gez); };
  h.children.list.forEach((o) => o.depth >= 100 && gez(o));
  if (h.modal && (h.modal.length ?? h.modal) && d.length) { d[d.length - 1].zone.emit('pointerup'); return; }
  if (h.tut) h.nextTut();
}"""

def main():
    os.makedirs(CIKTI, exist_ok=True)
    srv = Sunucu(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    hata, gorulen, rapor = [], set(), []
    with sync_playwright() as p:
        br = getattr(p, MOTOR).launch(headless=True, **({'channel': 'chrome', 'args': ['--ignore-gpu-blocklist']} if MOTOR == 'chromium' else {}))
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page()
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','%s')}" % DIL)
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
        pg.evaluate("(d)=>{P().lang=d; P().hero='aldric'; P().ilkKahraman='aldric'; P().katilan=['aldric']; P().kingdom='Kuzeyhan'; j(); window.takvimHazir=()=>false}", DIL)
        # oyun da yeni oyuncuyu arka yükleme bitmeden savaşa sokmaz
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=180000)
        for sid in range(ILK, SON + 1):
            pg.evaluate("(sid)=>{window.__eksikDoku=[]; const g=window.__game; P().snapshot=null; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
            try: pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000)
            except Exception: rapor.append({'bolum': sid, 'sorun': 'ACILMADI', 'hata': hata[-3:]}); print(sid, 'ACILMADI', hata[-2:], flush=True); continue
            pg.evaluate("()=>window.__game.scene.getScene('Battle').setSpeed(8)")
            kartlar = []
            for tur in range(70):
                pg.wait_for_timeout(500)
                d = pg.evaluate(ADIM)
                if d.get('kart'):
                    if d['kart'] not in gorulen:
                        gorulen.add(d['kart']); pg.wait_for_timeout(700)
                        pg.screenshot(path=os.path.join(CIKTI, f'b{sid:02d}_{len(gorulen):03d}.jpg'), type='jpeg', quality=80); kartlar.append(d['kart'])
                    pg.evaluate(KAPAT); continue
                if d.get('bitti') or tur > 45: break
            pg.evaluate("(sid)=>{const b=window.__game.scene.getScene('Battle'), h=window.__game.scene.getScene('Hud'); h.tut&&h.endTut(); if(!b.ended){b.ended=true; b.setSpeed(1); h.endSequence({victory:true,stars:3,hpPct:100,stageId:sid,rapor:{puan:1000,zMax:5}});}}", sid)
            for tur in range(14):
                pg.wait_for_timeout(700)
                if tur in (9, 13): pg.screenshot(path=os.path.join(CIKTI, f'b{sid:02d}_sonuc{tur}.jpg'), type='jpeg', quality=80)
                d = pg.evaluate(ADIM)
                if d.get('kart') and d['kart'].startswith('pencere'):
                    if d['kart'] not in gorulen:
                        gorulen.add(d['kart']); pg.screenshot(path=os.path.join(CIKTI, f'b{sid:02d}_{len(gorulen):03d}.jpg'), type='jpeg', quality=80); kartlar.append(d['kart'])
                    pg.evaluate(KAPAT)
            eksik = sorted({k for k in pg.evaluate("()=>window.__eksikDoku||[]") if not (len(k) == 36 and k.count("-") == 4)})  # UUID: yükleyicinin geçici anahtarı
            panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
            rapor.append({'bolum': sid, 'kart': kartlar, 'eksik': eksik, 'hata': hata[:3] + panel})
            print(sid, 'kart', len(kartlar), 'eksik', eksik[:6], (hata[:2] + panel) or '', flush=True); hata.clear()
            json.dump(rapor, open(os.path.join(CIKTI, 'rapor.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        br.close()
    srv.shutdown()

if __name__ == '__main__': main()
