# N388: kahraman_yeri.py tablosunu TABLO'ya yazar. Kullanim: python -X utf8 araclar/kahraman_yaz.py tablo.json [harita ...]
import json, os, re, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); p = K + '/kaynak/oyun.js'
def anahtar(h):
    if h == 'h99t': return None
    n = int(h[1:3]); return f'harita_stage{n}_' + ('tam' if h[3] == 't' else 'donus')
T = json.load(open(sys.argv[1])); sec = sys.argv[2:] or sorted(T); b = open(p, 'rb').read().decode(); tb = b.index('var TABLO = {')
for h in sec:
    r = T[h]
    if r['durum'] != 'secildi': continue
    k = anahtar(h)
    if not k: print(h, 'elle'); continue
    i = re.compile(r'\n  "?%s"?: \{' % k).search(b, tb).end(); j = re.compile(r'\n  \},?\r?\n').search(b, i).start(); g = b[i:j]
    yeni = 'kahraman: { x: %d, y: %d }' % (r['x'], r['y'])
    g2, n = re.subn(r'kahraman: \{ ?x: -?[\d.]+, y: -?[\d.]+ ?\}', yeni, g)
    if n == 0:
        g2, n = re.subn(r'(takim: \{[^{}]*?eski: \[\][^{}]*?)( ?\})', lambda m: m[1].rstrip(', ') + ', ' + yeni + ' }', g, count=1)
    print(h, n, 'yazildi' if n == 1 else 'KONTROL'); b = b[:i] + g2 + b[j:]
open(p, 'wb').write(b.encode())
