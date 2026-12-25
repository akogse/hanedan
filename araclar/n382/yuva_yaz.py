# N388: yuva_coz.py kaydirmalarini TABLO.spots'a yazar (yalniz kaide haritalari; boyali plakada rotus.py). python3 yuva_yaz.py tasi.json harita...
import json, os, re, sys
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); p = K + '/kaynak/oyun.js'
C = json.load(open(sys.argv[1])); s = open(p, 'rb').read().decode(); t = s.index('var TABLO = {')
for h in sys.argv[2:]:
    k = 'harita_stage%d_%s' % (int(h[1:3]), 'tam' if h[3] == 't' else 'donus')
    i = re.compile(r'\n  "?%s"?: \{' % k).search(s, t).end(); j = re.compile(r'\n  \},?\r?\n').search(s, i).start(); g = s[i:j]
    m = re.search(r'\bspots: \[(.*?)\]', g, re.S); L = re.findall(r'(b\(|\{ ?x: )(-?[\d.]+), (?:y: )?(-?[\d.]+)( ?\}|\))', m[1])
    if 'plakaBoyali: true' in g: print(h, 'BOYALI atlandi'); continue
    o = []
    for n, (a, x, y, z) in enumerate(L):
        d = C[h].get(str(n + 1), [0, 0]); x, y = round(float(x) + d[0]), round(float(y) + d[1])
        o.append(f'b({x}, {y})' if a == 'b(' else '{ x: %d, y: %d }' % (x, y))
    s = s[:i] + g[:m.start()] + 'spots: [' + ', '.join(o) + ']' + g[m.end():] + s[j:]; print(h, len(L), L[0][0], 'tasinan', len(C[h]))
open(p, 'wb').write(s.encode())
