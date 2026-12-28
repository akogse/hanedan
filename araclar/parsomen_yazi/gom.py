# 28 Ara: parsomen yazi tipi (SIL OFL) -> yalniz Turkce/Ingilizce harfler, woff, kaynak/sablon.html'e gomulur. python gom.py <ttf> [agirlik] [rakam ttf] [rakam olcegi]
# Rakamlar okunakli olsun diye ayri tipten gelebilir (Fondamento'nun 1'i noktasiz i gibi okunuyordu): ayni aile adi, unicode-range
import sys, os, re, base64, io
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); f = TTFont(sys.argv[1])
if 'fvar' in f: f = instancer.instantiateVariableFont(f, {'wght': float(sys.argv[2])})
U = ''.join(chr(c) for c in range(32, 127)) + 'ÇçĞğİıÖöŞşÜüÂâÎîÛûÉé“”‘’„…–—·•«»×±°'
def kucult(f, metin, olcek=1):
    o = subset.Options(); o.layout_features = ['kern', 'mark', 'mkmk', 'ccmp', 'locl']; o.hinting = False; x = subset.Subsetter(o); x.populate(text=metin); x.subset(f)
    if olcek != 1: from fontTools.ttLib.scaleUpem import scale_upem; u = f['head'].unitsPerEm; scale_upem(f, round(u * olcek)); f['head'].unitsPerEm = u
    f.flavor = 'woff'; b = io.BytesIO(); f.save(b); return b.getvalue()
def yuz(b, ek=''): return "@font-face{font-family:'Parsomen';src:url(data:font/woff;base64,%s) format('woff');font-weight:400;font-style:normal;font-display:block%s}\n" % (base64.b64encode(b).decode(), ek)
R = '0123456789/'; ayri = len(sys.argv) > 3; b = kucult(f, ''.join(c for c in U if not (ayri and c in R)))
p = K + '/kaynak/sablon.html'; h = open(p, encoding='utf-8').read(); h = re.sub(r"@font-face\{font-family:'Parsomen'[^}]*\}\n?", '', h)
y = yuz(b) + (yuz(kucult(TTFont(sys.argv[3]), R, float(sys.argv[4])), ';unicode-range:U+2F-39') if ayri else '')
i = h.index("@font-face{font-family:'Crimson Text'"); open(p, 'w', encoding='utf-8').write(h[:i] + y + h[i:]); print(os.path.basename(sys.argv[1]), len(b), 'bayt')
