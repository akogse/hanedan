# kale agzini boyali yolun ortasina ceker: takim.x/y ya da yan.x/y + gecis.x/y (harita_kapisi.py 'kale_kay' olcusu, dort ekranin uzlasan degeri)
# python3 kale_kaydir.py h04t:0,-12 h13d:43,13 ...
import re, sys
p = '/tmp/th/kaynak/oyun.js' if len(sys.argv) < 2 else __file__.rsplit('/araclar', 1)[0] + '/kaynak/oyun.js'
s = open(p, encoding='utf-8').read(); t = s.index('var TABLO = {')
for a in sys.argv[1:]:
    h, d = a.split(':'); dx, dy = map(float, d.split(',')); k = 'harita_stage%d_%s' % (int(h[1:3]), 'tam' if h[3] == 't' else 'donus')
    i = re.compile(r'\n  "?%s"?: \{' % k).search(s, t).end(); j = re.compile(r'\n  \},?\r?\n').search(s, i).start(); g = s[i:j]
    f = lambda m: '%sx: %g, y: %g' % (m[1], round(float(m[2]) + dx, 1), round(float(m[3]) + dy, 1))
    ad = 'yan' if re.search(r'\n    yan: \{', g) else 'takim'
    g, n = re.subn(r'(\n    %s: \{ (?:acik: 1, )?(?:zemin: "\w+", )?(?:kahraman: \{[^}]*\}, )?)x: (-?[\d.]+), y: (-?[\d.]+)' % ad, f, g, count=1); assert n, h
    if ad == 'yan': g, n = re.subn(r'(gecis: \{ img: "\w+", )x: (-?[\d.]+), y: (-?[\d.]+)', f, g, count=1); assert n, h
    s = s[:i] + g + s[j:]; print(h, ad, dx, dy)
open(p, 'w', encoding='utf-8').write(s)
