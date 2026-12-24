# N257: duzeltme paketi 1 (a)+(b): onayli resim icin plaka tasima/ekleme onerisi (1536x1024 resim px) + ISARETLI referans resim.
# Kurallar BIRLIKTE: BANT (en ust-en alt plaka y farki <= BANT_PX: gercek kule boyu 372 birim, 21:9 izin 891 birim => (891,4-372)/1,875 = 277 px; pay 40 px dahil),
# SERT kule ust uste (yakin_mi: plaka elipsi 250x126 birim VEYA |dx|<60 birim ise dy < 150-24*dx/60), yuva-yol 40-260 birim (21-139 px), orta bant x 154..1382 px, yol >= YOL_MIN px,
# kale kutusu/yasak kutular disi. Kalan (bantta kalan) onayli plakalar kendi aralarinda ESKI 132 kuralina tabidir; tasinan/eklenen plakalar komsularla YENI SERT kurala.
# Kullanim: python -X utf8 -E araclar/duzeltme_oneri.py <config.json> <cikti_klasoru>
# config: {ad, png, plakalar:[[x,y],..], yollar:{kol:[[x,y],..]}, kale_kutu:[x0,y0,x1,y1], yasak:[[x0,y0,x1,y1],..], bant_y0:null|px, hedef:N, kal:[plaka no (1 tabanli)] (zorla kalir), ek_aday:[[x,y]..] (elle onerilen)}
import sys, json, math, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
U = 1.875   # birim / px
BANT_PX = 270.0; X0, X1 = 175, 1360; YOL_MIN = 72.0; YOL_MAX = 125.0
def sert_dy(dxp):   # px; birim kural
    dx = dxp * U; return (150 - 24 * dx / 60) / U if dx < 60 else 0.0
def yakin_yeni(a, b):
    dx, dy = abs(a[0] - b[0]) * U, abs(a[1] - b[1]) * U
    if (dx / 250.0) ** 2 + (dy / 126.0) ** 2 < 1: return True
    return dx < 60 and dy < (150 - 24 * dx / 60)
def yakin_eski(a, b):
    dx, dy = abs(a[0] - b[0]) * U, abs(a[1] - b[1]) * U
    return (dx / 250.0) ** 2 + (dy / 126.0) ** 2 < 1 or (dx < 60 and dy < 132)
def yola(p, yollar):
    return min(float(np.min(np.hypot(np.array(c)[:, 0] - p[0], np.array(c)[:, 1] - p[1]))) for c in yollar.values())
def ic(p, k): return k[0] <= p[0] <= k[2] and k[1] <= p[1] <= k[3]
def main():
    cfg = json.load(open(sys.argv[1], encoding='utf-8')); cik = sys.argv[2]; os.makedirs(cik, exist_ok=True)
    P = [tuple(q) for q in cfg['plakalar']]; yol = cfg['yollar']; N = cfg.get('hedef', len(P)); kal = set(cfg.get('kal', []))
    # yol noktalari 6 px aralikla yogunlastir
    Y = {}
    for k, c in yol.items():
        c = np.array(c, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); t = np.arange(0, L[-1], 6.0); Y[k] = np.stack([np.interp(t, L, c[:, 0]), np.interp(t, L, c[:, 1])], 1)
    # bant secimi
    if cfg.get('bant_y0') is not None: y0 = float(cfg['bant_y0'])
    else:
        best = None
        for yy in range(0, int(1024 - BANT_PX), 6):
            ic_ = [i for i, p in enumerate(P) if yy <= p[1] <= yy + BANT_PX]; kapsam = sum(1 for c in Y.values() for q in c if yy - 80 <= q[1] <= yy + BANT_PX + 80)
            sk = len(ic_) * 1000 + kapsam + 5000 * sum(1 for i in kal if (i - 1) in ic_)
            if best is None or sk > best[0]: best = (sk, yy)
        y0 = best[1]
    y1 = y0 + BANT_PX
    kalan = [i for i, p in enumerate(P) if y0 <= p[1] <= y1]; kalkan = [i for i in range(len(P)) if i not in kalan]
    # kalanlar kendi aralarinda eski kural: ihlal olan cifti raporla (onayli oldugundan dokunulmaz)
    yeni = []; aday = cfg.get('ek_aday')
    kb = cfg.get('kale_kutu'); yasak = cfg.get('yasak', [])
    def uygun(p, sabit):
        if not (X0 <= p[0] <= X1 and y0 <= p[1] <= y1): return False
        if kb and ic(p, kb): return False
        if any(ic(p, k) for k in yasak): return False
        d = yola(p, Y)
        if not (YOL_MIN <= d <= YOL_MAX): return False
        return not any(yakin_yeni(p, q) for q in sabit)
    sabit = [P[i] for i in kalan]
    # kapsama: her yol noktasi icin menzil 125 px (yuva-yol 139) icindeki plaka sayisi
    allp = np.concatenate([c for c in Y.values()])
    def kapsam(pl): return sum(1 for q in allp if any(math.hypot(q[0] - p[0], q[1] - p[1]) <= 125 for p in pl))
    gerekli = max(0, N - len(kalan)); cand = []
    if aday: cand = [tuple(a) for a in aday]
    else:
        for yy in range(int(y0) + 5, int(y1), 8):
            for xx in range(X0, X1, 8): cand.append((xx, yy))
    if not aday:
        import duzeltme_olc as DO
    for _ in range(gerekli):
        bs = None; cc = cand
        if not aday:   # G8h (N248): bos ama gecerli aday yerler varsa yeni yuvayi oraya koy (kapsama en iyi olan)
            bp = DO.px_g8h(sabit + yeni, dict(yollar=cfg['yollar'], kale_kutu=cfg.get('kale_kutu'), yasak=cfg.get('yasak', [])))
            if bp: cc = [c for c in cand if any(math.hypot(c[0] - b[0], c[1] - b[1]) <= 36 for b in bp)] or cand
        for liste in (cc, cand):
            for c in liste:
                if not uygun(c, sabit + yeni): continue
                sk = kapsam(sabit + yeni + [c]) - 0.0001 * c[1]
                if bs is None or sk > bs[0]: bs = (sk, c)
            if bs is not None: break
        if bs is None: break
        yeni.append(bs[1])
    # tasima eslesmesi (kalkan -> yeni) en yakin
    from scipy.optimize import linear_sum_assignment
    esle = []
    if kalkan and yeni:
        M = np.array([[math.dist(P[i], q) for q in yeni] for i in kalkan]); r, c = linear_sum_assignment(M); esle = [(kalkan[a], b) for a, b in zip(r, c)]
    cikti = dict(harita=cfg['ad'], bant_px=[round(y0), round(y1)], bant_birim_span=round((max([p[1] for p in sabit + yeni] + [0]) - min([p[1] for p in sabit + yeni] + [1e9])) * U + 372, 1), izin_birim_21_9=891.4,
                 kalan=[dict(no=i + 1, xy=list(map(round, P[i]))) for i in kalan], kalkan=[dict(no=i + 1, xy=list(map(round, P[i]))) for i in kalkan], yeni=[list(map(round, q)) for q in yeni],
                 esleme=[dict(eski_no=a + 1, eski=list(map(round, P[a])), yeni=list(map(round, yeni[b]))) for a, b in esle],
                 yuvalar_eski_yeni=[[list(map(round, P[a])), list(map(round, yeni[b]))] for a, b in esle], toplam_yuva=len(kalan) + len(yeni), hedef=N,
                 yuva_yol_px=[round(yola(p, Y)) for p in sabit + yeni], kapsama_yol_orani=round(kapsam(sabit + yeni) / len(allp), 3),
                 sert_ihlal_yeni=[(list(map(round, a)), list(map(round, b))) for i, a in enumerate(yeni) for b in sabit + yeni if a != b and yakin_yeni(a, b)],
                 eski_kural_ihlal_kalan=[(i + 1, j + 1) for ii, i in enumerate(kalan) for j in kalan[ii + 1:] if yakin_eski(P[i], P[j])])
    json.dump(cikti, open(os.path.join(cik, 'oneri.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps({k: cikti[k] for k in ('bant_px', 'bant_birim_span', 'toplam_yuva', 'hedef', 'kapsama_yol_orani', 'sert_ihlal_yeni', 'eski_kural_ihlal_kalan')}, ensure_ascii=False))
    im = np.asarray(Image.open(cfg['png']).convert('RGB').resize((1536, 1024), Image.LANCZOS)); o = cv2.cvtColor(im, cv2.COLOR_RGB2BGR).copy(); k_ = o.copy()
    for a, b in esle:
        p = tuple(int(v) for v in P[a]); q = tuple(int(v) for v in yeni[b]); cv2.arrowedLine(o, p, q, (0, 215, 255), 4, tipLength=0.04)
    for i in kalkan:
        x, y = int(P[i][0]), int(P[i][1]); cv2.line(o, (x - 48, y - 28), (x + 48, y + 28), (0, 0, 255), 8); cv2.line(o, (x - 48, y + 28), (x + 48, y - 28), (0, 0, 255), 8)
    for j, q in enumerate(yeni): cv2.ellipse(o, (int(q[0]), int(q[1])), (60, 33), 0, 0, 360, (0, 255, 0), 6)
    cv2.imwrite(os.path.join(cik, cfg['ad'] + '_isaretli.png'), o); cv2.imwrite(os.path.join(cik, cfg['ad'] + '_isaretli.jpg'), cv2.resize(o, (1300, 867)), [cv2.IMWRITE_JPEG_QUALITY, 72])
    for c in Y.values(): cv2.polylines(k_, [c.astype(np.int32)], False, (255, 0, 255), 2)
    cv2.rectangle(k_, (0, int(y0)), (1535, int(y1)), (255, 255, 0), 3)
    for p in sabit: cv2.ellipse(k_, (int(p[0]), int(p[1])), (54, 30), 0, 0, 360, (255, 255, 255), 3)
    for q in yeni: cv2.ellipse(k_, (int(q[0]), int(q[1])), (54, 30), 0, 0, 360, (0, 255, 0), 3)
    for i in kalkan: cv2.circle(k_, (int(P[i][0]), int(P[i][1])), 10, (0, 0, 255), -1)
    cv2.imwrite(os.path.join(cik, cfg['ad'] + '_kontrol.jpg'), cv2.resize(k_, (1300, 867)), [cv2.IMWRITE_JPEG_QUALITY, 70])
if __name__ == "__main__": main()
