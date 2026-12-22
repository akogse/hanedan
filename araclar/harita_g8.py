# G8 (ANAYASA harita düzeni) yol ölçü tablosu, STATİK (tarayıcısız): 34 harita (16 tam + 16 dönüş + Kızıl Ay + Sonsuz), TABLO'dan.
# Kullanım: python -E araclar/harita_g8.py [--yaz]   tabloyu yazdırır; --yaz: notlar/inceleme/harita_g8.md; --mandal: baseline'ı (araclar/harita_g8_mandal.json) YALNIZ AZALIRSA indirir, artışta hata verir;
#           --mandal --yeniden "gerekçe": bilinçli kalibrasyon.
# Ölçüler (dünya birimi; W = 1920 ekran genişliği, G8b'nin birimi):
#   uzun/W     en uzun kolun yol uzunluğu / W (G8b >= 1.4)           kavis   en küçük eğrilik yarıçapı (48 birim adımlı üç nokta; >= 120)
#   giris_sn   her kolda ilk yuva menziline (en uzun kule menzili, sev.1) kadar yürüyüş: >= max(%15 kol, 3 sn x 90 birim/sn = 270)  (G8a)
#   kesisme    kollar arası enine kesişme (ortak gövde/kavuşma sayılmaz) + kolun kendi üstüne düğümü (G8b)
#   alan%      yol+yuva x genişliği / dünya genişliği (G8b >= %85);  avlu% kale kutusu / dünya alanı (G8b <= %6)
#   yuva       okçu sev.1 menzilinde yolun <%8'ini gören yuva sayısı (G8c, yuva_yarar.GEREKSIZ)
# 'tam' haritalar: resim ÖNCE çizilmiş (G8d tersini ister, yeni tasarımda), yol uzatma/avlu küçültme resmi bozar -> G8a/G8b 'sınırlı' işaretlenir, ihlal yine sayılır ama 'yeniden tasarım' yerine 'resim+veri' önerilir.
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY
import harita_denetim as HD
import yuva_yarar as Y
KOK = HD.KOK
MANDAL = os.path.join(KOK, 'araclar', 'harita_g8_mandal.json')
RAPOR = os.path.join(KOK, 'notlar', 'inceleme', 'harita_g8.md')
W = 1920.0; HIZ = 90.0; GIRIS_SN = 3.0; GIRIS_PAY = 0.15
ESIK = dict(uzun=1.4, kavis=120.0, alan=85.0, avlu=6.0, yuva=0.08)
KAT = ['giris', 'uzunluk', 'kavis', 'kesisme', 'dugum', 'alan', 'avlu', 'yuva']
KAT_AD = {'giris': 'G8a giriş koşusu', 'uzunluk': 'G8b yol <1,4W', 'kavis': 'G8b kavis <120', 'kesisme': 'G8b kollar kesişir', 'dugum': 'G8b kendi üstüne düğüm', 'alan': 'G8b alan <%85', 'avlu': 'G8b avlu >%6', 'yuva': 'G8c yuva <%8'}

def kol(p): return TY.catmull(p) if len(p) > 3 else list(p)
def resample(c, adim):
    out = [c[0]]; kal = adim
    for (x0, y0), (x1, y1) in zip(c, c[1:]):
        L = math.hypot(x1 - x0, y1 - y0); t = 0.0
        while L - t >= kal:
            t += kal; out.append((x0 + (x1 - x0) * t / L, y0 + (y1 - y0) * t / L)); kal = adim
        kal -= (L - t)
    return out
def uzunluk(c): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c, c[1:]))
def yaricap(c):
    r = resample(c, 48.0); m = 1e9
    for a, b, d in zip(r, r[1:], r[2:]):
        ab, bd, ad = math.dist(a, b), math.dist(b, d), math.dist(a, d)
        ar = abs((b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0])) / 2
        m = min(m, ab * bd * ad / (4 * ar) if ar > 1e-6 else 1e9)
    return m
def kes(p1, p2, p3, p4):
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9: return None
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d
    u = ((p3[0] - p1[0]) * (p2[1] - p1[1]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) / d
    if 0 < t < 1 and 0 < u < 1:
        a1 = math.atan2(p2[1] - p1[1], p2[0] - p1[0]); a2 = math.atan2(p4[1] - p3[1], p4[0] - p3[0])
        da = abs((a1 - a2 + math.pi) % (2 * math.pi) - math.pi); da = min(da, math.pi - da)
        return (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]), da)
def enine_kesisme(c1, c2):
    """iki kol arasında enine (>25 derece) kesişme noktası sayısı; yakın kesişmeler (<120) tek sayılır"""
    a = resample(c1, 24.0); b = resample(c2, 24.0); pts = []
    for i in range(len(a) - 1):
        for j in range(len(b) - 1):
            k = kes(a[i], a[i + 1], b[j], b[j + 1])
            if k and k[2] > math.radians(25) and not any(math.hypot(k[0] - x, k[1] - y) < 120 for x, y, _ in pts): pts.append(k)
    return len(pts)
def kendi_dugum(c):
    a = resample(c, 24.0); n = 0; pts = []
    for i in range(len(a) - 1):
        for j in range(i + 8, len(a) - 1):    # komşu olmayan (~190 birim ötesi) parçalar
            k = kes(a[i], a[i + 1], a[j], a[j + 1])
            if k and not any(math.hypot(k[0] - x, k[1] - y) < 120 for x, y, _ in pts): pts.append(k)
    return len(pts)
def giris(c, spots, mines, R):
    """kolun başından ilk yuva menziline kadar yürüyüş (birim); None = tüm kolda menzil yok"""
    r = resample(c, 8.0); gerek = max(GIRIS_PAY * uzunluk(c), HIZ * GIRIS_SN)
    for i, (x, y) in enumerate(r):
        if any((x - sx) ** 2 + ((y - sy) * Y.HAT) ** 2 <= R * R for j, (sx, sy) in enumerate(spots) if j not in mines): return i * 8.0, gerek
    return None, gerek

def olc(k, d, mr):
    R = max(v[0] for kk, v in mr.items() if kk != 'mine'); mines = set(d.get('mines') or [])
    cs = [kol(p) for p in d['paths']]; Ls = [uzunluk(c) for c in cs]
    gi = [giris(c, d['spots'], mines, R) for c in cs]
    giris_ihl = [i + 1 for i, (g, ge) in enumerate(gi) if g is not None and g < ge]
    kes_n = sum(enine_kesisme(cs[i], cs[j]) for i in range(len(cs)) for j in range(i + 1, len(cs)))
    dug = sum(kendi_dugum(c) for c in cs)
    pts = Y.yol_noktalari(d); xs = [x for x, _, _ in pts] + [s[0] for s in d['spots']]
    if d.get('kale_x'): xs += list(d['kale_x'])
    dw = 2304 + (d.get('ex') or 0); alan = (max(xs) - min(xs)) / dw * 100
    kb = Y.kale_kutu if hasattr(Y, 'kale_kutu') else None
    G = d['kale']; avlu = G * G * 0.8 / (dw * 1536.0) * 100   # kale kutusu ~ G x 0.8G (yuva_oner KALE_KOP), dünya alanı dw x 1536
    an = Y.analiz(d, mr); yuva = len(an['gereksiz'])
    kav = min(yaricap(c) for c in cs)
    E = dict(ESIK, **(d.get('esik') or {}))   # harita basi esik (spec: g8b_alan_esik, kavis_esik + g8b_esik_gerekce); varsayilan ESIK
    it = {'giris': len(giris_ihl), 'uzunluk': int(max(Ls) / W < E['uzun']), 'kavis': int(kav < E['kavis']), 'kesisme': kes_n, 'dugum': dug,
          'alan': int(alan < E['alan']), 'avlu': int(avlu > E['avlu']), 'yuva': yuva}
    return dict(tur=d['tur'], kol=len(cs), uzun_w=round(max(Ls) / W, 2), kavis=round(kav), giris=[(None if g is None else round(g / HIZ, 1), round(ge / HIZ, 1)) for g, ge in gi],
                kesisme=kes_n, dugum=dug, alan=round(alan), avlu=round(avlu, 1), yuva=yuva, yuva_sayi=len([1 for i in range(len(d['spots'])) if i not in mines]), ihlal=it, toplam=sum(it.values()))

def hepsi():
    dd = HD.veri(); mr = Y.menziller()
    return {k: olc(k, d, mr) for k, d in dd.items()}

def oneri(r):
    i = r['ihlal']; t = []
    if i['uzunluk'] or i['kavis'] or i['kesisme'] or i['dugum'] or i['giris']:
        t.append('yol uzatma/yeniden çizim' if r['tur'] == 'donus' else 'tam: G8a/G8b sınırlı (resim sabit; yuva kaydırma/kaldırma + gerekirse yeniden boyama)')
    if i['alan'] or i['avlu']: t.append('yeniden tasarım (alan/avlu)' if r['tur'] == 'donus' else 'tam: alan/avlu sınırlı')
    if i['yuva']: t.append(f"yuva_oner.py ({i['yuva']} yuva)")
    return '; '.join(t) or 'G8 ile uyumlu'

def md(sonuc):
    s = sorted(sonuc.items(), key=lambda kv: (-kv[1]['toplam'], kv[0]))
    uy = [k for k, r in s if r['toplam'] == 0]
    L = ['# Harita G8 yol ölçü tablosu (statik)', '', '`python -E araclar/harita_g8.py --yaz`. ANAYASA G8 (a giriş koşusu, b alan/yol/kavis, c yuva; d önce düzen). Birim: dünya birimi, W=1920. Baseline: araclar/harita_g8_mandal.json (gerileme.py `harita_g8`: ihlal artamaz).', '',
         'Kapsam: **dönüş/Sonsuz/Kızıl Ay** haritalar yeniden çizilebilir, G8 tamamı geçerli. **tam** haritalarda resim önce boyanmıştır: G8a/G8b **sınırlı** (yol uzatmak resmi yeniden boyamak demektir), G8c yuva verisi her zaman değiştirilebilir. Ölçü kısıtı: eğrilik 48 birim adımlı üç noktadan, kesişme enine >25 derece (ortak gövde/kavuşma sayılmaz), alan% = yol+yuva x genişliği / dünya genişliği, avlu% = kale kutusu / dünya alanı.', '',
         f'Toplam ihlal: **{sum(r["toplam"] for r in sonuc.values())}**; G8 ile uyumlu {len(uy)}/{len(sonuc)}: {", ".join(uy) or "-"}', '',
         '| harita | tur | kol | uzun/W | min yarıçap | giriş sn (ölçülen/gereken) | kesişme | düğüm | alan% | avlu% | yuva ihlal/yuva | ihlal | öneri |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for k, r in s:
        gi = ' '.join('-' if g is None else f'{g}/{ge}' for g, ge in r['giris'])
        L.append(f"| {k} | {r['tur']} | {r['kol']} | {r['uzun_w']} | {r['kavis']} | {gi} | {r['kesisme']} | {r['dugum']} | {r['alan']} | {r['avlu']} | {r['yuva']}/{r['yuva_sayi']} | **{r['toplam']}** | {oneri(r)} |")
    top = {c: sum(r['ihlal'][c] for r in sonuc.values()) for c in KAT}
    L += ['', '## Kategori toplamı', '', '| kategori | ihlal |', '|---|---|'] + [f'| {KAT_AD[c]} | {top[c]} |' for c in KAT]
    return '\n'.join(L) + '\n'

def say(sonuc): return {c: sum(r['ihlal'][c] for r in sonuc.values()) for c in KAT}

def mandal(sonuc, yeniden=None):
    n = say(sonuc); m = json.load(open(MANDAL, encoding='utf-8')) if os.path.exists(MANDAL) else None
    if m and not yeniden:
        art = [c for c in KAT if n[c] > m['say'].get(c, 0)]
        if art: print('G8 MANDAL ARTTI:', {c: (m['say'].get(c, 0), n[c]) for c in art}); sys.exit(1)
        n = {c: min(n[c], m['say'].get(c, 0)) for c in KAT}
    yeni = dict(_aciklama='G8 mandal: kategori başına ihlal tavanı; artamaz, azalınca --mandal ile iner; hedef 0.', say=n, toplam=sum(n.values()), gecmis=(m or {}).get('gecmis', []))
    if yeniden: yeni['gecmis'].append(dict(gerekce=yeniden, eski=(m or {}).get('say'), yeni=n))
    json.dump(yeni, open(MANDAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('mandal', n)

def main():
    a = sys.argv[1:]; sonuc = hepsi(); print(md(sonuc))
    if '--yaz' in a: open(RAPOR, 'w', encoding='utf-8').write(md(sonuc))
    if '--mandal' in a: mandal(sonuc, a[a.index('--yeniden') + 1] if '--yeniden' in a else None)
if __name__ == '__main__': main()
