"""N150: assets/kozmetik/ dosya listesi. derle.py oyuna gömer, gerileme.py (derleme_guncel) aynı satırı bekler."""
import json, os


def satir(kok):
    d = os.path.join(kok, 'assets', 'kozmetik')
    koz = {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith('.json'): continue
        bilgi = os.path.join(d, os.path.splitext(f)[0] + '.json')
        koz[f] = ['assets/kozmetik/' + f, None]
        if os.path.exists(bilgi):
            with open(bilgi, encoding='utf-8') as g: koz[f][1] = json.load(g)
    return 'var KOZMETIK_DOSYA = ' + json.dumps(koz, separators=(',', ':')) + ';\n'
