# N208: kule tepesi / yuva ust cubuk (HUD) altinda mi? Oyun ici olcum, 4 oran (21:9, 19,5:9, 16:9, 4:3), baslangic kamerasi.
# Kullanim: python -X utf8 -E araclar/ust_guvenli_olc.py <bolumId> [onek] [--yaz=YOL.json]
# Her yuvaya okcu kulesi kurulur; kule gorselinin tepe y'si oyun ekran birimine (scale.height) cevrilir; guvenli = tepe >= MENU_UST (110).
# Cikti: oran basina ihlalli yuvalar (tepe - MENU_UST < 0), en kotu marj, kamera zoom'u, yuva sayisi.
import functools, json, os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
SID = int(sys.argv[1]); YAZ = next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--yaz=')), None)
ORAN = {'21:9 (1050x450)': (1050, 450), '19,5:9 (844x390)': (844, 390), '16:9 (1280x720)': (1280, 720), '4:3 (1024x768)': (1024, 768)}
JS = """()=>{const b=window.__game.scene.getScene('Battle'),c=b.cameras.main,H=b.scale.height,UST=110;
 for(let i=0;i<b.stage.buildSpots.length;i++){try{b.placeTower(i,'archer',1)}catch(e){}}
 const sy=(wy)=>(wy-c.midPoint.y)*c.zoom+c.height/2, sx=(wx)=>(wx-c.midPoint.x)*c.zoom+c.width/2;
 const r=[];b.towers.forEach((t,i)=>{if(!t)return; let bb=null; for(const k of ['container','sprite','body','img']){ if(t[k]?.getBounds){bb=t[k].getBounds();break} } if(!bb&&t.getBounds) bb=t.getBounds();
   const sp=b.stage.buildSpots[i]; r.push({i, spot:[Math.round(sp.x),Math.round(sp.y)], tepe:bb?Math.round(sy(bb.top)):null, tepeUstMarj:bb?Math.round(sy(bb.top)-UST):null, altMarj:Math.round((H-150)-sy(sp.y)), kenarSol:bb?Math.round(sx(bb.left)):null, kenarSag:bb?Math.round(sx(bb.right)):null, anahtar: bb?null:Object.keys(t).slice(0,25)})});
 const yb=(b.paths||[]).map(P=>{const q=P.pts[0];return {dunya:[Math.round(q.x),Math.round(q.y)],ekran:[Math.round(sx(q.x)),Math.round(sy(q.y))],gorunur:sx(q.x)>=0&&sx(q.x)<=c.width&&sy(q.y)>=0&&sy(q.y)<=H}});
 return {yolBasi:yb, zoom:c.zoom, H, W:c.width, alan:b.stage.tablo?.alan??null, yuva:b.stage.buildSpots.length, kule:r}}"""
def main():
    from playwright.sync_api import sync_playwright
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8')); out = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        for ad, (w, h) in ORAN.items():
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, service_workers='block'); pg = ctx.new_page()
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
            if os.environ.get('OLC_SECIM'): pg.add_init_script('window.__OLC_SECIM=' + os.environ['OLC_SECIM'])   # N250: donus haritasi secimi
            pg.goto((os.environ.get('OLC_URL') or f'http://127.0.0.1:{srv.server_address[1]}') + '/index.html')   # N209: OLC_URL = resim_olc_hepsi kaplama sunucusu
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
            pg.evaluate(Z.BASLAT, SID); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(2500)
            r = pg.evaluate(JS); pg.wait_for_timeout(500)
            ih = [k for k in r['kule'] if k['tepeUstMarj'] is not None and k['tepeUstMarj'] < 0]
            r['ihlal'] = [(k['i'], k['spot'], k['tepeUstMarj']) for k in ih]; r['alt_ihlal'] = [(k['i'], k['spot'], k['altMarj']) for k in r['kule'] if k['altMarj'] < 0]; r['en_kotu_marj'] = min((k['tepeUstMarj'] for k in r['kule'] if k['tepeUstMarj'] is not None), default=None)
            out[ad] = r; print(ad, 'yolBasi', [(y['ekran'], 'GORUNUR' if y['gorunur'] else 'gorunmez') for y in r['yolBasi']], 'zoom', round(r['zoom'], 3), 'alan', r['alan'], 'yuva', r['yuva'], 'ihlal', r['ihlal'], 'en kotu marj', r['en_kotu_marj'], 'ALT ihlal(MENU_ALT 150)', r['alt_ihlal'], flush=True); ctx.close()
        br.close()
    srv.shutdown()
    if YAZ: json.dump(out, open(YAZ, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
main()
