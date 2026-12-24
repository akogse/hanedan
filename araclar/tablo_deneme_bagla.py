# N225: boyali (ChatGPT) tam harita resmini kaynak/oyun.js TABLO'ya DENEME olarak baglar (kol-metin; CANLIYA ALINMAZ).
# N237: DONUS haritalari da (s4_donus | s4d | s12d ...): anahtar harita_stage<N>_donus, yeni dosya tablo_stage<N>_donus_boyali.webp; zor/denge degismez.
# Kullanim: python -X utf8 -E araclar/tablo_deneme_bagla.py <s2_tam|s3_tam|s4_donus|s4d|...> <resim.png> [--alan a,b] [--cikti olc_klasoru]
# Yapar: assets/tablo_stage<N>_tam_boyali.webp (TUM 21:9 tuval 3072x2048, ex 192 / ey 128), kayit satiri, TABLO girdisi: img/plakaBoyali/kale 440/kaleTint/ex/alan/paths/spots/castle/ankraj;
# eski canli (ates/vadi/zemin), mines, ors, resim pikseline bagli eski veriler KALDIRILIR (zor/denge ve kayit bicimi DEGISMEZ). Video: yeni img adi TABLO_VIDEO'da yok -> eski resmin videosu kapali.
import sys, os, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import resim_olc_hepsi as R, tuval as TU, harita_baglama as BG
KOK = R.KOK
a = sys.argv[1:]; ad = a[0]; resim = a[1]
bay = lambda k: a[a.index(k) + 1] if k in a else None
anahtar, tur, n = R.coz(ad); yeni = 'tablo_stage%d_%s_boyali' % (n, tur)   # tur: tam | donus
cikti = bay('--cikti') or os.path.join(KOK, 'notlar', 'inceleme', 'paket11', 'olc_' + ad)
rs = json.load(open(os.path.join(cikti, 'resimden_%s.json' % ad), encoding='utf-8'))
def kirp(c, ymin=-432):
    # oyun dokusu tuvalin yatay orta kesiti (dunya y -240..1296): ustten giren yol dokunun 60 birim ustunde baslasin (gorunmez), ondan oncesi atilir
    if c[0][1] >= ymin: return c
    for i in range(1, len(c)):
        if c[i][1] >= ymin:
            (x0, y0), (x1, y1) = c[i - 1], c[i]; t = (ymin - y0) / (y1 - y0) if y1 != y0 else 0
            return [(round(x0 + (x1 - x0) * t), ymin)] + [tuple(q) for q in c[i:]]
    return c
rs['paths'] = [kirp([tuple(q) for q in c]) for c in rs['paths']]
md = open(os.path.join(cikti, 'baglama_sonuc_%s.md' % ad), encoding='utf-8').read()
m = re.search(r'\| tablo_stage\d+_(?:tam|donus) \| [\d.]+ \| [\d.]+ \| (0x[0-9a-f]+) \|', md); tint = m.group(1) if m else None
T = TU.arg_tuval(['--tuval', '21x9']); im = BG.oturt(Image.open(resim))[0]; og, ex = im, T.ex   # N225: TUM tuval dokusu (3072x2048): ex=192 yan, ey=128 ust/alt (kod: G.y/G.h ey destegi, N212); orta kesit KIRPILMAZ -> ust yuvalar icin kamera payi
og.save(os.path.join(KOK, 'assets', yeni + '.webp'), 'WEBP', quality=88, method=4)
p = os.path.join(KOK, 'kaynak', 'oyun.js'); s = open(p, encoding='utf-8').read()
if ('    %s: "assets/%s.webp",' % (yeni, yeni)) not in s:
    eski = '    tablo_stage%d_%s: "assets/tablo_stage%d_%s.webp",\n' % (n, tur, n, tur); assert eski in s, eski
    s = s.replace(eski, eski + '    %s: "assets/%s.webp",\n' % (yeni, yeni), 1)
i = s.index('\n  %s: {\n' % anahtar); j = s.index('\n  },', i) + 5; seg = s[i:j]
def setle(seg, ad_, deger):
    if re.search(r'\n    %s: ' % ad_, seg): return re.sub(r'\n    %s: [^\n]*' % ad_, lambda m_: '\n    %s: %s,' % (ad_, deger), seg, 1)
    return re.sub(r'(\n    y0: -?\d+,)', lambda m_: m_.group(1) + '\n    %s: %s,' % (ad_, deger), seg, 1)
def sil(seg, ad_): return re.sub(r'\n    %s: [^\n]*' % ad_, '', seg)
alan = bay('--alan'); alan = [int(x) for x in alan.split(',')] if alan else None
seg = setle(seg, 'img', '"%s"' % yeni)
seg = '\n  %s: {\n    img: "%s",\n    // N225 DENEME: boyali resim (ChatGPT, 21:9 tuval orta kesit; plaka merkezleri/yol RESIMDEN: araclar/plaka_resimden.py + yol_resimden.py); canliya ALINMAZ. Eski canli/video/mines/ors kaldirildi.' % (anahtar, yeni) + seg.split('\n', 3)[3] if False else seg
seg = setle(seg, 'plakaBoyali', 'true'); seg = setle(seg, 'kale', '440'); seg = setle(seg, 'ex', str(ex)); seg = setle(seg, 'ey', str(T.ey))
if tint: seg = setle(seg, 'kaleTint', tint)
seg = setle(seg, 'paths', '[' + ', '.join(R.b_(c) for c in rs['paths']) + ']'); seg = setle(seg, 'spots', R.b_(rs['spots']))
seg = setle(seg, 'castle', 'b(%d, %d)' % tuple(rs['ankraj'])); seg = setle(seg, 'ankraj', 'b(%d, %d)' % tuple(rs['ankraj']))
if alan: seg = setle(seg, 'alan', '[%d, %d]' % tuple(alan))
for k in ('canli', 'mines', 'ors'): seg = sil(seg, k)
seg = seg if 'N225 DENEME' in seg else seg.replace('    img: "%s",' % yeni, '    img: "%s",\n    // N225 DENEME: boyali resim (21:9 tuval orta kesit); yuva/yol RESIMDEN (plaka_resimden.py, yol_resimden.py); eski canli/video/mines kaldirildi; canliya ALINMAZ.' % yeni, 1)
s = s[:i] + seg + s[j:]; open(p, 'w', encoding='utf-8').write(s)
print('TABLO', anahtar, 'bagli: img', yeni, 'doku', og.size, 'ex', ex, 'kaleTint', tint, 'alan', alan)
