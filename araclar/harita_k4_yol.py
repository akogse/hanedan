# Kroki-kolu yardımcısı: yol noktalarını "yol_noktalari(köşeler, r)" ile üretir (köşeye yay yuvarlatma, düz bölüme <=130 aralık).
# Çıktı spec JSON'una (kollar / kollar_ek) elle ya da uygula() ile yazılır; JSON kaynak gerçektir, bu dosya yalnız üretim yardımcısıdır.
import json, math, os
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TAS = os.path.join(KOK, 'araclar', 'harita_tasarim')

def _norm(v):
    L = math.hypot(*v); return (v[0] / L, v[1] / L)

def yol_noktalari(w, r=150, adim=130, aci_adim=18):
    """w: [(x,y) veya (x,y,r)] köşe listesi (ilk ve son = uç noktalar). İç köşeler r yarıçaplı yayla yuvarlanır. Dönen: nokta listesi (int)."""
    pts = [(w[0][0], w[0][1])]
    n = len(w)
    for i in range(1, n - 1):
        p0, p1, p2 = w[i - 1], w[i], w[i + 1]; rr = p1[2] if len(p1) > 2 else r
        a = _norm((p0[0] - p1[0], p0[1] - p1[1])); b = _norm((p2[0] - p1[0], p2[1] - p1[1]))
        cosv = max(-1, min(1, a[0] * b[0] + a[1] * b[1])); th = math.acos(cosv)   # iç açı
        if th > math.radians(176): pts.append((p1[0], p1[1])); continue
        d = rr / math.tan(th / 2)
        lim = 0.5 * min(math.dist(p0[:2], p1[:2]), math.dist(p2[:2], p1[:2])) if (i > 1 and i < n - 2) else 0.98 * min(math.dist(p0[:2], p1[:2]), math.dist(p2[:2], p1[:2]))
        if d > lim: d = lim; rr = d * math.tan(th / 2)
        t1 = (p1[0] + a[0] * d, p1[1] + a[1] * d); t2 = (p1[0] + b[0] * d, p1[1] + b[1] * d)
        bis = _norm((a[0] + b[0], a[1] + b[1])); h = rr / math.sin(th / 2); c = (p1[0] + bis[0] * h, p1[1] + bis[1] * h)
        a1 = math.atan2(t1[1] - c[1], t1[0] - c[0]); a2 = math.atan2(t2[1] - c[1], t2[0] - c[0]); da = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi
        pts.append(t1); k = max(2, int(abs(math.degrees(da)) / aci_adim))
        for j in range(1, k): ang = a1 + da * j / k; pts.append((c[0] + rr * math.cos(ang), c[1] + rr * math.sin(ang)))
        pts.append(t2)
    pts.append((w[-1][0], w[-1][1]))
    out = [pts[0]]
    for q in pts[1:]:   # düz bölümleri bölerek ekle
        p = out[-1]; L = math.dist(p, q)
        if L > adim * 1.15:
            m = int(math.ceil(L / adim))
            for j in range(1, m): out.append((p[0] + (q[0] - p[0]) * j / m, p[1] + (q[1] - p[1]) * j / m))
        if L > 0.5: out.append(q)
    return [(round(x), round(y)) for x, y in out]

def ease_yol(ext, adim=60):
    """Kosinüs yumuşatmalı S: ext = [(x,y),...] ardışık uç noktalar (tepe/çukur); aralarında y kosinüsle geçer (uçlarda yatay teğet)."""
    out = []
    for (x0, y0), (x1, y1) in zip(ext, ext[1:]):
        m = max(2, int(abs(x1 - x0) / adim))
        for j in range(m): t = j / m; out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * (1 - math.cos(math.pi * t)) / 2))
    out.append(ext[-1]); return [(round(x), round(y)) for x, y in out]

def indeks(pts, x, y):
    return min(range(len(pts)), key=lambda i: math.dist(pts[i], (x, y)))

def yaz(n, **alan):
    """spec alanlarını yaz. alan: kollar=dict, arazi=list, tam=dict (güncelle), donus=dict (güncelle) vb."""
    f = os.path.join(TAS, f's{n}.json'); S = json.load(open(f, encoding='utf-8'))
    for k, v in alan.items():
        if k in ('tam', 'donus'): S[k].update(v)
        else: S[k] = v
    json.dump(S, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for d in ('', '_donus'):
        y = os.path.join(TAS, f's{n}{d}_yuva.json')
        if os.path.exists(y): os.remove(y)   # yuvalar yeniden üretilsin
