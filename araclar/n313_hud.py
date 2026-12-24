# N313(2): HUD kume varyantlari (statik, kol C n310 modeli): V0 kol C sinirlayici kutu, V1 mevcut L (portre + buyu sirasi sagda), V2 buyu sirasi Dalgayi Baslat'in soluna (dugme sabit)
# python -X utf8 -E araclar/n313_hud.py  -> n313/hud_varyant.json (+ ozet yazdirir). t270 n310 modulleri SALT OKUNUR kullanilir.
import sys, os, json, math
T270 = 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/'; sys.path.insert(0, T270 + 'araclar'); os.chdir(T270)
import n310_dalga as N, bplus_model as BM
OUT = 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/ko10/notlar/inceleme/n313/'; os.makedirs(OUT, exist_ok=True)
SLOT, NB = 158, 4   # buyu: 3 + bomba (kol C kutusu 301..933 = 4 yuva)
def varyant(W):
    P = (10, 793, 296, 1076)
    return {'V0 kol C kutusu (mevcut, sinirlayici)': [(10, 793, 933, 1076)],
            'V1 mevcut L: portre + buyu tek sira sagda': [P, (301, 909, 301 + NB * SLOT - 12 + 12, 1067)],
            'V2 portre solda; buyu sirasi Dalgayi Baslat soluna': [P, (W - 527 - 24 - NB * SLOT, 909, W - 527 - 24, 1067)],
            'V2b (V2, bomba yuvasi sayilmadan, 3 buyu)': [P, (W - 527 - 24 - 3 * SLOT, 909, W - 527 - 24, 1067)],
            'V1b (V1, 3 buyu)': [P, (301, 909, 301 + 3 * SLOT, 1067)]}
R = {}
for hk in sorted(N.D):
    for ad, w, h in BM.SC:
        W = 1080.0 * w / h; sc = N.sahne(hk, W); z = sc['z']; r = N.kamera(hk, W); vl, vt = r['vl'], r['vt']
        S = lambda x, y: ((x - vl) * z, (y - vt) * z); d = N.D[hk]; giris = []
        for Pp in d['paths']:
            x0, y0 = Pp[0]
            for q in Pp:
                if math.hypot(q[0] - x0, q[1] - y0) < 300: giris.append(S(*q))
        for n, rcs in varyant(W).items():
            res = dict(giris=False, yol=False, plaka=0, kale=False)
            for rc in rcs:
                inf = (rc[0] - 14, rc[1] - 14, rc[2] + 14, rc[3] + 14); ins = lambda p: inf[0] <= p[0] <= inf[2] and inf[1] <= p[1] <= inf[3]
                res['giris'] |= any(ins(p) for p in giris); res['yol'] |= any(ins(p) for p in sc['yol'] + sc['yol_son'])
                res['plaka'] += sum(1 for p in sc['plaka'] if N.kes(rc, p[4:])); res['kale'] |= N.kesim_alan(rc, sc['kale']) > 0
            # dalga dugmesi (sag-alt, sabit) ile ayni kutular: kol C tablosu (g_mevcut) h14t/h03d kale
            wb = (W - 527, 940, W - 37, 1050); res['dugme_kale'] = N.kesim_alan(wb, sc['kale']) > 0
            res['temiz'] = not (res['giris'] or res['plaka'] or res['kale'])
            R.setdefault(hk, {}).setdefault(ad, {})[n] = res
json.dump(R, open(OUT + 'hud_varyant.json', 'w'), indent=1)
ekr = ('667x375', '844x390', '1050x450'); names = list(next(iter(next(iter(R.values())).values())))
print('varyant | giris kapanan | plaka cakisan | kale cakisan | TEMIZ (giris+plaka+kale yok)  [667|844|1050], /%d' % len(R))
for n in names:
    c = lambda f: [sum(1 for hk in R if f(R[hk][s][n])) for s in ekr]
    print(n, c(lambda x: x['giris']), c(lambda x: x['plaka'] > 0), c(lambda x: x['kale']), c(lambda x: x['temiz']))
for n in names[:3]:
    print('SORUNLU', n, {s: sorted(hk[12:] for hk in R if not R[hk][s][n]['temiz']) for s in ekr})
