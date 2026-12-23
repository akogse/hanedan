# N296 (kullanici karari h10t B): AVLU GENISLETME ZIP'i (E'li 4 harita: h10t h11t h15t h10d). Girdi: E bagli resim (gb2 assets *_e.webp, tam tuval 3:2 -> 1536x1024),
# kale boyu = G_hedef (n277/g_hedef.json), yeni avlu zemin ayak izi = 0.90G x 0.33G (mavi cerceve, n295 B onizleme). KALE CIZDIRILMEZ (sprite). Cikti: teslim/e_paketi_v2/kullanici/NN_haritaNN_avlu/{1_resim.png,2_referans_B.jpg,3_duzeltme_isaretli.png,istem.txt} + E_avlu-4.zip
import os, sys, json, re, zipfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); KO10 = os.path.dirname(HERE); SP = os.path.dirname(KO10); GB2 = os.path.join(SP, 'gb2')
sys.path.insert(0, os.path.join(GB2, 'araclar'))
import numpy as np, cv2
from PIL import Image
import e_paketi_uret as E, duzeltme2_genel as D
assert os.path.abspath(E.KOK) == os.path.abspath(GB2)
SAHNE = {'stage10_tam': 'Harita 10 (autumn ruins with a carved stone face, gargoyle statues and a winding road, castle courtyard at the right)',
         'stage11_tam': 'Harita 11', 'stage15_tam': 'Harita 15', 'stage10_donus': 'Harita 10 return'}
SAHNE.update(json.load(open(os.path.join(HERE, 'n296_sahne.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'n296_sahne.json')) else {})
def hnn(k):
    m = re.match(r'stage(\d+)_(tam|donus)', k); return 'harita%02d_%s' % (int(m.group(1)), m.group(2))
def hazirla(key, sira):
    T = E.tablo(); tb = T['harita_' + key]; gj = json.load(open(os.path.join(GB2, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); cw, ch = gj['yeni_tuval_px']
    ps = gj.get('parcalar'); names = [q['img'] for q in ps] if ps else ['tablo_%s_e' % key]
    ims = [Image.open(os.path.join(GB2, 'assets', n + '.webp')).convert('RGB') for n in names]; W = sum(i.width for i in ims); big = Image.new('RGB', (W, ims[0].height)); x = 0
    for i in ims: big.paste(i, (x, 0)); x += i.width
    base = big.resize((1536, 1024), Image.LANCZOS); kt, Gx, Gy, Gw, s = D.geom(tb, cw); fx, fy = 1536.0 / cw, 1024.0 / ch
    Pw = lambda p: ((p[0] - Gx) * s * fx, (p[1] - Gy) * s * fy)
    av = json.load(open(os.path.join(KO10, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); gh = json.load(open(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n277', 'g_hedef.json'), encoding='utf-8'))[key]['G_hedef']
    poly = np.array([Pw(p) for p in av['avlu_poligon_dunya']]); ic_w = av['avlu_ic_genislik_dunya']
    wp, dp = 0.90 * gh * s * fx, 0.33 * gh * s * fy; cx = float(poly[:, 0].mean()); yb = float(poly[:, 1].max()); cx = min(max(cx, wp / 2 + 30), 1536 - wp / 2 - 30)
    rect = (cx - wp / 2, yb - dp, cx + wp / 2, yb)
    im = cv2.cvtColor(np.asarray(base), cv2.COLOR_RGB2BGR); mk = im.copy()
    cv2.polylines(mk, [poly.astype(np.int32).reshape(-1, 1, 2)], True, (0, 255, 255), 2, cv2.LINE_AA)   # mevcut avlu (sari-turuncu ince)
    HAY = os.path.exists(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n299', 'hayalet', key + '.json'))
    if not HAY: cv2.rectangle(mk, (int(rect[0]), int(rect[1])), (int(rect[2]), int(rect[3])), (255, 220, 0), 4, cv2.LINE_AA)
    if not HAY: cv2.putText(mk, 'NEW FLOOR >= %dx%d px' % (round(wp), round(dp)), (int(rect[0]) + 8, int(rect[1]) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 220, 0), 2, cv2.LINE_AA)
    d = os.path.join(KO10, 'teslim', 'e_paketi_v2', 'kullanici', '%02d_%s_avlu' % (sira, hnn(key))); os.makedirs(d, exist_ok=True)
    cv2.imwrite(os.path.join(d, '1_resim.png'), im); cv2.imwrite(os.path.join(d, '3_duzeltme_isaretli.png'), mk)
    ref = os.path.join(SP, 't270', 'notlar', 'inceleme', 'n295', key + '_AB.jpg'); refvar = os.path.exists(ref)
    if refvar: shutil.copy(ref, os.path.join(d, '2_referans_B.jpg'))
    oj = json.load(open(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n295', key + '_olcum.json'), encoding='utf-8')); kb = oj['B_isik']['kapiMerkez']; ys = oj['B_isik']['yolSon']; uz = ((kb[0] - ys[0]) ** 2 + (kb[1] - ys[1]) ** 2) ** 0.5; upct = 100.0 * uz / (cw / s)
    mevcut_w = float(poly[:, 0].max() - poly[:, 0].min()); mevcut_d = float(poly[:, 1].max() - poly[:, 1].min())
    ref_txt = ("- Image 2 (2_referans_B.jpg): a screenshot comparison of the game (left: today, right: the target; the castle in the right panel is only a size preview). It shows only HOW BIG the castle will be in the game; the castle is drawn by the game engine, NOT by you. The thin blue frame in the right panel is the floor area the new courtyard must provide.\n" if refvar else '')
    n3 = 3 if refvar else 2
    prompt = f"""You are enlarging ONE part of the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {SAHNE[key]}.

INPUTS
- Image 1 (1_resim.png, 1536x1024, 3:2): the approved full illustration. Everything in it stays exactly as it is except the courtyard job below.
{ref_txt}- Image {n3} (3_duzeltme_isaretli.png, 1536x1024): the same illustration with MARKINGS: the thin YELLOW outline = the current castle courtyard (floor enclosed by the stone wall); the CYAN rectangle = the MINIMUM paved floor area the new courtyard must cover (about {round(wp)} px wide and {round(dp)} px deep in the 1536-px-wide image; today's courtyard is only about {round(mevcut_w)} x {round(mevcut_d)} px). The markings only show positions; they must NOT appear in the result.

TASK (one job, output ONE image)
1. COURTYARD ENLARGEMENT. Replace the current small courtyard by a larger one that covers the cyan rectangle completely: paint the larger paved courtyard floor, the new surrounding stone wall with crenellations, banners and the courtyard gate, in exactly the same style, height, stone texture, weathering and perspective as the existing wall and gate. ROAD CONNECTION: the road itself must NOT be redrawn or moved. The new gate sits further from the road end than the old one (the castle becomes bigger), so the new gate threshold and the new courtyard floor must be joined to the END of the road by a short stone bridge or a few steps: the road ends right in front of the gate and the paved floor/gate threshold touches the bridge at the road end, no gap, no grass strip between road end and gate. The new gate threshold sits about {round(uz)} px (world units, about {upct:.0f}% of the image width) further from the road end than the old one; extend the bridge/stairs naturally so the road end meets the new gate (do not redraw the road). The new wall may push outward (away from the road, toward the picture edge and the back) and the old wall pieces that are now inside are removed. Everything outside the enlarged courtyard (every build plate, every road, terrain, props, vegetation, sky, fog, light, colours) stays identical and is repainted only where the enlarged courtyard and its wall need it, blended seamlessly.
The courtyard floor must stay completely EMPTY: do NOT draw a castle, keep, tower, house, tent, statue, stairs inside it, nothing on the floor except the paving stones (the game places the castle itself on it).
Output exactly 1536x1024 pixels (3:2), one PNG, no transparency, no flat-colour bands, same framing as Image 1 (no zooming, cropping or shifting).

FORBIDDEN
- Any castle, keep, fortress building or tower inside or on the courtyard; any new build plates, round stone platforms, characters, soldiers, enemies, animals; any change to the course or width of the roads; moving, adding or removing any build plate; leftover yellow, blue, orange, red or green marks, ghost, text or outline marks; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling the picture; zooming, cropping or moving the illustration.

OUTPUT FILE NAME: {hnn(key)}_avlu_duzeltilmis.png
"""
    if HAY:
        hj = json.load(open(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n299', 'hayalet', key + '.json'), encoding='utf-8'))
        prompt = re.sub(r"the CYAN rectangle = the MINIMUM paved floor area.*?The markings only show positions", "the translucent GHOST = the fixed castle (its ground footprint, its bridge and the direction its gate faces; ghost footprint roughly %d x %d px in the 1536-px-wide image) and the BLUE frame = the area around the ghost that the new courtyard must cover completely (today's courtyard is only about %d x %d px). The translucent ghost is a placement guide only: paint NO castle, NO ghost, NO outline in the final image. The markings only show positions" % (round(wp), round(dp), round(mevcut_w), round(mevcut_d)), prompt, flags=re.S)
        prompt = prompt.replace("covers the cyan rectangle completely", "covers the whole BLUE frame and the ghost with a margin: the paved floor spreads under the whole ghost footprint, the new wall, gate and the bridge-foot ramp wrap tightly around the ghost, in the exact size the ghost needs (the size is FIXED: not smaller, not larger)")
    open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(prompt)
    assert Image.open(os.path.join(d, '1_resim.png')).size == (1536, 1024) and rect[0] >= 0 and rect[2] <= 1536 and rect[1] >= 0, (key, rect)
    print(key, 'G_hedef', gh, 'yeni zemin px %dx%d' % (wp, dp), 'mevcut %dx%d' % (mevcut_w, mevcut_d), 'rect', [round(v) for v in rect], 'ref', refvar, flush=True)
    return d, os.path.join(d, '1_resim.png'), refvar
if __name__ == '__main__':
    out = []
    for i, k in enumerate(sys.argv[1:]): out.append(hazirla(k, 51 + i))
