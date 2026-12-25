"""N385: haritaya dönüş ve haritada gezinmede uzun karenin kökü. Playwright YOK, CDP Network YOK.
Chrome doğrudan başlatılır; oyunu sayfaya eklenen sürücü oynatır (savaş aç -> Harita'ya dön -> bekle -> haritayı sürükle).
Sayfa içi ölçüm: kare aralığı + o aralıkta çalışanlar (doku yükleme, shader, video, kayıt yazma, sahne preload/create, oyun adımı,
LoAF betik dökümü, heap düşüşü=GC). --cpu 4 yalnız Emulation.setCPUThrottlingRate için DevTools soketine bağlanır (başka alan açılmaz).
--iz sn: Chrome'un kendi açılış izi (--trace-startup); uzun kareler izde 'uzun:' işaretiyle bulunur (araclar/n376_iz.py).
Kullanım: python -X utf8 araclar/n376_takilma.py --cikti d.json [--kok klasor] [--tur 45] [--cpu 1] [--iz 0] [--kilit dosya sahip]"""
import argparse, base64, functools, http.server, json, os, shutil, socket, struct, subprocess, sys, tempfile, threading, time, urllib.request
BURA = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser(); ap.add_argument('--cikti', required=True); ap.add_argument('--kok', default=os.path.dirname(BURA)); ap.add_argument('--tur', type=int, default=45)
ap.add_argument('--cpu', type=int, default=1); ap.add_argument('--iz', type=int, default=0); ap.add_argument('--kilit', nargs=2); A = ap.parse_args()
kod = open(os.path.join(BURA, 'n376_uzun.py'), encoding='utf-8').read(); ns = {}
exec(kod[kod.index('KAYIT = '):kod.index('# ------------------------------------------------------------ sayfa')], ns)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

BAS = r"""<script>(()=>{localStorage.setItem('hanedan-kusatmasi-save-v1',@KAYIT@);
 if(navigator.serviceWorker) navigator.serviceWorker.register=()=>Promise.reject(new Error('olcum'));
 const O=window.__olay=[]; const now=()=>performance.now();
 const yaz=(ad,t0,d,ek)=>{O.push([ad,+t0.toFixed(1),+d.toFixed(1),ek||'']); if(O.length>60000) O.splice(0,20000);};
 window.__yaz=yaz;
 const sar=(o,ad,etiket,esik,ek)=>{const f=o&&o[ad]; if(!f) return; o[ad]=function(...a){const t=now(); const r=f.apply(this,a); const d=now()-t; if(d>=esik) yaz(etiket,t,d,ek?ek.call(this,a,r):''); return r;};};
 const boy=(a)=>{const s=a[a.length-1]; if(s&&s.width) return s.width+'x'+s.height+(s.src?' '+String(s.src).slice(-40):' '+(s.constructor?.name||'')); const w=a.filter(x=>typeof x==='number'&&x>16&&x<=16384); return w.slice(0,2).join('x');};
 for(const P of [window.WebGLRenderingContext&&WebGLRenderingContext.prototype, window.WebGL2RenderingContext&&WebGL2RenderingContext.prototype]){
   sar(P,'texImage2D','gpu.texImage2D',1,boy); sar(P,'texSubImage2D','gpu.texSubImage2D',1,boy); sar(P,'compressedTexImage2D','gpu.compressedTex',1,boy);
   sar(P,'generateMipmap','gpu.mipmap',1); sar(P,'linkProgram','gpu.linkProgram',1); sar(P,'getProgramParameter','gpu.programBekle',1); sar(P,'readPixels','gpu.readPixels',1); sar(P,'getError','gpu.getError',2);
 }
 sar(Storage.prototype,'setItem','kayit.yaz',0,(a)=>a[0]+' '+String(a[1]).length);
 sar(JSON,'stringify','json.stringify',2); sar(JSON,'parse','json.parse',2);
 sar(CanvasRenderingContext2D.prototype,'getImageData','2d.getImageData',2); sar(CanvasRenderingContext2D.prototype,'drawImage','2d.drawImage',4,boy);
 sar(HTMLCanvasElement.prototype,'toDataURL','2d.toDataURL',1);
 const M=HTMLMediaElement.prototype, gorulen=new WeakSet();
 const izle=(v)=>{if(gorulen.has(v))return; gorulen.add(v); for(const e of ['loadstart','loadedmetadata','canplay','playing','waiting','stalled','seeked']) v.addEventListener(e,()=>yaz('video.'+e,now(),0,String(v.currentSrc||v.src).slice(-36)+' '+v.videoWidth+'x'+v.videoHeight));};
 sar(M,'play','video.play()',0,function(){izle(this); return String(this.currentSrc||this.src).slice(-36);}); sar(M,'load','video.load()',0,function(){izle(this); return '';}); sar(M,'pause','video.pause()',1);
 const cib=window.createImageBitmap; window.createImageBitmap=function(...a){const t=now(); return cib.apply(this,a).then(r=>{yaz('cozme.imageBitmap',t,now()-t,r.width+'x'+r.height); return r;});};
 const AC=window.BaseAudioContext&&BaseAudioContext.prototype; if(AC){const d=AC.decodeAudioData; AC.decodeAudioData=function(...a){const t=now(); yaz('ses.decodeBasla',t,0,''); return d.apply(this,a);};}
 try{ new PerformanceObserver(l=>{for(const e of l.getEntries()) yaz('loaf',e.startTime,e.duration,JSON.stringify({blok:Math.round(e.blockingDuration),cizim:e.renderStart?Math.round(e.startTime+e.duration-e.renderStart):0,betik:(e.scripts||[]).map(s=>[Math.round(s.duration),s.invokerType,String(s.invoker).slice(0,60),s.sourceFunctionName,s.sourceCharPosition,Math.round(s.forcedStyleAndLayoutDuration)])}));}).observe({type:'long-animation-frame',buffered:true}); }catch(e){}
 const E=window.__hata=[]; addEventListener('error',e=>E.push(String(e.message))); addEventListener('unhandledrejection',e=>E.push(String(e.reason)));
})()</script>"""

SURUCU = r"""<script>(async()=>{const P_=(m)=>fetch('/ilerle',{method:'POST',body:JSON.stringify(m)});
 const uyu=(ms)=>new Promise(r=>setTimeout(r,ms)); const now=()=>performance.now(), O=window.__olay, yaz=window.__yaz;
 const bekle=async(f,ne,sn=300)=>{const t=Date.now(); for(;;){ try{ if(f()) return; }catch(e){} if(Date.now()-t>sn*1000) throw new Error('beklenen gelmedi: '+ne); await uyu(50);} };
 try{
  await bekle(()=>window.__game.scene.getScene('Opening').waiting===true,'acilis');
  const g=window.__game; Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();};
  for(const [ad,s] of [['Map',g.scene.getScene('Map')],['Battle',g.scene.getScene('Battle')]]){ const P=Object.getPrototypeOf(s);
    for(const f of ['preload','create','drawWorld','dunyaOlcekle','drawAmbient','drawTopBar','drawBottomBar','revealNewStage','kilitKontrol','vakaTomari','rehberKontrol','katilimKontrol','muhurKontrol']){ const o=P[f]; if(!o) continue;
      P[f]=function(...a){const t=now(); const r=o.apply(this,a); yaz('sahne.'+ad+'.'+f,t,now()-t,''); return r;}; } }
  const kareler=[]; let son=now(), heap=performance.memory.usedJSHeapSize, evre='acilis';
  const kare=(t)=>{const d=t-son; const h=performance.memory.usedJSHeapSize; if(h<heap-2e6) yaz('gc.heapDustu',son,d,((heap-h)/1048576).toFixed(1)+'MB'); heap=h; if(d>33.4){kareler.push([+son.toFixed(1),+d.toFixed(1),evre]); if(d>50) performance.mark('uzun:'+Math.round(d)+':'+evre);} son=t; requestAnimationFrame(kare);}; requestAnimationFrame(kare);
  const cb=g.loop.callback; g.loop.callback=function(a,b){const t=now(); const r=cb.call(this,a,b); const d=now()-t; if(d>=8) yaz('oyun.adim',t,d,''); return r;};
  const harita=()=>g.scene.isActive('Map')&&!g.scene.getScene('Map').load.isLoading();
  g.scene.getScene('Opening').goMenu(); await bekle(harita,'harita'); await bekle(()=>ARKA.hazir,'arka'); await uyu(6000);
  const fare=(tip,x,y)=>{const c=g.canvas, r=c.getBoundingClientRect(); (tip==='mouseup'?window:c).dispatchEvent(new MouseEvent(tip,{clientX:r.left+x,clientY:r.top+y,button:0,buttons:tip==='mouseup'?0:1,bubbles:true}));};
  const surukle=async(x0,x1,y,ms)=>{fare('mousedown',x0,y); const t=now(); for(;;){const q=Math.min(1,(now()-t)/ms); fare('mousemove',x0+(x1-x0)*q,y); if(q>=1)break; await new Promise(r=>requestAnimationFrame(r));} fare('mouseup',x1,y);};
  const SIRA=[1,2,3,8,99,4,16,199,5,19,24,6,28,32,7];
  await P_({tur:0,kareler:kareler.splice(0),olay:O.splice(0)});
  for(let i=1;i<=@TUR@;i++){
    const sid=SIRA[(i-1)%SIRA.length];
    evre='yukle'; g.scene.getScenes(true).find(x=>x.scene.key!=='Arka'&&x.scene.key!=='Hud').scene.start('Battle',{stageId:sid});
    await bekle(()=>{const b=g.scene.getScene('Battle'); return g.scene.isActive('Battle')&&b.stage&&b.stage.id===sid&&b.waves&&!b.load.isLoading()},'savas '+sid);
    evre='savas'; await uyu(1500); const b=g.scene.getScene('Battle'); b.gold=99999; b.canCallWave()&&b.startNextWave(); await uyu(3000);
    kareler.splice(0); O.splice(0);
    const t0=now(); evre='donus'; yaz('isaret.donusBasla',t0,0,''); b.scene.start('Map'); await bekle(harita,'donus'); const t1=now(); yaz('isaret.haritaHazir',t1,0,'');
    evre='harita'; await uyu(4000);
    evre='gezinme'; const m=g.scene.getScene('Map'), s0=m.scroll; const W=innerWidth, H=innerHeight*0.45; let oynadi=0;
    for(const [a,z] of [[0.75,0.2],[0.75,0.2],[0.2,0.8],[0.2,0.8],[0.6,0.35]]){ await surukle(W*a,W*z,H,500); oynadi=Math.max(oynadi,Math.abs(m.scroll-s0)); await uyu(700); }
    const d_=document.getElementById('hataKutu');
    await P_({tur:i,sid,donus_ms:Math.round(t1-t0),t0,t1,kaydirma:Math.round(oynadi),kareler:kareler.splice(0),olay:O.splice(0),hata:window.__hata.splice(0),panel:d_?d_.textContent:''});
  }
  await P_({bitti:1});
 }catch(e){ await P_({bitti:1,kaldi:String(e&&e.stack||e)}); }
})()</script>"""

sonuc, bitti, profil = [], threading.Event(), tempfile.mkdtemp(prefix='n376_takilma_')
def tazele():
    if A.kilit:
        try:
            if open(A.kilit[0]).read().split()[0] == A.kilit[1]: open(A.kilit[0], 'w').write(f'{A.kilit[1]} {int(time.time())}\n')
        except Exception: pass

class S(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def handle(self):
        try: super().handle()
        except (ConnectionError, OSError): pass
    def do_GET(self):
        if self.path.split('?')[0] == '/oyun.html':
            h = open(os.path.join(A.kok, 'index.html'), encoding='utf-8').read()
            i = h.index('<head>') + 6
            h = h[:i] + BAS.replace('@KAYIT@', json.dumps(json.dumps(ns['KAYIT']))) + h[i:]
            j = h.rfind('</body>'); ek = SURUCU.replace('@TUR@', str(A.tur))
            g = (h[:j] + ek + h[j:]).encode('utf-8')
            self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(g))); self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(g); return
        return super().do_GET()
    def do_POST(self):
        m = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        self.send_response(204); self.end_headers()
        if 'tur' in m:
            sonuc.append(m); tazele()
            if m['tur']:
                uz = [(k[1], k[2]) for k in m['kareler'] if k[1] > 50]
                print(m['tur'], 'b', m['sid'], 'donus_ms', m['donus_ms'], 'kaydirma', m['kaydirma'], 'uzun', uz, (m.get('panel') or ''), m.get('hata') or '', flush=True)
            json.dump(sonuc, open(A.cikti, 'w', encoding='utf-8'), ensure_ascii=False)
        if m.get('bitti'):
            if m.get('kaldi'): print('KALDI', m['kaldi'], flush=True)
            bitti.set()

def ws_gonder(url, mesajlar):
    """En küçük WebSocket istemcisi; soket açık tutulur (CPU yavaşlatma oturuma bağlıdır)."""
    host, yol = url[5:].split('/', 1); h, p = host.split(':')
    s = socket.create_connection((h, int(p)), timeout=30)
    s.sendall((f'GET /{yol} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
    assert b' 101 ' in s.recv(4096)
    for m in mesajlar:
        v = json.dumps(m).encode(); mk = os.urandom(4)
        bas = bytes([0x81, 0x80 | len(v)]) if len(v) < 126 else bytes([0x81, 0xfe]) + struct.pack('>H', len(v))
        s.sendall(bas + mk + bytes(b ^ mk[i % 4] for i, b in enumerate(v)))
        print('devtools yanit', s.recv(4096)[2:120], flush=True)
    return s

srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(S, directory=A.kok)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
adres = f'http://127.0.0.1:{srv.server_address[1]}/oyun.html'
arg = [CHROME, '--headless=new', f'--user-data-dir={profil}', '--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-gpu-rasterization',
       '--enable-precise-memory-info', '--window-size=932,430', '--force-device-scale-factor=2', '--no-first-run', '--mute-audio',
       '--disable-background-networking', '--disable-component-update', '--disable-extensions', '--autoplay-policy=no-user-gesture-required', '--remote-debugging-port=0']
if A.iz:
    arg += ['--trace-startup=toplevel,devtools.timeline,v8,disabled-by-default-v8.gc,blink,blink.user_timing,cc,gpu,media,loading', f'--trace-startup-duration={A.iz}',
            f'--trace-startup-file={os.path.abspath(A.cikti)}.iz.json', '--trace-startup-format=json']
arg.append('about:blank')
pr = subprocess.Popen(arg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    pf = os.path.join(profil, 'DevToolsActivePort')
    for _ in range(300):
        if os.path.exists(pf) and open(pf).read().strip(): break
        time.sleep(0.1)
    port = open(pf).read().split()[0]
    sayfa = next(t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list')) if t['type'] == 'page')
    ws = ws_gonder(sayfa['webSocketDebuggerUrl'], ([{'id': 1, 'method': 'Emulation.setCPUThrottlingRate', 'params': {'rate': A.cpu}}] if A.cpu > 1 else []) + [{'id': 2, 'method': 'Page.navigate', 'params': {'url': adres}}])
    if not bitti.wait(timeout=300 + A.tur * 90 * A.cpu): print('ZAMAN ASIMI', flush=True)
    if A.iz:
        iz = os.path.abspath(A.cikti) + '.iz.json'
        t = time.time()
        while time.time() - t < A.iz + 60 and not os.path.exists(iz): time.sleep(5); tazele()
        time.sleep(15)
finally:
    subprocess.run(['taskkill', '/PID', str(pr.pid), '/T', '/F'], capture_output=True)   # yalniz kendi baslattigim surec agaci
    time.sleep(2); shutil.rmtree(profil, ignore_errors=True)
print('TAKILMA BITTI tur', len(sonuc) - 1, 'cpu', A.cpu)
