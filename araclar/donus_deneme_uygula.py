# Dönüş resmi DENEME bağlama (N220/N223): resimden çıkan veriyi (resim_olc_hepsi çıktısı resimden_<ad>.json) kaynak/oyun.js TABLO'ya yazar.
# Kullanım: python -X utf8 -E araclar/donus_deneme_uygula.py <s1d|s2d|s3d|s10d|s13d> <resim.png> <resimden.json> [--alan=a,b] [--yagmur-yok]
# Yazar: assets/tablo_stage<N>_donus_yeni.webp (eski dosya KORUNUR), TABLO girdisi: img (yeni), paths/spots/castle/ankraj, ex, alan, plakaBoyali; eski 'canli' (eski resmin piksel noktaları) kaldırılır.
# Canlıya ALINMAZ (DENEME). Denge (zor) ve kayıt biçimi değişmez.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tuval as TU, resim_olc_hepsi as R
from PIL import Image
ad, resim, rj = sys.argv[1:4]; a = sys.argv[4:]
anahtar, tur, no = R.coz(ad); kok = R.KOK
alan = next((tuple(int(v) for v in x.split('=')[1].split(',')) for x in a if x.startswith('--alan=')), None)
yagmur_yok = '--yagmur-yok' in a
d = json.load(open(rj, encoding='utf-8')); d['castle'] = d['ankraj']
T = TU.al('21x9'); img = Image.open(resim).convert('RGB').resize((3072, 2048), Image.LANCZOS)
og, ex = R.oyun_gorseli(img, T); yeni = 'tablo_stage%d_donus_yeni' % no
og.save(os.path.join(kok, 'assets', yeni + '.webp'), 'WEBP', quality=88, method=4)
p = os.path.join(kok, 'kaynak', 'oyun.js'); s = open(p, encoding='utf-8').read()
s = R.yamala(s, anahtar, d, d['ex'], yeni, {}, alan)
i = s.index('\n  %s: {\n' % anahtar); j = s.index('\n  },', i) + 5; seg = s[i:j]
seg = re.sub(r'\n    img: "[^"]*",', '\n    img: "%s",\n    // DENEME (N220/N223, onaysiz): yeni donus resmi harita%02d_donus; yol/yuva/ankraj resimden (araclar/donus_deneme_uygula.py); canliya ALINMAZ.\n    plakaBoyali: true,' % (yeni, no), seg, 1)
seg = re.sub(r'\n    // resimdeki canlanacak[^\n]*', '', seg); seg = re.sub(r'\n    canli: \{[^\n]*\},', '', seg)
if yagmur_yok: seg = re.sub(r'(\n    alan: \[[^\n]*\],)', lambda m_: m_.group(1) + '\n    yagmurYok: true, // N220: resimde boyali yagmur var; kod yagmuru (ortamKur) kapali, video gelince yagmur videoda hareketlenir (cift yagmur olmasin). Not: harita_genislet.tablolar() ayrıştırıcısı img ile sw arasına yalnız yorum/plakaBoyali/kaleTint/zeminTint kabul eder'.replace('. Not:', ';')[:200], seg, 1)
s = s[:i] + seg + s[j:]
reg = '    tablo_stage%d_donus: "assets/tablo_stage%d_donus.webp",' % (no, no)
assert reg in s; s = s.replace(reg, reg + '\n    %s: "assets/%s.webp",' % (yeni, yeni), 1)
open(p, 'w', encoding='utf-8').write(s); print('tamam', ad, yeni, 'ex', d['ex'], 'alan', alan)
