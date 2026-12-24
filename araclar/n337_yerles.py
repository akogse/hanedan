# N337: dort yeni genis resim (h12t h99t h08t h05d) icin yol/yuva/kale yerlesimi, saf hesap (tarayicisiz). Resim px -> dunya SIFT ile olculdu: 1 px = 1,916 birim, sol ust (-319,5; -453); tuval 3924x2616, ex 213, ey 142.
# python -X utf8 araclar/n337_yerles.py [--yaz]   (veri: notlar/inceleme/n337/bagla.json: yol px, F, yuva, G)
import json, os, re, sys, numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = 1962 / 1536 * 1.5; X0, Y0 = -319.5, -453.0; KF = (0.115, 0.915); BB = (0.0307, 0.0258, 1.0702, 1.0252)
EK = {'844x390': 844 / 390, '667x375': 667 / 375, '1050x450': 1050 / 450}
D = json.load(open(os.path.join(KOK, 'notlar/inceleme/n337/bagla.json'), encoding='utf8'))
def yol(d):
    r = []
    for q in d['yol']:
        p = [(X0 + x * O, Y0 + y * O) for x, y in q]; p = [z for z in p if np.hypot(z[0] - d['F'][0], z[1] - d['F'][1]) > 60]
        a, b = p[0], p[2]
        if a[0] < -250:
            e = (a[1] - b[1]) / max(1, b[0] - a[0]); p = [(x, a[1] + e * (a[0] - x)) for x in (-420.0, -335.0)] + [z for z in p if z[0] > -300]
        else: p = [tuple(z) for z in d.get('ustbas', [])] + p
        r.append(p + [tuple(d['F'])])
    return r
def kamera(d, en):
    W = 1080 * en; z = max(W / 2943, 1080 / 1962); a = min(y for _, y in d['yuva']) - 294; b = max(y for _, y in d['yuva']) + 75; bant = 1080 - 260
    cy = (a + b) / 2 + 20 / z if (b - a) * z <= bant + 1 else b - 930 / z + 540 / z
    cy = min(max(cy, Y0 + 540 / z), Y0 + 1962 - 540 / z); return W, z, 1152 - W / 2 / z, cy - 540 / z
def denetle(h, d, yaz=print):
    P = yol(d); N = np.array([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for p in P for a, b in zip(p, p[1:]) for t in np.linspace(0, 1, 12)]); F, G = d['F'], d['G']; kus = []
    A = [F[0] + (BB[0] - KF[0]) * G, F[1] + (BB[1] - KF[1]) * G, F[0] + (BB[2] - KF[0]) * G, F[1] + (BB[3] - KF[1]) * G]; t = np.linspace(0, 6.283, 48)
    for i, (x, y) in enumerate(d['yuva']):
        E = np.c_[x + 115 * np.cos(t), y + 22 + 58 * np.sin(t)]; m = np.hypot(E[:, None, 0] - N[None, :, 0], E[:, None, 1] - N[None, :, 1]).min() - 28
        if (((N[:, 0] - x) / 115) ** 2 + ((N[:, 1] - y - 22) / 58) ** 2 < 1).any(): m = -99
        if m < 30: kus.append(f'G{i+1} yola {m:.0f}')
        if np.hypot(x - F[0], (y + 22 - F[1]) * 1.4) < 210: kus.append(f'G{i+1} kopru onu')
        if x + 115 > A[0] + 20 and A[1] + .45 * G < y + 22 < A[3] + 45: kus.append(f'G{i+1} kale halkasi')
        for j, (u, v) in enumerate(d['yuva']):
            if j > i and ((u - x) / 240) ** 2 + ((v - y) / 124) ** 2 < 1: kus.append(f'G{i+1}-G{j+1} degiyor')
            if j != i and abs(u - x) < 90 and 20 < y - v < 170: kus.append(f'G{i+1} kulesi G{j+1} ustunde')
        for ad, en in EK.items():
            W, z, l, u = kamera(d, en); q = [(x - 115 - l) * z, (y + 22 - 58 - u) * z, (x + 115 - l) * z, (y + 22 + 58 - u) * z]; tep = (y - 250 - u) * z
            for n, r in (('portre', (0, 793, 300, 1080)), ('buyu', (0, 900, 640, 1080)), ('dalga', (W - 620, 890, W, 1080))):
                if q[0] < r[2] and q[2] > r[0] and q[3] > r[1] and q[1] < r[3]: kus.append(f'G{i+1} {n} {ad}')
            if tep < 0 or q[3] > 1076 or q[0] < 4 or q[2] > W - 4: kus.append(f'G{i+1} ekran kenari {ad} tepe {tep:.0f}')
    for ad, en in EK.items():
        W, z, l, u = kamera(d, en); yaz(h, ad, 'zoom %.3f' % z, 'kale tepe %.0f' % ((A[1] - u) * z), 'sag %.0f/%.0f' % ((A[2] - l) * z, W), 'alt %.0f' % ((A[3] - u) * z))
    yaz(h, 'yol boyu', [round(float(np.hypot(*np.diff(np.array(p), axis=0).T).sum())) for p in P], 'yuva', len(d['yuva']), 'kusur', kus); return kus
def satir(d):
    b = lambda q: 'b(%g, %g)' % (round(q[0]), round(q[1])); ys = [y for _, y in d['yuva']]
    return dict(paths='[' + ', '.join('[' + ', '.join(map(b, p)) + ']' for p in yol(d)) + ']', spots='[' + ', '.join(map(b, d['yuva'])) + ']', alan='[%d, %d]' % (min(ys) - 260, max(ys) + 85), castle=b(d['F']), ankraj=b(d['F']))
if __name__ == '__main__':
    p = os.path.join(KOK, 'kaynak/oyun.js'); s = open(p, encoding='utf8', newline='').read().replace('\r\n', '\n')
    for h, d in D.items():
        denetle(h, d)
        if '--yaz' not in sys.argv: continue
        i = s.index('  harita_%s: {\n' % d['key']); j = s.index('\n  },\n', i) + 1; t = s[i:j]; v = satir(d)
        v.update(img='"tablo_%s_e"' % d['key'], ex='213', ey='142', kaide='{ acik: 1, tint: %s }' % d['kaide'], takim='{ acik: 1, x: %g, y: %g, g: %g, ust: 1, eski: [], kahraman: { x: %g, y: %g } }' % (*d['F'], d['G'], *d['kahraman']), canli=d['canli'], seritYok='true', **d.get('ek', {}))
        for k, w in v.items():
            t, n = re.subn(r'(?m)^    %s: .*$' % k, lambda m: '    %s: %s,' % (k, w), t, count=1)
            if not n: t = t.rstrip('\n') + '\n    %s: %s,\n' % (k, w)
        s = s[:i] + t + s[j:]; a = 'tablo_%s_e: "assets/tablo_%s_e.webp",' % (d['key'], d['key'])
        if a not in s: q = '    tablo_%s: "assets/tablo_%s.webp",\n' % (d['key'], d['key']); assert s.count(q) == 1; s = s.replace(q, q + '    ' + a + '\n')
    if '--yaz' in sys.argv: open(p, 'w', encoding='utf8', newline='').write(s.replace('\n', '\r\n')); print('yazildi')
