# N176-d: doku başına EKRANDAKİ EN BÜYÜK GÖSTERİM ölçeği (iç tuval pikseli / doku karesi pikseli). dogrusal.py akışı (32 bölüm) boyunca her 120 ms'de
# görünen her görsel nesnenin dünya ölçeği (kapsayıcılar + kamera yakınlaştırması) okunur, doku anahtarı başına en büyüğü tutulur.
# Kullanım (depo kökünden, 3 parça paralel): AD=1-11 python araclar/doku_olcek.py chromium tr 1-11 ...; sonra olcek_birlestir (boyut.md tablosu).
# Çıktı: $CIKTI/<AD>/olc.json  {anahtar: {r, fw, fh, n, tip}}   r < 1: doku ekranda gösterilenden büyük (küçültülebilir).
# N99: sıfır kayıtla 1→32 doğrusal oyun; her kart/pencere/öğretici adımında görüntü ve eksik doku (__MISSING) denetimi.
# Kullanım: python araclar/dogrusal.py [chromium|webkit] [tr|en] [ilk-son]
import os, sys, threading, functools, http.server, socketserver, json, base64
import numpy as np, cv2
from playwright.sync_api import sync_playwright

KOK = os.path.join(os.getcwd(), os.environ.get('SUNUM', '.'))  # depo kökünden çalıştırılır
MOTOR = sys.argv[1] if len(sys.argv) > 1 else 'chromium'
DIL = sys.argv[2] if len(sys.argv) > 2 else 'tr'
ILK, SON = map(int, (sys.argv[3] if len(sys.argv) > 3 else '1-32').split('-'))
CIKTI = os.path.join(os.getcwd(), os.environ.get('CIKTI', 'cikti_olcek'), os.environ.get('AD', 'x'))
ISTEK = set()
OLC = r"""(() => { window.__olc = {};
 const kaydet = (o, sc) => { const tx = o.texture, fr = o.frame; if (!tx || !fr || !o.visible || o.alpha < 0.05) return; const k = tx.key; if (k.startsWith('__') || k.length === 36) return;
   let m; try { m = o.getWorldTransformMatrix(); } catch (e) { return; }
   const z = sc.cameras.main.zoom || 1, sx = Math.hypot(m.a, m.b) * z, sy = Math.hypot(m.c, m.d) * z;
   const fw = fr.realWidth || fr.width, fh = fr.realHeight || fr.height; const r = Math.max(sx, sy);
   const e = window.__olc[k] ||= { r: 0, fw, fh, n: 0, tip: o.type }; e.n++; if (r > e.r) e.r = r; };
 const gez = (o, sc) => { if (o.list) o.list.forEach((c) => gez(c, sc)); else if (o.texture) kaydet(o, sc); };
 setInterval(() => { const g = window.__game; if (!g || !g.scene) return; for (const sc of g.scene.getScenes(true)) { if (sc.scene.key === 'Arka') continue; try { sc.children.list.forEach((o) => gez(o, sc)); } catch (e) {} } }, 120); })()"""


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True

# H0/N101: oyun boyunca her karede arayüz nesneleri izlenir (titreme, sıçrama, geçişsiz belirme, 100 ms üstü donma)
IZLE = r"""(() => {
  window.__olay = []; const iz = new Map(), ids = new WeakMap(); let say = 0, once = 0, kare = 0;
  const ek = (tur, ad, ek2) => { if (window.__olay.length < 400) window.__olay.push([tur, ad, ek2]); };
  const f = (t) => {
    requestAnimationFrame(f);
    const g = window.__game; if (!g?.scene) return; kare++;
    if (once && t - once > 100) ek('donma', g.scene.getScenes(true).map((x) => x.scene.key).join('+'), Math.round(t - once));
    once = t;
    const gor = new Set();
    for (const sc of g.scene.getScenes(true)) {
      if (!['Hud', 'Map', 'Intro', 'Opening'].includes(sc.scene.key)) continue;
      const gez = (o, a, d) => {
        if (!o.visible) return; const al = a * (o.alpha ?? 1); if (al < 0.05) return;
        const anahtar = o.texture?.key ?? '';
        if (o.getWorldTransformMatrix && o.type !== 'Zone' && o.type !== 'Arc' && !/duman|parcacik|kivilcim|yaprak|kar_/.test(anahtar)) {
          let id = ids.get(o); if (!id) ids.set(o, (id = ++say));
          gor.add(id);
          const m = o.getWorldTransformMatrix(), w = (o.width || 0) * Math.hypot(m.a, m.b);
          const ad = sc.scene.key + ' ' + o.type + ' ' + (o.type === 'Text' ? String(o.text).slice(0, 20) : anahtar);
          let z = iz.get(id);
          if (!z) { iz.set(id, (z = { s: [], ad, w, al })); if (w > 300 && al > 0.9 && d < 2 && kare > 5 && m.ty > 0 && m.ty < 1080) ek('ani_belirme', ad, Math.round(w)); }
          z.s.push([m.tx, m.ty, w, kare]); if (z.s.length > 8) z.s.shift(); z.w = w; z.al = al;
          if (z.s.length === 8) for (let e = 0; e < (o.type === 'Text' ? 2 : 3); e++) {  // sayaç yazısının eni değişir: kusur değil
            const v = z.s.map((q) => q[e]), fark = v.slice(1).map((x, i) => x - v[i]);
            const isaret = fark.filter((x) => Math.abs(x) > 1).map(Math.sign);
            const don = isaret.slice(1).filter((x, i) => x !== isaret[i]).length;
            if (don >= 3 && !z['t' + e]) { z['t' + e] = 1; ek('titreme', ad, 'xyw'[e] + ':' + Math.round(Math.max(...v) - Math.min(...v))); }
            if (Math.abs(fark[3]) > 12 && Math.abs(fark[2]) < 0.5 && Math.abs(fark[4]) < 0.5 && !z['s' + e]) { z['s' + e] = 1; ek('sicrama', ad, 'xyw'[e] + ':' + Math.round(fark[3])); }
          }
        }
        if (o.type === 'Container') o.list.forEach((c) => gez(c, al, d + 1));
      };
      sc.children.list.forEach((o) => gez(o, 1, 0));
    }
    for (const [id, z] of iz) if (!gor.has(id)) { const sy = z.s[z.s.length - 1]?.[1] ?? 0; if (sy > 0 && sy < 1080 && z.w > 300 && z.al > 0.9 && g.scene.isActive(z.ad.split(' ')[0])) ek('ani_kaybolma', z.ad, Math.round(z.w)); iz.delete(id); }
  };
  requestAnimationFrame(f);
})()"""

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
        pg.on('request', lambda r: ISTEK.add(r.url.split('127.0.0.1:')[-1].split('/',1)[-1])); pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        konsol = []  # T10
        pg.on('console', lambda m: m.type in ('error', 'warning') and konsol.append(m.type + ': ' + m.text[:200]))
        pg.on('response', lambda r: r.status >= 400 and konsol.append(f'{r.status} {r.url[-60:]}'))
        pg.on('requestfailed', lambda r: konsol.append(f'yuklenemedi {r.failure} {r.url[:90]}'))
        pg.add_init_script(IZLE); pg.add_init_script(OLC)
        # T1/T3: boş (tek renk) kare — yalnız Chromium ekran yayını
        bos = []
        if MOTOR == 'chromium':
            cdp = ctx.new_cdp_session(pg)
            def kare(k):
                g = cv2.imdecode(np.frombuffer(base64.b64decode(k['data']), np.uint8), cv2.IMREAD_GRAYSCALE)
                if g.std() < 5:
                    ad = f'bos_{len(bos):03d}.jpg'; bos.append([round(float(g.mean())), ad])
                    if len(bos) <= 40: open(os.path.join(CIKTI, ad), 'wb').write(base64.b64decode(k['data']))
                try: cdp.send('Page.screencastFrameAck', {'sessionId': k['sessionId']})
                except Exception: pass
            cdp.on('Page.screencastFrame', kare)
            cdp.send('Page.startScreencast', {'format': 'jpeg', 'quality': 40, 'maxWidth': 466, 'maxHeight': 215})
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
            olay = pg.evaluate("()=>window.__olay.splice(0)")
            rapor.append({'bolum': sid, 'kart': kartlar, 'eksik': eksik, 'hata': hata[:3] + panel, 'olay': olay, 'konsol': sorted(set(konsol))[:20], 'bos_kare': bos[:]})
            konsol.clear(); bos.clear() if len(bos) > 40 else None
            print(sid, 'kart', len(kartlar), 'eksik', eksik[:6], 'olay', len(olay), 'konsol', len(rapor[-1]['konsol']), 'bos', len(rapor[-1]['bos_kare']), (hata[:2] + panel) or '', flush=True); hata.clear()
            json.dump(rapor, open(os.path.join(CIKTI, 'rapor.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        json.dump(sorted(ISTEK), open(os.path.join(CIKTI,'istek.json'),'w')); json.dump(pg.evaluate('()=>window.__olc'), open(os.path.join(CIKTI,'olc.json'),'w')); br.close()
    srv.shutdown()

if __name__ == '__main__': main()
