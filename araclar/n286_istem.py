# N286: harita basina BIRLESIK TEK ISTEM TASLAGI (duzelt + avlu genislet + 3:2 kenar genislet); ZIP YOK. python -X utf8 -E araclar/n286_istem.py stage9_tam stage7_tam
# cikti: notlar/inceleme/n280/istem_taslak/<harita>/{1_sablon.png, 2_isaretli.png, istem.txt, OKU.md, isaret.json, isaretli_onizleme.jpg}
import os, sys, json, math, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image
import e_paketi_uret as E, e_paketi_v2 as P, duzeltme2_genel as D, bplus_model as M
KOK = E.KOK; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'n280', 'istem_taslak')
SAHNE = {'stage13_tam': 'Harita 13 (mountain pass at dusk, castle courtyard with a low round wall at the top right of the picture)', 'stage13_donus': 'Harita 13 return (mountain pass at dusk, castle courtyard with a low round wall at the top right of the picture)', 'stage15_donus': 'Harita 15 return (garden maze at night, moonlight, burning mountains, castle courtyard on the right)', 'stage4_donus': 'Harita 4 return (river valley with a mine and a stone bridge, castle courtyard on the right)', 'stage9_tam': 'Harita 9 (graveyard plain under a grey ash sky, castle courtyard on the left, before the siege)',
         'stage7_tam': 'Harita 7 (burnt forest, looted camp with a tent, sunset, castle courtyard at the top left)'}
GREEN_MAN = {'stage4_donus': [(144, 240, 28.6), (0, 456, 22.3), (-72, 96, 20.8)]}   # otomatik yesiller elenmisti (nehir yamaci): zemin ELLE cizdirilecek
GREEN_SEC = {'stage9_tam': [2]}   # yalniz R1 (krater 0%) -> ust yatay yol yesili; R2 (4%) yerinde kalir (alt kivrim yesili R2'ye 25 px: anlamsiz tasima)
EXTRA_AV = {'stage9_tam': ' The courtyard must not reach the horizontal road above it: keep at least 30 px of plain ground between the courtyard and that road (so the extra depth is only possible where there is room; widen to the left first).'}
HEDEF_G = 815   # avlu genisletme hedefi: kale boyu 700 (g10c_sigma.md); 815 secenegi OKU.md'de
def sec(key):
    h = json.load(open(os.path.join(OUT, '..', key + '.hesap.json'), encoding='utf-8')); T = E.tablo(); tb = T['harita_' + key]; v = M.veri(T, 'harita_' + key)
    k, Gx, Gy, Gw, s = D.geom(tb, 1536); spots = v['spots']; kap = h['yuva_kapsama_pct']; kir = sorted(h['kirmizi'], key=lambda i: kap[i - 1]); yes = h['yesil']
    TS = json.load(open(os.path.join(OUT, '..', 'yesil_tasima.json'), encoding='utf-8')) if os.path.exists(os.path.join(OUT, '..', 'yesil_tasima.json')) else {}
    if key in TS or key in ('stage13_tam', 'stage13_donus'):
        mv = TS.get(key, {}).get('tasi', []); kir = [m['yuva'] for m in mv]; yes = [dict(x=m['yeni'][0], y=m['yeni'][1], kazanc_pct=m['yeni_hucre']) for m in mv]; GREEN_SEC[key] = list(range(len(yes)))
    elif key in GREEN_MAN: yes = [dict(x=a, y=b, kazanc_pct=c) for a, b, c in GREEN_MAN[key]]
    yes = [yes[i] for i in GREEN_SEC.get(key, range(len(yes)))]; n = min(len(kir), len(yes)); kir = kir[:n]; yes = yes[:n]   # kir: (tasima ise sirali yuva no)
    Pp = lambda x, y: (round((x - Gx) * s, 1), round((y - Gy) * s, 1))
    kirpx = [Pp(spots[i - 1][0], spots[i - 1][1] + 22) for i in kir]; yespx = [Pp(g['x'], g['y'] + 22) for g in yes]
    return h, tb, kir, kirpx, yes, yespx
def avlu(key):
    a = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); poly = np.array(a['avlu_poligon_px'], float)
    # g10c_sigma.md tablosu (G700): +gen/+der dunya birimi -> 1536 px
    POLY_EL = {'stage9_tam': [(0, 209), (321, 223), (419, 300), (440, 420), (300, 445), (100, 450), (0, 458)]}   # goz: stage9_tam avlu ic zemini (kapi onu degil)
    if key in POLY_EL: poly = np.array(POLY_EL[key], float)
    gerek = {'stage9_tam': (0, 0), 'stage7_tam': (0, 0), 'stage15_donus': (305, 90), 'stage4_donus': (0, 0), 'stage13_tam': (211, 83), 'stage13_donus': (211, 83)}[key]; return a, poly, gerek   # G815 (g10c_sigma.md); G_hedef kol C tablosu gelince guncellenir; return a, poly, gerek
def uret(key):
    h, tb, kir, kirpx, yes, yespx = sec(key); a, poly, (gen, der) = avlu(key)
    T = E.tablo(); P.uret(T, key, sira=90, zip_yaz=False)
    kd = [d for d in os.listdir(os.path.join(KOK, 'teslim', 'e_paketi_v2', 'kullanici')) if d.startswith('90_')][0]; ud = os.path.join(KOK, 'teslim', 'e_paketi_v2', 'kullanici', kd)
    js = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); ic_w, ic_h = js['onayli_sablonda_px']; ox, oy = js['onayli_sablonda_ofset']; f = ic_w / 1536.0
    d = os.path.join(OUT, key); os.makedirs(d, exist_ok=True); shutil.copy(os.path.join(ud, '1_sablon.png'), os.path.join(d, '1_sablon.png')); shutil.copy(os.path.join(ud, '2_kenar_referansi.png'), os.path.join(d, '2_kenar_referansi.png')); shutil.rmtree(ud)
    I = Image.open(os.path.join(KOK, 'assets', tb['img'] + '.webp')).convert('RGB').resize((1536, 1024), Image.LANCZOS); im = cv2.cvtColor(np.asarray(I), cv2.COLOR_RGB2BGR)
    RX, RY = 66, 30
    for n_, (x, y) in enumerate(kirpx, 1):
        c = (int(x), int(y)); cv2.ellipse(im, c, (RX, RY), 0, 0, 360, (0, 0, 255), 3, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] - 14), (c[0] + 22, c[1] + 14), (0, 0, 255), 6, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] + 14), (c[0] + 22, c[1] - 14), (0, 0, 255), 6, cv2.LINE_AA)
        cv2.putText(im, 'R%d' % n_, (c[0] - 14, c[1] - RY - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2, cv2.LINE_AA)
    for n_, (x, y) in enumerate(yespx, 1):
        c = (int(x), int(y)); cv2.ellipse(im, c, (RX, RY), 0, 0, 360, (0, 220, 0), 4, cv2.LINE_AA); cv2.putText(im, 'G%d' % n_, (c[0] - 14, c[1] - RY - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 220, 0), 2, cv2.LINE_AA)
    ISTE = (gen / 1.875 > 15 or der / 1.875 > 15)
    pts = poly.astype(np.int32).reshape(-1, 1, 2)
    if ISTE: cv2.polylines(im, [pts], True, (0, 255, 255), 3, cv2.LINE_AA)
    # avlu: kenar tarafi (en yakin resim kenari) ve geri duvar (ust) yonunde oklar
    cx, cy = poly.mean(0); sol = poly[:, 0].min() < 1536 - poly[:, 0].max()
    ex = (int(poly[:, 0].min()), int(cy)) if sol else (int(poly[:, 0].max()), int(cy)); dx = -1 if sol else 1
    tp = (int(cx), int(poly[:, 1].min()))
    if ISTE:
        cv2.arrowedLine(im, ex, (ex[0] + dx * 70, ex[1]), (0, 255, 255), 5, cv2.LINE_AA, tipLength=0.4)
        cv2.arrowedLine(im, tp, (tp[0], tp[1] - 60), (0, 255, 255), 5, cv2.LINE_AA, tipLength=0.4)
    cv2.imwrite(os.path.join(d, '2_isaretli.png'), im); cv2.imwrite(os.path.join(d, 'isaretli_onizleme.jpg'), cv2.resize(im, (1100, 733)), [cv2.IMWRITE_JPEG_QUALITY, 80])
    T_ = lambda p: (round(ox + p[0] * f), round(oy + p[1] * f))
    red = [dict(no='R%d' % n_, yuva=i, image2_px=[round(p[0]), round(p[1])], sablon_px=T_(p)) for n_, (i, p) in enumerate(zip(kir, kirpx), 1)]
    grn = [dict(no='G%d' % n_, image2_px=[round(p[0]), round(p[1])], sablon_px=T_(p), kazanc_pct=g['kazanc_pct']) for n_, (g, p) in enumerate(zip(yes, yespx), 1)]
    json.dump(dict(harita=key, kirmizi=red, yesil=grn, avlu_poligon_image2_px=poly.tolist(), avlu_genis_dunya=gen, avlu_derin_dunya=der, avlu_hedef_G=HEDEF_G, sablon_orta=[ic_w, ic_h, ox, oy]), open(os.path.join(d, 'isaret.json'), 'w', encoding='utf-8'), indent=1)
    gpx, dpx = round(gen / 1.875), round(der / 1.875); yan = 'LEFT' if sol else 'RIGHT'
    avl = ('COURTYARD ENLARGEMENT: the castle courtyard (the paved floor enclosed by the stone wall, outlined in YELLOW in Image 2) is slightly too small. ' + ('Make it about %d px wider (in the 1536-px-wide Image 2) by extending the paved floor and its wall toward the %s image edge, into the margin, in the same style and perspective; ' % (gpx, yan) if gpx else '') + ('make it about %d px deeper toward the back wall (up in the picture: move the back wall up and extend the floor to it). ' % dpx if dpx else '') + 'The gate, the bridge/road end in front of the gate and the road itself do NOT move; only the courtyard floor and the walls around it grow. Wall height, banners and stone texture match the existing wall.' + EXTRA_AV.get(key, '')) if (gen / 1.875 > 15 or der / 1.875 > 15) else 'COURTYARD: the existing courtyard is already large enough for the game (G700 needs only +%d px wide / +%d px deep in this 1536-px picture): keep it exactly as it is; only continue its wall and floor into the margin where it touches the edge of the illustration.' % (round(gen / 1.875), round(der / 1.875))
    ctx = {}
    plaka = ' '.join('Plate R%d (RED X at Image 2 (%d,%d); in Image 1 about (%d,%d)) is REMOVED completely: paint natural ground in its place, matching the surroundings, no ring, no shadow, no stone remains. ' % (n_ + 1, *r['image2_px'], *r['sablon_px']) for n_, r in enumerate(red))
    yeni = ' '.join('NEW plate G%d: inside the GREEN RING at Image 2 (%d,%d) (Image 1 about (%d,%d)) paint ONE new round stone tower platform; centre it on the ring. ' % (n_ + 1, *g['image2_px'], *g['sablon_px']) for n_, g in enumerate(grn))
    ZEM = 'If the ground under a green ring is not flat and clear (rubble, graves, rocks, thick grass), first paint a small flat cleared patch of the same ground type around it so the plate sits naturally, like the other plates do.'
    HAS = bool(red)
    JOB1 = ('1. MOVE BUILD PLATES. ' + plaka + yeni + ZEM + ' Each new plate must match the existing plates exactly: same round stone platform, same size and perspective, same light and weathering as its neighbours.\n') if HAS else ''
    njobs = 'three jobs' if HAS else 'two jobs'; n2 = 2 if HAS else 1; n3 = n2 + 1
    prompt = f"""You are correcting AND extending the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {SAHNE[key]}.

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved illustration sits in the middle of the frame at reduced size ({ic_w}x{ic_h} px, centred, left edge x={ox}, top edge y={oy}). The margins around it are EMPTY (transparent).
- Image 2 (2_isaretli.png, 1536x1024): the same illustration at full size with MARKINGS: RED X/ellipse = a build plate to remove, GREEN ellipse = where a new build plate must be painted, YELLOW outline + arrows (only if present) = the castle courtyard to enlarge. The markings only show positions; they must NOT appear in the result. To map a position from Image 2 to Image 1: x1 = {ox} + x2*{f:.4f}, y1 = {oy} + y2*{f:.4f}.

TASK ({njobs} in ONE pass, output ONE image)
{JOB1}{n2}. {avl}
{n3}. EXTEND THE FRAME: fill the empty margins of Image 1 so the whole frame becomes one continuous painting: continue every element touching the edge of the illustration straight outward (terrain, rocks, trees, walls, fog, sky), same light, palette, brush style and detail; same horizon height; no blur, no mirrored or repeated copies.
The corrected illustration stays in the middle of the frame at the same size and position as in Image 1; everything outside the three jobs (every other plate, the roads, props, vegetation) stays identical to Image 1/2, repainted only where the jobs require and blended seamlessly.
Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

FORBIDDEN
- Any change to the course or width of the roads; leaving any plate that has a red X; plates anywhere except the green rings; leftover red/green/yellow/blue/orange marks, outlines or text; new characters, soldiers, enemies, animals; new buildings or towers other than the courtyard enlargement; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling the picture; zooming, cropping or moving the illustration.

OUTPUT FILE NAME: {P.haritaNN(key)}_duzeltilmis_genis.png
"""
    open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(prompt)
    oku = f"""# {key}: birlesik tek istem taslagi (N286; ZIP YOK, inceleyen onayi bekler)
Hukum: SORUNLU. Kirmizi plaka(lar) (yuva no): {[r['yuva'] for r in red]}; yesil yer(ler): {[(g['image2_px']) for g in grn]} (image2 px; kazanc %{[g['kazanc_pct'] for g in grn]}). Avlu: G{HEDEF_G} icin +{gen} dunya gen, +{der} dunya derinlik (g10c_sigma.md; G815 secenegi daha buyuk).
Dosyalar: 1_sablon.png (3:2, orta onayli orijinal kucuk, kenarlar bos), 2_isaretli.png (1536x1024 onayli resim + kirmizi/yesil/sari isaret), istem.txt (EN), isaret.json (koordinatlar), isaretli_onizleme.jpg.
BIRLESTIRME NOTU: ChatGPT ciktisinda ORTA DUZELTILMIS orta olur (onayli orijinal DEGIL): birlestirmede orta ChatGPT'den alinir (e_birlestir 'orta birebir' kontrolu bu harita icin degisir: yalniz hizalama + dikis + isaret kalintisi 1:1 kontrol), duzeltme disi alanlarin onayliyla farki olculur.
"""
    open(os.path.join(d, 'OKU.md'), 'w', encoding='utf-8').write(oku); print(key, 'kirmizi', red, 'yesil', grn, 'avlu', gen, der)
if __name__ == '__main__':
    for k in sys.argv[1:]: uret(k)
