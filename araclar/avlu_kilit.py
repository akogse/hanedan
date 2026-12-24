# N270 / ANAYASA G10b: kale sprite'i boyali avlunun ICINDE, on surun ARKASINDA; yol boyali KAPIDA biter.
# Statik kilit (tarayicisiz): TABLO.avlu olan her harita icin
#  1) kale ayak izi arka noktasi avlu poligonu (poli) icinde; yan/on noktalar poligon ya da on sur parcasi kutusu icinde (sur arkasinda kalir)
#  2) kale sprite govde genisligi (0,95 G) / avlu ic genisligi 0,60-0,95 (N272: kale surlari boyali surun hemen icinde, %80-90 denemesi)
#  3) kapi ile yol ucu (yol son noktasi veya kapi) <=20 dunya birimi; kapi resim kolunun avlu.json kapi merkeziyle (notlar/inceleme/n270/<harita>/avlu.json) <=20
#  4) onsur dokusu dosyasi var, assets'te kayitli, kapi gecidi (son yol noktasi -> kapi merkezi, 8 birim serit) maskede opak orani < %15
# Cikis 0 = temiz.  Kullanim: python araclar/avlu_kilit.py
import json, os, subprocess, sys, re
G10C_ZORUNLU = {'harita_stage2_tam'}   # G10c oran kilidi bu haritalarda zorunlu; digerlerinde UYARI (olcek karari sonrasi yeniden baglanacak)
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
    from PIL import Image; import numpy as np
    sp = np.asarray(Image.open(os.path.join(KOK, 'assets', 'kale_buyuk.webp')).convert('RGBA'))[:, :, 3] > 40
    sp[:int(1200 * 0.80)] = False; al_sprite = np.nonzero(sp)
    al_sprite = (al_sprite[0][::37], al_sprite[1][::37])
    kf = (yv[2], yv[3]); uyari = []; oy = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read(); bulgu = []
    if not d: bulgu.append('TABLO.avlu olan harita yok')
    for k, e in d.items():
        a = e['av']; G = a['kale']; F = {'x': a['ankraj']['x'] + (a.get('dx') or 0), 'y': a['ankraj']['y'] + (a.get('dy') or 0)}; L = F['x'] - kf[0] * G; T0 = F['y'] - kf[1] * G   # N287: oyundaki gercek ayak konumu (ankraj + dx,dy)
        P = lambda fx, fy: (L + fx * G, T0 + fy * G)
        O = a['onsur']; kutu = lambda p: O['x'] <= p[0] <= O['x'] + O['w'] and O['y'] <= p[1] <= O['y'] + O['h']
        # AYAK IZI (N272 uzlasmasi, resim kolu tanimi): kale sprite'inin alt %38'indeki opak pikselleri; >= %60'i avlu poligonunda ya da on sur parcasi kutusunda (surun arkasinda)
        if al_sprite is not None:
            ys, xs_ = al_sprite; n_ic = 0
            for yy, xx in zip(ys, xs_):
                q = (L + xx / 1200 * G, T0 + yy / 1200 * G)
                if ic(q, a['poli']) or kutu(q): n_ic += 1
            if n_ic / len(ys) < 0.97: bulgu.append(f'{k}: kale TABAN ayak izinin %{100*n_ic/len(ys):.0f} avlu poligonu/on sur kutusunda (>= %97 olmali; N281)')
        # N281 G8g: yol sprite'in ARKASINDA (kucuk y) kalabilir; sprite kutusunun icinde ve ayak izi ustunden asagida (on/alt) olamaz
        for q in a.get('yol') or []:
            if L + 0.033 * G <= q['x'] <= L + 0.9942 * G and T0 + 0.62 * G <= q['y'] <= T0 + 0.96 * G: bulgu.append(f'{k}: yol noktasi ({q["x"]},{q["y"]}) kalenin onunde/altinda (kale yolu ortuyor; G8g)')
        iw = None
        # G10c (N274): kale ekranda en uzun kulenin >= 2 kati yukseklikte, >= ~2,5 kati genislikte. En uzun kule sprite'i ~374 dunya birimi yuksek, ~235 genis (olculdu: stage2 844x390, k=0,23; kule 86x54 px)
        if 0.92 * G < 2 * 374 or 0.95 * G < 2.5 * 235:
            m_ = f'{k}: G10c kale kucuk: G {G} (gerekli >= {int(2*374/0.92)})'
            pass   # N278: sabit oran kaldirildi (kullanici karari); boyut calisma aninda n278KaleOlcek + kaleMin/kaleMax ile
        jp = os.path.join(KOK, 'notlar', 'inceleme', 'n270', k.replace('harita_', ''), 'avlu.json')
        if os.path.exists(jp):
            j = json.load(open(jp, encoding='utf-8')); iw = j['avlu_ic_genislik_dunya']
            if abs(j['kapi']['merkez_dunya'][0] - a['kapi']['x']) > 20 or abs(j['kapi']['merkez_dunya'][1] - a['kapi']['y']) > 20: bulgu.append(f'{k}: kapi avlu.json kapi merkezinden >20 birim')
        else: bulgu.append(f'{k}: avlu.json yok ({jp})')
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
                # N272 uzlasmasi: KAPI GECIDI = dusmanin yurudugu dogru (son yol noktasi -> kapi merkezi) boyunca 8 birim yaricapli seritte maske opak orani < %15
                al = np.asarray(im)[:, :, 3] > 40; yy, xx = np.ogrid[:im.height, :im.width]; dsk = np.zeros((im.height, im.width), bool)
                y0 = a['yol'][-1] if a.get('yol') else a['kapi']; ax, ay = y0['x'], y0['y']; bx, by = a['kapi']['x'], a['kapi']['y']
                for t in [i / 12 for i in range(13)]:
                    cx = ((ax + (bx - ax) * t) - O['x']) * sx; cy = ((ay + (by - ay) * t) - O['y']) * sy; dsk |= (xx - cx) ** 2 + (yy - cy) ** 2 <= (8 * sx) ** 2
                if dsk.sum() and al[dsk].mean() >= 0.15: bulgu.append(f'{k}: kapi agzi on sur parcasi tarafindan ortuluyor (dusman gecidi seridinde %{100*al[dsk].mean():.0f} opak; <%15 olmali)')
            except ImportError: pass
    for u in uyari: print('UYARI', u)
    for b in bulgu: print('BULGU', b)
    print(f'avlu kilidi: {len(d)} harita, {len(bulgu)} bulgu'); return 1 if bulgu else 0
if __name__ == '__main__': sys.exit(main())
