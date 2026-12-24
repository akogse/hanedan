# N330: dogus noktasi (her yolun ilk noktasi) 3 ekranda acilis kadrajinin ICINDE mi? python -X utf8 -E araclar/n330_dogus.py <h> [x,y;x,y ... yuva]  (yol: n318/yol_duzeni_<h>.json)
import sys, os, json
sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import bplus_model as BM, e_paketi_uret as E
h = sys.argv[1]; J = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h), encoding='utf-8')); key = 'harita_' + J['harita']
T = E.tablo(); v = BM.veri(T, key); spots = J['spots'] if len(sys.argv) < 3 else [tuple(map(float, s.split(','))) for s in sys.argv[2].split(';')]
os.chdir(cw)
for pi, p in enumerate(J['paths']):
    x, y = p[0]; ic = []
    for ad, w, hh in BM.SC:
        W = 1080.0 * w / hh; a = BM.acilis(v['tb'], [tuple(s) for s in spots], tuple(J['castle']), v['alan'], W, 1080.0)
        z = a['z0r']; vl, vt = a['vl'], a['vt']; ice = vl <= x <= vl + W / z and vt <= y <= vt + 1080.0 / z
        ic.append('%s: %s (kadraj x %d..%d, y %d..%d)' % (ad, 'ICINDE' if ice else 'disinda', vl, vl + W / z, vt, vt + 1080.0 / z))
    print('yol %d basi (%d,%d): %s' % (pi + 1, x, y, ' | '.join(ic)))
