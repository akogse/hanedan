# N299 (4): HAYALET KILIDI. Hayaletin AYAK IZI (araclar/n299_hayalet.py) ile avlu siniri:
#  istem modu (varsayilan): mavi cerceve (0,90G x 0,33G taban) ayak izini >= %90 ortmeli -> ortmuyorsa avlu istemi YAZILMAZ (tasma yalniz bilgi: kopru ucu ~0,03G cerceve disina cikar).
#  resim modu (--resim): boyali avlu ic siniri (avlu.json avlu_poligon_px, resim gelince yenilenir) ayak izini >= %90 ortmeli; ayak izinin poligon disina tasan kismi <= 12 birim.
# GERCEK CERCEVE: kol A isaretli resimdeki mavi cerceveyi (PIKSEL) notlar/inceleme/n299/cerceve/<harita>.json olarak verir:
#   {"harita": "stage10_tam", "resim_px": [3072, 2048], "cerceve_resim_px": [[x,y],...]}  (poligon, hayaletle AYNI resim px; kose sirasi serbest). Varsa istem modu bu cerceveyi kullanir (tautoloji biter).
# Kullanim: python -X utf8 -E araclar/n299_hayalet_kilit.py [--resim] [harita,...]   Cikis 0 = temiz. Cikti: orten orani + tasma (dunya birimi).
import sys, os, json, glob, numpy as np
from PIL import Image, ImageDraw
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESIM = '--resim' in sys.argv; SEC = [a for a in sys.argv[1:] if not a.startswith('--')]; SEC = SEC[0].split(',') if SEC else None
ESIK, TASMA = 0.90, 12.0
bulgu = 0; GERCEK = False
for f in sorted(glob.glob(os.path.join(KOK, 'notlar/inceleme/n299/hayalet/*.json'))):
    h = json.load(open(f, encoding='utf-8')); m = h['harita']; GERCEK = False
    if SEC and m not in SEC: continue
    aj = json.load(open(os.path.join(KOK, 'notlar/inceleme/n270', m, 'avlu.json'), encoding='utf-8'))
    ol = aj['px_dunya_olcek'][0] / (h['resim_px'][0] / aj['resim_mantiksal_px'][0])   # dunya birimi / fiziksel px
    ayak = h['ayak_izi_poligon_resim_px']
    if RESIM:
        k = (h['resim_px'][0] / aj['resim_mantiksal_px'][0]); sınır = [[x * k, y * k] for x, y in aj['avlu_poligon_px']]; ad = 'boyali avlu poligonu'
    else:
        cf = os.path.join(KOK, 'notlar/inceleme/n299/cerceve', m + '.json')
        if os.path.exists(cf):
            cj = json.load(open(cf, encoding='utf-8')); k = h['resim_px'][0] / cj['resim_px'][0]; sınır = [[x * k, y * k] for x, y in cj['cerceve_resim_px']]; ad = 'GERCEK mavi cerceve (kol A)'; GERCEK = True
        else: sınır = h['avlu_cercevesi_resim_px']; ad = 'turetilmis cerceve (tautolojik; gercek cerceve JSON yok)'
    W, H = h['resim_px']
    mk = lambda P: np.asarray(Image.new('L', (W, H), 0).copy() if False else (lambda im: (ImageDraw.Draw(im).polygon([tuple(p) for p in P], fill=1), im)[1])(Image.new('L', (W, H), 0)), bool)
    A = mk(ayak); B = mk(sınır); n = A.sum()
    ic = (A & B).sum() / n
    # tasma: ayak izi piksellerinin sinira uzakligi (disarida kalanlarin en uzagi, birim)
    out = A & ~B
    if out.any():
        from numpy import ogrid
        ys, xs = np.nonzero(out); by, bx = np.nonzero(B)
        sub = slice(None, None, max(1, len(bx) // 4000)); d = np.sqrt(((xs[::max(1, len(xs) // 800), None] - bx[sub][None]) ** 2 + (ys[::max(1, len(ys) // 800), None] - by[sub][None]) ** 2)).min(1).max() * ol if B.any() else 1e9
    else: d = 0.0
    ok = ic >= ESIK and (d <= TASMA if (RESIM or GERCEK) else True)   # istem modunda yalniz ortme (tasma bilgi: kopru ucu 0,90G cercevesinin disina cikabilir)
    print(f'{m}: {ad} ayak izini %{100*ic:.0f} ortuyor, tasma {d:.0f} birim' + ('' if RESIM or d <= TASMA else ' (bilgi: kopru ucu cerceve disinda)') + ' ->', 'TEMIZ' if ok else 'BULGU (ortme >= %90 ve tasma <= 12 olmali)')
    if not ok: bulgu += 1
print(f'hayalet kilidi ({"resim" if RESIM else "istem"}): {bulgu} bulgu'); sys.exit(1 if bulgu else 0)
