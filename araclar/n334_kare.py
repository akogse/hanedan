# N334: deneme kareleri (844x390 / 667x375 / 1050x450, dsf 3). Oyun kodu DEGISMEZ: ayar savas acilmadan TABLO.takim'e calisma aninda yazilir.
# python -X utf8 -E araclar/n334_kare.py <cikti_dizin>   (ortak tarayici kilidi disaridan alinir)
import sys, os, json, subprocess, time
sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *; from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PORT = '8843'; OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); R = {}
srv = subprocess.Popen([sys.executable, '-X', 'utf8', '-E', '-m', 'http.server', PORT, '--bind', '127.0.0.1'], cwd=KOK, stdout=-3, stderr=-3); time.sleep(1.5)
SID = "(key)=>{for(let i=1;i<=200;i++){try{if(haritaTam(bolumBul(i))===key) return i}catch(x){}} return null}"
KUR = "()=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};const ids=Object.keys(oe),o=['archer','fire','ballista','frost','storm'];b.stage.buildSpots.forEach((q,i)=>{const t=o[i%5];b.build(i,ids.includes(t)?t:ids[i%ids.length])})}"
BILGI = "()=>{const b=window.__game.scene.getScene('Battle'),k=b.castle;return {harita:haritaTam(b.stage),takim:!!b.n325,F:[Math.round(k.x),Math.round(k.y)],G:Math.round(k.displayWidth),kahraman:[Math.round(b.hero.x),Math.round(b.hero.y)],z:b.cameras.main.zoom*b.game.canvas.getBoundingClientRect().height/b.scale.height}}"
CUBUK = "(px)=>{const b=window.__game.scene.getScene('Battle'),z=b.cameras.main.zoom*b.game.canvas.getBoundingClientRect().height/b.scale.height;b.scene.pause();const x=b.hero.x;b.hero.x=x+px/z;b.drawBars();b.hero.x=x}"
def kare(pg, ad): f = os.path.join(OUT, ad + '.jpg'); pg.screenshot(path=f, type='jpeg', quality=90); return f
def ac(p, w, h, key, q, takim=None):
    lib.URL = 'http://127.0.0.1:%s/index.html%s' % (PORT, q); br, pg, errs = acik(p, w, h, 3); ist = []; pg.on('request', lambda r: 'avlu_' in r.url and ist.append(r.url.split('/')[-1]))
    if takim: pg.evaluate("([k,t])=>{TABLO[k].takim={...(TABLO[k].takim||{}),...t}}", [key, takim])
    sid = pg.evaluate(SID, key); savas(pg, sid); pg.wait_for_timeout(1200); return br, pg, errs, ist
try:
  with sync_playwright() as p:
    for ad, key, takim, ekran in (('h10t_g1050', 'harita_stage10_tam', {'g': 1050}, ((844, 390), (667, 375), (1050, 450))), ('h02t_takim', 'harita_stage2_tam', {'x': 1766, 'y': 612, 'g': 946}, ((844, 390),)), ('h10t_cubuk', 'harita_stage10_tam', None, ((844, 390), (667, 375), (1050, 450)))):
        for w, h in ekran:
            br, pg, errs, ist = ac(p, w, h, key, '?avlutakim=1', takim)
            try:
                pg.evaluate(KUR); pg.wait_for_timeout(4000); r = pg.evaluate(BILGI)
                if ad == 'h10t_cubuk':
                    for px in (0, -8, 8): pg.evaluate(CUBUK, px); pg.wait_for_timeout(400); kare(pg, f'{ad}_{w}_{px}')
                else: kare(pg, f'{ad}_{w}x{h}')
                R[f'{ad}_{w}'] = dict(r, istek=sorted(set(ist)), hata=errs[:3]); print(ad, w, json.dumps(R[f'{ad}_{w}']), flush=True)
            except Exception as x: print(ad, w, 'BULGU', str(x)[:300], flush=True)
            finally: br.close()
    # H2/H4/H6 eski modda (bayraksiz) var mi: ayni dogal kosu, 25-60 sn arasi 3 sn'de bir kare
    for q, ad in (('?avlutakim=0', 'eski'), ('?avlutakim=1', 'takim')):
        br, pg, errs, ist = ac(p, 844, 390, 'harita_stage10_tam', q)
        try:
            pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.basarimSay=()=>{};b.waves.start(0)}"); pg.wait_for_timeout(28000)
            for i in range(9): kare(pg, f'h10t_dogal_{ad}_{i}'); pg.wait_for_timeout(2500)
            R['dogal_' + ad] = dict(pg.evaluate(BILGI), hata=errs[:3]); print('dogal', ad, json.dumps(R['dogal_' + ad]), flush=True)
        except Exception as x: print('dogal', ad, 'BULGU', str(x)[:300], flush=True)
        finally: br.close()
finally: srv.kill(); json.dump(R, open(os.path.join(OUT, 'n334.json'), 'w'), indent=1)
