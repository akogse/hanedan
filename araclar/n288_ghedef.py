# N288: G_HEDEF tablosu: kale boyu AVLU SINIRSIZ (yalniz ekran: ust HUD +8 px, sol/sag kenar, alt HUD), 844x390 ve 1050x450'nin dar olani; G_max (avlu siniri) yaninda.
# Girdi: notlar/inceleme/n277/kamera_b.json (n249_w/n288_kamera.py: harita x ekran acilis kamerasi), avlu.json (kale_sinir.kaleMax: resim kolu n270-avlu-olcum), TABLO bagli F (varsa) yoksa avlu poligon merkezi (n270_tablo_bagla kurali).
import json, os, subprocess, sys, glob
sys.path.insert(0, os.path.dirname(__file__))
from n277_kale_ara import ekran_G, KF
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cam = json.load(open(os.path.join(KOK, 'notlar/inceleme/n277/kamera_b.json')))
JS = r"""const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').split('\n');
let i0=src.findIndex(l=>l.startsWith('var TABLO = {')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('};'));
const b=(x,y)=>({x,y});const T=eval('('+src.slice(i0,i1+1).join('\n').replace('var TABLO = ','').replace(/;\s*$/,'')+')');
const o={};for(const [k,t] of Object.entries(T)) o[k]=t.avlu?{dx:t.avlu.dx,dy:t.avlu.dy,ank:t.avlu.ankraj,kale:t.avlu.kale,spots:(t.spots||[]).map(q=>[q.x,q.y])}:{ank:t.ankraj||t.castle,spots:(t.spots||[]).map(q=>[q.x,q.y]),meydan:true};console.log(JSON.stringify(o));"""
TB = json.loads(subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak/oyun.js')], capture_output=True, text=True).stdout)
def merkez(pl):
    A = cx = cy = 0
    for i in range(len(pl)):
        x0, y0 = pl[i]; x1, y1 = pl[(i + 1) % len(pl)]; c = x0 * y1 - x1 * y0; A += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    A /= 2; return cx / (6 * A), cy / (6 * A)
sat = []; sonuc = {}
for f in sorted(glob.glob(os.path.join(KOK, 'notlar/inceleme/n270/*/avlu.json'))):
    j = json.load(open(f, encoding='utf-8')); ad = j['harita']
    meydan = not j.get('avlu_var')
    try: ks = json.loads(subprocess.run(['git', '-C', KOK, 'show', f'n270-avlu-olcum:notlar/inceleme/n270/{ad}/avlu.json'], capture_output=True, text=True, encoding='utf-8').stdout)['kale_sinir']; gmax = ks.get('kaleMax')
    except Exception: gmax = None
    if gmax is None and TB.get('harita_' + ad): gmax = None
    o = (j.get('kale_oneri_olcum') or {}).get('kale_oneri'); ank = (o or {}).get('ankraj_dunya') or (j.get('oneri') or {}).get('ankraj_dunya') or j['mevcut_kale_dunya']
    TBA = TB.get('harita_' + ad); bound = TBA; sp = (bound or {}).get('spots') or []; bound = bound if (bound and 'dx' in bound) else None; cx, cy = merkez(j['avlu_poligon_dunya']) if not meydan else (0, 0)
    res = {}
    for ekr in ('844x390', '1050x450'):
        c = cam.get(f'{ad}_{ekr}')
        if not c: res[ekr] = None; continue
        z, W, H = c['z'], c['W'], c['H']; vx = c['mx'] - W / z / 2; vy = c['my'] - H / z / 2; best = None
        for G in range(300, 2000, 5):
            if meydan: F = (TBA['ank']['x'], TBA['ank']['y']) if TBA and TBA.get('ank') else (ank[0], ank[1])
            elif bound: F = (bound['ank']['x'] + (bound['dx'] or 0), bound['ank']['y'] + (bound['dy'] or 0))
            else: F = (max(ank[0] - 250, min(ank[0] + 250, cx - 0.385 * G)), max(ank[1] - 200, min(ank[1] + 200, cy + 0.115 * G)))
            lim, det = ekran_G(F, vx, vy, z, W, H, c['MU'], c['MA'], 8, c['ch'])
            if meydan:
                BB = (0.0333, 0.0258, 0.9942, 0.96); L = F[0] - KF[0] * G; T0 = F[1] - KF[1] * G; cat = [i + 1 for i, q in enumerate(sp) if L + BB[0] * G < q[0] + 80 and L + BB[2] * G > q[0] - 80 and T0 + BB[1] * G < q[1] + 45 and T0 + BB[3] * G > q[1] - 25]
                if cat: lim = min(lim, 0); det = dict(det, plaka=0)
                if G <= lim: best = (G, min(det, key=det.get))
                continue
            if G <= lim: best = (G, min(det, key=det.get))
        res[ekr] = best
    vals = [v for v in res.values() if v]
    if not vals:
        sat.append(f'| {ad} | YOK (G=300 bile sigmiyor: F ust/kenar/plaka sinirinda) | - | {gmax if gmax else "?"} | - | EVET (konum/avlu) | {"TABLO F" if bound else "poligon merkezi"} |'); sonuc[ad] = dict(G_hedef=None); continue
    gh = min(v[0] for v in vals); bag = [v[1] for v in vals if v[0] == gh][0]
    gm = 1000 if meydan else gmax; oran = (gm / gh) if gm else None
    sonuc[ad] = dict(G_hedef=gh, bagli=bag, G_max=gm, oran=oran, ekran=res, bagli_tablo=bool(bound))
    sat.append(f'| {ad} | {gh} ({bag}) | {res["844x390"][0] if res["844x390"] else "-"} / {res["1050x450"][0] if res["1050x450"] else "-"} | {gm if gm else "?"}{' (meydan: tavan 1000)' if meydan else ''} | {f"{oran:.2f}" if oran else "?"} | {"EVET" if (oran is not None and oran < 0.9) else ("hayir" if oran else "?")} | {"TABLO F" if bound else "poligon merkezi"} |')
open(os.path.join(KOK, 'notlar/inceleme/n277/g_hedef.md'), 'w', encoding='utf-8').write('# G_HEDEF tablosu (N288)\n\nG_hedef = kalenin AVLU SINIRSIZ cikabilecegi en buyuk G (ust HUD +8 px, sol/sag kenar, alt HUD; 844x390 ve 1050x450 acilis kamerasi, ikisinin dar olani). G_max = avlu siniri (resim kolu kale_sinir.kaleMax, >=%60 kurali, arama tavani 1000). AVLU GENISLETME = G_max < 0,9 x G_hedef.\nF (ayak): TABLO baglisinda TABLO konumu, degilse avlu poligonu merkezi (n270_tablo_bagla kurali). Ekran sutunu: 844 / 1050 ayri G_hedef.\n\n| harita | G_hedef (bagli kural) | 844 / 1050 | G_max | G_max/G_hedef | AVLU GENISLET | F kaynagi |\n|---|---|---|---|---|---|---|\n' + '\n'.join(sat) + '\n')
json.dump(sonuc, open(os.path.join(KOK, 'notlar/inceleme/n277/g_hedef.json'), 'w'), indent=1); print('\n'.join(sat))
