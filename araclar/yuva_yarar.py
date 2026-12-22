# N187/N188: YUVA YARARLILIK DENETİMİ (statik; tarayıcı açmaz). TABLO (tam+dönüş+Sonsuz+Kızıl Ay) her yuvası için her kule türünün menzilinde kalan yol uzunluğu.
# Menzil kuralı koddaki gibi: elips |dx|,|dy*1.15| <= menzil (Tower.range ; tryRally: tıklama noktası menzilde ve yola <=90).
# Kule menzilleri oyun.js `oe` (kule tanımları) seviye 1 ve 3'ten OKUNUR (elle yazılmaz). Maden yuvaları (TABLO.mines) yol dışı gelir kaynağıdır: yararlılık denetimi dışı.
# GEREKSIZ = okçu SEV.1 menzilinde yolun <%8'i (tüm yol üzerinden; benzersiz yol hücresi) VEYA kışla toplanma noktası (menzil+90) yola ulaşamıyor.
# YENİ YUVA KURALI (N188): + iki yuva arası >= plaka çapı+20 (elips 250x126), kavşak/dönemeç çevresi yuvalı, yol uçlarından uzak ölü köşe yok.
# Kullanım: python -E araclar/yuva_yarar.py [--yaz] [--yalniz harita_stage12_donus]   (--yaz: notlar/inceleme/yuva_yarar.md + araclar/yuva_yarar.json)
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY
import harita_denetim as HD
KOK = HD.KOK
HAT = 1.15
PLAKA_W, PLAKA_H, PAY = 230.0, 106.0, 20.0     # plaka (kule_zemin) boyutu dünya birimi = harita_tuval.PLAKA (230x106)
HUCRE = 24                                       # yol hücresi (birim): ortak gövde bir kez sayılır
KULELER = ['archer', 'barracks', 'fire', 'frost', 'ballista', 'storm', 'eagle', 'alchemist', 'rune']

def menziller():
    s = HD.oyun_metni(); out = {}
    for k in KULELER:
        m = re.search(r'\n  ' + k + r': \{(.*?)\n  \},', s[s.index('var oe = {') if 'var oe = {' in s else 0:], re.S)
        if not m: continue
        r = [int(x) for x in re.findall(r'range: (\d+)', m.group(1))]
        if len(r) >= 3: out[k] = (r[0], r[2])
    return out

def yol_noktalari(d, adim=8.0):
    """yol(lar) boyunca ~adim birim aralıkla örnekler; (x,y,yol_no,u). Ortak gövde hücre anahtarıyla bir kez sayılır."""
    pts = []
    for pi, p in enumerate(d['paths']):
        c = TY.catmull(p) if len(p) > 3 else p
        for (x0, y0), (x1, y1) in zip(c, c[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) / adim))
            for q in range(n): pts.append((x0 + (x1 - x0) * q / n, y0 + (y1 - y0) * q / n, pi))
    return pts

def _hucre(x, y): return (int(x // HUCRE), int(y // HUCRE))

def yol_kapsama(pts, sx, sy, r):
    """menzil elipsi (r) içinde kalan benzersiz yol hücresi sayısı ve uzunluğu (hücre*HUCRE)"""
    tum = {_hucre(x, y) for x, y, _ in pts}
    ic = {_hucre(x, y) for x, y, _ in pts if (x - sx) ** 2 + ((y - sy) * HAT) ** 2 <= r * r}
    return len(ic) * HUCRE, len(ic) / max(1, len(tum))

def en_yakin_yol(pts, sx, sy):
    """menzil-elips metriğiyle yola en yakın uzaklık (kışla toplanma noktası: tıklama menzilde ve yola <=90)"""
    return min(math.hypot(x - sx, (y - sy) * HAT) for x, y, _ in pts)

def yol_uzunlugu(pts): return len({_hucre(x, y) for x, y, _ in pts}) * HUCRE

def analiz(d, mr):
    pts = yol_noktalari(d); top = yol_uzunlugu(pts); mines = set(d.get('mines') or [])
    sat = []
    for i, (sx, sy) in enumerate(d['spots']):
        if i in mines: sat.append(dict(i=i, x=sx, y=sy, maden=True)); continue
        kap = {k: dict(uz1=yol_kapsama(pts, sx, sy, mr[k][0]), uz3=yol_kapsama(pts, sx, sy, mr[k][1])) for k in mr if k != 'mine'}
        ya = kap['archer']['uz1'][1]; ya3 = kap['archer']['uz3'][1]
        kd = en_yakin_yol(pts, sx, sy); kislaok = kd <= mr['barracks'][1] + 90
        # komşu mesafe (elips 250x126)
        kom = min((math.sqrt(((sx - qx) / (PLAKA_W + PAY)) ** 2 + ((sy - qy) / (PLAKA_H + PAY)) ** 2) for j, (qx, qy) in enumerate(d['spots']) if j != i), default=9)
        gerek = (ya < 0.08) or (not kislaok)
        sat.append(dict(i=i, x=sx, y=sy, maden=False, okcu1_pct=round(ya * 100, 1), okcu3_pct=round(ya3 * 100, 1), okcu1_birim=kap['archer']['uz1'][0], kisla_yol=round(kd, 0),
                        kisla_ulasir=kislaok, komsu_elips=round(kom, 2), cakisma=kom < 1.0, gereksiz=gerek,
                        tur={k: round(v['uz1'][1] * 100, 1) for k, v in kap.items()}))
    return dict(yol_birim=top, yuvalar=sat, gereksiz=[s['i'] for s in sat if not s['maden'] and s['gereksiz']], cakisan=[s['i'] for s in sat if not s['maden'] and s['cakisma']])

def kavsak_donemec(d):
    """kavşaklar (yolların birleştiği/ayrıldığı) ve dönemeçler (yön değişimi >50 derece / 120 birim) noktaları"""
    pts = []
    for p in d['paths']:
        c = TY.catmull(p) if len(p) > 3 else p; ang = lambda a, b: math.atan2(b[1] - a[1], b[0] - a[0])
        for q in range(12, len(c) - 12, 6):
            a1 = ang(c[q - 12], c[q]); a2 = ang(c[q], c[q + 12]); da = abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi)
            if da > math.radians(50): pts.append((round(c[q][0]), round(c[q][1]), 'donemec'))
    # kavşak: farklı yolların birbirine <40 birim yaklaştığı ilk nokta
    if len(d['paths']) > 1:
        a = TY.catmull(d['paths'][0]) if len(d['paths'][0]) > 3 else d['paths'][0]
        for pi in range(1, len(d['paths'])):
            b = TY.catmull(d['paths'][pi]) if len(d['paths'][pi]) > 3 else d['paths'][pi]
            for (x, y) in b:
                if any(math.hypot(x - u, y - v) < 40 for u, v in a): pts.append((round(x), round(y), 'kavsak')); break
    # yakın olanları birleştir
    out = []
    for p in pts:
        if not any(math.hypot(p[0] - o[0], p[1] - o[1]) < 160 and p[2] == o[2] for o in out): out.append(p)
    return out

def md_tablo(sonuc):
    L = ['# Yuva yararlılık denetimi (N187/N188)', '', '`python -E araclar/yuva_yarar.py --yaz`. Menzil kodtan (`oe`): ' + ', '.join(f'{k} {a}-{b}' for k, (a, b) in menziller().items()) + '. Yuva = TABLO.spots (maden yuvaları ayrı, denetim dışı). Okçu sev.1 menzilinde (elips, dy*1,15) yolun yüzdesi; kışla toplanma noktası = yola menzil+90 içinde.', '',
         'EŞİK (kullanıcı/inceleyen): kışla toplanma noktası yola ulaşamıyor ya da okçu menzilinde yolun <%8\'i = **GEREKSIZ**. Plaka çakışması: iki yuva elipsi 245x113 (plaka+20) içinde = **ÇAKIŞMA**.', '',
         '| harita | yuva | maden | yol birim | GEREKSIZ | ÇAKIŞAN çift | okçu %% min / med | gereksiz yuva no |', '|---|---|---|---|---|---|---|---|']
    for k, r in sonuc.items():
        ys = [s for s in r['yuvalar'] if not s['maden']]; v = sorted(s['okcu1_pct'] for s in ys)
        L.append(f"| {k} | {len(r['yuvalar'])} | {sum(s['maden'] for s in r['yuvalar'])} | {r['yol_birim']} | {len(r['gereksiz'])} | {len(r['cakisan'])} | {v[0] if v else '-'} / {v[len(v)//2] if v else '-'} | {', '.join(str(i + 1) for i in r['gereksiz']) or '-'} |")
    return '\n'.join(L) + '\n'

def main():
    a = sys.argv[1:]; dd = HD.veri(); mr = menziller()
    sec = a[a.index('--yalniz') + 1].split(',') if '--yalniz' in a else list(dd)
    sonuc = {k: analiz(dd[k], mr) for k in sec if k in dd}
    for k, r in sonuc.items(): print(k, 'yuva', len(r['yuvalar']), 'gereksiz', [i + 1 for i in r['gereksiz']], 'cakisan', [i + 1 for i in r['cakisan']])
    if '--yaz' in a:
        json.dump(sonuc, open(os.path.join(KOK, 'araclar', 'yuva_yarar.json'), 'w', encoding='utf-8'), ensure_ascii=False)
        open(os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar.md'), 'w', encoding='utf-8').write(md_tablo(sonuc))
if __name__ == '__main__': main()
