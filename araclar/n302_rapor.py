"""N302: telemetri JSON'larindan harita raporu + isi haritasi PNG.
Kullanim: python -X utf8 -E araclar/n302_rapor.py <tel_klasoru> <etiket_oneki> <bolum_id> <cikti_md> [--sahne dosya.txt] [--png cikti.png] [--tablo_kok k5/tabsurum/..]
Etiket oneki: dosya adi '<etiket>_b<id>_z<zorK>_t<tohum>_d<deneme>.json'. Birden cok dosya ortalanir (sayilar toplanir/ortalanir)."""
import glob, json, os, sys, math
from collections import defaultdict
from PIL import Image, ImageDraw

def ort(l): return sum(l) / len(l) if l else 0

def yukle(kl, et, sid):
    out = []
    for f in sorted(glob.glob(os.path.join(kl, f'{et}_b{sid}_z*_t*_d*.json'))):
        out.append(json.load(open(f, encoding='utf-8')))
    return out

def main():
    a = sys.argv[1:]
    kl, et, sid, md = a[0], a[1], int(a[2]), a[3]
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    sahne = open(opt('--sahne'), encoding='utf-8').read().strip() if opt('--sahne') else '(sahne okumasi yazilacak)'
    png = opt('--png')
    R = yukle(kl, et, sid)
    if not R: sys.exit('dosya yok')
    n = len(R); m = R[0]['meta']
    gec = [r for r in R if r['sonuc']['kale'] > 0 and r['sonuc']['dalga'] >= m['dalgaToplam']]
    L = []
    P = L.append
    P(f'# N302 harita raporu: bolum {sid} ({et})\n')
    P('## SAHNE OKUMASI\n')
    P(sahne + '\n')
    P(f'## Olcum ozeti ({n} kosu)\n')
    P(f'- gecti: {len(gec)}/{n}; kale kalan ort {ort([r["sonuc"]["kale"] for r in R]):.1f}/{m["kaleMax"]}; sure ort {ort([r["sonuc"]["sn"] for r in R]):.0f} sn; yuva {m["yuvaSayisi"]}; kule ort {ort([r["sonuc"]["kuleSayisi"] for r in R]):.1f}')
    P(f'- zorluk: zorK {sorted({r["meta"]["zorK"] for r in R})}, tohum {sorted({r["meta"]["tohum"] for r in R})}\n')
    # DALGA
    P('## DALGA\n')
    P('| dalga | sure sn | kale kaybi | sizan | harcama | basta altin |')
    P('|---|---|---|---|---|---|')
    ws = sorted({q['w'] for r in R for q in r['dalga'] if q['w'] > 0})
    en = None
    for w in ws:
        qs = [q for r in R for q in r['dalga'] if q['w'] == w]
        kk = ort([q['kaleKayip'] for q in qs])
        P(f'| {w} | {ort([q.get("sure",0) for q in qs]):.0f} | {kk:.1f} | {ort([q["sizan"] for q in qs]):.1f} | {ort([q["harcama"] for q in qs]):.0f} | {ort([q["basAltin"] for q in qs]):.0f} |')
        if en is None or kk > en[1]: en = (w, kk)
    P(f'\nEn zor dalga: {en[0]} (ort kale kaybi {en[1]:.1f}).\n')
    er = [e for r in R for e in r['erken'] if e['w'] > 1]
    if er: P(f'Erken cagri: {len(er)} olay, ort kazanc {ort([e["kazanc"] for e in er]):.0f} altin, ort canli dusman {ort([e["canliOnce"] for e in er]):.1f}.\n')
    # EKONOMI
    P('## EKONOMI\n')
    P(f'- kill geliri ort {ort([r["eko"]["killGelir"] for r in R]):.0f}, diger gelir {ort([r["eko"]["digerGelir"] for r in R]):.0f}, harcama {ort([r["eko"]["harcama"] for r in R]):.0f}, bitis altini {ort([r["sonuc"]["altin"] for r in R]):.0f} (harcanmayan).')
    P('- dalga basina kill geliri: ' + ', '.join(f'{w}:{ort([r["eko"]["dalgaGelir"].get(str(w),{}).get("kill",0) for r in R]):.0f}' for w in ws) + '\n')
    # KALE
    P('## KALE\n')
    P(f'- kale kaybi toplam ort {ort([m["kaleMax"] - r["sonuc"]["kale"] for r in R]):.1f}; kale darbe olayi ort {ort([len(r["kaleDarbe"]) for r in R]):.1f}')
    kt = defaultdict(float)
    for r in R:
        for e in r['kaleDarbe']: kt[e['tur']] += e['hasar'] / n
    P('- kale hasari dusman turune gore (ort): ' + (', '.join(f'{k} {v:.1f}' for k, v in sorted(kt.items(), key=lambda x: -x[1])) or 'yok') + '\n')
    # DUSMAN
    P('## DUSMAN\n')
    P('| tur | dogan | olum | sizan | kale hasari | ort omur sn | kapiya varis sn |')
    P('|---|---|---|---|---|---|---|')
    turler = sorted({t for r in R for t in r['dusman']})
    for t in turler:
        D = [r['dusman'][t] for r in R if t in r['dusman']]
        ks = [d['kapiOrt'] for d in D if d['kapiOrt'] is not None]
        kv = f'{ort(ks):.1f}' if ks else '-'
        P(f'| {t} | {ort([d["dogan"] for d in D]):.0f} | {ort([d["olum"] for d in D]):.0f} | {ort([d["kacak"] for d in D]):.1f} | {ort([d["kaleHasar"] for d in D]):.1f} | {ort([d["yasamOrt"] or 0 for d in D]):.1f} | {kv} |')
    P('')
    # KULE / YUVA
    P('## YUVA ve KULE\n')
    P('| yuva | konum | kurulus sn | toplam hasar | oldurme (katki) | fazla hasar % | aktif sn | bos sn | harcanan altin | hasar/altin |')
    P('|---|---|---|---|---|---|---|---|---|---|')
    ns = m['yuvaSayisi']
    for i in range(ns):
        K = [r['kule'].get(str(i)) for r in R]
        K2 = [k for k in K if k]
        kul = len(K2) / n
        if not K2:
            P(f'| {i} | {m["yuvalar"][i]} | HIC KURULMADI | 0 | 0 | - | 0 | 0 | 0 | - |'); continue
        h = ort([k['hasar'] for k in K2]); al = ort([k['altin'] for k in K2]); fz = ort([k['fazla'] for k in K2])
        P(f'| {i} | {m["yuvalar"][i]} | {ort([k["ilkSn"] or 0 for k in K2]):.0f} (kullanim {kul*100:.0f}%) | {h:.0f} | {ort([k["oldurme"] for k in K2]):.0f} | {100*fz/(h+fz) if h+fz else 0:.0f} | {ort([k["aktifSn"] for k in K2]):.0f} | {ort([k["bosSn"] for k in K2]):.0f} | {al:.0f} | {h/al if al else 0:.1f} |')
    P('\nNot: barinak (barracks) kulesinin vuruslari "asker", kahramanin vuruslari "kahraman" kaynagina yazilir; oldurme sayisi kuleye menzil+40 icindeki en yakin kuleye verilir (oyunun kulePayi kurali, tek sayim).\n')
    # KAYNAK
    P('## HASAR KAYNAGI (kule, kahraman, buyu, asker, etki)\n')
    kk = defaultdict(lambda: [0, 0, 0])
    for r in R:
        for k, v in r['kaynak'].items():
            kk[k][0] += v['hasar'] / n; kk[k][1] += v['olum'] / n; kk[k][2] += v['fazla'] / n
    P('| kaynak | hasar | olum | fazla hasar |')
    P('|---|---|---|---|')
    for k, v in sorted(kk.items(), key=lambda x: -x[1][0]): P(f'| {k} | {v[0]:.0f} | {v[1]:.0f} | {v[2]:.0f} |')
    P('')
    bu = [b for r in R for b in r['buyu']]
    P(f'Buyu kullanimi: ort {len(bu)/n:.1f} kez/kosu; ort hedef dusman sayisi {ort([b["dusman"] for b in bu]):.1f}.\n')
    # YOL
    P('## YOL (isi haritasi: 40 birimlik hucre)\n')
    top = defaultdict(float)
    for r in R:
        for k, v in r['isi']['korumasiz'].items(): top[k] += v / n
    t5 = sorted(top.items(), key=lambda x: -x[1])[:5]
    P('- korumasiz yol hucreleri (ort sn, en yuksek 5): ' + ', '.join(f'{k}→{v:.0f}' for k, v in t5))
    kc = defaultdict(float)
    for r in R:
        for k, v in r['isi']['kacakYol'].items(): kc[k] += v / n
    t5 = sorted(kc.items(), key=lambda x: -x[1])[:5]
    P('- sizanlarin gectigi hucreler: ' + (', '.join(f'{k}→{v:.1f}' for k, v in t5) or 'sizan yok'))
    yg = defaultdict(int)
    for r in R:
        for k, v in r['isi']['yogun'].items(): yg[k] = max(yg[k], v)
    t5 = sorted(yg.items(), key=lambda x: -x[1])[:5]
    P('- tikanma (ayni hucrede en cok dusman): ' + ', '.join(f'{k}→{v}' for k, v in t5))
    if png: P(f'\nIsi haritasi: `{os.path.basename(png)}` (kirmizi: olum noktasi, mavi: dusman yogunlugu, sari kontur: korumasiz yol, yuvalar numarali).\n')
    open(md, 'w', encoding='utf-8').write('\n'.join(L))
    if png: isi_png(R, m, sid, png, opt('--resim'))

def isi_png(R, m, sid, png, resim):
    W, H = 1536, 1024
    im = Image.open(resim).convert('RGB').resize((W, H)) if resim and os.path.exists(resim) else Image.new('RGB', (W, H), (40, 40, 40))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    px = lambda x, y: ((x + 288) / 1.875, (y + 432) / 1.875)
    def agg(anahtar):
        t = defaultdict(float)
        for r in R:
            for k, v in r['isi'][anahtar].items(): t[k] += v / len(R)
        return t
    def ciz(t, renk, ust):
        if not t: return
        mx = max(t.values())
        for k, v in t.items():
            cx, cy = [int(q) * 40 for q in k.split(',')]
            x0, y0 = px(cx - 20, cy - 20); x1, y1 = px(cx + 20, cy + 20)
            al = int(30 + ust * v / mx)
            d.rectangle([x0, y0, x1, y1], fill=renk + (min(al, 230),))
    ciz(agg('konum'), (40, 120, 255), 150)
    ciz(agg('olum'), (255, 30, 30), 200)
    for k, v in agg('korumasiz').items():
        if v > 0.5:
            cx, cy = [int(q) * 40 for q in k.split(',')]; x0, y0 = px(cx - 20, cy - 20); x1, y1 = px(cx + 20, cy + 20)
            d.rectangle([x0, y0, x1, y1], outline=(255, 230, 0, 255), width=2)
    for i, (x, y) in enumerate(m['yuvalar']):
        cx, cy = px(x, y + 22); d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], outline=(255, 255, 255, 255), width=3); d.text((cx - 5, cy - 6), str(i), fill=(255, 255, 255, 255))
    Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB').save(png)

main()
