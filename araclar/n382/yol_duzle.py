# yol kuyrugundaki geri donusleri (ekleme yeri) siler: python -X utf8 araclar/n382/yol_duzle.py <key ...>
import sys, os, re, math
p = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/kaynak/oyun.js'; s = open(p, 'rb').read().decode()
for ad in sys.argv[1:]:
    i = s.index(f'harita_{ad}: {{'); a = s.index('paths: [[', i) + 9; b = s.index(']],', a); yn = []
    for y in s[a:b].split('], ['):
        P = [(int(u), int(v)) for u, v in re.findall(r'b\((-?\d+), (-?\d+)\)', y)]; n0 = len(P); k = max(1, len(P) - 45)
        while k < len(P) - 1:
            u = (P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1]); v = (P[k + 1][0] - P[k][0], P[k + 1][1] - P[k][1])
            if (u[0] * v[0] + u[1] * v[1]) / ((math.hypot(*u) * math.hypot(*v)) or 1) < 0.6: del P[k]; k = max(1, k - 1)
            else: k += 1
        print(ad, 'silinen', n0 - len(P)); yn.append(', '.join('b(%d, %d)' % q for q in P))
    s = s[:a] + '], ['.join(yn) + s[b:]
open(p, 'wb').write(s.encode())
