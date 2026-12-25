# N264 (ANAYASA G11): hicbir ekran oraninda/zoomda harita resminin DISI (duz zemin, koyu serit, ayna dolgu) gorunmez.
# Kullanim:
#   python araclar/serit_olc.py --analitik [--kapi]   tarayicisiz: TABLO x 3 ekran, setupCamera modeli; gorunen dunya / resim tasmasi orani
#                                                       --kapi: genis_resim (eGen) bayrakli her haritada B+ acik olmali ve tasma 0 olmali (cikis 1 = bulgu)
#   python araclar/serit_olc.py --kare URL HARITA[,..] [EKRAN,..] [--sentetik GEN]
#         tarayici (headless, tek sayfa/hucre): duz zemin dikdortgeni camgobegine boyanir, ekran goruntusunde camgobegi piksel orani = harita disi oran.
#         --sentetik GEN: gercek genisletilmis resim yokken TABLO'ya genis_resim=GEN ve ex payi eklenir (resim gerilir, yalniz geometri/kapi/video pad dogrulanir)
# Yeni genisletilmis resim baglaninca: TABLO girdisine `genis_resim: <her yana eklenen dunya birimi>` (= e_paketi genislesme.json yan_dunya = video pad) yazilir.
import json, os, subprocess, sys
SAVE = {"version": 1, "lang": "tr", "identity": "commander", "kingdom": "Kuzeyhan", "hero": "aldric", "ilkKahraman": "aldric", "katilan": ["aldric", "sarya", "velmora", "thorgar"],
        "bestStars": {str(i): 3 for i in range(1, 33)}, "tutorialDone": {k: True for k in ["basics", "burn", "combo", "spell", "hero", "mine", "flying", "branch", "rally", "fusion"]}, "introDone": True, "mapSeen": 40,
        "rehber": {"ilk": 1, "z1": 1, "z2": 1, "z3": 1, "z4": 1, "z8": 1, "hz": 1, "el": 1, "z5": 1, "z6": 1, "z7": 1, "z9": 1}, "sefer": 2, "yildiz3": 1, "seenTowers": [], "perdeGor": {str(i): 1 for i in range(1, 9)}}
BASLAT = """(k)=>{const s=P(); s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1}; s.seenTowers=Object.keys(oe); s.seenEnemies=s.seenEnemies||[]; Object.defineProperty(s.seenEnemies,"includes",{value:()=>true,enumerable:false}); j(); seferKur();
 const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); Object.getPrototypeOf(g.scene.getScene('Hud')).modal=function(){return Promise.resolve();};
 for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===k){g.scene.start('Battle',{stageId:i}); return i}} return 0}"""
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EKRANLAR = [('844x390', 844, 390), ('667x375', 667, 375), ('1050x450', 1050, 450)]
JS = r"""
const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').split('\n');
let i0=src.findIndex(l=>l.startsWith('var TABLO = {')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('};'));
const b=(x,y)=>({x,y});const TABLO=eval('('+src.slice(i0,i1+1).join('\n').replace('var TABLO = ','').replace(/;\s*$/,'')+')');
const re=2304,ue=1296,BP=0.8;
// N385: oyundaki N292 (G11) kilidi modele yansitilir; kilit kaynaktan silinirse model de kilitsiz hesaplar ve bulgu geri gelir
const KILIT=src.some(l=>l.trim().startsWith('if (n260K && !N278.g11Kapali) z0 = Math.max(z0, W / G.w + 0.0005);'));
function cam(tb,W,H,bp){const MU=110,MA=150,k=re/tb.sw,exw=(tb.ex||0)*k;
 const G={w:re+2*exw,h:(tb.sh+(tb.ey||0)+(tb.eyb??tb.ey??0))*k};const zc=Math.max(W/G.w,H/G.h);
 let y0=1/0,y1=-1/0;for(const P of tb.paths)for(const q of P)if(q.x>0&&q.x<re&&q.y>-90&&q.y<ue+60){y0=Math.min(y0,q.y-70);y1=Math.max(y1,q.y+30)}
 for(const q of tb.spots){y0=Math.min(y0,q.y-120);y1=Math.max(y1,q.y+60)} if(tb.alan)[y0,y1]=tb.alan;
 let acik=false;const gx=+(tb.genis_resim??tb.eGen)||0,gy=+(tb.genis_resim_y??tb.eGenY)||0;
 if(bp&&gx>0){acik=true;for(const Wx of [W,H*21/9,H*1050/450]){const zt=BP*Math.max(Wx/(G.w-2*gx),H/(G.h-2*gy));if(Wx/zt+40>G.w||H/zt>G.h)acik=false}}
 const sigZ=(H-MU-MA)/Math.max(1,y1-y0),kesik=1-sigZ/zc;
 let z0=kesik<=0.05?zc:Math.max(zc*0.8,sigZ,(tb.ex&&!acik)?W/G.w:0);
 if(acik){let a=1/0,bb=-1/0;for(const q of tb.spots){a=Math.min(a,q.y+22-316);bb=Math.max(bb,q.y+22+53)}
  const zr=(H-MU-MA)/Math.max(1,bb-a);z0=Math.min(z0,Math.max(BP*Math.max(W/(G.w-2*gx),H/(G.h-2*gy)),Math.min(zc,zr)))}
 if(acik&&KILIT)z0=Math.max(z0,W/G.w+0.0005);
 return {z0,G,acik,gx}}
const out=[];
for(const [k,tb] of Object.entries(TABLO))for(const [sn,w,h] of [['844x390',844,390],['667x375',667,375],['1050x450',1050,450]]){
 const W=1080*w/h,H=1080;for(const bp of [0,1]){const c=cam(tb,W,H,bp);const bay=c.gx>0;if(bp&&!bay)continue;
  const gw=W/c.z0,gh=H/c.z0;const ow=Math.max(0,gw-c.G.w)/gw,oh=Math.max(0,gh-c.G.h)/gh;
  out.push({harita:k,ekran:sn,bplus:!!bp,acik:c.acik,disi_x_oran:+ow.toFixed(4),disi_y_oran:+oh.toFixed(4),bayrakli:bay})}}
console.log(JSON.stringify(out));"""
def analitik(kapi):
    r = subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak', 'oyun.js')], capture_output=True, text=True)
    if r.returncode: print(r.stderr[:500]); return 2
    d = json.loads(r.stdout); t0 = [x for x in d if not x['bplus']]
    taban = [x for x in t0 if x['disi_x_oran'] > 0 or x['disi_y_oran'] > 0]
    print(f"B+ kapali (bugunku kural): resim disi gorunen harita x ekran {len(taban)}/{len(t0)} (bilgi: eski davranis)")
    for x in taban: print('  eski', x['harita'], x['ekran'], 'x', x['disi_x_oran'], 'y', x['disi_y_oran'])
    bay = [x for x in d if x['bplus']]
    print(f"genis_resim bayrakli harita x ekran: {len(bay)}")
    bul = [x for x in bay if not x['acik'] or x['disi_x_oran'] > 0 or x['disi_y_oran'] > 0]
    for x in bul: print('  BULGU', x)
    return 1 if (kapi and bul) else 0
def ram():
    r = subprocess.run(['powershell', '-NoProfile', '-c', '$o=Get-CimInstance Win32_OperatingSystem; [math]::Round(100*(1-$o.FreePhysicalMemory/$o.TotalVisibleMemorySize))'], capture_output=True, text=True).stdout.strip()
    return int(r or 0)
def bellek_kapisi(lim=90, bekle=60, en_cok=600):
    t = 0
    while ram() > lim:
        if t >= en_cok: print('RAM > %d, 10 dk beklendi: durdum' % lim, flush=True); sys.exit(3)
        import time; time.sleep(bekle); t += bekle
def kare(url, haritalar, ekranlar, gen=0):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    os.makedirs(os.path.join(KOK, 'notlar', 'inceleme', 'serit'), exist_ok=True); sonuc = {}
    with sync_playwright() as p:
        for hm in haritalar:
            for ad, w, h in ekranlar:
                bellek_kapisi(); r0 = ram()
                br = p.chromium.launch(channel='chrome', headless=True); pg = br.new_context(viewport={'width': w, 'height': h}, service_workers='block').new_page()
                pg.add_init_script("localStorage.setItem('hanedan-kusatmasi-save-v1',%s)" % json.dumps(json.dumps(SAVE)))
                pg.goto(url); pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
                pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=200000)
                if gen: pg.evaluate("([k,g])=>{const T=TABLO[k],q=2304/T.sw,gy=0.665*g; T.genis_resim=g; T.genis_resim_y=gy; T.ex=(T.ex||0)+g/q; T.ey=(T.ey||0)+gy/q; if(T.eyb!=null)T.eyb+=gy/q}", [hm, gen])
                pg.evaluate(BASLAT, hm)
                pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=120000); pg.wait_for_timeout(2500)
                bilgi = pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.children.list.filter(o=>o.type==='Rectangle'&&o.depth<=-1090).forEach(o=>o.setFillStyle(0xff00ff,1)); const v=b.tabloVideoObj,G=b.genis; const cm=b.cameras.main,c=window.__game.canvas.getBoundingClientRect(),vw=cm.worldView,k=cm.zoom*c.width/window.__game.scale.width,Sy=y=>(y-vw.y)*k,MA=MENU_ALT*c.height/1080,MU=MENU_UST*c.height/1080,kr=b.castle?b.castle.getBounds():null,sp=b.stage.buildSpots;  const alt=Math.max(...sp.map(q=>Sy(q.y+22+53))),ust=Math.min(...sp.map(q=>Sy(q.y+22-316)));  return {bplus_acik:!!b.n260Bant,zoom:+cm.zoom.toFixed(3),G:G&&[G.x,G.w,G.h],video:v?[v.x,v.y,v.displayWidth,v.displayHeight]:null,kale_alt_girdi:kr?+Math.max(0,Sy(kr.bottom)-(c.height-MA)).toFixed(1):null,plaka_alt_girdi:+Math.max(0,alt-(c.height-MA)).toFixed(1),kafa_ust_girdi:+Math.max(0,MU-ust).toFixed(1)}}")
                pg.wait_for_timeout(400); yol = os.path.join(KOK, 'notlar', 'inceleme', 'serit', f'{hm}_{ad}{"_sent" if gen else ""}.png'); pg.screenshot(path=yol)
                im = Image.open(yol).convert('RGB'); px = im.load(); n = sum(1 for x in range(w) for y in range(h) if px[x, y][0] > 120 and px[x, y][2] > 120 and px[x, y][1] < 0.5 * min(px[x, y][0], px[x, y][2]))
                im.save(yol.replace('.png', '.jpg'), quality=70); os.remove(yol)
                sonuc[f'{hm}_{ad}'] = round(n / (w * h), 4); print(hm, ad, 'resim disi piksel orani', sonuc[f'{hm}_{ad}'], 'ram_basi', r0, 'ram_tepe', ram(), bilgi, flush=True); br.close()
    return 1 if any(v > 0 for v in sonuc.values()) else 0
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--analitik': sys.exit(analitik('--kapi' in a))
    if a and a[0] == '--kare':
        gen = float(a[a.index('--sentetik') + 1]) if '--sentetik' in a else 0
        pos = [x for i, x in enumerate(a) if not x.startswith('--') and a[i - 1] != '--sentetik']
        e = [x for x in EKRANLAR if x[0] in (pos[2].split(',') if len(pos) > 2 else [y[0] for y in EKRANLAR])]
        sys.exit(kare(pos[0], pos[1].split(','), e, gen))
    print(__doc__)
