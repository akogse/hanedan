# N325 kale takimi kilidi (N324 olcutu takim modelinde): acikta sur ucu olmaz, katmanlar oturur, direk basligi kesilmez, eski boyali avlu disari tasmaz.
# python -X utf8 -E araclar/n325_kilit.py                    TABLO.takim olan her harita (tarayicisiz; yerlesim oyunun kendi n325Yer'inden, G = takim.g)
# python -X utf8 -E araclar/n325_kilit.py --oyun kare.json   OYUN ICI: n326_kare.py'nin canli sahneden okudugu sprite kutulari, dokular, derinlikler (her ekran)
# python -X utf8 -E araclar/n325_kilit.py --test             kirmizi birim testi: her bozuk kurgu kendi kuralindan KIRMIZI, saglam kurgu TEMIZ olmali
# Kurallar (1 dunya birimi izgara; alfa > 40):
#  1 katman: on katman siluetinin >= %99'u arka katmanin ustunde; derinlik arka < kale < direk < F.y < on
#  2 kesik uc: on surun IKI ucunun disa bakan 10 br komsulugu >= %97 kale / direk / arka sur (acik zemine biten uc yok)
#  3 sur hatti: arka katmanin dis cizgisi kesintisiz; takim resmin (oyun icinde ekranin da) disina tasmaz (kenarda kesilen sur = acik uc)
#  4 giris: kale koprusu sur acikligini kapatir (>= %90)
#  5 eski avlu: TABLO.takim.eski dis hattinin takimin disinda kalan payi <= %0.5
#  6 direk: sol dis diregin basligi (dokunun ust 48 px'i) butun gorunur (kale ortmez) ve arka katmandaki direkle ust uste
import sys, os, json, subprocess, copy
import numpy as np
from PIL import Image, ImageDraw
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AS = os.path.join(KOK, 'assets')
JS = r"""
const fs=require('fs'),src=fs.readFileSync(process.argv[1],'utf8').split(/\r?\n/).join('\n');const b=(x,y)=>({x,y});
const i0=src.indexOf('var AVLUTAKIM = {'),i1=src.indexOf('if (AVLUTAKIM.kip !==',i0);
const {A,Y}=new Function('URLSearchParams','location',src.slice(i0,i1)+';return {A:AVLUTAKIM,Y:n325Yer}')(URLSearchParams,{search:''});
const t0=src.indexOf('var TABLO = {'),t1=src.indexOf('\n};\n',t0)+3;const T=eval('('+src.slice(t0+12,t1-1)+')');const KF=[0.115,0.915],o={};
for(const [k,t] of Object.entries(T)) if(t.takim){const q=t.takim,F={x:q.x,y:q.y},y=Y(F,KF,q.g,false),K=(l)=>[y.x-l.ox*l.w,y.y-l.oy*l.h,l.w,l.h],h=t.kaleHava,s=h?'_'+h:'',d=F.y-q.g*0.55;
 o[k.slice(7)]={doku:{arka:'avlu_arka'+s,kale:'kale_buyuk'+s,dir:'avlu_dir'+s,on:'avlu_on'+s},eski:q.eski||null,resim:t.ex?[-687.375,-698.25,3678.75,2452.5]:null,arka:K(y.arka),on:K(y.on),dir:K(y.dir),kale:[F.x-KF[0]*q.g,F.y-KF[1]*q.g,q.g,q.g],Fy:F.y,d:{arka:d-2,kale:d,dir:d+0.5,on:y.dOn}}}
console.log(JSON.stringify(o));"""
_al = {}
def alfa(ad):
    if ad not in _al: _al[ad] = Image.open(os.path.join(AS, ad + '.webp')).convert('RGBA').getchannel('A')
    return _al[ad]
def kontrol(q, sil=None):
    """q: kutular [x,y,w,h] dunya, doku adlari, derinlikler; sil: birim testi icin (katman, kesir kutusu) silinecek parca"""
    B = []; hs = [q[k] for k in ('arka', 'on', 'dir', 'kale')]; x0 = int(min(k[0] for k in hs)) - 40; y0 = int(min(k[1] for k in hs)) - 40; x1 = int(max(k[0] + k[2] for k in hs)) + 40; y1 = int(max(k[1] + k[3] for k in hs)) + 40; W, H = x1 - x0, y1 - y0
    def mas(kat):
        a = alfa(q['doku'][kat]); kutu = q[kat]
        if sil and sil[0] == kat: a = a.copy(); w, h = a.size; s = sil[1]; a.paste(0, (int(s[0] * w), int(s[1] * h), int(s[2] * w), int(s[3] * h)))
        M = Image.new('L', (W, H), 0); M.paste(a.resize((max(1, round(kutu[2])), max(1, round(kutu[3]))), Image.BILINEAR), (round(kutu[0]) - x0, round(kutu[1]) - y0)); return np.asarray(M) > 40
    A, O, D, K = mas('arka'), mas('on'), mas('dir'), mas('kale'); T = A | O | D | K; S = A | K | D; d = q['d']
    o = (O & A).sum() / max(1, O.sum())
    if o < .99: B.append('1 katman: on sur arka katmanla ortusmuyor (%%%.1f)' % (100 * o))
    if not d['arka'] < d['kale'] < d['dir'] < q['Fy'] < d['on']: B.append('1 derinlik sirasi bozuk %s' % d)
    ys, xs = np.nonzero(O); r = 10; sol = xs.min(); yy = ys[xs <= sol + 2]; bant = S[yy.min() + 3:yy.max() - 2, sol - r:sol]
    yan = bant[:max(1, int(.75 * len(bant)))].mean() if len(bant) > 4 else 0      # alt %25 = ot/tas etegi, sur govdesi degil
    if yan < .97: B.append('2 kesik uc SOL (kopru yani): komsuluk %%%.0f kapali' % (100 * yan))
    ob = lambda t: int(q['on'][0] - x0 + (t - 492) * q['on'][2] / 752); sg = [S[u - r:u, c].mean() if O[:, c].any() else 0 for c in range(ob(1212), ob(1226)) for u in [np.nonzero(O[:, c])[0].min() if O[:, c].any() else r]]; sag = float(np.mean(sg))   # tuval x 1212..1226 = on surun arka sura dondugu govde (daha sagi dipteki tas etek)
    if sag < .97: B.append('2 kesik uc SAG (sur donusu): ustunde %%%.0f kapali' % (100 * sag))
    ks = np.nonzero(A.any(0))[0]; k0, k1 = ks.min(), ks.max(); C = [np.nonzero(A[:, c])[0] for c in range(k0, k1 + 1)]; olc = q['arka'][2] / 960
    if any(len(c) == 0 for c in C): B.append('3 sur hatti kesik: arka katmanda bos sutun')
    else:
        u = np.array([c.min() for c in C]); a = np.array([c.max() for c in C]); m = slice(14, -14); du, da = np.abs(np.diff(u[m])).max(), np.abs(np.diff(a[m])).max(); dol = (A[:, k0:k1 + 1].sum(0) / (a - u + 1))[m].min()
        if max(du, da) > 45 * olc or dol < .9: B.append('3 sur hatti kesik (sicrama ust %d alt %d br, doluluk %%%.0f)' % (du, da, 100 * dol))
    ty, tx = np.nonzero(T); tk = tuple(int(v) for v in (tx.min() + x0, ty.min() + y0, tx.max() + x0, ty.max() + y0))
    for ad in ('resim', 'ekran'):
        R = q.get(ad)
        if R and (tk[0] < R[0] or tk[1] < R[1] or tk[2] > R[0] + R[2] or tk[3] > R[1] + R[3]): B.append('3 takim %s disina tasiyor: takim %s, sinir %s' % (ad, tk, [round(v) for v in (R[0], R[1], R[0] + R[2], R[1] + R[3])]))
    k = q['arka'][2] / 960; px = lambda a, b: (int(q['arka'][0] - x0 + (a - 284) * k), int(q['arka'][1] - y0 + (b - 368) * k))   # aciklik avluya gore
    n = np.mean([K[p[1], p[0]] for t in np.linspace(0, 1, 40) for p in [px(382 + 60 * t, 775 + 40 * t)]])
    if n < .9: B.append('4 giris acikligi: kale koprusu %%%.0f kapatiyor' % (100 * n))
    ac = None
    if q.get('eski'):
        E = Image.new('L', (W, H), 0); ImageDraw.Draw(E).polygon([(a - x0, b - y0) for a, b in q['eski']], fill=1); E = np.asarray(E) > 0; ac = (E & ~T).sum() / E.sum()
        if ac > .005: ye, xe = np.nonzero(E & ~T); B.append('5 eski avlu %%%.1f acikta (dunya x %d..%d y %d..%d)' % (100 * ac, xe.min() + x0, xe.max() + x0, ye.min() + y0, ye.max() + y0))
    bas = D.copy(); bas[int(q['dir'][1] - y0 + q['dir'][3] * 48 / 136):] = False; top = bas.sum()
    gor = 0 if not top else (1.0 if d['dir'] > d['kale'] else (bas & ~K).sum() / top); ot = (D & A).sum() / max(1, D.sum()); bek = 2500 * (q['dir'][2] / 88) ** 2 * .6
    if gor < .995 or ot < .99 or top < bek: B.append('6 direk basligi kesik/kaymis: gorunen %%%.0f, arka ile %%%.0f, alan %d (en az %d)' % (100 * gor, 100 * ot, top, bek))
    return B, 'on/arka %%%.1f, sol uc %%%.0f, sag uc %%%.0f, direk %%%.0f, eski avlu acikta %s' % (100 * o, 100 * yan, 100 * sag, 100 * gor, '-' if ac is None else '%%%.2f' % (100 * ac))
def tablo():
    r = subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak', 'oyun.js')], capture_output=True, text=True, encoding='utf-8')
    if r.returncode: raise SystemExit('BULGU node: ' + r.stderr[:400])
    return json.loads(r.stdout)
def test():
    q = tablo()['stage10_tam']; bad = 0
    def bek(ad, d, kural, sil=None):
        nonlocal bad
        t = copy.deepcopy(q); t.update(d); B, _ = kontrol(t, sil); ok = (not B) if kural is None else any(b.startswith(kural) for b in B); bad += not ok; print('GECTI' if ok else 'KALDI', ad, '->', B or 'TEMIZ')
    kay = lambda k, dx, dy, s=1: [q[k][0] + dx, q[k][1] + dy, q[k][2] * s, q[k][3] * s]; D = q['d']
    bek('saglam kurgu', {}, None)
    for h in ('_gece', '_kis', '_firtina'): bek('saglam kurgu' + h, {'doku': {k: v + h for k, v in q['doku'].items()}}, None)
    for h in ('_hasar_hafif', '_hasar'): bek('saglam kurgu' + h, {'doku': dict(q['doku'], kale='kale_buyuk' + h)}, None)
    bek('on katman kaymis', {'on': kay('on', 40, 25)}, '1 katman'); bek('on katman kalenin altinda', {'d': dict(D, on=D['kale'] - 1)}, '1 derinlik')
    bek('arka surun sag ucu yok (acik uc)', {}, '2 kesik uc SAG', ('arka', (.93, 0, 1, .52))); bek('arka surda bosluk', {}, '3 sur', ('arka', (.80, 0, .86, 1)))
    bek('sol uc acik (kale kucuk/uzakta)', {'kale': kay('kale', 150, -90, .8)}, '2 kesik uc SOL', ('arka', (0, .5, .235, 1)))
    bek('resim kenarinda kesilen sur', {'resim': [-687, -698, 3300, 2452]}, '3 takim resim'); bek('ekran kenarinda kesilen sur', {'ekran': [0, -100, 2700, 1200]}, '3 takim ekran')
    bek('giris acik (kale uzakta)', {'kale': kay('kale', 330, -160)}, '4'); bek('eski avlu disarida', {'eski': [[a - 160, b - 60] for a, b in q['eski']]}, '5')
    bek('direk basligini kaya kesiyor (goz bulgusu)', {'d': dict(D, dir=D['kale'] - 0.5)}, '6'); bek('direk dokusu yarim', {}, '6', ('dir', (.5, 0, 1, 1)))
    print('n325 kilit testi: %d kaldi' % bad); return bad
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--test']: sys.exit(1 if test() else 0)
    T = tablo(); L = list(T.items()); bad = 0
    if a[:1] == ['--oyun']:
        L = [(r['harita'] + ' ' + ek, dict(r['takim_dunya'], eski=T.get(r['harita'], {}).get('eski'))) for ek, r in json.load(open(a[1], encoding='utf-8')).items() if r.get('takim_dunya')]
        if not L: print('BULGU: kare.json icinde takim_dunya yok'); sys.exit(1)
    for k, q in L: B, tx = kontrol(q); bad += bool(B); print('%s: %s -> %s' % (k, tx, 'KIRMIZI ' + ' | '.join(B) if B else 'TEMIZ'))
    print('n325 kilidi: %d kurulum, %d kirmizi' % (len(L), bad)); sys.exit(1 if bad else 0)
