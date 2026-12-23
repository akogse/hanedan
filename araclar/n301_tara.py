"""N301: bolum basina bot alt siniri (min kule). Kullanim: python -X utf8 -E araclar/n301_tara.py <bolum> <cikti_klasoru>
Yontem: probe kosusu (tam yuva, tohum 0) yuva+yol verir; yuvalar yol kapsamasina gore greedy atilir (en az katkili once; maden yuvalari hep kalir).
k = yuva sayisinin %100,%80,%60,%45 sonra ikili arama; her k icin 3 tohum normal (gecti = 3/3); zorK1.5 yalniz alt sinir civarinda dogrulanir.
Sonuc: <klasor>/b<id>_sonuc.json. Telemetri her kosuda yazilir (etiket k<k>)."""
import json, math, os, re, subprocess, sys
BOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bot32.py')
sid = int(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
STR = next((a.split('=')[1] for a in sys.argv if a.startswith('--sadece=')), '1')
ET = next((a.split('=')[1] for a in sys.argv if a.startswith('--ek=')), '')   # etiket eki (strateji adi)
ONLY = [int(x) for x in next((a.split('=')[1] for a in sys.argv if a.startswith('--k=')), '').split(',') if x]

KILIT = 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad'
def kapi():
    # ORTAK BOT KILIDI (N307) + RAM %85 kapisi; bitince birak() cagrilmali
    import time
    while True:
        subprocess.run(['sh', KILIT + '/bot_kilit_al.sh', 'kol-b'])
        q = subprocess.run(['powershell', '-c', "$o=Get-CimInstance Win32_OperatingSystem; [int](100-100*$o.FreePhysicalMemory/$o.TotalVisibleMemorySize)"], capture_output=True, text=True).stdout.split()
        if q and int(q[0]) < 85: return
        subprocess.run(['sh', KILIT + '/bot_kilit_birak.sh', 'kol-b']); time.sleep(30)

def birak():
    subprocess.run(['sh', KILIT + '/bot_kilit_birak.sh', 'kol-b'])

def kos(k, z, t, yfile=None, strat=None, et=''):
    kapi()
    args = ['python', '-X', 'utf8', '-E', BOT, str(sid), f'--sadece={strat or STR}', f'--zorK={z}', f'--tohum={t}', '--tel', out, '--etiket', f'k{k}{ET}{et}']
    if yfile: args += ['--yuva', yfile]
    try: r = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    finally: birak()
    m = re.search(r'"gecti": (true|false), "kale": "(\d+)/(\d+)"', r.stdout)
    if not m: return None
    return m.group(1) == 'true', int(m.group(2)), int(m.group(3))

def tel(k, z, t):
    import glob
    f = glob.glob(os.path.join(out, f'k{k}{ET}_b{sid}_z{float(z)}_t{t}_d*.json'))
    return json.load(open(f[0], encoding='utf-8')) if f else None

# probe
r = kos('full', 1.0, 0)
T = tel('full', 1.0, 0)
if not T: sys.exit('probe basarisiz')
M = T['meta']; S = M['yuvalar']; mine = set(M['mineSpots']); n = len(S)
pts = []
for path in M['yolNokta']:
    for a, b in zip(path, path[1:]):
        c = max(1, int(math.dist(a, b) // 10))
        for i in range(c): pts.append((a[0] + (b[0] - a[0]) * i / c, a[1] + (b[1] - a[1]) * i / c))
cov = [set(i for i, q in enumerate(pts) if math.hypot(q[0] - s[0], (q[1] - s[1] - 22) * 1.15) < 260) for s in S]
pool = [i for i in range(n) if i not in mine]
sets = {len(pool): list(pool)}
alive = list(pool)
while len(alive) > 1:
    cnt = {}
    for i in alive:
        for q in cov[i]: cnt[q] = cnt.get(q, 0) + 1
    sc = {i: sum(1 / cnt[q] for q in cov[i]) for i in alive}
    d = min(alive, key=lambda i: sc[i]); alive.remove(d); sets[len(alive)] = list(alive)
def yfile(k):
    l = sets[k]
    f = os.path.join(out, f'yuva_k{k}.json')
    json.dump({str(sid): [S[i] for i in l] + [S[i] + [1] for i in sorted(mine)]}, open(f, 'w'))
    return f
N = len(pool)
res = {'bolum': sid, 'yuva': n, 'maden': len(mine), 'havuz': N, 'normal': {}, 'zor': {}, 'zirh': {}, 'sira_atilan': [], 'probe_gecti': r and r[0]}
cache = {}
def gec(k, z, strat=None):
    key = (k, z, strat)
    if key in cache: return cache[key]
    f = yfile(k); sonuc = []
    for t in range(3):
        q = kos(k, z, t, f, strat, '_zirh' if strat else ''); sonuc.append(q)
    ok = all(x and x[0] for x in sonuc)
    (res['zirh'] if strat else (res['normal'] if z == 1.0 else res['zor']))[str(k)] = {'gecti': sum(1 for x in sonuc if x and x[0]), 'kale': [x[1] if x else None for x in sonuc]}
    cache[key] = ok; json.dump(res, open(os.path.join(out, f'b{sid}_sonuc.json'), 'w'), ensure_ascii=False)
    return ok
def min_k(z, hi, lo_known_fail=0):
    # hi gecer varsayilir; asagi dogru ikili arama
    lo = lo_known_fail  # lo gecmez
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid < 1: break
        if gec(mid, z): hi = mid
        else: lo = mid
    return hi
# kaba tarama
esik = [N] + [max(1, round(N * p)) for p in (0.8, 0.6, 0.45)]
esik = sorted(set(esik), reverse=True)
hi, lo = None, 0
for i, k in enumerate(esik):
    if gec(k, 1.0): hi = k
    else: lo = k; break
else:
    # ilk uc esik (%100/80/60) ve %45 hep gecti: kolay bolum, ikili arama yerine k=2 ve k=1
    for k in (2, 1):
        if k < hi:
            if gec(k, 1.0): hi = k
            else: lo = k; break
if hi is None:
    res['min_normal'] = None; res['not'] = 'tam yuvada bile gecmedi'
else:
    res['min_normal'] = min_k(1.0, hi, lo)
    # zor: normal alt sinir civari + hi ile dogrula
    zh = res['min_normal'] + 1
    if gec(min(N, zh), 1.5): res['min_zor'] = min_k(1.5, min(N, zh), max(0, res['min_normal'] - 1))
    else: res['min_zor'] = '>' + str(min(N, zh))
if res.get('min_normal'):
    for kk in (res['min_normal'] - 1, res['min_normal'] - 2):
        if kk >= 1: gec(kk, 1.0, '3')   # zirhli dogrulamasi: stratejiye bagimlilik kaniti
res['pay'] = (N - res['min_normal']) if res.get('min_normal') else None
json.dump(res, open(os.path.join(out, f'b{sid}_sonuc.json'), 'w'), ensure_ascii=False)
print(json.dumps(res, ensure_ascii=False))
