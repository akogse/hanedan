"""30 Ara: iPhone'daki motorla (WebKit, Metal) dokunus basina kare boslugu ve hangi tarayici cagrisinin tuttugu. macOS Actions'ta calisir.
python -u araclar/webkit_olc.py http://127.0.0.1:8904/index.html"""
import json, sys, time
from playwright.sync_api import sync_playwright
URL = sys.argv[1]
SAR = r"""
(()=>{const O=window.__o={};const now=()=>performance.now();
const w=(p,k,ad)=>{let d;try{d=Object.getOwnPropertyDescriptor(p,k)}catch(e){return} if(!d||typeof d.value!=='function')return;const f=d.value;p[k]=function(){const t=now();try{return f.apply(this,arguments)}finally{const s=now()-t;const q=O[ad+'.'+k]??=[0,0,0];q[0]++;q[1]+=s;if(s>q[2])q[2]=s}}};
const hep=(p,ad)=>{for(const k of Object.getOwnPropertyNames(p))if(k!=='constructor')w(p,k,ad)};
hep(CanvasRenderingContext2D.prototype,'2d');hep(WebGLRenderingContext.prototype,'gl');window.WebGL2RenderingContext&&hep(WebGL2RenderingContext.prototype,'gl2');
w(HTMLCanvasElement.prototype,'getContext','canvas');w(HTMLCanvasElement.prototype,'toDataURL','canvas');w(Storage.prototype,'setItem','ls');w(JSON,'stringify','json');w(JSON,'parse','json');
for(const C of ['BaseAudioContext','AudioContext','AudioNode','AudioBufferSourceNode','AudioScheduledSourceNode','AudioParam'])window[C]&&hep(window[C].prototype,'ses');
w(HTMLMediaElement.prototype,'play','medya');w(HTMLMediaElement.prototype,'load','medya');w(Document.prototype,'createElement','dom');
const el=EventTarget.prototype.addEventListener;window.__ev=0;
window.__g=[];let s=now();const k=()=>{const t=now();window.__g.push(t-s);s=t;requestAnimationFrame(k)};requestAnimationFrame(k);
window.__sifir=()=>{for(const a in O)delete O[a];window.__g=[];};
window.__rapor=()=>({kare:window.__g.length,bos:[...window.__g].sort((a,b)=>b-a).slice(0,6).map(Math.round),cagri:Object.entries(O).filter(e=>e[1][1]>1).sort((a,b)=>b[1][1]-a[1][1]).slice(0,14).map(([k,v])=>k+' '+v[0]+'x '+Math.round(v[1])+'ms max'+Math.round(v[2]))});
})()"""
B = "window.__game.scene.getScene('Battle')"
with sync_playwright() as p:
    br = p.webkit.launch(headless=False)
    ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=3, service_workers='block')
    pg = ctx.new_page(); pg.set_default_timeout(240000); hata = []
    pg.on('pageerror', lambda e: hata.append(str(getattr(e,'stack',e))[:900])); pg.add_init_script(SAR)
    t0 = time.time(); pg.goto(URL, wait_until='commit', timeout=240000)
    print('GPU', pg.evaluate("()=>{const g=document.createElement('canvas').getContext('webgl');const e=g.getExtension('WEBGL_debug_renderer_info');return [navigator.userAgent,e&&g.getParameter(e.UNMASKED_RENDERER_WEBGL)]}"), flush=True)
    for _ in range(300):
        if pg.evaluate("()=>{try{return !!window.__game&&window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')}catch(e){return false}}"): break
        pg.wait_for_timeout(1000)
    print('acilis sn', round(time.time() - t0), pg.evaluate("()=>window.__rapor()"), flush=True)
    pg.evaluate("()=>window.__sifir()"); t0 = time.time()
    pg.evaluate("""()=>{const s=P();s.hesapSoruldu=1;s.takvim={gun:1,son:gunTarih()};s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1};s.perdeGor={1:1,2:1};s.seenTowers=Object.keys(oe);j();seferKur();const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Battle',{stageId:1})}""")
    for _ in range(120):
        if pg.evaluate("()=>{const b=%s;return !!(b&&b.sys.isActive()&&b.paths)}" % B): break
        pg.wait_for_timeout(500)
    print('savas acilis sn', round(time.time() - t0, 1), json.dumps(pg.evaluate("()=>window.__rapor()"), ensure_ascii=False), flush=True)
    pg.evaluate("()=>window.__sifir()"); pg.wait_for_timeout(8000)
    print('SAVAS BOS 8 sn', json.dumps(pg.evaluate("()=>window.__rapor()"), ensure_ascii=False), flush=True)
    pg.evaluate("()=>{%s.gold=99999}" % B)
    def yer(js): return pg.evaluate("()=>{const g=window.__game,r=g.canvas.getBoundingClientRect(),b=%s,c=b.cameras.main;const q=(%s);const x=q.d?q.x:(q.x-c.worldView.x)*c.zoom+c.x,y=q.d?q.y:(q.y-c.worldView.y)*c.zoom+c.y;return [r.left+x*r.width/g.scale.width,r.top+y*r.height/g.scale.height]}" % (B, js))
    def dokun(ad, x, y, bek=2500):
        pg.evaluate("()=>window.__sifir()"); t = time.time(); pg.mouse.move(x, y); pg.mouse.down(); pg.wait_for_timeout(60); pg.mouse.up(); pg.wait_for_timeout(bek)
        print('DOKUN', ad, json.dumps(pg.evaluate("()=>window.__rapor()"), ensure_ascii=False), flush=True)
    for tur in range(2):
        for i in (0, 2, 4):
            x, y = yer('b.stage.buildSpots[%d]' % i); dokun('yuva%d tur%d' % (i, tur), x, y)
        dokun('bos zemin', 466, 420)
    pg.screenshot(path='webkit1.png')
    pg.evaluate("()=>{const b=%s;['archer','barracks','archer'].forEach((t,i)=>b.build(i,t))}" % B); pg.wait_for_timeout(5000)
    for i in (0, 1, 0): x, y = yer('b.stage.buildSpots[%d]' % i); dokun('kule%d' % i, x, y)
    pg.evaluate("()=>window.__sifir()"); pg.evaluate("()=>%s.startNextWave()" % B); pg.wait_for_timeout(15000)
    print('DALGA 15 sn', json.dumps(pg.evaluate("()=>window.__rapor()"), ensure_ascii=False), flush=True)
    pg.screenshot(path='webkit2.png'); pg.evaluate("()=>window.__sifir()")
    pg.evaluate("()=>{const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"); pg.wait_for_timeout(9000)
    print('HARITA', json.dumps(pg.evaluate("()=>window.__rapor()"), ensure_ascii=False), flush=True)
    for ad, x, y in (('ordu', 246, 372), ('kapat', 900, 30), ('pazar', 100, 372), ('kapat', 900, 30)): dokun(ad, x, y, 4000)
    pg.screenshot(path='webkit3.png'); print('UZUN', json.dumps(pg.evaluate("()=>YUK.uzun"), ensure_ascii=False)); print('HATA', hata[:5]); br.close()
