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

def kale_kutu(d, pay=0):
    G = d['kale']; ax, ay = d['ankraj'] or d['castle']
    return (ax - KALE_KOP[0] * G - pay, ay - KALE_KOP[1] * G - pay, ax + (1 - KALE_KOP[0]) * G + pay, ay + (1 - KALE_KOP[1]) * G + pay)

def oner(d, mr):
    pts = Y.yol_noktalari(d); cells = {}
    for x, y, _ in pts: cells.setdefault(Y._hucre(x, y), (x, y))
    cl = list(cells.values()); sp = [tuple(q) for q in d['spots']]; mines = set(d.get('mines') or [])
    def cov(sx, sy): return {Y._hucre(x, y) for x, y in cl if (x - sx) ** 2 + ((y - sy) * Y.HAT) ** 2 <= R * R}
    def yd(sx, sy): return min(math.hypot(x - sx, (y - sy) * Y.HAT) for x, y in cl)
    a0, a1 = d['alan']; ymin, ymax = max(110, a0 + 100), min(930 if a1 > 1000 else a1 - 60, a1 - 60)
    ymin, ymax = (a0 + 100, a1 - 60)
    kb = kale_kutu(d, 125); xmax = 2304 + (d.get('ex') or 0) - 100
    def uygun(x, y, diger): return (100 <= x <= xmax and ymin <= y <= ymax and not (kb[0] <= x <= kb[2] and kb[1] <= y <= kb[3]) and yd(x, y) >= 125 and all(((x - qx) / PW) ** 2 + ((y - qy) / PH) ** 2 >= 1 for qx, qy in diger))
    pay = lambda i: len(cov(*sp[i])) / max(1, len(cells))
    kald = set(i for i in range(len(sp)) if i not in mines and (pay(i) < 0.08 or yd(*sp[i]) > mr['barracks'][1] + 90 or (kb[0] <= sp[i][0] <= kb[2] and kb[1] <= sp[i][1] <= kb[3])))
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
                sk = sum(1.0 / (1 + sayac[c]) ** 2 for c in cc)
                if best is None or sk > best[0]: best = (sk, x, y)
        if best: yeni[i] = (best[1], best[2]); [sayac.__setitem__(c, sayac[c] + 1) for c in cov(best[1], best[2])]
        else: sil.append(i)
    yd_ = [sp[i] if i not in yeni else yeni[i] for i in range(len(sp))]
    return dict(eski=[list(s) for s in sp], tasinan={i + 1: list(v) for i, v in yeni.items()}, kaldirilan=[i + 1 for i in sil], yeni_spots=[list(yd_[i]) for i in range(len(sp)) if i not in sil],
                yeni_sayi=len(sp) - len(sil), eski_sayi=len(sp), kale_kutusu_dunya=[round(v) for v in kb])

def main():
    a = sys.argv[1:]; dd = HD.veri(); mr = Y.menziller()
    sec = a[a.index('--yalniz') + 1].split(',') if '--yalniz' in a else list(dd)
    out = os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar'); satir = []
    for k in sec:
        d = dd[k]; r0 = Y.analiz(d, mr); o = oner(d, mr)
        d2 = dict(d, spots=[tuple(q) for q in o['yeni_spots']])
        # kaldırılanlar çıkınca maden indeksleri kayar: yeni analiz yalnız yuva kural kontrolü için (maden yok sayılır)
        d2['mines'] = []; r1 = Y.analiz(d2, mr)
        o['onceki'] = dict(gereksiz=len(r0['gereksiz']), cakisan=len(r0['cakisan'])); o['sonraki'] = dict(gereksiz=len(r1['gereksiz']), cakisan=len(r1['cakisan'])); o['maden_indeks'] = d.get('mines') or []
        satir.append((k, d['tur'], len(r0['gereksiz']), len(r0['cakisan']), o)); print(k, o['onceki'], '->', o['sonraki'], 'yuva', o['eski_sayi'], '->', o['yeni_sayi'])
        if '--yaz' in a:
            os.makedirs(out, exist_ok=True); json.dump(o, open(os.path.join(out, f'yuva_yarar_{k}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if '--yaz' in a:
        satir.sort(key=lambda s: (-s[2], -s[3]))
        L = ['# Yuva yarar önerisi: haritalar GEREKSİZ yuva sayısına göre (çoktan aza) (N189)', '', '`python -E araclar/yuva_oner.py --yaz`: veri ÖNERİSİ (uygulanmadı). Her harita `yuva_yarar_<harita>.json`. Görsel zemin bilinmez: tam haritada yeni yerler 1:1 kontrol edilmeli.', '',
             '| sıra | harita | tür | GEREKSİZ | çakışan | yuva eski -> yeni | taşınan | kaldırılan | sonra: gereksiz/çakışan | maden (dokunulmaz) |', '|---|---|---|---|---|---|---|---|---|---|']
        for n, (k, t, g, c, o) in enumerate(satir, 1):
            L.append(f"| {n} | {k} | {t} | {g} | {c} | {o['eski_sayi']} -> {o['yeni_sayi']} | {len(o['tasinan'])} | {', '.join(map(str, o['kaldirilan'])) or '-'} | {o['sonraki']['gereksiz']}/{o['sonraki']['cakisan']} | {o['maden_indeks'] or '-'} |")
        open(os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar_oneri.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
if __name__ == '__main__': main()
