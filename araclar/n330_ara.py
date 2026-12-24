# N330: kural ihlali olan plakalari kaydir (n330_kural) + n318_yuva temiz olmali. python -X utf8 -E araclar/n330_ara.py <h> [maxr=300]
import sys, os, json, math, subprocess, re
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import n330_kural as K
h = sys.argv[1]; MR = float(sys.argv[2]) if len(sys.argv) > 2 else 300
J = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h), encoding='utf-8')); key = J['harita']; T = json.load(open(os.path.join(KO, 'notlar/inceleme/n328/%s_takim.json' % key), encoding='utf-8'))
HP = [((a - 166.75) / 0.7829, (b - 111.17) / 0.7829) for a, b in T['halka_E_tuval_px']]; G = T['G']; F = J['castle']
yf = os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h)
pl = json.load(open(os.path.join(KO, 'teslim/tek/%s_onhazirlik/yuva_dunya.json' % h), encoding='utf-8'))
KB = 99; HB = None
def hud(a):
    m = re.search(r'hud_m3 (\{.*?\}) g8h', a); return m.group(1) if m else '{}'
def g8h_ok(a):
    import cv2, numpy as np
    m = re.search(r'g8h (\d+) (\[.*?\])(?: \||$)', a)
    if not m or m.group(1) == '0': return True
    gaps = eval(m.group(2)); Hn = np.array(HP, np.float32).reshape(-1, 1, 2)
    return all(cv2.pointPolygonTest(Hn, (float(K.W2(x, y)[0]), float(K.W2(x, y)[1])), False) >= 0 for x, y in gaps) and len(gaps) <= int(m.group(1))
def yuva(P):
    r = subprocess.run([sys.executable, '-X', 'utf8', '-E', 'araclar/n318_yuva.py', key, ';'.join('%d,%d' % tuple(p) for p in P)], cwd=KO, capture_output=True, text=True, env=dict(os.environ, N318_YOL=yf, PYTHONDONTWRITEBYTECODE='1'))
    o = r.stdout.strip().splitlines(); a = o[-2]; b = o[-1]
    temiz = 'SERT []' in a and 'kum250 []' in a and 'bant {}' in a and (os.environ.get('N334_NOG8H') or g8h_ok(a)) and int(re.search(r'korumasiz (\d+)', b).group(1)) <= KB + int(os.environ.get('N334_KBPLUS', 0)) and 'uzak []' in b and (HB is None or HB != '{}' or hud(a) == '{}')
    return temiz, a + ' | ' + b
def kum(P, i):
    return all(math.hypot((P[i][0] - q[0]) / 250, (P[i][1] - q[1]) / 126) >= 1.0 for j, q in enumerate(P) if j != i)
_ZK = os.environ.get('N334_ZEMIN')   # 'stage_key[:asset]' -> plaka zemini temiz degilse ihlal (kemik/kaya/lav dokusu)
if _ZK:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import n334_zemin as Z; _zi = Z.yukle(*_ZK.split(':'))
def ih(P, i):
    r = list(K.ihlal_bir(P[i][0], P[i][1], J['paths'], F, G, HP))
    if _ZK:
        s = Z.skor(*_zi, P[i][0], P[i][1]); a, d = s[0], s[1]; l = s[2] if len(s) > 2 else 0
        if d > float(os.environ.get('N334_DOKU', 0.12)) or a > 0.06 or l > float(os.environ.get('N334_LAVMAX', 0.03)): r.append('zemin dokulu/lav acik %.2f doku %.2f lav %.2f' % (a, d, l))
    return r
KB = 0
_b = yuva(pl); KB = int(re.search(r'korumasiz (\d+)', _b[1]).group(1)); HB = hud(_b[1]); print('baslangic', _b, 'KB', KB)
for _ in range(3):
    bad = [i for i in range(len(pl)) if ih(pl, i)]
    if not bad: break
    for i in bad:
        x0, y0 = pl[i]; cand = []
        for r in range(40, int(MR) + 1, 20):
            for a in range(0, 360, 15):
                x, y = x0 + r * math.cos(math.radians(a)), y0 + r * math.sin(math.radians(a)); Q = [list(p) for p in pl]; Q[i] = [round(x), round(y)]
                if not (100 < x < 2000 and 100 < y < 1150) or ih(Q, i) or not kum(Q, i): continue
                cand.append((r, Q[i]))
        def dp(c): return min(K.segd(c, a, b) for P_ in J['paths'] for a, b in zip(P_, P_[1:]))
        cand.sort(key=lambda t: dp(t[1]))
        done = False
        for r, c in cand[:int(os.environ.get("N330_N", 25))]:
            Q = [list(p) for p in pl]; Q[i] = c; ok, msg = yuva(Q)
            if ok: pl = Q; print('G%d (%d,%d) -> %s  (r=%d)' % (i + 1, x0, y0, c, r)); done = True; break
        if not done: print('G%d (%d,%d): temiz aday yok (r<=%d, %d aday)' % (i + 1, x0, y0, MR, len(cand)))
print('KALAN ihlal', [(i + 1, ih(pl, i)) for i in range(len(pl)) if ih(pl, i)]); print('YUVA', ';'.join('%d,%d' % tuple(p) for p in pl)); print(yuva(pl))
