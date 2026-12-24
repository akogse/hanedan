# N329 v2 paket: spec_<h>.json (eski) + yol json + takim json -> spec_<h>_v2.json, yol_duzeni, yama, paket, n303. python -X utf8 -E araclar/n318_v2.py <key> <h> "<yuva x,y;...>"
import sys, os, json, subprocess
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); YD = os.path.join(SP, 'yd'); key, h, S = sys.argv[1:4]
J_EK = open(os.path.join(YD, 'ek_%s.txt' % h), encoding='utf-8').read() if os.path.exists(os.path.join(YD, 'ek_%s.txt' % h)) else ''
K = [[float(a) for a in s.split(',')] for s in S.split(';')]; o = json.load(open(os.path.join(YD, 'yol_%s.json' % h))); F = o['castle']
sp = json.load(open(os.path.join(YD, 'spec_%s.json' % h))); sys.path.insert(0, SP + '/t270/araclar'); _cw = os.getcwd(); os.chdir(SP + '/t270'); import e_paketi_uret as _E, duzeltme2_genel as _D; _tb = _E.tablo()['harita_' + key]; _k, _Gx, _Gy, _Gw, _s = _D.geom(_tb, 1536); os.chdir(_cw)
Fp = [round((F[0] - _Gx) * _s), round((F[1] - _Gy) * _s)]; J = o['paths'][0][-2]; Jp = [round((J[0] - _Gx) * _s), round((J[1] - _Gy) * _s)]
sp['yuva_dunya'] = K; sp['F'] = Fp; sp['F_kutu'] = [Fp[0] - 80, Fp[1] - 40, Fp[0] + 80, Fp[1] + 40]; sp['takim'] = 'notlar/inceleme/n328/%s_takim.json' % key
for k in ('kirmizi_xler', 'kirmizi_cizgi', 'kirmizi_acik', 'rem_par', 'ek_is'): sp.pop(k, None)
sp['njob'] = 'three'; sp['legend_ek'] = '; thin BLUE outline labelled KEEP BARE FLAT GROUND = the ground where the game will place the castle with its courtyard'
sp['f_is'] = "The game road ends at F at about Image 3 ({F0},{F1}) (in Image 1 about ({Fi0},{Fi1})), inside the ORANGE rectangle from ({X0},{Y0}) to ({X1},{Y1}). The road follows the existing road until about Image 3 (%d,%d), then continue it as a worn flagstone path (soil mixed with stone or cobbles, ragged scattered edges, same width and colour as the road, blending softly into the existing road, no hard seam) to F. Any other old road stretch that now leads away from this route inside or next to the BLUE outline is painted over with the surrounding ground." % tuple(Jp)
sp['keep_par'] = "\nKEEP BARE FLAT GROUND. Inside the thin BLUE outline (label KEEP BARE FLAT GROUND) leave bare, flat, empty ground the size of the outline, continuing the surrounding ground of the map: old road stretches, props, rocks, ropes, bones, debris, lava, bridges, cliffs, arches, walls, fences, fires, trees, poles and ships inside the outline are painted over with the same bare ground; no plate stands inside it. This is where the game places the castle with its courtyard: do NOT draw any castle, courtyard, wall, gate, bridge or tower. The BLUE outline and its label must not appear in the result.\n\n"
sp['keep_par'] = sp['keep_par'] + (J_EK if os.path.exists(os.path.join(YD, 'ek_%s.txt' % h)) else '')
sp['locked_ek'] = ' and inside the BLUE outline'; _ek = os.path.join(YD, 'ek_%s.json' % h)
if os.path.exists(_ek): sp.update(json.load(open(_ek, encoding='utf-8')))
json.dump(sp, open(os.path.join(YD, 'spec_%s_v2.json' % h), 'w'))
y = dict(harita=key, paths=o['paths'], castle=o['castle'], ankraj=o['ankraj'], spots=K, not_='kol A N329: F kaydirma + takim halkasi; oyun.js yamasi: paths/spots/castle/ankraj'); json.dump(y, open(os.path.join(YD, 'yol_duzeni_%s.json' % h), 'w'))
os.makedirs(os.path.join(KO, 'notlar/inceleme/n318'), exist_ok=True); json.dump(y, open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h), 'w'))
f = os.path.join(KO, 'notlar/inceleme/n299/kopru_ayagi/%s.json' % h); j = json.load(open(f, encoding='utf-8')); j['kopru_ayagi_resim_px'] = Fp; j['tablo_yol_sonu_px'] = Fp; j['yontem'] = j['yontem'][:200] + ' | v2 (N329): F kaydirildi, takim halkasi'; json.dump(j, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
subprocess.run(['git', 'checkout', 'kaynak/oyun.js'], cwd=KO, capture_output=True)
print(subprocess.run([sys.executable, '-X', 'utf8', '-E', 'araclar/n318_yama.py', key, os.path.join(YD, 'yol_duzeni_%s.json' % h), 'notlar/inceleme/n318/yol_duzeni_%s.patch' % h, '--tut'], cwd=KO, capture_output=True, text=True).stdout)
subprocess.run([sys.executable, '-X', 'utf8', '-E', 'araclar/n318_paket.py', key, os.path.join(YD, 'spec_%s_v2.json' % h)], cwd=KO, capture_output=True)
r = subprocess.run([sys.executable, '-X', 'utf8', '-E', 'araclar/n303_kontrol.py', key, '--yuva', 'teslim/tek/%s_onhazirlik/yuva_dunya.json' % h, '--paket', 'teslim/tek/%s_onhazirlik' % h, '--rapor', 'teslim/tek/%s_onhazirlik/kontrol_raporu.md' % h, '--takim=%d' % json.load(open(os.path.join(KO, 'notlar/inceleme/n328/%s_takim.json' % key)))['G']], cwd=KO, capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1')).stdout
for l in r.splitlines():
    if l[:2] in ('1.', '2.', '3.', '4.', '5.', '6.', '7.', '8.'): print(l[:210])
subprocess.run(['git', 'checkout', 'kaynak/oyun.js'], cwd=KO, capture_output=True)
