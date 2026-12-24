"""N22: cihaz profillerinde tek koşu ölçüm (açılış -> DEVAM -> harita -> bölüm savaşı -> haritaya dönüş).
kullanım (depo kökünden): python araclar/cihaz_matris.py [profil ...] [--bolum 32] [--sn 25]
DİKKAT: masaüstü Chrome'da BENZETİMdir: ekran boyu/yoğunluğu ve CPU yavaşlatma taklit edilir; telefonun GPU'su, belleği ve ısınması edilmez.
CPU çarpanları varsayımdır; gerçek karar gerçek telefondadır. Doku belleği kartın desteklediği sıkıştırmaya göre değişir."""
import functools, http.server, json, os, sys, threading, time
from playwright.sync_api import sync_playwright

# ad: (en, boy, yoğunluk, CPU yavaşlatma)
PROFIL = {
    'iphone_se':  (667, 375, 2.0, 2),
    'iphone_8':   (667, 375, 2.0, 3),
    'iphone_14':  (844, 390, 3.0, 1),
    'galaxy_a':   (915, 412, 2.625, 4),
    'galaxy_j':   (640, 360, 2.0, 6),
}

KAYIT = {"version": 1, "lang": "tr", "identity": "commander", "kingdom": "Kuzeyhan", "hero": "aldric", "ilkKahraman": "aldric",
         "katilan": ["aldric", "sarya", "velmora", "thorgar"], "bestStars": {str(i): 3 for i in range(1, 33)},
         "tutorialDone": {k: True for k in ["basics", "burn", "combo", "spell", "hero", "mine", "flying", "branch", "rally", "fusion"]},
         "introDone": True, "mapSeen": 40, "rehber": {k: 1 for k in ["ilk", "z1", "z2", "z3", "z4", "z5", "z6", "z7", "z8", "z9", "hz", "el"]},
         "sefer": 2, "yildiz3": 1, "seenTowers": [], "perdeGor": {str(i): 1 for i in range(1, 9)}}

BELLEK = """()=>{let t=0; const L=window.__game.textures.list; for(const k in L){ if(k.startsWith('__')) continue; for(const s of L[k].source){
  const sik=s.compressionAlgorithm; t+=s.width*s.height*(sik?1:4) } } return Math.round(t/1048576)}"""
KARE = """(sn)=>new Promise(coz=>{const d=[]; let o=performance.now(); const bit=o+sn*1000; const f=(n)=>{d.push(n-o); o=n; n<bit?requestAnimationFrame(f):(d.sort((a,b)=>a-b),
  coz([d[d.length>>1],d[Math.floor(d.length*0.99)],d[d.length-1],d.length].map(Math.round)))}; requestAnimationFrame(f)})"""
HATA = "()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA')).length"
HARITA = "window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()"
SAVAS = "(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"


class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def olc(br, adres, ad, bolum, sn):
    en, boy, yog, cpu = PROFIL[ad]
    ctx = br.new_context(viewport={'width': en, 'height': boy}, device_scale_factor=yog, has_touch=True, is_mobile=True, service_workers='block')
    pg = ctx.new_page()
    hata = []
    pg.on('pageerror', lambda e: hata.append('pageerror ' + str(e)[:120]))
    pg.on('console', lambda m: m.type == 'error' and hata.append('console ' + m.text[:120]))
    pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(KAYIT)))
    ctx.new_cdp_session(pg).send('Emulation.setCPUThrottlingRate', {'rate': cpu})
    r = {'profil': ad}
    bekle = lambda kosul: pg.wait_for_function(kosul, timeout=240000)
    try:
        t = time.time()
        pg.goto(adres)
        bekle("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true")
        r['menu_sn'] = round(time.time() - t, 1)
        t = time.time()
        pg.evaluate("()=>window.__game.scene.getScene('Opening').goMenu()")
        bekle(HARITA)
        r['harita_sn'] = round(time.time() - t, 1)
        bekle('ARKA.hazir')
        pg.wait_for_timeout(3000)
        r['harita_MB'] = pg.evaluate(BELLEK)
        t = time.time()
        pg.evaluate("(sid)=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid})}", bolum)
        bekle(SAVAS)
        r['savas_yukleme_sn'] = round(time.time() - t, 1)
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.gold=99999; b.canCallWave() && b.startNextWave()}")
        r['kare_ms_p50_p99_enuzun_adet'] = pg.evaluate(KARE, sn)
        r['savas_MB'] = pg.evaluate(BELLEK)
        pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key)); g.scene.start('Map')}")
        bekle(HARITA)
    except Exception as e:
        r['KALDI'] = str(e).split('\n')[0][:160]
    r['hata_paneli'] = pg.evaluate(HATA)
    r['hata'] = hata[:5]
    ctx.close()
    return r


if __name__ == '__main__':
    arg = sys.argv[1:]
    bolum = int(arg[arg.index('--bolum') + 1]) if '--bolum' in arg else 32
    sn = int(arg[arg.index('--sn') + 1]) if '--sn' in arg else 25
    profiller = [a for a in arg if a in PROFIL] or list(PROFIL)
    kok = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    sunucu = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=kok))
    threading.Thread(target=sunucu.serve_forever, daemon=True).start()
    adres = 'http://127.0.0.1:%d/index.html' % sunucu.server_port
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for ad in profiller:
            print(json.dumps(olc(br, adres, ad, bolum, sn), ensure_ascii=False), flush=True)
        br.close()
    sunucu.shutdown()
