"""N381: bellek ölçümü Playwright ve DevTools (CDP) OLMADAN. Chrome doğrudan başlatılır (headless=new), oyunu sayfaya eklenen
sürücü betiği oynatır ve her turda yerel sunucuya bildirir; süreç özel belleği işletim sisteminden okunur (yalnız kendi profil klasörlü süreçler).
  --mod oyun     : sahneler (vars. 99,199) sırayla açılır, her biri haritaya döner; tur sonunda GC + bellek, tex, heap, canlı blob
  --mod kontrol  : OYUN YOK; --liste dosyasındaki adresler her turda fetch->blob->objectURL->revoke (oyunun bir turda istediği adresler)
  --gizli        : --incognito (Playwright bağlamı gibi bellek içi önbellek); yoksa olağan profil (disk önbelleği)
Kullanım: python -X utf8 araclar/n376_yalin.py --mod oyun --tur 20 --cikti d.json [--kok klasor] [--sahneler 99,199] [--gizli] [--kilit dosya sahip]"""
import argparse, ctypes, functools, http.server, json, os, shutil, subprocess, sys, tempfile, threading, time
BURA = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser(); ap.add_argument('--mod', default='oyun'); ap.add_argument('--tur', type=int, default=20); ap.add_argument('--cikti', required=True)
ap.add_argument('--kok', default=os.path.dirname(BURA)); ap.add_argument('--sahneler', default='99,199'); ap.add_argument('--liste'); ap.add_argument('--gizli', action='store_true')
ap.add_argument('--kilit', nargs=2); ap.add_argument('--index'); A = ap.parse_args()
kod = open(os.path.join(BURA, 'n376_uzun.py'), encoding='utf-8').read()
ns = {}
exec(kod[kod.index('import argparse'):kod.index('KOK = ')], ns)
exec(kod[kod.index('KAYIT = '):kod.index('class Sessiz')], ns)
exec(kod[kod.index('class PMC'):kod.index('class MS')], ns)
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'

BAS = """<script>(()=>{localStorage.setItem('hanedan-kusatmasi-save-v1',%s);
 if(navigator.serviceWorker) navigator.serviceWorker.register=()=>Promise.reject(new Error('olcum'));
 const c=URL.createObjectURL.bind(URL), r=URL.revokeObjectURL.bind(URL), M=window.__blob=new Map();
 URL.createObjectURL=(o)=>{const u=c(o); M.set(u,o.size||0); return u;}; URL.revokeObjectURL=(u)=>{M.delete(u); r(u);};
 const U=window.__url=[]; const xo=XMLHttpRequest.prototype.open; XMLHttpRequest.prototype.open=function(m,u,...k){ if(!String(u).startsWith('blob:')&&!String(u).startsWith('data:')) U.push(String(u)); return xo.call(this,m,u,...k); };
 const E=window.__hata=[]; addEventListener('error',e=>E.push(String(e.message))); addEventListener('unhandledrejection',e=>E.push(String(e.reason)));
})()</script>""" % json.dumps(json.dumps(ns['KAYIT'])).replace('</', '<\\/')

SURUCU = """<script>(async()=>{const P_=(m)=>fetch('/ilerle',{method:'POST',body:JSON.stringify(m)});
 const uyu=(ms)=>new Promise(r=>setTimeout(r,ms));
 const bekle=async(f,ne,sn=180)=>{const t=Date.now(); for(;;){ try{ if(f()) return; }catch(e){} if(Date.now()-t>sn*1000) throw new Error('beklenen gelmedi: '+ne); await uyu(100);} };
 try{
  await bekle(()=>window.__game.scene.getScene('Opening').waiting===true,'acilis',300);
  const g=window.__game; const H=g.scene.getScene('Hud'); Object.getPrototypeOf(H).modal=function(){return Promise.resolve();};
  const harita=()=>g.scene.isActive('Map')&&!g.scene.getScene('Map').load.isLoading();
  g.scene.getScene('Opening').goMenu(); await bekle(harita,'harita',300); await bekle(()=>ARKA.hazir,'arka',300);
  const bildir=async(tur)=>{ await uyu(1500); window.gc&&(gc(),gc()); await uyu(500);
    const L=g.textures.list, d={}; for(const k in L){ if(k.startsWith('__')) continue; let b=0; for(const s of L[k].source) b+=s.width*s.height*(s.compressionAlgorithm?1:4); d[k]=b; }
    const d_=document.getElementById('hataKutu');
    await P_({tur, heap:+(performance.memory.usedJSHeapSize/1048576).toFixed(1), doku:d, blob_n:window.__blob.size, blob_mb:+([...window.__blob.values()].reduce((a,b)=>a+b,0)/1048576).toFixed(1), hata:window.__hata.splice(0), url:window.__url.splice(0), panel:d_?d_.textContent:''}); };
  await bildir(0);
  const SAHNE=%s;
  for(let i=1;i<=%d;i++){
    for(const sid of (SAHNE.tekil?[SAHNE.l[(i-1)%%SAHNE.l.length]]:SAHNE.l)){
      g.scene.getScenes(true).find(x=>x.scene.key!=='Arka'&&x.scene.key!=='Hud').scene.start('Battle',{stageId:sid});
      await bekle(()=>{const b=g.scene.getScene('Battle'); return g.scene.isActive('Battle')&&b.stage&&b.stage.id===sid&&b.waves&&!b.load.isLoading()},'savas '+sid);
      await uyu(1000); const b=g.scene.getScene('Battle'); b.gold=99999; b.canCallWave()&&b.startNextWave(); await uyu(2500);
      b.scene.start('Map'); await bekle(harita,'donus');
    }
    await bildir(i);
  }
  await P_({bitti:1});
 }catch(e){ await P_({bitti:1, kaldi:String(e&&e.stack||e)}); }
})()</script>"""

KONTROL = """<!doctype html><meta charset=utf-8><script>(async()=>{const P_=(m)=>fetch('/ilerle',{method:'POST',body:JSON.stringify(m)}); const uyu=(ms)=>new Promise(r=>setTimeout(r,ms));
 const L=%s; await uyu(3000); window.gc&&gc(); await P_({tur:0});
 for(let i=1;i<=%d;i++){ let hata=0; for(const u of L){ try{ const b=await (await fetch(u)).blob(); URL.revokeObjectURL(URL.createObjectURL(b)); }catch(e){hata++} }
   await uyu(1500); window.gc&&(gc(),gc()); await uyu(500); await P_({tur:i, istek:L.length, hata:hata}); }
 await P_({bitti:1});})()</script>"""

tek = len(A.sahneler.split(',')) > 2
sahne = json.dumps({'l': [int(x) for x in A.sahneler.split(',')], 'tekil': tek})
istekler, sonuc, bitti, profil = [], [], threading.Event(), tempfile.mkdtemp(prefix='n376_yalin_')

def bellek():
    q = ("Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | ? { $_.CommandLine -like '*@@*' } | % { $t='tarayici'; "
         "if($_.CommandLine -match '--type=([a-z-]+)'){$t=$matches[1]}; \"$($_.ProcessId) $t\" }").replace('@@', os.path.basename(profil))
    o = {}
    for l in subprocess.run(['powershell', '-NoProfile', '-c', q], capture_output=True, text=True).stdout.split('\n'):
        p = l.split()
        if len(p) != 2: continue
        b = ns['bellek'](int(p[0]))
        if b:
            ad = {'tarayici': 'tarayici', 'renderer': 'renderer', 'gpu-process': 'gpu'}.get(p[1], 'diger'); o[ad] = o.get(ad, 0) + b[0]
    return o

class S(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def handle(self):
        try: super().handle()
        except (ConnectionError, OSError): pass
    def yolla(self, govde):
        self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8'); self.send_header('Content-Length', str(len(govde))); self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(govde)
    def do_GET(self):
        yol = self.path.split('?')[0]
        if yol == '/kontrol.html':
            L = json.load(open(A.liste, encoding='utf-8'))
            return self.yolla((KONTROL % (json.dumps(L), A.tur)).encode('utf-8'))
        if yol == '/oyun.html':
            h = open(A.index or os.path.join(A.kok, 'index.html'), encoding='utf-8').read()
            i = h.index('<head>') + 6 if '<head>' in h else 0
            h = h[:i] + BAS + h[i:]
            j = h.rfind('</body>')
            ek = SURUCU % (sahne, A.tur)
            h = h[:j] + ek + h[j:] if j >= 0 else h + ek
            return self.yolla(h.encode('utf-8'))
        istekler.append(self.path)
        return super().do_GET()
    def do_POST(self):
        m = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        if 'tur' in m:
            m['surec'] = bellek()
            yeni = istekler[:]; istekler.clear(); m['adresler'] = yeni
            if 'doku' in m: m['tex_mb'] = round(sum(m['doku'].values()) / 1048576, 1); m['tex_n'] = len(m['doku'])
            sonuc.append(m)
            print(m['tur'], 'surec', m['surec'], 'tex', m.get('tex_mb'), m.get('tex_n'), 'heap', m.get('heap'), 'blob', m.get('blob_n'), m.get('blob_mb'), 'istek', len(yeni), 'xhr', len(m.get('url') or []), 'hata', m.get('hata') or '', m.get('panel') or '', flush=True)
            json.dump(sonuc, open(A.cikti, 'w', encoding='utf-8'), ensure_ascii=False)
            if A.kilit:
                try:
                    if open(A.kilit[0]).read().split()[0] == A.kilit[1]: open(A.kilit[0], 'w').write(f'{A.kilit[1]} {int(time.time())}\n')
                except Exception: pass
        if m.get('bitti'):
            if m.get('kaldi'): print('KALDI', m['kaldi'], flush=True)
            bitti.set()
        self.send_response(204); self.end_headers()

srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(S, directory=A.kok)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
arg = [CHROME, '--headless=new', f'--user-data-dir={profil}', '--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-gpu-rasterization',
       '--enable-precise-memory-info', '--js-flags=--expose-gc', '--window-size=932,430', '--force-device-scale-factor=2', '--no-first-run', '--mute-audio',
       '--disable-background-networking', '--disable-component-update', '--disable-extensions', '--autoplay-policy=no-user-gesture-required']
if A.gizli: arg.append('--incognito')
arg.append(f"http://127.0.0.1:{srv.server_address[1]}/{'oyun' if A.mod == 'oyun' else 'kontrol'}.html")
pr = subprocess.Popen(arg, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    tamam = bitti.wait(timeout=120 + A.tur * 90)
    if not tamam: print('ZAMAN ASIMI', flush=True)
finally:
    subprocess.run(['taskkill', '/PID', str(pr.pid), '/T', '/F'], capture_output=True)   # yalniz kendi baslattigim surec agaci
    time.sleep(2); shutil.rmtree(profil, ignore_errors=True)
print('YALIN BITTI', A.mod, 'gizli' if A.gizli else 'olagan', len(sonuc) - 1, 'tur')
