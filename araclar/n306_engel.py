# N306: engel ustune dusen yesil daireler icin istemde 'CLEAR' cumlesi (inceleyen karari). Idempotent. Kullanim: python araclar/n306_engel.py
import os, re, glob, json
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEK = os.path.join(KO, 'teslim', 'tek')
ENGEL = {'h15t': {1: 'burning catapult wreck debris and charred timbers'}, 'h07t': {2: 'small rocks and stumps', 3: 'broken timber and rocks', 4: 'rocks and broken timber debris'}, 'h09t': {1: 'gravestone', 2: 'gravestones', 3: 'gravestones', 4: 'gravestones'}, 'h03d': {5: 'wrecked catapult and cart debris'}, 'h07d': {1: 'rock and ember debris', 5: 'rim of the green acid pool (the pool itself stays unchanged)', 2: 'dirt road edge (the road course and width stay exactly as they are, clear only the roadside ground next to it)'},
         'h04d': {1: 'river-bank rocks', 2: 'river-bank rocks', 3: 'river-bank rocks and stones', 5: 'river-bank rocks and stones'}}
for h, gs in ENGEL.items():
    p = os.path.join(TEK, h, 'istem.txt'); t = open(p, encoding='utf-8').read(); sayi = 0
    t = re.sub(r' At Image 3 \(\d+,\d+\) (?:first )?CLEAR the [^\n]*?keep the rest of the scene unchanged\.', '', t)
    for g, obj in gs.items():
        m = re.search(r'(NEW plate G%d: inside the GREEN (?:RING|ELLIPSE) at Image 3 \((\d+),(\d+)\)[^\n]*?)( NEW plate G|  Plate R|\n)' % g, t)
        if not m: print(h, 'G%d bulunamadi' % g); continue
        ek = ' At Image 3 (%s,%s) first CLEAR the %s and level the ground there into a flat bare-earth patch about 132 px wide matching the surrounding ground, then paint the round stone platform on it; keep the rest of the scene unchanged.' % (m.group(2), m.group(3), obj)
        if ek in t: continue
        t = t[:m.end(1)] + ek + t[m.end(1):]; sayi += 1
    open(p, 'w', encoding='utf-8').write(t)
    r = os.path.join(TEK, h, 'kol_a_olcum_notu.md')
    if os.path.exists(r):
        mm = open(r, encoding='utf-8').read()
        if 'YESIL ENGEL' not in mm: open(r, 'w', encoding='utf-8').write(mm + '\n\nYESIL ENGEL USTU: istem temizletiyor (inceleyen onayi bekler): ' + '; '.join('G%d=%s' % kv for kv in gs.items()) + '\n')
    print(h, 'engel cumlesi', sayi)
