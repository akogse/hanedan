# N318: ON HAZIRLIK paketi (kol A). python -X utf8 -E araclar/n318_paket.py <stage_key> <spec.json>  -> teslim/tek/<h>_onhazirlik/ (1_sablon, 2_kenar_referansi, 3_duzeltme_isaretli, istem.txt, yuva*.json)
# spec: yuva_dunya [[x,y]..], F [x,y] (orijinal 1536 px), F_kutu [x0,y0,x1,y1], sahne, kenar, f_is (EN metin; {F} {Fi1} yer tutucu)
import sys, os, json, re, cv2, numpy as np
sys.dont_write_bytecode = True
from PIL import Image
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); key = sys.argv[1]; S = json.load(open(sys.argv[2], encoding='utf-8'))
m = re.match(r'stage(\d+)_(tam|donus)', key); h = 'h%02d%s' % (int(m.group(1)), 't' if m.group(2) == 'tam' else 'd'); nn = 'harita%02d_%s' % (int(m.group(1)), m.group(2))
d = os.path.join(KO, 'teslim', 'tek', h + '_onhazirlik'); os.makedirs(d, exist_ok=True)
sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270'); import e_paketi_uret as E, duzeltme2_genel as D; tb = E.tablo()['harita_' + key]; kt, Gx, Gy, Gw, s = D.geom(tb, 1536); os.chdir(cw)
ic_w, ic_h, ox, oy = 1203, 802, 166, 111
_L0 = Image.open(os.path.join(KO, 'assets', S.get('asset', 'tablo_%s' % key) + '.webp')).convert('RGB'); IH = round(1536 * _L0.size[1] / _L0.size[0])  # N335: 3:2 disi resim (h13d 1.876): tam genislik, IH yukseklik, tuval ortasina
if IH != 1024: ic_h = round(ic_w * IH / 1536); oy = round((1024 - ic_h) / 2)
L = _L0.resize((1536, IH), Image.LANCZOS)
can = Image.new('RGBA', (1536, 1024), (0, 0, 0, 0)); can.paste(L.resize((ic_w, ic_h), Image.LANCZOS).convert('RGBA'), (ox, oy)); can.save(os.path.join(d, '1_sablon.png'))
sw = int(1536 * 0.15); ref = Image.new('RGB', (sw * 2 + 8, IH), (255, 255, 255)); ref.paste(L.crop((0, 0, sw, IH)), (0, 0)); ref.paste(L.crop((1536 - sw, 0, 1536, IH)), (sw + 8, 0)); ref.save(os.path.join(d, '2_kenar_referansi.png'))
W = S['yuva_dunya']; sp = [(round((x - Gx) * s), round((y + 22 - Gy) * s)) for x, y in W]
json.dump(W, open(os.path.join(d, 'yuva_dunya.json'), 'w')); json.dump(dict(yuva_px=sp, yuva_dunya=W, F=S['F']), open(os.path.join(d, 'yuva.json'), 'w'))
im = cv2.cvtColor(np.array(L), cv2.COLOR_RGB2BGR)
for i, (x, y) in enumerate(sp): cv2.ellipse(im, (x, y), (46, 24), 0, 0, 360, (0, 200, 0), 4); cv2.putText(im, 'G%d' % (i + 1), (x - 16, y + 7), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
x0, y0, x1, y1 = S['F_kutu']
for (a, b) in S.get('kirmizi_xler', []): cv2.line(im, (a-18, b-18), (a+18, b+18), (0, 0, 255), 6); cv2.line(im, (a-18, b+18), (a+18, b-18), (0, 0, 255), 6)
for (a, b, c, e) in S.get('kirmizi_cizgi', []): cv2.line(im, (a, b), (c, e), (0, 0, 255), 4)
if S.get('takim'):
    _t = json.load(open(os.path.join(KO, S['takim']), encoding='utf-8')); _p = np.array([[(a - 166.75) / 0.7829, (b - 111.17) / 0.7829] for a, b in _t['halka_E_tuval_px']], np.int32)
    cv2.polylines(im, [_p.reshape(-1, 1, 2)], True, (255, 90, 0), 3, cv2.LINE_AA); _c = _p.mean(0).astype(int); cv2.putText(im, 'KEEP BARE FLAT GROUND', (int(_c[0]) - 150, int(_c[1])), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 90, 0), 2, cv2.LINE_AA)
if S.get('yol_cizgi'): cv2.polylines(im, [np.array(S['yol_cizgi'], np.int32).reshape(-1, 1, 2)], False, (0, 255, 255), 4, cv2.LINE_AA)
cv2.rectangle(im, (x0, y0), (x1, y1), (0, 140, 255), 4); cv2.imwrite(os.path.join(d, '3_duzeltme_isaretli.png'), im)
T_ = lambda p: (round(ox + p[0] * ic_w / 1536), round(oy + p[1] * ic_h / IH)); F = S['F']; Fi = T_(F)
pl = ' '.join('Tower spot G%d: the GREEN ELLIPSE at Image 3 (%d,%d) (Image 1 about (%d,%d)).' % (i + 1, x, y, *T_((x, y))) for i, (x, y) in enumerate(sp))
fis = S['f_is'].format(F0=F[0], F1=F[1], X0=x0, Y0=y0, X1=x1, Y1=y1, Fi0=Fi[0], Fi1=Fi[1])
NPL = len(sp)
t = f"""You are correcting AND extending the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {S['sahne']}.

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved illustration sits in the middle of the frame at reduced size ({ic_w}x{ic_h} px, centred, left edge x={ox}, top edge y={oy}). The margins around it are EMPTY (transparent).
- Image 2 (2_kenar_referansi.png): crops of the left edge (left half) and the right edge (right half) of the approved illustration at full resolution: reference for texture, colour, brush style and detail when you extend the margins.
- Image 3 (3_duzeltme_isaretli.png, 1536x{IH}): the same illustration at full size with MARKINGS: GREEN ellipse (G1..G{len(sp)}) = a tower spot: leave plain, flat, open ground there (the game adds the tower base itself; NO plate is painted); ORANGE rectangle (letter F) = the road end{S.get('kirmizi_acik','')}{S.get('legend_ek','')}. The markings only show positions; they must NOT appear in the result. To map a position from Image 3 to Image 1: x1 = {ox} + x3*{ic_w/1536:.4f}, y1 = {oy} + y3*{ic_h/IH:.4f}.

TASK ({S.get('njob','three')} jobs in ONE pass, output ONE image)
1. EXTEND THE FRAME: fill the empty margins of Image 1 so the whole frame becomes one continuous painting: continue every element touching the edge of the illustration straight outward, same light, palette, brush style and detail; same horizon height; no blur, no mirrored or repeated copies. Edge specifics: {S['kenar']}
2. TOWER SPOTS: NO PLATES. {pl} Do NOT paint any build plate, platform, stone ring, pad or base anywhere. Inside and just around each green ellipse leave only plain, flat, open ground of the surrounding type: where a stone, bone tip, rock, bush, fire, smoke, {S.get('lav_s', 'lava')}, crater edge, ruin piece, pole, debris or an old faint round ground mark reaches into or touches an ellipse, paint it over with the same flat ground. Everything else near the spots stays as painted.
3. BRIDGE FOOT TRANSITION (road end). {fis}{S.get('ek_is','')} Paint ONLY this ground; draw no castle, bridge, stairs, gate, courtyard or wall.

{S.get('rem_par','')}{S.get('keep_par','')}The corrected illustration stays in the middle of the frame at the same size and position as in Image 1; everything outside the jobs stays identical, repainted only where the jobs require and blended seamlessly.
Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

FORBIDDEN
- Any change to the course or width of the roads (except the road stretch you paint in job 3); any build plate, platform or stone ring anywhere in the picture; leftover green/orange/blue/red{'/yellow' if S.get('yol_cizgi') else ''} marks, outlines or text; new characters, soldiers, enemies, animals; new buildings, walls, towers or courtyard; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling; zooming, cropping or moving the illustration.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. Before painting, look at all inputs and ask yourself what would make this look better in the game: richer colour, light, material, texture, atmosphere, a more convincing continuation of the edges, more natural ground around the plates. If you have a better idea than the text above, USE IT.
LOCKED, never change, because the game code depends on it: the course, width and ends of the roads (the road end F at the marked place), the places of the {NPL} marked tower spots G1 to G{NPL} (plain flat open ground, no build plate is painted there), the flat empty ground left for the castle beyond F{S.get('locked_ek','')}, the frame and scale (the approved illustration stays at {ic_w}x{ic_h} px at x={ox}, y={oy} of Image 1), the image size 1536x1024 and the file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
AFTER THE IMAGE: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: {nn}_duzeltilmis_genis.png
"""
open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(t); print(d, len(sp), sp)
