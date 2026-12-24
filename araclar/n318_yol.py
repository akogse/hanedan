# N329: F secimi -> yol json (yd/yol_<h>.json): her yol en yakin kose + F. python -X utf8 -E araclar/n318_yol.py <key> <Fx> <Fy> <cikti.json>
import sys, os, json
import numpy as np
sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import harita_denetim as HD
key = sys.argv[1]; F = np.array([float(sys.argv[2]), float(sys.argv[3])]); d = HD.veri()['harita_' + key]; os.chdir(cw)
off = (d['ankraj'][0] - d['castle'][0], d['ankraj'][1] - d['castle'][1]); P = []
for p in d['paths']:
    p = np.array(p, float); j = int(np.argmin(np.hypot(*(p[:-1] - F).T))); j = j - 1 if (j > 0 and np.dot(F - p[j], p[j] - p[j - 1]) < 0) else j; P.append([list(map(float, q)) for q in p[:j + 1]] + [list(map(float, F))])
json.dump(dict(paths=P, castle=list(map(float, F)), ankraj=[F[0] + off[0], F[1] + off[1]]), open(sys.argv[4], 'w')); print('ok', len(P[0]), 'ankraj', F + np.array(off))
