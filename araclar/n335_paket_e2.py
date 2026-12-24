# N335: E asset tabanli genel paket (plaka cizme yok). python -X utf8 -E araclar/n335_paket_e2.py <h> <stage_key> <E_asset_adi> "<sahne>" "<ring_temizle>" "<yol_sonu_temizle>"
# Girdi: notlar/inceleme/n328/<key>_takim.json (n318_takim), yuva+F: harita_denetim (TABLO). Cikti: teslim/tek/<h>_onhazirlik/
import os, sys, json, cv2, numpy as np
from PIL import Image
sys.dont_write_bytecode = True
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); SP = os.path.abspath(os.path.join(KO, '..'))
h, key, asset, sahne, ring_t, end_t = sys.argv[1:7]
sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import harita_denetim as HD
v = HD.veri()['harita_' + key]; os.chdir(cw)
d = os.path.join(KO, 'teslim/tek/%s_onhazirlik' % h); os.makedirs(d, exist_ok=True)
S = 1 / 2.395; W2 = lambda x, y: ((x + 687.4) * S, (y + 722) * S)
spots = [[round(a), round(b)] for a, b in v['spots']]; F = v['paths'][0][-1]
T = json.load(open(os.path.join(KO, 'notlar/inceleme/n328/%s_takim.json' % key))); halka = np.array(T['halka_E_tuval_px'], np.int32)
im0 = Image.open(os.path.join(KO, 'assets/%s.webp' % asset)).convert('RGB').resize((1536, 1024), Image.LANCZOS); im0.save(os.path.join(d, '1_sablon.png'))
im = cv2.cvtColor(np.array(im0), cv2.COLOR_RGB2BGR); sp = [tuple(round(q) for q in W2(x, y + 22)) for x, y in spots]
for i, (x, y) in enumerate(sp): cv2.ellipse(im, (x, y), (46, 24), 0, 0, 360, (0, 200, 0), 4); cv2.putText(im, 'G%d' % (i + 1), (x - 16, y + 7), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
cv2.polylines(im, [halka.reshape(-1, 1, 2)], True, (255, 90, 0), 3, cv2.LINE_AA); c = halka.mean(0).astype(int); cv2.putText(im, 'KEEP BARE FLAT GROUND', (int(c[0]) - 150, int(c[1])), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 90, 0), 2, cv2.LINE_AA)
Fp = tuple(round(q) for q in W2(*F)); fb = (Fp[0] - 70, Fp[1] - 35, Fp[0] + 70, Fp[1] + 35); cv2.rectangle(im, fb[:2], fb[2:], (0, 140, 255), 4)
cv2.imwrite(os.path.join(d, '3_duzeltme_isaretli.png'), im); json.dump(spots, open(os.path.join(d, 'yuva_dunya.json'), 'w')); json.dump(dict(yuva_px=sp, yuva_dunya=spots, F=list(Fp)), open(os.path.join(d, 'yuva.json'), 'w'))
N = len(sp); sl = ' '.join('Tower spot G%d: the GREEN ELLIPSE at Image 3 (%d,%d).' % (i + 1, x, y) for i, (x, y) in enumerate(sp)); G = ', '.join('G%d (%d,%d)' % (i + 1, x, y) for i, (x, y) in enumerate(sp))
t = f"""You are correcting the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {sahne}

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved, already complete painting. Do NOT extend or crop it.
- Image 3 (3_duzeltme_isaretli.png, 1536x1024): the same painting with MARKINGS: GREEN ellipse (G1..G{N}) = a tower spot: leave plain, flat, open ground there (the game adds the tower base itself; NO plate is painted); ORANGE rectangle (letter F) = the road end; thin BLUE outline labelled KEEP BARE FLAT GROUND = the ground where the game will place the castle. The markings only show positions; they must NOT appear in the result. Image 3 and Image 1 use the same pixel coordinates.

TASK (three jobs in ONE pass, output ONE image)
1. TOWER SPOTS: NO PLATES. {sl} The painting already contains round stone build plates at these places: repaint every one of them (and any other round stone plate anywhere in the picture) as plain flat open ground of the surrounding type, with no ring, rim, pad or shadow left; the game draws all tower bases itself. COVER WITH THE SAME GROUND: where a stone, plank, post, reed, rock, prop, flag or old faint ground mark stands in or touches the ellipses at {G}, paint it over with the same flat ground so each ellipse and about 40 px around it is plain open ground. Everything else near the spots stays as painted.
2. BRIDGE FOOT TRANSITION (road end). The game road ends at F at about Image 3 ({Fp[0]},{Fp[1]}), inside the ORANGE rectangle from ({fb[0]},{fb[1]}) to ({fb[2]},{fb[3]}). The existing road already runs to this place: keep it, and let it end flat and open inside the orange rectangle (same width, colour and material as the road, no hard seam). {end_t} Paint ONLY this ground; draw no castle, bridge, stairs, gate, courtyard or wall.
3. KEEP BARE FLAT GROUND. Inside the thin BLUE outline leave bare, flat, empty ground the size of the outline, continuing the surrounding ground type of the painting. {ring_t} This is where the game places the castle: do NOT draw any castle, courtyard, wall, gate, bridge or tower. The BLUE outline and its label must not appear in the result.
Everything outside these jobs stays identical to Image 1, repainted only where the jobs require and blended seamlessly. Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

FORBIDDEN
- Any change to the course or width of the roads (except the road end in job 2); any build plate, platform or stone ring anywhere in the picture; leftover green/orange/blue marks, outlines or text; new characters, soldiers, enemies, animals; new buildings, walls, towers or courtyard; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling; zooming, cropping or moving the picture.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. Before painting, look at all inputs and ask yourself what would make this look better in the game: richer colour, light, material, texture, atmosphere, more natural ground. If you have a better idea than the text above, USE IT.
LOCKED, never change, because the game code depends on it: the course, width and ends of the roads (the road end F at the marked place), the places of the {N} marked tower spots G1 to G{N} (plain flat open ground, no build plate is painted there), the flat empty ground left for the castle inside the BLUE outline, the frame and scale, the image size 1536x1024 and the file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
AFTER THE IMAGE: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: harita_{h}_duzeltilmis.png
"""
open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(t); print(d, N, Fp)
