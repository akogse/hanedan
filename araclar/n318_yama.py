# N329: yol_duzeni json -> kaynak/oyun.js yamasi (paths, spots, castle, ankraj). python -X utf8 -E araclar/n318_yama.py <stage_key> <yol_duzeni.json> <cikti.patch> [--tut]
# --tut: yama ko10 calisma kopyasinda KALIR (n303 icin gecici; ISIN SONUNDA: git checkout kaynak/oyun.js). Yoksa yalniz patch uretilir ve dosya eski haline doner.
import sys, os, re, json, subprocess
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); key, yj, out = sys.argv[1:4]; J = json.load(open(yj, encoding='utf-8'))
f = os.path.join(KO, 'kaynak', 'oyun.js'); s = open(f, encoding='utf-8').read(); i = s.index('  harita_%s: {' % key); j = s.index('\n  },\n', i); b = s[i:j]
fb = lambda p: 'b(%g, %g)' % (round(p[0]), round(p[1]))
pa = 'paths: [' + ', '.join('[' + ', '.join(fb(q) for q in p) + ']' for p in J['paths']) + '],'
b2 = re.sub(r'paths: \[\[.*?\]\],\n', pa + '\n', b, count=1, flags=re.S)
b2 = re.sub(r'spots: \[.*?\],\n', 'spots: [' + ', '.join(fb((x, y - 0)) for x, y in J['spots']) + '],\n', b2, count=1)
b2 = re.sub(r'castle: b\([^)]*\),', 'castle: ' + fb(J['castle']) + ',', b2, count=1); b2 = re.sub(r'ankraj: b\([^)]*\),', 'ankraj: ' + fb(J['ankraj']) + ',', b2, count=1)
open(f, 'w', encoding='utf-8', newline='').write(s[:i] + b2 + s[j:])
d = subprocess.run(['git', 'diff', '--', 'kaynak/oyun.js'], cwd=KO, capture_output=True, text=True).stdout; open(out, 'w', encoding='utf-8', newline='').write(d)
if '--tut' not in sys.argv: subprocess.run(['git', 'checkout', 'kaynak/oyun.js'], cwd=KO)
print('patch', len(d), 'bayt', 'TUTULDU' if '--tut' in sys.argv else 'geri alindi')
