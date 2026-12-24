# N335: E asset tabanli GENEL paket (spec json ile): python -X utf8 -E araclar/n335_paket_e3.py <spec.json>  (Image 1 = E asset, genisletme YOK)
import os, sys, json, cv2, numpy as np
from PIL import Image
SPEC = json.load(open(sys.argv[1], encoding='utf-8'))
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); key = SPEC['key']; h = SPEC['h']
d = os.path.join(KO, 'teslim/tek/%s_onhazirlik' % SPEC.get('dir', h)); os.makedirs(d, exist_ok=True)
S = 1 / 2.395; W2 = lambda x, y: ((x + 687.4) * S, (y + 698) * S)
yd = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h))); spots = yd['spots']; F = yd['castle']
T = json.load(open(os.path.join(KO, 'notlar/inceleme/n328/%s_takim.json' % key))); import sys; sys.path.insert(0, os.path.join(KO, '..', 't270', 'araclar')); import n325_tablo as N325; _H = N325.halka(tuple(F), T['G']); halka = np.array([W2(a, b) for a, b in _H], np.int32)  # N335 duzeltme: E halkasi dunya halkasindan E modeliyle
im0 = Image.open(os.path.join(KO, 'assets/%s.webp' % SPEC['asset'])).convert('RGB').resize((1536, 1024), Image.LANCZOS); im0.save(os.path.join(d, '1_sablon.png'))
im = cv2.cvtColor(np.array(im0), cv2.COLOR_RGB2BGR); sp = [tuple(round(v) for v in W2(x, y + 22)) for x, y in spots]
for i, (x, y) in enumerate(sp): cv2.ellipse(im, (x, y), (46, 24), 0, 0, 360, (0, 200, 0), 4); cv2.putText(im, 'G%d' % (i + 1), (x - 16, y + 7), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
cv2.polylines(im, [halka.reshape(-1, 1, 2)], True, (255, 90, 0), 3, cv2.LINE_AA); c = halka.mean(0).astype(int); cv2.putText(im, 'KEEP BARE FLAT GROUND', (int(c[0]) - 150, int(c[1])), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 90, 0), 2, cv2.LINE_AA)
Fp = tuple(round(v) for v in W2(*F)); fb = (Fp[0] - 70, Fp[1] - 35, Fp[0] + 70, Fp[1] + 35); cv2.rectangle(im, fb[:2], fb[2:], (0, 140, 255), 4)
GX = T['G']; cx0 = round((F[0] - 0.115 * GX + 687.4) * S); cx1 = round((F[0] + 0.885 * GX + 687.4) * S); cy0 = round((F[1] - 0.915 * GX + 698) * S); cy1 = round((F[1] + 0.085 * GX + 698) * S); cv2.rectangle(im, (cx0, cy0), (cx1, cy1), (0, 255, 255), 3)
X = [tuple(q) for q in SPEC['X']] + [tuple(q) for q in SPEC.get('X_ek', [])]  # N340: X_ek = ayri REMOVE cumlesindeki ek X (orn. maden kulubesi)
for a, b in X: cv2.line(im, (a-18, b-18), (a+18, b+18), (0, 0, 255), 6); cv2.line(im, (a-18, b+18), (a+18, b-18), (0, 0, 255), 6)
cv2.imwrite(os.path.join(d, '3_duzeltme_isaretli.png'), im); json.dump(spots, open(os.path.join(d, 'yuva_dunya.json'), 'w')); json.dump(dict(yuva_px=sp, yuva_dunya=spots, F=list(Fp), model='E: x=(X+687.4)/2.395,y=(Y+698)/2.395'), open(os.path.join(d, 'yuva.json'), 'w'))
sl = ' '.join('Tower spot G%d: the GREEN ELLIPSE at Image 3 (%d,%d).' % (i + 1, x, y) for i, (x, y) in enumerate(sp)); N = len(sp)
_XM = X[:len(SPEC['X'])]; XS = ', '.join('the RED X at Image 3 (%d,%d)' % q for q in _XM[:-1]) + ' and ' + 'the RED X at Image 3 (%d,%d)' % _XM[-1]
t = f"""You are correcting the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {SPEC['sahne']}

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved, already extended painting. It is already a complete frame: do NOT extend or crop it.
- Image 3 (3_duzeltme_isaretli.png, 1536x1024): the same painting with MARKINGS: GREEN ellipse (G1..G{N}) = a tower spot: leave plain, flat, open ground there (the game adds the tower base itself; NO plate is painted); ORANGE rectangle (letter F) = the road end; thin BLUE outline labelled KEEP BARE FLAT GROUND = the ground where the game will place the castle; RED X = the old painted castle plaza (or the small mine) to REMOVE; thin YELLOW rectangle (x {cx0}-{cx1}, y {cy0}-{cy1}) = the full size of the castle the game places there (do NOT draw it; {SPEC.get('sari_not','nothing tall may be painted inside it except the road')}). The markings only show positions; they must NOT appear in the result. Image 3 and Image 1 use the same pixel coordinates.

TASK (three jobs in ONE pass, output ONE image)
1. TOWER SPOTS: NO PLATES. {sl} Do NOT paint any build plate, platform, stone ring, pad or base anywhere. Inside and just around each green ellipse leave only plain, flat, open ground of the surrounding type: where a stone, grave, bush, fire, ruin piece, pole or debris reaches into or touches an ellipse, paint it over with the same flat ground. Everything else near the spots stays as painted ({SPEC['cover'].format(sp=sp)}) (EVERY round stone plate that is painted anywhere in the picture is repainted as plain flat ground too, including the old plate under and beside the ellipses; the game draws all tower bases itself).
2. BRIDGE FOOT TRANSITION (road end). The game road ends at F at about Image 3 ({Fp[0]},{Fp[1]}), inside the ORANGE rectangle from ({fb[0]},{fb[1]}) to ({fb[2]},{fb[3]}). {SPEC['yol_sonu']} Paint ONLY this ground; draw no castle, bridge, stairs, gate, courtyard or wall.

REMOVE the old painted castle courtyard: {SPEC['avlu_tarif']}, marked by {XS}. Repaint the whole area as bare, flat, empty ground of the surrounding {SPEC['zemin']} (same colour, texture and light as the open ground next to it); no paving, wall, post, banner or stone edge may remain, and do NOT draw any new courtyard, castle, wall or plaza. KEEP BARE FLAT GROUND: inside the thin BLUE outline leave bare, flat, empty ground (props, rocks, graves, trees, fences, lanterns and debris inside the outline are painted over with the same bare ground); this is where the game places the castle: do NOT draw any castle, courtyard, wall, gate, bridge or tower. The BLUE outline and its label must not appear in the result.{SPEC.get('ek_remove','')}
Everything outside these jobs stays identical to Image 1, repainted only where the jobs require and blended seamlessly. Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

FORBIDDEN
- Any change to the course or width of the roads (except the road end in job 2); any build plate, platform or stone ring anywhere in the picture; leftover green/orange/blue/red/yellow marks, outlines or text; new characters, soldiers, enemies, animals; new buildings, walls, towers or courtyard; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling; zooming, cropping or moving the picture.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. Before painting, look at all inputs and ask yourself what would make this look better in the game: richer colour, light, material, texture, atmosphere, more natural ground. If you have a better idea than the text above, USE IT.
LOCKED, never change, because the game code depends on it: the course, width and ends of the roads (the road end F at the marked place), the places of the {N} marked tower spots G1 to G{N} (plain flat open ground, no build plate is painted there), the flat empty ground left for the castle inside the BLUE outline and the full castle area inside the YELLOW rectangle (x {cx0}-{cx1}, y {cy0}-{cy1}, kept free of new objects), the frame and scale, the image size 1536x1024 and the file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
AFTER THE IMAGE: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: harita{SPEC['h'][1:3]}_{SPEC['h'][3:]}_duzeltilmis_e.png
"""
open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(t); print(d, sp, Fp)
