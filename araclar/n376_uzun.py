"""N376 madde 3 (H10): uzun kesintisiz oyun koşusu. TEK tarayıcı, TEK sayfa, yeniden yükleme yok.
Bölüm 1..32 + Sonsuz (99) + Kızıl Ay (199), sonra 99<->199 geçişi N kez, sonra süre dolana dek tekrar turu.
Ekran kartlı headless Chrome; her örnekte JS heap, süreç özel belleği (tarayıcının kendi PID'leri), oyun nesne sayıları,
kare aralığı ve oyun adımı (CPU) süresi yazılır. Haritaya her dönüşte zorla GC sonrası "taban" örneği alınır (sızıntı eğrisi).
Kullanım: python -X utf8 araclar/n376_uzun.py <cikti_klasoru> [--sure 7200] [--savas 150] [--gecis 50] [--bolumler 1,2,..]
  [--kilit dosya sahip]  (ortak bot kilidinin zaman damgasını koşu boyunca tazeler)"""
import argparse, ctypes, ctypes.wintypes as wt, functools, http.server, json, os, subprocess, sys, threading, time
from playwright.sync_api import sync_playwright

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
ap = argparse.ArgumentParser()
ap.add_argument('cikti'); ap.add_argument('--sure', type=int, default=7200); ap.add_argument('--savas', type=int, default=150)
ap.add_argument('--gecis', type=int, default=50); ap.add_argument('--bolumler', default=','.join(map(str, list(range(1, 33)) + [99, 199])))
ap.add_argument('--kilit', nargs=2); ap.add_argument('--gecis-sn', type=int, default=6, dest='gsn')
A = ap.parse_args()
os.makedirs(A.cikti, exist_ok=True)

KAYIT = {"version": 1, "lang": "tr", "identity": "commander", "kingdom": "Kuzeyhan", "hero": "aldric", "ilkKahraman": "aldric",
         "katilan": ["aldric", "sarya", "velmora", "thorgar"], "bestStars": {str(i): 3 for i in range(1, 33)},
         "tutorialDone": {k: True for k in ["basics", "burn", "combo", "spell", "hero", "mine", "flying", "branch", "rally", "fusion"]},
         "introDone": True, "mapSeen": 40, "rehber": {k: 1 for k in ["ilk", "z1", "z2", "z3", "z4", "z5", "z6", "z7", "z8", "z9", "hz", "el"]},
         "sefer": 2, "yildiz3": 1, "seenTowers": [], "perdeGor": {str(i): 1 for i in range(1, 9)}}

# ------------------------------------------------------------ sayfa içi ölçüm ve oyuncu botu
KUR = """()=>{
 const g=window.__game, N=window.__n376={kare:[], adim:[], uzun:[], son:performance.now(), etiket:'acilis', kayip:0};
 const f=(t)=>{const d=t-N.son; N.son=t; if(d>0){N.kare.push(d); if(d>50 && N.uzun.length<200) N.uzun.push([Math.round(t), Math.round(d), N.etiket]);} requestAnimationFrame(f)}; requestAnimationFrame(f);
 const cb=g.loop.callback; g.loop.callback=function(a,b){const t0=performance.now(); const r=cb.call(this,a,b); N.adim.push(performance.now()-t0); return r;};
 const H=g.scene.getScene('Hud'); Object.getPrototypeOf(H).modal=function(){return Promise.resolve();};
 g.canvas.addEventListener('webglcontextlost',()=>N.kayip++);
 // oyuncu botu: saniyede iki karar
 const TUR=['archer','fire','barracks','frost','ballista','storm','alchemist','eagle','rune'];
 let k=0;
 window.__bot=setInterval(()=>{ try{
   if(!g.scene.isActive('Battle')) return; const b=g.scene.getScene('Battle');
   if(!b.stage||!b.stage.buildSpots||b.load.isLoading()||b.ended) return; k++;
   if(b.speed!==2) b.setSpeed(2);
   if(b.gold<2500) b.gold=4000;
   if(b.castleHp<b.castleMax*0.5) b.castleHp=b.castleMax;
   const av=b.availableTowers().filter(x=>x!=='mine' && TUR.includes(x));
   const bos=b.stage.buildSpots.map((s,i)=>i).filter(i=>!b.towers[i]);
   if(bos.length && av.length){ const x=av[k%av.length]; const c=oe[x].levels[0].cost; b.gold-=c; b.placeTower(bos[0],x,1,undefined,true); }
   else { const l=b.towers.filter(t=>t && !(t.insaT>0) && !t.birlesiyor);
     const u=l.filter(t=>t.level<3 && !t.branch); const br=l.filter(t=>t.level===3 && !t.branch && t.def.branches);
     if(u.length){ const t=u[k%u.length]; b.gold-=t.def.levels[t.level].cost; t.upgrade(); }
     else if(br.length && b.stage.id>=17){ const t=br[k%br.length]; const d=t.def.branches[k%t.def.branches.length]; if(d) t.takeBranch(d.id); } }
   if(k%4===0 && b.waves && b.canCallWave() && b.enemies.length<45) b.startNextWave();
   const h=b.hero, es=b.enemies.filter(e=>e.alive);
   if(h&&h.alive&&es.length&&k%3===0) for(let i=0;i<2;i++) if(b.spellUnlocked(i)&&!(h.spellCd[i]>0)){ const e=es[(k+i)%es.length]; b.castSpell(i,e.x,e.y); break; }
 }catch(e){ (window.__botHata??=[]).length<20 && window.__botHata.push(N.etiket+': '+e.message+' '+String(e.stack).split('\\n')[1]); } },500);
}"""

ORNEK = """()=>{
 const g=window.__game, N=window.__n376;
 const oz=(a)=>{ if(!a.length) return null; const s=a.slice().sort((x,y)=>x-y), n=s.length; let t=0,u33=0,u100=0; for(const v of s){t+=v; if(v>33.4)u33++; if(v>100)u100++;}
   return {n, ort:+(t/n).toFixed(2), p50:+s[n>>1].toFixed(2), p99:+s[Math.floor((n-1)*0.99)].toFixed(2), max:+s[n-1].toFixed(1), u33, u100}; };
 const kare=oz(N.kare), adim=oz(N.adim); N.kare=[]; N.adim=[]; const uzun=N.uzun.splice(0);
 let tex=0,texN=0; const L=g.textures.list; for(const k in L){ if(k.startsWith('__')) continue; texN++; for(const s of L[k].source) tex+=s.width*s.height*(s.compressionAlgorithm?1:4); }
 let tween=0, zaman=0, nesne=0, dinleyici=0, guncel=0;
 const say=(l)=>{let n=0; for(const o of l){n++; if(o.list&&Array.isArray(o.list)) n+=say(o.list);} return n;};
 const sahneler=[];
 for(const s of g.scene.getScenes(false)){ const st=s.sys.settings.status; if(st>=8) continue; if(st<2) continue;
   sahneler.push(s.scene.key); tween+=s.tweens.getTweens().length; zaman+=(s.time._active?.length||0); nesne+=say(s.children.list); guncel+=s.sys.updateList.length;
   for(const n of s.events.eventNames()) dinleyici+=s.events.listenerCount(n); }
 const sayE=(e)=>{let n=0; for(const k of e.eventNames()) n+=e.listenerCount(k); return n;};
 const b=g.scene.isActive('Battle')?g.scene.getScene('Battle'):null;
 const d=document.getElementById('hataKutu'), panel=d?d.textContent:''; d?.remove();
 return {kare, adim, uzun, panel, botHata:(window.__botHata||[]).splice(0), kayip:N.kayip,
   tex_mb:Math.round(tex/1048576), tex_n:texN, tween, zaman, nesne, guncel, dinleyici, oyunOlay:sayE(g.events), olcekOlay:sayE(g.scale), ses:g.sound.sounds.length,
   animasyon:g.anims.anims.size, sahneler, domN:document.getElementsByTagName('*').length,
   savas:b?{dusman:b.enemies?.length, kule:b.towers?.filter(Boolean).length, dalga:b.waves?.index, ended:!!b.ended, paused:!!b.paused}:null};
}"""

class PMC(ctypes.Structure):
    _fields_ = [('cb', wt.DWORD), ('PageFaultCount', wt.DWORD)] + [(n, ctypes.c_size_t) for n in
                ('PeakWorkingSetSize', 'WorkingSetSize', 'QuotaPeakPagedPoolUsage', 'QuotaPagedPoolUsage', 'QuotaPeakNonPagedPoolUsage',
                 'QuotaNonPagedPoolUsage', 'PagefileUsage', 'PeakPagefileUsage', 'PrivateUsage')]
k32 = ctypes.WinDLL('kernel32', use_last_error=True); psapi = ctypes.WinDLL('psapi')
k32.OpenProcess.restype = wt.HANDLE; k32.OpenProcess.argtypes = [wt.DWORD, wt.BOOL, wt.DWORD]; k32.CloseHandle.argtypes = [wt.HANDLE]
psapi.GetProcessMemoryInfo.argtypes = [wt.HANDLE, ctypes.c_void_p, wt.DWORD]
def bellek(pid):
    h = k32.OpenProcess(0x1000 | 0x0010, False, pid)
    if not h: return None
    c = PMC(); c.cb = ctypes.sizeof(c)
    ok = psapi.GetProcessMemoryInfo(h, ctypes.byref(c), c.cb); k32.CloseHandle(h)
    return (round(c.PrivateUsage / 1048576), round(c.WorkingSetSize / 1048576)) if ok else None
class MS(ctypes.Structure):
    _fields_ = [('l', wt.DWORD), ('yuk', wt.DWORD)] + [(n, ctypes.c_ulonglong) for n in 'abcdefg']
def sistem_bellek():
    m = MS(); m.l = ctypes.sizeof(m); k32.GlobalMemoryStatusEx(ctypes.byref(m)); return m.yuk

gpu = {'pid': None, 'kul': None, 'mb': None}
def gpu_izle():
    while True:
        pid = gpu['pid']
        if pid:
            r = subprocess.run(['powershell', '-NoProfile', '-c',
                f"$s=(Get-Counter '\\GPU Engine(pid_{pid}_*)\\Utilization Percentage','\\GPU Process Memory(pid_{pid}_*)\\Dedicated Usage' -ErrorAction SilentlyContinue).CounterSamples; "
                "'{0} {1}' -f [int](($s|?{$_.Path -match 'utilization'}|Measure-Object CookedValue -Sum).Sum), [int]((($s|?{$_.Path -match 'dedicated'}|Measure-Object CookedValue -Sum).Sum)/1MB)"],
                capture_output=True, text=True)
            try: gpu['kul'], gpu['mb'] = map(int, r.stdout.split()[-2:])
            except Exception: pass
        if A.kilit:
            try:
                if open(A.kilit[0]).read().split()[0] == A.kilit[1]:
                    open(A.kilit[0], 'w').write(f'{A.kilit[1]} {int(time.time())}\n')
            except Exception: pass
        time.sleep(60)

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def handle(self):
        try: super().handle()
        except (ConnectionError, OSError): pass

def main():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK)); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    threading.Thread(target=gpu_izle, daemon=True).start()
    yaz = open(os.path.join(A.cikti, 'ornek.jsonl'), 'a', encoding='utf-8')
    t0 = time.time(); hatalar = []; durum = {'faz': 'acilis', 'bolum': None, 'tur': 0, 'cokme': False}
    def kayit(tip, **kw):
        yaz.write(json.dumps(dict(t=round(time.time() - t0, 1), tip=tip, **durum, **kw), ensure_ascii=False) + '\n'); yaz.flush()
    def hata(m):
        hatalar.append(m); kayit('hata', m=m); print('HATA', round(time.time() - t0), durum['faz'], durum['bolum'], m[:300], flush=True)
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist',
                               '--enable-gpu-rasterization', '--enable-precise-memory-info'])
        bs = br.new_browser_cdp_session()
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, has_touch=True, service_workers='block')
        pg = ctx.new_page()
        def cokme(*_): durum['cokme'] = True; hata('SAYFA ÇÖKTÜ (renderer)')
        pg.on('crash', cokme)
        pg.on('pageerror', lambda e: hata('pageerror ' + str(e.stack or e)[:600]))
        pg.on('console', lambda m: kayit('konsol', m=m.type + ': ' + m.text[:300]) if m.type in ('error', 'warning') else None)
        pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(KAYIT)))
        cdp = ctx.new_cdp_session(pg); cdp.send('Performance.enable')
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=240000)
        webgl = pg.evaluate("""()=>{const gl=window.__game.renderer.gl; if(!gl) return 'CANVAS'; const e=gl.getExtension('WEBGL_debug_renderer_info');
            return gl.getParameter(e?e.UNMASKED_RENDERER_WEBGL:gl.RENDERER)}""")
        info = bs.send('SystemInfo.getInfo')
        kayit('gpu', webgl=webgl, ozellik=info.get('gpu', {}).get('featureStatus'), surum=br.version)
        print('WEBGL:', webgl, flush=True)
        if 'SwiftShader' in webgl or webgl == 'CANVAS' or 'Basic Render' in webgl:
            hata('GPU KULLANILMIYOR: ' + webgl); br.close(); return 2
        pg.evaluate(KUR)
        HARITA = "window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()"
        SAVAS = "(()=>{const g=window.__game; if(!g.scene.isActive('Battle'))return false; const b=g.scene.getScene('Battle'); return !!(b.stage&&b.stage.buildSpots&&b.waves&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()"

        def ornek(tip='ornek', **kw):
            r = pg.evaluate(ORNEK)
            m = {x['name']: x['value'] for x in cdp.send('Performance.getMetrics')['metrics']}
            r['heap'] = round(m['JSHeapUsedSize'] / 1048576, 1); r['heap_top'] = round(m['JSHeapTotalSize'] / 1048576, 1)
            r['nodes'] = int(m['Nodes']); r['jsdin'] = int(m['JSEventListeners'])
            sur = {}
            for q in bs.send('SystemInfo.getProcessInfo')['processInfo']:
                b = bellek(q['id'])
                if not b: continue
                ad = {'GPU': 'gpu', 'gpu-process': 'gpu', 'browser': 'tarayici', 'renderer': 'renderer'}.get(q['type'], 'diger')
                if ad == 'gpu': gpu['pid'] = q['id']
                s = sur.setdefault(ad, [0, 0]); s[0] += b[0]; s[1] += b[1]
            r['surec'] = sur; r['gpu_kul'] = gpu['kul']; r['gpu_vram'] = gpu['mb']; r['sis'] = sistem_bellek()
            if r['panel']: hata('HATA paneli: ' + r['panel'].replace('\n', ' | '))
            for h in r['botHata']: hata('bot: ' + h)
            kayit(tip, **r, **kw)
            return r

        def bekle(kosul, ne, sn=120):
            t = time.time()
            try: pg.wait_for_function(kosul, timeout=sn * 1000); return round(time.time() - t, 2)
            except Exception as e:
                if durum['cokme']: raise
                hata(f'{ne} {sn} sn icinde gelmedi: ' + str(e).split('\n')[0])
                try: pg.screenshot(path=os.path.join(A.cikti, f'takildi_{int(time.time() - t0)}.png'))
                except Exception: pass
                return None

        def etiket(s): pg.evaluate("(s)=>{window.__n376.etiket=s}", s)
        def ac(sid):
            durum['bolum'] = sid; etiket(f'yukle {sid}')
            pg.evaluate("""(sid)=>{const g=window.__game; const s=g.scene.getScenes(true).find(x=>x.scene.key!=='Arka'&&x.scene.key!=='Hud');
                s.scene.start('Battle',{stageId:sid})}""", sid)
            y = bekle(SAVAS + f"&&window.__game.scene.getScene('Battle').stage.id==={sid}", f'savas {sid}'); etiket(f'savas {sid}'); return y
        def haritaya():
            etiket(f'donus {durum["bolum"]}')
            # sonuc ekranindaki / duraklat menusundeki "Harita" dugmesinin yaptigi cagri
            pg.evaluate("()=>{const g=window.__game; const s=g.scene.isActive('Battle')?g.scene.getScene('Battle'):g.scene.getScenes(true)[0]; s.scene.start('Map')}")
            y = bekle(HARITA, 'harita'); etiket('harita'); return y
        def taban(**kw):
            pg.wait_for_timeout(2500); cdp.send('HeapProfiler.collectGarbage'); cdp.send('HeapProfiler.collectGarbage'); pg.wait_for_timeout(500)
            return ornek('taban', **kw)

        def savas(sid, sure):
            y = ac(sid)
            if y is None: haritaya(); return
            bas = time.time(); bitti = None; ekran = False; son = {}
            ornek('ornek', yukleme=y)
            while time.time() - bas < sure:
                pg.wait_for_timeout(5000); son = ornek()
                if son['savas'] is None: break
                if son['savas']['ended']: bitti = time.time() - bas; pg.wait_for_timeout(6000); ornek(); break
                if not ekran and time.time() - bas > sure * 0.6:
                    pg.screenshot(path=os.path.join(A.cikti, f'b{sid}_{durum["tur"]}.jpg'), type='jpeg', quality=60, scale='css'); ekran = True
                    pg.evaluate("()=>{window.__n376.kare=[];window.__n376.adim=[];window.__n376.uzun=[]}")
            k = son.get('kare') or {}
            print(round(time.time() - t0), 'b', sid, 'yukleme', y, 'bitti' if bitti else 'sure', son.get('savas'), 'kare_p99', k.get('p99'), 'heap', son.get('heap'), 'renderer', (son.get('surec') or {}).get('renderer'), flush=True)
            yd = haritaya()
            tb = taban(donus=yd)
            print(round(time.time() - t0), 'taban', sid, 'heap', tb['heap'], 'tex', tb['tex_mb'], 'nesne', tb['nesne'], 'tween', tb['tween'], 'din', tb['dinleyici'], tb['oyunOlay'], tb['olcekOlay'], 'ses', tb['ses'], 'surec', tb['surec'], 'gpu%', tb['gpu_kul'], flush=True)

        try:
            durum['faz'] = 'menu'
            pg.evaluate("()=>window.__game.scene.getScene('Opening').goMenu()"); bekle(HARITA, 'ilk harita', 240)
            bekle('ARKA.hazir', 'arka yukleme', 240)
            taban()
            durum['faz'] = 'sefer'; durum['tur'] = 1
            for sid in [int(x) for x in A.bolumler.split(',') if x]:
                savas(sid, A.savas)
            durum['faz'] = 'gecis'
            for i in range(A.gecis):
                durum['tur'] = i + 1; yk = []
                for sid in (99, 199):
                    y = ac(sid); yk.append(y)
                    pg.wait_for_timeout(A.gsn * 1000); ornek('ornek', yukleme=y)
                    # cift turda dogrudan 99->199 (haritasiz), tek turda haritadan gecerek
                    if sid == 99 and i % 2 == 1: continue
                    yd = haritaya(); pg.wait_for_timeout(800)
                taban(gecis=i + 1)
                print(round(time.time() - t0), 'gecis', i + 1, yk, flush=True)
            durum['faz'] = 'tekrar'; tur = 1
            sira = [32, 199, 8, 99, 16, 24, 1, 28]
            while time.time() - t0 < A.sure:
                for sid in sira:
                    if time.time() - t0 >= A.sure: break
                    durum['tur'] = tur; savas(sid, min(A.savas, max(20, A.sure - (time.time() - t0))))
                tur += 1
        except Exception as e:
            hata('KOSU KESILDI: ' + str(e)[:600])
        kayit('son', hata_sayisi=len(hatalar), sure=round(time.time() - t0))
        try: br.close()
        except Exception: pass
    print('BITTI sure', round(time.time() - t0), 'sn; hata', len(hatalar), flush=True)
    return 1 if hatalar else 0

sys.exit(main())
