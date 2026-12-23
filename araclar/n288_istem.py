# N288: SORUNLU haritalar icin duzeltme istem taslaklari (ZIP YOK). gb2 (genis-baglama2: E bagli TABLO + dokular) uzerinde calisir, ciktiyi ko10 n280/istem_taslak'a yazar.
#   python -X utf8 -E araclar/n288_istem.py normal stage3_tam stage5_tam ...   (genisletilmis harita: yalniz NORMAL boy 1536x1024 duzeltme: orta kutu 1_resim + 2_isaretli)
#   python -X utf8 -E araclar/n288_istem.py genis stage3_donus stage7_donus stage14_tam   (genisletilmemis: BIRLESIK duzelt+genislet, 3:2 sablon)
import os, sys, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); KO10 = os.path.dirname(HERE); GB2 = os.path.join(os.path.dirname(KO10), 'gb2')
sys.path.insert(0, os.path.join(GB2, 'araclar'))
import numpy as np, cv2
from PIL import Image
import e_paketi_uret as E, e_paketi_v2 as P, duzeltme2_genel as D, bplus_model as M
assert os.path.abspath(E.KOK) == os.path.abspath(GB2), E.KOK
N280 = os.path.join(KO10, 'notlar', 'inceleme', 'n280'); OUT = os.path.join(N280, 'istem_taslak')
SAHNE = {'stage3_tam': 'Harita 3 (mountain pass with a waterfall and a ballista, castle courtyard on the right)', 'stage5_tam': 'Harita 5 (heather moor under a stormy sky with a banner and a torch tower, castle courtyard at the bottom)',
 'stage6_tam': 'Harita 6 (frozen swamp with a wooden boardwalk and an alchemist tower, castle courtyard on the right)', 'stage6_donus': 'Harita 6 return (frozen swamp with a wooden boardwalk and an alchemist tower, moonlight, castle courtyard on the right)',
 'stage12_donus': 'Harita 12 return (snowy valley with frozen trenches, two roads from the top-left bridge and the lower-left valley merging, castle wall on the right)', 'stage16_tam': 'Harita 16 (purple bone wasteland with a bone throne, castle courtyard on the right)',
 'stage3_donus': 'Harita 3 return (snowy mountain pass with a frozen waterfall, two roads entering from the left, castle courtyard and gate on the right)', 'stage7_donus': 'Harita 7 return (burnt forest, looted camp, moonlight, castle courtyard at the top left)',
 'stage14_tam': 'Harita 14 (frozen northern coast, castle on the right)'}
ELE = json.load(open(os.path.join(N280, 'yesil_ele.json'), encoding='utf-8'))
GREEN_SEC = {}   # anahtar -> yesil indeksleri (hesap.json yesil listesinde)
EKSTRA_SIL = {'stage12_donus': [('unlabeled plate (top left, above the 12%/13% plates)', (966, 606))]}   # E2 tuval px (456,304.5 kutu ofseti cikarilir)
AVLU_EL = {}   # N294: avlu genisletme yalniz h13t/h13d (n286); 3d icin kaldirildi (G_hedef 760 < G_max)
_AVLU_ESKI = {'stage3_donus': dict(poly=[(1250, 520), (1420, 470), (1536, 500), (1536, 740), (1400, 745), (1300, 705)], gen=150, der=0, yon='RIGHT')}   # goz kontrollu; gen: 1536 px'te en az +150 (G700 ic gen 337 px)
def hesap(key): return json.load(open(os.path.join(N280, key + '.hesap.json'), encoding='utf-8'))
def veri(key):
    h = hesap(key); T = E.tablo(); tb = T['harita_' + key]; v = M.veri(T, 'harita_' + key); spots = v['spots']; kap = h['yuva_kapsama_pct']
    kir = sorted(h['kirmizi'], key=lambda i: kap[i - 1]); yes = [g for i, g in enumerate(h['yesil']) if i not in ELE.get(key, [])]
    if key in GREEN_SEC: yes = [yes[i] for i in GREEN_SEC[key]]
    _f = os.path.join(N280, 'yesil_tasima.json')
    if os.path.exists(_f) and key in json.load(open(_f, encoding='utf-8')):
        mv = json.load(open(_f, encoding='utf-8'))[key]['tasi']; kir = [m['yuva'] for m in mv]; yes = [dict(x=m['yeni'][0], y=m['yeni'][1], kazanc_pct=m['yeni_hucre']) for m in mv]
    return h, tb, spots, kir, yes
def kutu_resim(key, tb, mode):
    """(kutu 1536x1024 BGR, harita dunya->kutu px fonksiyonu)"""
    k = E.RE_ / tb['sw']
    if mode == 'genis':   # onayli resim (gelen/ yerine asset: boyali 3072x2048 -> 1536x1024), TABLO ex/ey ile
        I = Image.open(os.path.join(GB2, 'assets', tb['img'] + '.webp')).convert('RGB').resize((1536, 1024), Image.LANCZOS); kt, Gx, Gy, Gw, s = D.geom(tb, 1536)
        return cv2.cvtColor(np.asarray(I), cv2.COLOR_RGB2BGR), (lambda x, y: ((x - Gx) * s, (y - Gy) * s))
    gj = json.load(open(os.path.join(GB2, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8'))
    cw, ch = gj['yeni_tuval_px']; ps = gj.get('parcalar'); names = [q['img'] for q in ps] if ps else [gj['img'].replace('_boyali', '').replace('_yeni', '') if False else 'tablo_%s_e' % key]
    ims = [Image.open(os.path.join(GB2, 'assets', n + '.webp')).convert('RGB') for n in names]; W = sum(i.width for i in ims); big = Image.new('RGB', (W, ims[0].height)); x = 0
    for i in ims: big.paste(i, (x, 0)); x += i.width
    f = W / cw; kt, Gx, Gy, Gw, s = D.geom(tb, cw); x0, y0 = (cw - 1536) / 2.0, (ch - 1024) / 2.0
    box = big.crop((round(x0 * f), round(y0 * f), round(x0 * f) + round(1536 * f), round(y0 * f) + round(1024 * f))).resize((1536, 1024), Image.LANCZOS)
    return cv2.cvtColor(np.asarray(box), cv2.COLOR_RGB2BGR), (lambda x, y: ((x - Gx) * s - x0, (y - Gy) * s - y0))
def isaretle(im, kirpx, yespx, extra=(), poly=None, ok=None):
    RX, RY = 66, 30
    for n_, (x, y) in enumerate(kirpx, 1):
        c = (int(x), int(y)); cv2.ellipse(im, c, (RX, RY), 0, 0, 360, (0, 0, 255), 3, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] - 14), (c[0] + 22, c[1] + 14), (0, 0, 255), 6, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] + 14), (c[0] + 22, c[1] - 14), (0, 0, 255), 6, cv2.LINE_AA)
        cv2.putText(im, 'R%d' % n_, (c[0] - 14, c[1] - RY - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2, cv2.LINE_AA)
    for n_, (x, y) in enumerate(yespx, 1):
        c = (int(x), int(y)); cv2.ellipse(im, c, (RX, RY), 0, 0, 360, (0, 220, 0), 4, cv2.LINE_AA); cv2.putText(im, 'G%d' % n_, (c[0] - 14, c[1] - RY - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 220, 0), 2, cv2.LINE_AA)
    if poly is not None:
        cv2.polylines(im, [np.array(poly, np.int32).reshape(-1, 1, 2)], True, (0, 255, 255), 3, cv2.LINE_AA)
        pts = np.array(poly, float); cx = pts[:, 0].mean(); cv2.arrowedLine(im, (int(pts[:, 0].max()) - 4, int(pts[:, 1].mean())), (int(pts[:, 0].max()) - 4 + 0, int(pts[:, 1].mean())), (0, 255, 255), 1)
        cv2.arrowedLine(im, (1440, int(pts[:, 1].mean())), (1530, int(pts[:, 1].mean())), (0, 255, 255), 5, cv2.LINE_AA, tipLength=0.4)
ZEM = 'If the ground under a green ring is not flat and clear (rubble, rocks, graves, stumps, thick grass, water edge, ice), first paint a small flat cleared patch of the same ground type around it (same colour, texture and lighting, edges blended) and put the plate on it, so it sits naturally like the other plates do. The flat ground has to be painted by hand into the picture there: do not leave the plate floating over rough ground.'
YENI = 'Each new plate must match the existing plates exactly: the same round stone platform, the same size and perspective, the same light and weathering as its neighbours.'
def uret(key, mode):
    h, tb, spots, kir, yes = veri(key); box, W = kutu_resim(key, tb, mode)
    ekstra = EKSTRA_SIL.get(key, []); n = min(len(kir), len(yes)); kir = kir[:n]; yes = yes[:n]
    kirpx = [W(spots[i - 1][0], spots[i - 1][1] + 22) for i in kir]; yespx = [W(g['x'], g['y'] + 22) for g in yes]
    ekpx = [(p[0] - 456, p[1] - 304.5) for _, p in ekstra]   # E2 tuval px -> kutu px (stage12_donus)
    allred = kirpx + ekpx; d = os.path.join(OUT, key); os.makedirs(d, exist_ok=True)
    av = AVLU_EL.get(key); im = box.copy(); isaretle(im, allred, yespx, poly=(av['poly'] if av else None))
    cv2.imwrite(os.path.join(d, '2_isaretli.png'), im); cv2.imwrite(os.path.join(d, 'isaretli_onizleme.jpg'), cv2.resize(im, (1100, 733)), [cv2.IMWRITE_JPEG_QUALITY, 80])
    red = [dict(no='R%d' % (j + 1), yuva=(kir[j] if j < len(kir) else None), image2_px=[round(p[0]), round(p[1])]) for j, p in enumerate(allred)]; grn = [dict(no='G%d' % (j + 1), image2_px=[round(p[0]), round(p[1])], kazanc_pct=g['kazanc_pct']) for j, (g, p) in enumerate(zip(yes, yespx))]
    plaka = ' '.join('Plate R%d (RED X at Image 2 (%d,%d)) is REMOVED completely: paint natural ground in its place, matching the surroundings (no ring, no shadow, no stone, no leftover outline). ' % (j + 1, *r['image2_px']) for j, r in enumerate(red))
    if ekstra: plaka += 'R%d is an unlabeled plate that does not belong to the map (%s): delete it and its stone ring completely. ' % (len(red), ekstra[0][0])
    yeni = ' '.join('NEW plate G%d: inside the GREEN ELLIPSE at Image 2 (%d,%d) paint ONE new round stone tower platform centred on the ellipse. ' % (j + 1, *g['image2_px']) for j, g in enumerate(grn))
    if mode == 'normal':
        gorev = plaka + yeni + (ZEM + ' ' if grn else '') + YENI
        tmpl = f"""You are correcting the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {SAHNE[key]}.

INPUTS
- Image 1 (1_resim.png, 1536x1024, 3:2): the approved map illustration.
- Image 2 (2_isaretli.png): the same illustration with markings: RED X/ellipse = a build plate to remove, GREEN ellipse = where a new build plate must be painted. The marks only show positions; they must not appear in the result.

TASK
{gorev}

KEEP EVERYTHING ELSE IDENTICAL
- Composition and framing, camera angle, horizon and sky, roads and paths (not one pixel of their course changes), the castle and its courtyard, every other plate, props, vegetation, water, fog, smoke, snow. Repaint only the small areas around the marks and blend them seamlessly (same brush style, grain and detail level). The whole outer margin of the picture stays pixel-identical in character: it is continued by other artwork.
- Light direction, colour temperature, palette, shadows, contrast and atmosphere stay exactly as in Image 1.
- Output exactly 1536x1024 pixels (3:2), one PNG, no transparency, no borders.

FORBIDDEN
- Any change to the roads or the castle; new plates anywhere other than the green ellipses; leaving or painting over a plate that has a red X; leftover red X or green marks, outlines, glows or text; new characters, soldiers, enemies, animals; new buildings, towers or structures; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring, sharpening or restyling of the rest; zooming, cropping or moving the picture.

OUTPUT FILE NAME: {P.haritaNN(key)}_duzeltilmis.png
"""
        Image.fromarray(cv2.cvtColor(box, cv2.COLOR_BGR2RGB)).save(os.path.join(d, '1_resim.png'))
        kutu = 'orta 1536x1024 kutu (onayli genisletilmis resmin ortasi = onayli orijinal)'
    else:
        T = E.tablo(); P.uret(T, key, sira=90, zip_yaz=False)
        kd = [x for x in os.listdir(os.path.join(GB2, 'teslim', 'e_paketi_v2', 'kullanici')) if x.startswith('90_')][0]; shutil.copy(os.path.join(GB2, 'teslim', 'e_paketi_v2', 'kullanici', kd, '1_sablon.png'), os.path.join(d, '1_sablon.png')); shutil.copy(os.path.join(GB2, 'teslim', 'e_paketi_v2', 'kullanici', kd, '2_kenar_referansi.png'), os.path.join(d, '2_kenar_referansi.png')); shutil.rmtree(os.path.join(GB2, 'teslim', 'e_paketi_v2', 'kullanici', kd))
        js = json.load(open(os.path.join(GB2, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); ic_w, ic_h = js['onayli_sablonda_px']; ox, oy = js['onayli_sablonda_ofset']; f = ic_w / 1536.0
        T_ = lambda p: (round(ox + p[0] * f), round(oy + p[1] * f))
        for r in red: r['sablon_px'] = T_(r['image2_px'])
        for g in grn: g['sablon_px'] = T_(g['image2_px'])
        plaka = ' '.join('Plate R%d (RED X at Image 2 (%d,%d); in Image 1 about (%d,%d)) is REMOVED completely: paint natural ground in its place, matching the surroundings (no ring, no shadow, no stone remains). ' % (j + 1, *r['image2_px'], *r['sablon_px']) for j, r in enumerate(red))
        yeni = ' '.join('NEW plate G%d: inside the GREEN ELLIPSE at Image 2 (%d,%d) (Image 1 about (%d,%d)) paint ONE new round stone tower platform centred on the ellipse. ' % (j + 1, *g['image2_px'], *g['sablon_px']) for j, g in enumerate(grn))
        if av:
            avl = ('COURTYARD: the castle courtyard (the paved floor enclosed by the stone wall behind the gate, outlined in YELLOW in Image 2) is cut by the right edge of the illustration and is too small for the castle that stands on it in the game. Continue and ENLARGE it into the right margin: the paved floor inside the wall must become at least about 340 px wide and 125 px deep (measured in the 1536-px-wide Image 2), i.e. extend the floor and the stone wall at least %d px beyond the current right edge of the illustration, in the same style, perspective and wall height (battlements, banners, stone texture). The gate, the road in front of the gate and the road itself do NOT move.' % av['gen'])
        else: avl = 'COURTYARD: the courtyard is already large enough for the game at the target castle size (G700); keep it exactly as it is, only continue its wall and floor into the margin where it touches the edge of the illustration.'
        tmpl = f"""You are correcting AND extending the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {SAHNE[key]}.

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved illustration sits in the middle of the frame at reduced size ({ic_w}x{ic_h} px, centred, left edge x={ox}, top edge y={oy}). The margins around it are EMPTY (transparent).
- Image 2 (2_isaretli.png, 1536x1024): the same illustration at full size with MARKINGS: RED X/ellipse = a build plate to remove, GREEN ellipse = where a new build plate must be painted, YELLOW outline + arrow (only if present) = the castle courtyard to enlarge. The marks only show positions; they must NOT appear in the result. To map a position from Image 2 to Image 1: x1 = {ox} + x2*{f:.4f}, y1 = {oy} + y2*{f:.4f}.

TASK (all jobs in ONE pass, output ONE image)
1. MOVE BUILD PLATES. {plaka}{yeni}{ZEM if grn else ''} {YENI}
2. {avl}
3. EXTEND THE FRAME: fill the empty margins of Image 1 so the whole frame becomes one continuous painting: continue every element touching the edge of the illustration straight outward (terrain, rocks, trees, walls, snow, fog, sky), same light, palette, brush style and detail; same horizon height; no blur, no mirrored or repeated copies.
The corrected illustration stays in the middle of the frame at the same size and position as in Image 1; everything outside the jobs (every other plate, the roads, props, vegetation) stays identical, repainted only where the jobs require and blended seamlessly.
Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

FORBIDDEN
- Any change to the course or width of the roads; leaving any plate that has a red X; plates anywhere except the green ellipses; leftover red/green/yellow/blue/orange marks, outlines or text; new characters, soldiers, enemies, animals; new buildings or towers other than the courtyard enlargement; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling the picture; zooming, cropping or moving the illustration.

OUTPUT FILE NAME: {P.haritaNN(key)}_duzeltilmis_genis.png
"""
        kutu = '3:2 sablon (orta onayli resim kucuk, kenarlar bos) + 1536x1024 isaretli'
    open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(tmpl)
    json.dump(dict(harita=key, mod=mode, kirmizi=red, yesil=grn, avlu_el=av), open(os.path.join(d, 'isaret.json'), 'w', encoding='utf-8'), indent=1)
    yesz = [g['no'] for g in grn]; zem = 'Yesil yerlerde duz zemin ELLE cizdirilecek (istemde acik).' if grn else ''
    oku = f"""# {key}: {'NORMAL boy duzeltme' if mode == 'normal' else 'BIRLESIK tek istem (duzelt + genislet)'} istem taslagi (N288; ZIP YOK, inceleyen onayi bekler)
Mod: {mode}; kutu: {kutu}.
Kirmizi (kaldir): {[(r['no'], r['yuva'], r['image2_px']) for r in red]} ; yesil (yeni plaka): {[(g['no'], g['image2_px'], g['kazanc_pct']) for g in grn]}. {zem}
Not: yesil sayisi kirmizidan azsa kalan kirmizilar yerinde kalir (tasima yalniz en dusuk kapsamli plakalar icin). Otomatik yesiller 'yesil_ele.json' ile elenmistir.
{'Cikti: 1536x1024 duzeltilmis orta kutu; genisletilmis dokunun ortasina yapistirilir (kenarlar hazir, N284 tek hak). Yapistirma icin e_birlestir yerine duz yapistirma + 32 px tuy gerekir.' if mode == 'normal' else 'Cikti: 3:2 duzeltilmis+genisletilmis tam kare; birlestirmede orta ChatGPT duzeltilmis orta olur (onayli orijinal degil).'}
"""
    open(os.path.join(d, 'OKU.md'), 'w', encoding='utf-8').write(oku); print(key, mode, 'R', [r['image2_px'] for r in red], 'G', [g['image2_px'] for g in grn])
if __name__ == '__main__':
    for k in sys.argv[2:]: uret(k, sys.argv[1])
