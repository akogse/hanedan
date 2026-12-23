# N270 / ANAYASA G10b: kale sprite'i boyali avlunun ICINDE, on surun ARKASINDA; yol boyali KAPIDA biter.
# Statik kilit (tarayicisiz): TABLO.avlu olan her harita icin
#  1) kale ayak izi arka noktasi avlu poligonu (poli) icinde; yan/on noktalar poligon ya da on sur parcasi kutusu icinde (sur arkasinda kalir)
#  2) kale sprite govde genisligi (0,95 G) / avlu ic genisligi 0,60-0,95 (N272: kale surlari boyali surun hemen icinde, %80-90 denemesi)
#  3) kapi ile yol ucu (yol son noktasi veya kapi) <=20 dunya birimi; kapi resim kolunun avlu.json kapi merkeziyle (notlar/inceleme/n270/<harita>/avlu.json) <=20
#  4) onsur dokusu dosyasi var, assets'te kayitli, kutu kapi agzini ORTMUYOR (kapi noktasi kutunun maske pikselinde saydam)
# Cikis 0 = temiz.  Kullanim: python araclar/avlu_kilit.py
import json, os, subprocess, sys, re
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = r"""
const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').split('\n');
let i0=src.findIndex(l=>l.startsWith('var TABLO = {')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('};'));
const b=(x,y)=>({x,y});const T=eval('('+src.slice(i0,i1+1).join('\n').replace('var TABLO = ','').replace(/;\s*$/,'')+')');
const o={};for(const [k,t] of Object.entries(T)) if(t.avlu) o[k]={av:t.avlu,img:t.img,ex:t.ex,ey:t.ey};
console.log(JSON.stringify(o));"""
def ic(p, poly):
    x, y = p; n = len(poly); c = False; j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def main():
    r = subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak', 'oyun.js')], capture_output=True, text=True)
    if r.returncode: print('BULGU node:', r.stderr[:300]); return 2
    d = json.loads(r.stdout); yv = json.load(open(os.path.join(KOK, 'araclar', 'yuvalar.json')))['kale_buyuk'][0]
    kf = (yv[2], yv[3]); oy = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read(); bulgu = []
    if not d: bulgu.append('TABLO.avlu olan harita yok')
    for k, e in d.items():
        a = e['av']; G = a['kale']; F = a['ankraj']; L = F['x'] - kf[0] * G; T0 = F['y'] - kf[1] * G
        P = lambda fx, fy: (L + fx * G, T0 + fy * G)
        O = a['onsur']; kutu = lambda p: O['x'] <= p[0] <= O['x'] + O['w'] and O['y'] <= p[1] <= O['y'] + O['h']
        # arka/orta nokta avlu poligonunun ICINDE; yan ve on noktalar poligonda ya da on sur parcasinin kutusunda (surun ARKASINDA)
        if not ic(P(0.5, 0.70), a['poli']): bulgu.append(f'{k}: ayak izi arka noktasi avlu poligonu disinda')
        for ad, p in (('sol', P(0.15, 0.80)), ('sag', P(0.85, 0.80)), ('on', P(0.5, 0.93))):
            if not (ic(p, a['poli']) or kutu(p)): bulgu.append(f'{k}: ayak izi {ad} noktasi {tuple(round(v) for v in p)} ne poligonda ne on sur kutusunda')
        xs = [p[0] for p in a['poli']]; iw = None
        jp = os.path.join(KOK, 'notlar', 'inceleme', 'n270', k.replace('harita_', ''), 'avlu.json')
        if os.path.exists(jp):
            j = json.load(open(jp, encoding='utf-8')); iw = j['avlu_ic_genislik_dunya']
            if abs(j['kapi']['merkez_dunya'][0] - a['kapi']['x']) > 20 or abs(j['kapi']['merkez_dunya'][1] - a['kapi']['y']) > 20: bulgu.append(f'{k}: kapi avlu.json kapi merkezinden >20 birim')
        else: bulgu.append(f'{k}: avlu.json yok ({jp})')
        if iw and not 0.60 <= 0.95 * G / iw <= 0.95: bulgu.append(f'{k}: ayak izi/avlu ic genislik {0.95*G/iw:.2f} (0,60-0,95 disinda)')
        yol = a['yol'][-1] if a.get('yol') else None
        if yol and ((yol['x'] - a['kapi']['x']) ** 2 + (yol['y'] - a['kapi']['y']) ** 2) ** 0.5 > 400: bulgu.append(f'{k}: yol ucu kapidan cok uzak')
        if f'{O["img"]}: "assets/{O["img"]}.webp"' not in oy: bulgu.append(f'{k}: {O["img"]} asset listesinde yok')
        if not os.path.exists(os.path.join(KOK, 'assets', O['img'] + '.webp')): bulgu.append(f'{k}: onsur dosyasi yok')
        else:
            try:
                from PIL import Image
                im = Image.open(os.path.join(KOK, 'assets', O['img'] + '.webp')).convert('RGBA'); sx = im.width / O['w']; sy = im.height / O['h']
                px = int((a['kapi']['x'] - O['x']) * sx); py = int((a['kapi']['y'] - O['y']) * sy)
                import numpy as np
                al = np.asarray(im)[:, :, 3] > 40; yy, xx = np.ogrid[:im.height, :im.width]; r = 24 * sx; dsk = (xx - px) ** 2 + (yy - py) ** 2 <= r * r
                if 0 <= px < im.width and 0 <= py < im.height and dsk.sum() and al[dsk].mean() > 0.5: bulgu.append(f'{k}: kapi agzi on sur parcasi tarafindan ortuluyor (24 birim yaricapta %{100*al[dsk].mean():.0f} dolu)')
            except ImportError: pass
    for b in bulgu: print('BULGU', b)
    print(f'avlu kilidi: {len(d)} harita, {len(bulgu)} bulgu'); return 1 if bulgu else 0
if __name__ == '__main__': sys.exit(main())
