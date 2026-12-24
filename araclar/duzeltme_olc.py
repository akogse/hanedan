# N257: duzeltme paketi olcumu: G8h (otomatik, g8h_olc tanimi: kolun yan yana iki bacagi >=6 hucre, yola>=125 birim, yakin_mi bos) + --bant-resim kapisi (T=200, pay 40; UYARI T=316).
# Kullanim: python -X utf8 -E araclar/duzeltme_olc.py <klasor> [yuvalar.json (1536 px son yuva listesi, yoksa oneri.json'dan)]
import sys, os, json, math, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yuva_yarar as Y, harita_paket_f78 as H
K = 0.5333
def W(p): return (p[0] / K - 288, p[1] / K - 432)
def son_yuvalar(o): return [tuple(q['xy']) for q in o['kalan']] + [tuple(q) for q in o['yeni']]
import numpy as _np
def _HP(h):
    import n315_kilit as _N; return _N._P(_np.asarray(h))
def g8h(spots, yol, kb=None, yasak=(), halka=None, pay=60):
    # N330: halka = takim halkasi (n325_tablo.halka(F,G) dunya noktalari): aday halkanin icinde ya da pay br yakininda ise bos yer sayilmaz (eski model: kb kutusu)
    R1 = Y.menziller()['archer'][0]; cells = {}; pos = {}
    for k, c in yol.items():
        acc = 0.0
        for i, p in enumerate(c):
            if i: acc += math.dist(p, c[i - 1])
            cells.setdefault(Y._hucre(*p), p); pos.setdefault(Y._hucre(*p), (k, acc))
    cl = list(cells.values()); bos = []
    xs = [p[0] for c in yol.values() for p in c]; ys = [p[1] for c in yol.values() for p in c]
    for x in range(H.SAFE_X[0] + 115, H.SAFE_X[1] - 114, 24):
        for y in range(H.SAFE_Y[0] + 29, H.SAFE_Y[1] - 77, 24):
            if kb and kb[0] - 125 <= x <= kb[2] + 125 and kb[1] - 60 <= y <= kb[3] + 60: continue
            if any(a[0] <= x <= a[2] and a[1] <= y <= a[3] for a in yasak): continue
            if halka is not None and (_HP(halka).contains_points(_np.array([[x, y]]))[0] or _np.hypot(*(halka - (x, y)).T).min() < pay + 60): continue
            dd = min(math.hypot(px - x, (py - y) * Y.HAT) for px, py in cl)
            if dd < 125 or dd > 300: continue
            if any(H.yakin_mi(x, y, qx, qy) for qx, qy in spots): continue
            cv = {Y._hucre(px, py) for px, py in cl if (px - x) ** 2 + ((py - y) * Y.HAT) ** 2 <= R1 ** 2}
            if len(cv) / len(cl) < 0.095: continue
            bac = []
            for k in yol:
                ps = sorted(pos[c][1] for c in cv if c in pos and pos[c][0] == k); grp = []
                for q in ps:
                    if grp and q - grp[-1][-1] <= 600: grp[-1].append(q)
                    else: grp.append([q])
                bac += [(k, sum(g) / len(g), len(g)) for g in grp if len(g) >= 6]
            if len(bac) >= 2: bos.append((x, y))  # aday (dunya birimi)
    return bos
def yol_dunya(cfg):
    yol = {}
    for k, c in cfg['yollar'].items():
        w = [W(p) for p in c]; out = []
        for a, b in zip(w, w[1:]):
            n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
        yol[k] = out + [w[-1]]
    return yol
def kutular(cfg):
    kb = None
    if cfg.get('kale_kutu'):
        q = cfg['kale_kutu']; a, b = W((q[0], q[1])), W((q[2], q[3])); kb = (a[0], a[1], b[0], b[1])
    yas = [(W((q[0], q[1]))[0], W((q[0], q[1]))[1], W((q[2], q[3]))[0], W((q[2], q[3]))[1]) for q in cfg.get('yasak', [])]
    return kb, yas
def px_g8h(px, cfg):
    kb, yas = kutular(cfg); return [(round((x + 288) * K), round((y + 432) * K)) for x, y in g8h([W(p) for p in px], yol_dunya(cfg), kb, yas)]

def main():
    d = sys.argv[1]; o = json.load(open(os.path.join(d, 'oneri.json'), encoding='utf-8')); cfg = json.load(open(os.path.join(d, 'config.json')))
    px = [tuple(q) for q in json.load(open(sys.argv[2]))] if len(sys.argv) > 2 else son_yuvalar(o)
    spots = [W(p) for p in px]
    yol = {}
    for k, c in cfg['yollar'].items():
        w = [W(p) for p in c]; out = []
        for a, b in zip(w, w[1:]):
            n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
        yol[k] = out + [w[-1]]
    kb = None
    if cfg.get('kale_kutu'):
        q = cfg['kale_kutu']; a, b = W((q[0], q[1])), W((q[2], q[3])); kb = (a[0], a[1], b[0], b[1])
    yas = [(W((q[0], q[1]))[0], W((q[0], q[1]))[1], W((q[2], q[3]))[0], W((q[2], q[3]))[1]) for q in cfg.get('yasak', [])]
    # G8h icin kale/yasak kutular: yalniz yasak alan disinda aday say
    bos_ = g8h(spots, yol, kb, yas)
    # eski plakalar (karsilastirma)
    eski = [tuple(q) for q in cfg['plakalar']]; bos0 = g8h([W(p) for p in eski], yol, kb, yas)
    f = io.StringIO()
    with contextlib.redirect_stdout(f):
        b = H.bant_guvenli(spots, None, 40.0)
        for k, v in b['uyari_T316']['oran'].items(): print(o['harita'], k, 'UYARI T=316:', 'uygun' if not v['asan_px'] and not v['yasak_alan'] else f"asan {v['asan_px']} px yasak {[(q['yuva'], q['alan']) for q in v['yasak_alan']]}")
        for k, v in b['oran'].items(): print(o['harita'], k, 'SERT', 'UYGUN' if v['uygun'] else f"IHLAL asan {v['asan_px']} px (en alt yuva {v['en_alt_yuva']} {v['en_alt_xy']}) yasak {[(q['yuva'], q['alan']) for q in v['yasak_alan']]}")
    txt = f.getvalue() + f"G8H bos gecerli aday (yeni): {len(bos_)} ({'IHLAL' if bos_ else 'uygun'}), ornek {[tuple(round(v) for v in q) for q in bos_[:3]]}; eski plakalarla: {len(bos0)}\n"
    txt += f"yuva dunya (birim): {[tuple(round(v) for v in s) for s in spots]}\n"
    open(os.path.join(d, 'bant.txt'), 'w', encoding='utf-8').write(txt); print(txt)
    o['g8h'] = dict(bos_aday_yeni=len(bos_), bos_aday_eski=len(bos0), uygun=not bos_); json.dump(o, open(os.path.join(d, 'oneri.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__': main()
