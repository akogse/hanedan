# 28 Ara: parsomen yazi tipi (SIL OFL) -> yalniz Turkce/Ingilizce harfler, woff, kaynak/sablon.html'e gomulur. python gom.py <ttf> [agirlik] [rakam ttf] [rakam olcegi]
# Rakamlar okunakli olsun diye ayri tipten gelebilir (Fondamento'nun 1'i noktasiz i gibi okunuyordu): ayni aile adi, unicode-range
# Baska aile icin ortam degiskeni: AILE=Govde python gom.py 'Texturina[opsz,wght].ttf' 600  (koyu zemindeki krem yazi)
import sys, os, re, base64, io
AILE = os.environ.get('AILE', 'Parsomen'); AG = sys.argv[2] if len(sys.argv) > 2 and AILE != 'Parsomen' else '400'
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); f = TTFont(sys.argv[1])
if 'fvar' in f: f = instancer.instantiateVariableFont(f, {'wght': float(sys.argv[2]), **({'opsz': 20} if any(a.axisTag == 'opsz' for a in f['fvar'].axes) else {})})
if AILE != 'Parsomen':   # eski usul (inip cikan) rakam yerine duz rakam
    for r in f['GSUB'].table.FeatureList.FeatureRecord:
        if r.FeatureTag == 'lnum':
            M = {}
            for i in r.Feature.LookupListIndex:
                for st in f['GSUB'].table.LookupList.Lookup[i].SubTable: M.update(getattr(st, 'ExtSubTable', st).mapping)
            for c in f['cmap'].tables:
                for k in list(c.cmap):
                    if c.cmap[k] in M and 48 <= k <= 57: c.cmap[k] = M[c.cmap[k]]
U = ''.join(chr(c) for c in range(32, 127)) + 'ÇçĞğİıÖöŞşÜüÂâÎîÛûÉé“”‘’„…–—·•«»×±°₺∞×%'
def kucult(f, metin, olcek=1):
    o = subset.Options(); o.layout_features = ['kern', 'mark', 'mkmk', 'ccmp', 'locl']; o.hinting = False; x = subset.Subsetter(o); x.populate(text=metin); x.subset(f)
    if olcek != 1: from fontTools.ttLib.scaleUpem import scale_upem; u = f['head'].unitsPerEm; scale_upem(f, round(u * olcek)); f['head'].unitsPerEm = u
    f.flavor = 'woff'; b = io.BytesIO(); f.save(b); return b.getvalue()
def yuz(b, ek=''): return "@font-face{font-family:'%s';src:url(data:font/woff;base64,%s) format('woff');font-weight:%s;font-style:normal;font-display:block%s}\n" % (AILE, base64.b64encode(b).decode(), AG, ek)
R = '0123456789/'; ayri = len(sys.argv) > 3; b = kucult(f, ''.join(c for c in U if not (ayri and c in R)))
p = K + '/kaynak/sablon.html'; h = open(p, encoding='utf-8').read(); h = re.sub(r"@font-face\{font-family:'" + AILE + r"'[^}]*\}\n?", '', h)
y = yuz(b) + (yuz(kucult(TTFont(sys.argv[3]), R, float(sys.argv[4])), ';unicode-range:U+2F-39') if ayri else '')
i = h.index("@font-face{font-family:'Crimson Text'"); open(p, 'w', encoding='utf-8').write(h[:i] + y + h[i:]); print(os.path.basename(sys.argv[1]), len(b), 'bayt')
