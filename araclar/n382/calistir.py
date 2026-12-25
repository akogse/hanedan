# N382: n368/harita.py ve bagla2.py'yi bu makinede calistirir (girdi: assets/tablo_<img>.webp 1536 kopyasi + TABLO; /tmp yerine N382_TMP)
# python -X utf8 araclar/n382/calistir.py <cfg.py> [--bagla]   (cfg: n368 bicimi + KEY, IMG)
import sys, os, json, subprocess, tempfile
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))).replace('\\', '/') + '/'
T = os.environ.get('N382_TMP', tempfile.gettempdir().replace('\\', '/') + '/n382')
cfg = sys.argv[1]; C = {}; exec(open(cfg, encoding='utf-8').read(), C); key, img, ad = C['KEY'], C.get('IMG', C['KEY'] + '_e'), C['AD']
os.makedirs(T + '/p6', exist_ok=True); os.makedirs(f'{T}/cik/{ad}', exist_ok=True)
js = r"""const fs=require('fs'),src=fs.readFileSync(process.argv[1],'utf8'); const i=src.indexOf('var TABLO = {'), j=src.indexOf('\n};',i)+3;
const T=new Function('b','window','location','URLSearchParams',src.slice(i,j)+';return TABLO')((x,y)=>({x,y}),{}, {search:''},URLSearchParams); const t=T['harita_'+process.argv[2]];
console.log(JSON.stringify({parca:(t.genis_parcalar||[]).map(q=>q.img),ex:t.ex||0,ey:t.ey||0,y0:t.y0,sw:t.sw,paths:t.paths.map(p=>p.map(q=>[q.x,q.y]))}))"""
# N382_CALISMA=1: calisma agacindaki oyun.js (once yol_otur.py ile oturtulmus yollar)
oyun = open(R + 'kaynak/oyun.js', 'rb').read() if os.environ.get('N382_CALISMA') else subprocess.run(['git', '-C', R, 'show', 'HEAD:kaynak/oyun.js'], capture_output=True, check=True).stdout
open(T + '/oyun.js', 'wb').write(oyun)
t = json.loads(subprocess.run(['node', '-e', js, T + '/oyun.js', key], capture_output=True, text=True, check=True).stdout)
k = 2304 / t['sw']; gw = 2304 + 2 * t['ex'] * k
d = dict(z=1536 / gw, x0=-t['ex'] * k, y0=-t['y0'] * k - t['ey'] * k, paths=t['paths'])
json.dump({key: d}, open(T + '/p6/d.json', 'w'))
# resim her zaman islenmemis haldeki (HEAD) kopyadan: bagla2 dosyanin ustune yazar
ham = f'{T}/p6/{key}_ham.webp'
def bas(ad): return subprocess.run(['git', '-C', R, 'show', f'HEAD:assets/tablo_{ad}.webp'], capture_output=True, check=True).stdout
if t['parca']:   # N269 parcali tuval: yan yana dikilir, baglamadan sonra ayni genisliklerle geri bolunur
    par = [Image.open(__import__('io').BytesIO(bas(q.replace('tablo_', '', 1)))).convert('RGB') for q in t['parca']]
    tum = Image.new('RGB', (sum(q.width for q in par), par[0].height)); x = 0
    for q in par: tum.paste(q, (x, 0)); x += q.width
    tum.save(ham, lossless=True)
else: open(ham, 'wb').write(bas(img))
im = Image.open(ham).convert('RGB'); im.resize((1536, round(1536 * im.height / im.width)), Image.LANCZOS).save(f'{T}/p6/{key}.png')
def yamala(f):
    s = open(R + 'araclar/n368/' + f, encoding='utf-8').read()
    s = s.replace("R='/home/claude/hanedan/'", f"R={R!r}").replace('/tmp/p6/', T + '/p6/').replace('/tmp/h/cik/', T + '/cik/').replace('/tmp/b1/kale_buyuk.webp', R + 'assets/kale_buyuk.webp').replace("/tmp/h/kale_buyuk_{hv}.webp", R + "assets/kale_buyuk_{hv}.webp")
    s = s.replace("'/home/claude/hanedan/'+", f"{(T + '/p6/')!r}+").replace("open(sys.argv[1]).read()", "open(sys.argv[1],encoding='utf-8').read()").replace("['python3',", "[sys.executable,'-X','utf8',")
    # yalniz PADS'te adi gecen (tasinan) yuvalar yeniden boyanir; yerinde kalan boyali plakalara dokunulmaz
    s = s.replace("for a_,q in YENI.items():\n    X,Y=cv(q)", "for a_,q in [(n_,v_) for n_,v_ in YENI.items() if n_ in PADS]:\n    X,Y=cv(q)")
    out = f'{T}/{f}'; open(out, 'w', encoding='utf-8').write(s); return out
subprocess.run([sys.executable, '-X', 'utf8', yamala('harita.py'), cfg], check=True)
if '--bagla' in sys.argv:
    # bagla2 kaynak resmi p6/assets/... yolunda arar
    os.makedirs(T + '/p6/assets', exist_ok=True); open(T + f'/p6/assets/tablo_{img}.webp', 'wb').write(open(ham, 'rb').read())
    import re
    for yol in re.findall(r'\n  %s: \["[^"]+", "([^"]+)"\]' % img, open(T + '/oyun.js', encoding='utf-8').read()):   # canli video maskesi (HEAD kopyasi)
        os.makedirs(os.path.dirname(T + '/p6/' + yol), exist_ok=True); open(T + '/p6/' + yol, 'wb').write(subprocess.run(['git', '-C', R, 'show', 'HEAD:' + yol], capture_output=True, check=True).stdout)
    subprocess.run([sys.executable, '-X', 'utf8', yamala('bagla2.py'), cfg, R], check=True)
    if t['parca']:
        tum = Image.open(R + f'assets/tablo_{img}.webp').convert('RGB'); x = 0
        for ad_, q in zip(t['parca'], par): tum.crop((x, 0, x + q.width, tum.height)).save(R + f'assets/{ad_}.webp', quality=90, method=5); x += q.width
        os.remove(R + f'assets/tablo_{img}.webp')
