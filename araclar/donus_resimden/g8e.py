import sys, json, numpy as np
sys.path.insert(0, 'araclar')
import harita_denetim as HD, harita_g8 as G8, yuva_yarar as Y
V = HD.veri()
HAR = {'s1d': ('harita_stage1_tam', 1), 's2d': ('harita_stage2_tam', 2), 's3d': ('harita_stage3_tam', 3), 's10d': ('harita_stage10_tam', 10), 's13d': ('harita_stage13_tam', 13)}
def mesafe(P, Q):
    P = np.array(P, float); Q = np.array(Q, float)
    return np.min(np.hypot(P[:, None, 0] - Q[None, :, 0], P[:, None, 1] - Q[None, :, 1]), axis=1)
def dens(c, step=10):
    c = np.array(c, float); out = []
    for a, b in zip(c[:-1], c[1:]):
        n = max(1, int(np.hypot(*(b - a)) // step)); out += [a + (b - a) * t / n for t in range(n)]
    return np.array(out + [c[-1]])
for ad, (tk, no) in HAR.items():
    try: r = json.load(open('../don/o2_%s/resimden_%s.json' % (ad, ad)))
    except Exception as e: print(ad, 'veri yok'); continue
    import os
    ko5 = {'s1d': 'olc_s1t/resimden_s1t.json', 's2d': 'olc_s2_tam/resimden_s2_tam.json', 's3d': 'olc_s3_tam/resimden_s3_tam.json', 's10d': 'olc_s10_tam/resimden_s10_tam.json', 's13d': 'olc_s13_tam/resimden_s13_tam.json'}[ad]
    kp = '../ko5/notlar/inceleme/paket11/' + ko5
    tam = json.load(open(kp)) if os.path.exists(kp) else V[tk]
    T = np.vstack([dens(p) for p in tam['paths']]); out = {}
    for i, p in enumerate(r['paths']):
        D = dens(p); d = mesafe(D, T); out[i] = dict(uz=int(np.sum(np.hypot(*np.diff(D, axis=0).T))), fark_pay=round(float((d > 90).mean()) * 100, 1), azami=int(d.max()))
    # giris: ilk ziyaret yol uzunluk ve giris suresi (G8)
    g_d = G8.olc(ad, dict(V[HAR[ad][0].replace('_tam', '_donus')], **{k: r[k] for k in ('paths', 'spots', 'ankraj')}), Y.menziller()) if False else None
    P = [np.array(q) for q in [dens(p) for p in r['paths']]]; yd = []
    for sp in r['spots']:
        yd.append(int(min(np.min(np.hypot(Q[:,0]-sp[0], Q[:,1]-sp[1])) for Q in P)))
    print(ad, 'plaka-yol uzakligi (birim, spot y=plaka-24)', sorted(yd))
    print(ad, 'ilk ziyaret yol sayisi', len(tam['paths']), 'donus kollari', out)
