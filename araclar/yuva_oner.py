# N189: yuva_yarar.py kural ihlallerini gideren VERİ ÖNERİSİ (uygulamaz). Her harita için: GEREKSIZ ve plaka+20 çakışan (kapsaması düşük olan) yuvalar çıkarılır, en çok yolu görecek
# yeni yer aranır (kural: okçu sev.1 menzilinde yolun >=%8'i, yola >=125 birim, 250x126 elips aralık, kale kutusu(+plaka yarı genişliği) dışı, yuva alanı bandı içi);
# yer bulunamayan KALDIRILIR. Kaldırılan yuva indeksleri listelenir (TABLO.spots sırası ve `mines` indeksleri uygulamada elle yeniden numaralanır; maden yuvaları (mines) dokunulmaz).
# Görsel zemin (su, ağaç, kaya) bu araçta BİLİNMEZ: yeni yerler görselde plaka alanı olarak uygun mu, tam haritada 1:1 kontrol (overlay jpg) gerekir; dönüşte zaten yeniden boyanıyor.
# Kullanım: python -E araclar/yuva_oner.py [--yaz] [--yalniz harita_a,harita_b]  -> notlar/inceleme/yuva_yarar/yuva_yarar_<harita>.json + yuva_yarar_oneri.md (GEREKSIZ sayısına göre sıralı)
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yuva_yarar as Y, harita_denetim as HD
KOK = HD.KOK; R = 300; PW, PH = 250.0, 126.0
KALE_KOP = (0.115, 0.915)
CEZA = 0.02            # taşıma cezası (skor birimi / dünya birimi): 400 birim = 8 puan
UZAK = 400             # bu mesafeden uzun taşıma 'dikkat: görsel zemin' (tam haritada resimle uyumsuz olabilir)

# N193 (G8c): yerleştirici ceza/kısıtları: yola uzaklık (>UZAK_YOL ceza, >YOL_MAX yasak), önü kesilen yuva (aynı hizada ön sıradaki yuva arkadakini örter), giriş koşusu (her kolun ilk GIRIS birimi hiçbir yuvanın R_GIRIS menzilinde değil)
import tablo_yerlesim as TY
YOL_MIN, UZAK_YOL, YOL_MAX = 120, 180, 320; GIRIS, R_GIRIS = 380.0, 345.0; ON_DX, ON_DY = 0.9 * PW, 1.3 * PH; UZAK_CEZA = 0.03
def giris_noktalari(d):
    out = []
    for p in d['paths']:
        c = TY.catmull(p) if len(p) > 3 else p; acc = 0.0; L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c, c[1:])); lim = max(GIRIS, 0.15 * L)
        for a, b in zip(c, c[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if acc > lim: break
            out.append((float(b[0]), float(b[1])))
    return out
def on_kesen(q, diger): return any(abs(q[0] - s[0]) < ON_DX and abs(q[1] - s[1]) < ON_DY for s in diger)
def g8c_ihlal(d, spots, mr):
    """bir yerleşimin G8c bilgi tablosu: yola uzak (>YOL_MAX), önü kesilen çift, giriş koşusu ihlali (menzil R_GIRIS)"""
    pts = Y.yol_noktalari(d); cl = list({Y._hucre(x, y): (x, y) for x, y, _ in pts}.values()); gir = giris_noktalari(d)
    yd = lambda s: min(math.hypot(x - s[0], (y - s[1]) * Y.HAT) for x, y in cl)
    uzak = [i + 1 for i, s in enumerate(spots) if yd(s) > YOL_MAX]
    on = [(i + 1, j + 1) for i, a in enumerate(spots) for j, b in enumerate(spots) if j > i and abs(a[0] - b[0]) < ON_DX and abs(a[1] - b[1]) < ON_DY]
    gi = [i + 1 for i, s in enumerate(spots) if any((s[0] - x) ** 2 + ((s[1] - y) * Y.HAT) ** 2 <= R_GIRIS ** 2 for x, y in gir)]
    return dict(yola_uzak=uzak, onu_kesilen=on, giris_kosusu_ihlal=gi)

def kale_kutu(d, pay=0):
    G = d['kale']; ax, ay = d['ankraj'] or d['castle']
    return (ax - KALE_KOP[0] * G - pay, ay - KALE_KOP[1] * G - pay, ax + (1 - KALE_KOP[0]) * G + pay, ay + (1 - KALE_KOP[1]) * G + pay)

def oner(d, mr):
    pts = Y.yol_noktalari(d); cells = {}; gir = giris_noktalari(d)
    for x, y, _ in pts: cells.setdefault(Y._hucre(x, y), (x, y))
    cl = list(cells.values()); sp = [tuple(q) for q in d['spots']]; mines = set(d.get('mines') or [])
    def cov(sx, sy): return {Y._hucre(x, y) for x, y in cl if (x - sx) ** 2 + ((y - sy) * Y.HAT) ** 2 <= R * R}
    def yd(sx, sy): return min(math.hypot(x - sx, (y - sy) * Y.HAT) for x, y in cl)
    a0, a1 = d['alan']; ymin, ymax = max(110, a0 + 100), min(930 if a1 > 1000 else a1 - 60, a1 - 60)
    ymin, ymax = (a0 + 100, a1 - 60)
    kb = kale_kutu(d, 125); xmax = 2304 + (d.get('ex') or 0) - 100
    def uygun(x, y, diger): return (100 <= x <= xmax and ymin <= y <= ymax and not (kb[0] <= x <= kb[2] and kb[1] <= y <= kb[3]) and YOL_MIN <= yd(x, y) <= YOL_MAX and not on_kesen((x, y), diger) and all(((x - gx) ** 2 + ((y - gy) * Y.HAT) ** 2) > R_GIRIS ** 2 for gx, gy in gir) and all(((x - qx) / PW) ** 2 + ((y - qy) / PH) ** 2 >= 1 for qx, qy in diger))
    pay = lambda i: len(cov(*sp[i])) / max(1, len(cells))
    kald = set(i for i in range(len(sp)) if i not in mines and (pay(i) < 0.08 or yd(*sp[i]) > mr['barracks'][1] + 90 or (kb[0] <= sp[i][0] <= kb[2] and kb[1] <= sp[i][1] <= kb[3])))
    # N193 G8c: giriş koşusu menzilindeki ya da yola çok uzak yuva da serbest bırakılır; önü kesen çiftte kapsaması düşük olan taşınır
    for i in range(len(sp)):
        if i in mines or i in kald: continue
        if any((sp[i][0] - gx) ** 2 + ((sp[i][1] - gy) * Y.HAT) ** 2 <= R_GIRIS ** 2 for gx, gy in gir) or yd(*sp[i]) > YOL_MAX: kald.add(i)
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            if i in mines or j in mines or i in kald or j in kald: continue
            if abs(sp[i][0] - sp[j][0]) < ON_DX and abs(sp[i][1] - sp[j][1]) < ON_DY: kald.add(i if pay(i) <= pay(j) else j)
    # çakışmalar: aynı çiftten kapsaması düşük olan taşınır
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            if i in mines or j in mines or i in kald or j in kald: continue
            if ((sp[i][0] - sp[j][0]) / PW) ** 2 + ((sp[i][1] - sp[j][1]) / PH) ** 2 < 1: kald.add(i if pay(i) <= pay(j) else j)
    keep = [s for i, s in enumerate(sp) if i not in kald]; sayac = {c: 0 for c in cells}
    for s in keep:
        for c in cov(*s): sayac[c] += 1
    yeni = {}; sil = []
    for i in sorted(kald):
        best = None
        for x in range(100, int(xmax) + 1, 12):
            for y in range(int(ymin), int(ymax) + 1, 12):
                if not uygun(x, y, keep + list(yeni.values())): continue
                cc = cov(x, y); p = len(cc) / len(cells)
                if p < 0.08: continue
                sk = sum(1.0 / (1 + sayac[c]) ** 2 for c in cc) - CEZA * math.hypot(x - sp[i][0], y - sp[i][1]) - UZAK_CEZA * max(0, yd(x, y) - UZAK_YOL)   # N189 en az taşıma + N193 yola uzaklık cezası
                if best is None or sk > best[0]: best = (sk, x, y)
        if best: yeni[i] = (best[1], best[2]); [sayac.__setitem__(c, sayac[c] + 1) for c in cov(best[1], best[2])]
        else: sil.append(i)
    yd_ = [sp[i] if i not in yeni else yeni[i] for i in range(len(sp))]
    return dict(eski=[list(s) for s in sp], tasinan={i + 1: list(v) for i, v in yeni.items()}, kaldirilan=[i + 1 for i in sil], yeni_spots=[list(yd_[i]) for i in range(len(sp)) if i not in sil],
                yeni_sayi=len(sp) - len(sil), eski_sayi=len(sp), kale_kutusu_dunya=[round(v) for v in kb])

def ihtiyatli(d, mr):
    """N189 İHTİYATLI tur (tam haritalar; yeni yer arama YOK): GEREKSİZ yuvalar KALDIRILIR; plaka+20 çakışan çiftte kapsaması düşük olan 10-20 birim kaydırılır (olmazsa çakışma kalır ve yazılır). Maden yuvaları dokunulmaz."""
    pts = Y.yol_noktalari(d); cells = {Y._hucre(x, y) for x, y, _ in pts}; cl = list({Y._hucre(x, y): (x, y) for x, y, _ in pts}.values())
    sp = [tuple(q) for q in d['spots']]; mines = set(d.get('mines') or []); kb = kale_kutu(d, 0)
    def cov(sx, sy): return len({Y._hucre(x, y) for x, y in cl if (x - sx) ** 2 + ((y - sy) * Y.HAT) ** 2 <= R * R}) / max(1, len(cells))
    def yd(sx, sy): return min(math.hypot(x - sx, (y - sy) * Y.HAT) for x, y in cl)
    kald = [i for i in range(len(sp)) if i not in mines and (cov(*sp[i]) < 0.08 or yd(*sp[i]) > mr['barracks'][1] + 90)]
    kal = [i for i in range(len(sp)) if i not in kald]; yeni = dict((i, sp[i]) for i in kal); kay = {}; kalan = []
    cak = lambda a, b: ((a[0] - b[0]) / PW) ** 2 + ((a[1] - b[1]) / PH) ** 2 < 1
    for i in kal:
        for j in kal:
            if j <= i or i in mines or j in mines or not cak(yeni[i], yeni[j]): continue
            m = i if cov(*sp[i]) <= cov(*sp[j]) else j; o = j if m == i else i; ok = False
            for r in (10, 14, 18, 20):
                for a in range(0, 360, 30):
                    q = (sp[m][0] + r * math.cos(math.radians(a)), sp[m][1] + r * math.sin(math.radians(a)))
                    if all(not cak(q, yeni[k]) for k in kal if k != m) and cov(*q) >= 0.08 and yd(*q) >= 125 - 1:
                        yeni[m] = (round(q[0]), round(q[1])); kay[m + 1] = r; ok = True; break
                if ok: break
            if not ok: kalan.append((i + 1, j + 1))
    yl = [list(yeni[i]) for i in range(len(sp)) if i in yeni or i in mines] if False else [list(yeni.get(i, sp[i])) for i in range(len(sp)) if i not in kald]
    return dict(eski=[list(s) for s in sp], kaldirilan=[i + 1 for i in kald], kaydirilan={k: v for k, v in kay.items()}, cakisma_kalan=kalan, yeni_spots=yl, eski_sayi=len(sp), yeni_sayi=len(yl))

def main():
    """dönüş (yeniden boyanacak): serbest yeni yer, en az taşıma, >UZAK dikkat işareti. tam (resim boyalı): --ihtiyatli: yalnız kaldır + 10-20 birim kaydır. Varsayılan: ikisi de, haritanın türüne göre."""
    a = sys.argv[1:]; dd = HD.veri(); mr = Y.menziller()
    sec = a[a.index('--yalniz') + 1].split(',') if '--yalniz' in a else list(dd)
    out = os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar'); oi = os.path.join(out, 'ihtiyatli'); satir = []
    for k in sec:
        d = dd[k]; r0 = Y.analiz(d, mr); tam = d['tur'] != 'donus'
        if tam or '--ihtiyatli' in a:
            o = ihtiyatli(d, mr); o['mod'] = 'ihtiyatli'; o['tasima_ort'] = 0.0; o['dikkat'] = []
        else:
            o = oner(d, mr); o['mod'] = 'serbest'
            uz = {int(i): round(math.hypot(v[0] - o['eski'][int(i) - 1][0], v[1] - o['eski'][int(i) - 1][1])) for i, v in o['tasinan'].items()}
            o['tasima_birim'] = uz; o['dikkat'] = [i for i, u in uz.items() if u > UZAK]; o['tasima_ort'] = round(sum(uz.values()) / max(1, len(uz)))
        d2 = dict(d, spots=[tuple(q) for q in o['yeni_spots']]); d2['mines'] = []; r1 = Y.analiz(d2, mr)
        o['g8c_once'] = g8c_ihlal(d, [tuple(q) for q in d['spots']], mr); o['g8c_sonra'] = g8c_ihlal(d2, d2['spots'], mr)
        o['onceki'] = dict(gereksiz=len(r0['gereksiz']), cakisan=len(r0['cakisan'])); o['sonraki'] = dict(gereksiz=len(r1['gereksiz']), cakisan=len(r1['cakisan'])); o['maden_indeks'] = d.get('mines') or []
        satir.append((k, d['tur'], len(r0['gereksiz']), len(r0['cakisan']), o)); print(k, o['mod'], o['onceki'], '->', o['sonraki'], 'yuva', o['eski_sayi'], '->', o['yeni_sayi'], 'tasima_ort', o['tasima_ort'], 'dikkat', o['dikkat'], 'G8c once', {k: len(v) for k, v in o['g8c_once'].items()}, 'sonra', {k: len(v) for k, v in o['g8c_sonra'].items()})
        if '--yaz' in a:
            kl = oi if o['mod'] == 'ihtiyatli' else out; os.makedirs(kl, exist_ok=True); json.dump(o, open(os.path.join(kl, f'yuva_yarar_{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if '--yaz' in a:
        satir.sort(key=lambda s: (-s[2], -s[3]))
        L = ['# Yuva yarar önerisi: haritalar GEREKSİZ yuva sayısına göre (çoktan aza) (N189)', '', '`python -E araclar/yuva_oner.py --yaz`: veri ÖNERİSİ (uygulanmadı). TAM haritalar (resim boyalı, plakalar kod sprite\'ı): İHTİYATLI mod = yalnız GEREKSİZ yuvaları kaldır + çakışanı 10-20 birim kaydır, yeni yer arama YOK (`yuva_yarar/ihtiyatli/`). DÖNÜŞ (yeniden boyanacak): serbest yeni yer, en az taşıma (ceza %s/birim), taşıma >%d birim = DİKKAT (görsel zemin; kılavuzda ayrı renk, yeni plaka yeri olarak ChatGPT\'ye verilir) (`yuva_yarar/`).' % (CEZA, UZAK), '',
             '| sıra | harita | mod | GEREKSİZ önce | çakışan önce | yuva eski -> yeni | kaldırılan | kaydırılan (birim) / taşınan | taşıma ort (birim) | dikkat (>400) | sonra: gereksiz/çakışan | çakışma KALAN | maden |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for n, (k, t_, g, c, o) in enumerate(satir, 1):
            ks = (', '.join(f'{i}:{u}' for i, u in o['kaydirilan'].items()) or '-') if o['mod'] == 'ihtiyatli' else f"{len(o['tasinan'])} taşınan"
            L.append(f"| {n} | {k} | {o['mod']} | {g} | {c} | {o['eski_sayi']} -> {o['yeni_sayi']} | {', '.join(map(str, o['kaldirilan'])) or '-'} | {ks} | {o['tasima_ort'] or '-'} | {', '.join(map(str, o['dikkat'])) or '-'} | {o['sonraki']['gereksiz']}/{o['sonraki']['cakisan']} | {o.get('cakisma_kalan') or '-'} | {o['maden_indeks'] or '-'} |")
        open(os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar_oneri.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__': main()
