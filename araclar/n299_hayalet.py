# N299: HAYALET PNG: kalenin G_sabit'teki sprite silueti + AYAK IZI poligonu + kopru ayagi F + kapi merkezi, avlu isteminin resim koordinatlarinda (referans, resme BOYANMAZ).
# Kullanim: python -X utf8 -E araclar/n299_hayalet.py stage10_tam[,stage11_tam,...]
# Cikti: notlar/inceleme/n299/hayalet/<harita>.png (resim_mantiksal_px x2 tuval, RGBA) + <harita>.json (resim px: ayak izi poligonu, F, kapi, G, kapsayan kutu, avlu cercevesi 0.90G x 0.33G)
# env F_DX/F_DY: ankraji (dunya birimi) kaydirir (deneme/oneri). F: TABLO ankraj (+ avlu dx,dy varsa); G: n299/g_sabit.json; kale yonu: avlu.json oneri.ayna (yol sagdan geliyorsa kale aynalanir)
import sys, os, json, re, subprocess, numpy as np
from PIL import Image, ImageDraw
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KF = (0.115, 0.915); KK = (0.3, 0.77)
JS = r"""const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').split('\n');
let i0=src.findIndex(l=>l.startsWith('var TABLO = {')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('};'));
const b=(x,y)=>({x,y});const T=eval('('+src.slice(i0,i1+1).join('\n').replace('var TABLO = ','').replace(/;\s*$/,'')+')');
const o={};for(const [k,t] of Object.entries(T)) o[k]={ank:t.avlu?{x:t.avlu.ankraj.x+(t.avlu.dx||0),y:t.avlu.ankraj.y+(t.avlu.dy||0)}:(t.ankraj||t.castle||null),avlu:!!t.avlu,yol:(t.paths&&t.paths[0]||[]).map(q=>[q.x,q.y])};
console.log(JSON.stringify(o));"""
TB = json.loads(subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak/oyun.js')], capture_output=True, text=True).stdout)
GS = json.load(open(os.path.join(KOK, 'notlar/inceleme/n299/g_sabit.json'), encoding='utf-8'))
spr = np.asarray(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))[..., 3] > 40
H0 = spr.shape[0]
def hull(P):
    P = sorted(set(map(tuple, P)))
    if len(P) < 3: return P
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo = []; up = []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]
for m in sys.argv[1].split(','):
    m, _, gov = m.partition(':')   # harita:G  -> G'yi elle ver (G_sabit yok olan haritalarda hayalet onerisi)
    G = float(gov) if gov else GS[m]['G_sabit']; t = TB['harita_' + m]; F = dict(t['ank']); F['x'] += float(os.environ.get('F_DX', 0)); F['y'] += float(os.environ.get('F_DY', 0))   # F_DX/F_DY: avlu kaydirma onerisi (N306 h15d)
    aj = json.load(open(os.path.join(KOK, 'notlar/inceleme/n270', m, 'avlu.json'), encoding='utf-8'))
    ayna = bool((aj.get('oneri') or {}).get('ayna'))
    if not t['avlu'] and t['yol']:   # oyun kodundaki kural (setup): yol kaleye saga dogru degil de sola giderek geliyorsa ayna (ham poligon yaklasimi)
        Y = t['yol']; cum = [0]
        for i in range(1, len(Y)): cum.append(cum[-1] + ((Y[i][0] - Y[i-1][0]) ** 2 + (Y[i][1] - Y[i-1][1]) ** 2) ** 0.5)
        ek = min(range(len(Y)), key=lambda i: (Y[i][0] - F['x']) ** 2 + (Y[i][1] - F['y']) ** 2)
        def at(dd):
            i = min(range(len(Y)), key=lambda i: abs(cum[i] - dd)); return Y[i]
        ya, yb = at(max(0, cum[ek] - 230)), at(cum[ek]); ayna = (yb[0] - ya[0]) < -0.5 * ((yb[0] - ya[0]) ** 2 + (yb[1] - ya[1]) ** 2) ** 0.5
    sol_ust = aj['resim_dunya_sol_ust']; ol = aj['px_dunya_olcek'][0]; lw, lh = aj['resim_mantiksal_px']
    pf = os.path.join(KOK, 'assets', aj['resim'] + '.webp'); fz = Image.open(pf).size[0] / lw if os.path.exists(pf) else 2.0
    W, Hh = int(lw * fz), int(lh * fz)
    # sprite piksel (u,v 0..1) -> dunya -> resim px
    def px(x, y): return ((x - sol_ust[0]) / ol * fz, (y - sol_ust[1]) / ol * fz)
    # ayna: u -> (1-u) yansimasi, ayak noktasi (1-KF0)
    def dun(u, v):
        if not ayna: return (F['x'] + (u - KF[0]) * G, F['y'] + (v - KF[1]) * G)
        return (F['x'] + (KF[0] - u) * G, F['y'] + (v - KF[1]) * G)
    img = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    # silüet: sprite alfa maskesi, G olcekli, resim px
    n = 400; ys, xs = np.nonzero(spr[::3, ::3]); U = (xs * 3 + 1.5) / H0; V = (ys * 3 + 1.5) / H0
    sil = Image.new('L', (W, Hh), 0); sd = ImageDraw.Draw(sil); r = max(1.0, G / ol * fz / H0 * 3 / 2 + 0.6)
    for u, v in zip(U, V):
        x, y = px(*dun(u, v)); sd.ellipse((x - r, y - r, x + r, y + r), fill=255)
    fill = Image.new('RGBA', (W, Hh), (80, 200, 255, 0)); fill.putalpha(sil.point(lambda a: 90 if a else 0)); img.alpha_composite(fill)
    # ayak izi: alt %20 opak pikseller, dis hull
    fy, fx = np.nonzero(spr[int(H0 * 0.80)::4, ::4]); fy = fy * 4 + int(H0 * 0.80); fx = fx * 4
    foot_w = [dun((x + 2) / H0, (y + 2) / H0) for x, y in zip(fx, fy)]
    hp = hull([(round(a, 1), round(b, 1)) for a, b in foot_w]); hpx = [px(*q) for q in hp]
    d.polygon(hpx, outline=(255, 60, 60, 255)); d.line(hpx + [hpx[0]], fill=(255, 60, 60, 255), width=3)
    Fp = px(F['x'], F['y']); kap = px(*dun(*KK))
    for (cx, cy), col in ((Fp, (255, 255, 0, 255)), (kap, (60, 255, 60, 255))): d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), outline=col, width=3)
    # avlu cercevesi (0.90G x 0.33G taban), merkez sprite govde orta, alt = 0.96
    cxw = F['x'] + ((0.514 - KF[0]) * G if not ayna else (KF[0] - 0.514) * G); yb = F['y'] + (0.96 - KF[1]) * G
    cr = [px(cxw - .45 * G, yb - .33 * G), px(cxw + .45 * G, yb - .33 * G), px(cxw + .45 * G, yb), px(cxw - .45 * G, yb)]
    d.line(cr + [cr[0]], fill=(60, 140, 255, 255), width=3)
    os.makedirs(os.path.join(KOK, 'notlar/inceleme/n299/hayalet'), exist_ok=True)
    img.save(os.path.join(KOK, 'notlar/inceleme/n299/hayalet', m + '.png'))
    bx = [px(*dun(u, v)) for u, v in ((.0333, .0258), (.9942, .96))]
    out = dict(harita=m, resim=aj['resim'], resim_px=[W, Hh], G=G, F_dunya=[F['x'], F['y']], F_resim_px=[round(Fp[0], 1), round(Fp[1], 1)], kapi_merkez_resim_px=[round(kap[0], 1), round(kap[1], 1)],
               ayna=ayna, ayak_izi_poligon_resim_px=[[round(a, 1), round(b, 1)] for a, b in hpx], avlu_cercevesi_resim_px=[[round(a, 1), round(b, 1)] for a, b in cr],
               sprite_kutu_resim_px=[[round(a, 1), round(b, 1)] for a, b in bx], kural='ayak izi = kale sprite alt %20 opak piksel dis (convex) poligonu', not_='F = TABLO ankraj (+dx,dy); PNG: mavi dolgu = silüet, kirmizi = ayak izi, sari = kopru ayagi F, yesil = kapi merkezi, mavi dikdortgen = avlu tabani 0.90G x 0.33G')
    json.dump(out, open(os.path.join(KOK, 'notlar/inceleme/n299/hayalet', m + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(m, 'G', G, 'F px', out['F_resim_px'], 'resim', W, Hh, 'ayna', ayna)
