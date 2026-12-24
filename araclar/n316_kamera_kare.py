# N316(3): n323_kare.py kopyasi; KAMERA_QS=?kamera=1 ortam degiskeni ile kamera taslagi karesi. (orijinal) N323/N324: gercek oyundan deviceScaleFactor 3 dolu kule karesi + kale kirpmasi (tam cozunurluk, buyutme YOK). Tek tarayici, harita/ekran sirayla.
# python -X utf8 -E araclar/n323_kare.py <cikti_dizin> <on_ek> <h10t,h10d,...> [667x375,844x390,1050x450] [--ez dosya.json] [--port N]
# --ez: {"h10t":{"avlu":{"dx":..,"dy":..,"kaleG":..},"spots":[[x,y],..]}}: TABLO'yu yalniz bu oturumda degistirir (dosya yazmaz). Cikti kare.json: kamera, F, G, sinirlayici, kahraman, hata paneli.
import sys, os, json, subprocess, time, re
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
a = sys.argv[1:]; opt = {}
for o in ('--ez', '--port'):
    if o in a: i = a.index(o); opt[o] = a[i + 1]; del a[i:i + 2]
OUT, PRE, HS = a[0], a[1], a[2].split(','); SC = [tuple(map(int, s.split('x'))) for s in (a[3] if len(a) > 3 else '667x375,844x390,1050x450').split(',')]
PORT = opt.get('--port', '8843'); lib.URL = 'http://127.0.0.1:%s/index.html' % PORT + os.environ.get('KAMERA_QS', '')
KEY = {}
for h in HS: m = re.fullmatch(r'h(\d+)([td])', h); KEY[h] = 'harita_stage%d_%s' % (int(m.group(1)), {'t': 'tam', 'd': 'donus'}[m.group(2)])
EZ = json.load(open(opt['--ez'], encoding='utf-8')) if '--ez' in opt else {}
os.makedirs(OUT, exist_ok=True); jp = os.path.join(OUT, PRE + 'kare.json'); R = json.load(open(jp)) if os.path.exists(jp) else {}
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); time.sleep(1.5)
BILGI = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,k=b.castle,wv=c.worldView,z=c.zoom,cs=b.game.canvas.getBoundingClientRect(),o=cs.width/b.scale.width;
 const S=(x,y)=>[Math.round(((x-wv.x)*z)*o+cs.left),Math.round(((y-wv.y)*z)*o+cs.top)];
 return {F:[k.x,k.y],G:Math.round(k.displayWidth),log:b.n278Log,wv:[wv.x,wv.y,wv.width,wv.height],px:o*z,kale_css:[...S(k.x-k.originX*k.displayWidth,k.y-k.originY*k.displayHeight),Math.round(k.displayWidth*z*o)],kahraman:[Math.round(b.hero.x),Math.round(b.hero.y)],kahraman_css:S(b.hero.x,b.hero.y),yolSon:b.paths[0].pts.slice(-1)[0],kule:b.towers.filter(Boolean).length,yuva:b.stage.buildSpots.length,panel:[...document.querySelectorAll('*')].filter(e=>e.children.length===0&&/HATA/.test(e.textContent)&&e.offsetParent!==null&&!/SCRIPT|STYLE/.test(e.tagName)).length}}"""
try:
  with sync_playwright() as p:
    for (w, h_) in SC:
        br, pg, errs = acik(p, w, h_, 3)
        try:
            for h in HS:
                e = EZ.get(h, {})
                pg.evaluate("([k,e])=>{const t=TABLO[k]; if(e.avlu)Object.assign(t.avlu,e.avlu); if(e.spots)t.spots=e.spots.map(q=>b(q[0],q[1])); if(e.kahraman)t.kahraman=b(...e.kahraman)}", [KEY[h], e])
                sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}", KEY[h])
                savas(pg, sid); pg.wait_for_timeout(1500)
                pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])})}")
                pg.wait_for_timeout(4500)
                r = pg.evaluate(BILGI); r['hata'] = errs[:3]; R[f'{h}_{w}x{h_}'] = r
                f = os.path.join(OUT, f'{PRE}{h}_{w}x{h_}.jpg'); pg.screenshot(path=f, type='jpeg', quality=88)
                im = Image.open(f) if 'Image' in globals() else __import__('PIL.Image').Image.open(f); x, y, g = r['kale_css']
                im.crop((max(0, 3 * x - 90), max(0, 3 * y - 30), min(im.width, 3 * (x + g) + 60), min(im.height, 3 * (y + g) + 60))).save(os.path.join(OUT, f'{PRE}{h}_{w}x{h_}_kale3x.jpg'), quality=90)
                print(h, w, h_, 'G', r['G'], (r['log'] or {}).get('bagli'), 'tepeY', (r['log'] or {}).get('tepeY'), 'kahraman', r['kahraman'], 'kule', r['kule'], '/', r['yuva'], 'panel', r['panel'], errs[:2], flush=True)
                json.dump(R, open(jp, 'w'), indent=1)
        finally: br.close()
finally: srv.kill()
