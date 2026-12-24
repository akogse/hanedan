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
import atexit, time
HELD = [False, 0]   # [tutuluyor mu, blokta kosu sayisi]
def _rel():
    subprocess.run(['sh', KILIT + '/bot_kilit_birak.sh', 'kol-b']); HELD[0] = False; HELD[1] = 0
atexit.register(lambda: HELD[0] and _rel())
def ram():
    q = subprocess.run(['powershell', '-c', "$o=Get-CimInstance Win32_OperatingSystem; [int](100-100*$o.FreePhysicalMemory/$o.TotalVisibleMemorySize)"], capture_output=True, text=True).stdout.split()
    return int(q[0]) if q else 99
def kapi():
    # ORTAK BOT KILIDI (N307): 8 kosuluk bloklar halinde tutulur (kol C kilit_bekle.txt yazarsa blok biter); RAM %85 kapisi
    while True:
        if not HELD[0]:
            while ram() >= 75: time.sleep(30)   # N332: yeni hucre (blok) %75 ustunde acilmaz
            w = 0
            while os.path.exists(KILIT + '/kilit_bekle.txt') and w < 1200: time.sleep(20); w += 20   # kol C/D bekliyor: en cok 20 dk yol ver
            subprocess.run(['sh', KILIT + '/bot_kilit_al.sh', 'kol-b']); HELD[0] = True; HELD[1] = 0
        else:
            open(KILIT + '/bot_kilit.txt', 'w').write(f'kol-b {int(time.time())}')
        if ram() < 85: HELD[1] += 1; return
        _rel(); time.sleep(30)

def birak():
    if HELD[1] >= 8 or os.path.exists(KILIT + '/kilit_bekle.txt'): _rel()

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
res = {'bolum': sid, 'yuva': n, 'maden': len(mine), 'havuz': N, 'normal': {}, 'zor': {}, 'zirh': {}, 'tek_tohum_ilk_gecis': True, 'probe_gecti': bool(r and r[0])}
cache = {}
def gec(k, z, tohumlar, strat=None):
    """tohumlar: kullanilacak tohum listesi; hepsi gecerse True. Sonuc cache'i tohum basina tutulur."""
    ok = True
    for t in tohumlar:
        key = (k, z, strat, t)
        if key not in cache:
            q = kos(k, z, t, yfile(k), strat, '_zirh' if strat else '')
            cache[key] = bool(q and q[0])
            h = (res['zirh'] if strat else (res['normal'] if z == 1.0 else res['zor'])).setdefault(str(k), {'gecti': 0, 'tohum': 0, 'kale': []})
            h['tohum'] += 1; h['gecti'] += 1 if cache[key] else 0; h['kale'].append(q[1] if q else None)
            json.dump(res, open(os.path.join(out, f'b{sid}_sonuc.json'), 'w'), ensure_ascii=False)
        ok = ok and cache[key]
        if not ok: break
    return ok
def bitir():
    json.dump(res, open(os.path.join(out, f'b{sid}_sonuc.json'), 'w'), ensure_ascii=False)
    print(json.dumps(res, ensure_ascii=False)); sys.exit(0)
if not res['probe_gecti']:
    res['min_normal'] = None; res['not'] = 'tam yuvada bile gecmedi (tohum 0)'; bitir()
k45 = max(1, round(N * 0.45))
# 1) ilk gecis: tek tohum, yalniz k=2 ve k=%45
p2 = gec(2, 1.0, [0]) if N > 2 else True
p45 = gec(k45, 1.0, [0]) if k45 > 2 else p2
if p2 and p45:
    res['not'] = 'kolay: k=2 ve %45 tek tohumla gecti'
    res['min_normal'] = 1 if gec(1, 1.0, [0]) else 2
    res['hizli'] = True
else:
    hi = k45 if p45 else N   # N probe ile gecti
    lo = 2 if p45 else k45   # lo: gecmeyen
    if p45 and p2: lo = 1
    # ikili arama (tek tohum)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if gec(mid, 1.0, [0]): hi = mid
        else: lo = mid
    k = hi
    # sinirda 3 tohum dogrulama: k 3/3 gecmeli, k-1 3/3 gecmemeli
    while k < N and not gec(k, 1.0, [0, 1, 2]): k += 1
    while k > 1 and gec(k - 1, 1.0, [0, 1, 2]): k -= 1
    res['min_normal'] = k
mk = res['min_normal']
# zirhli (min k-1, tek tohum) ve zorK1.5 (min k ve k-1, tek tohum)
if mk > 1: gec(mk - 1, 1.0, [0], '3')
res['min_zor'] = mk if gec(mk, 1.5, [0]) else '>' + str(mk)
if mk > 1 and gec(mk - 1, 1.5, [0]): res['min_zor'] = mk - 1
res['pay'] = N - mk
bitir()
