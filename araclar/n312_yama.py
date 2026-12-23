# N312: TABLO yama paketi (h04d n311 akisi): <anahtar> <hNNx>; cikti notlar/inceleme/n312/<h>/<h>_tablo.patch + tablo_<anahtar>_e.webp (oyun.js DEGISTIRILMEZ, yalniz yama)
import sys, os, re, json, difflib, subprocess
from PIL import Image
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; key, hk = sys.argv[1], sys.argv[2]; d = KO + 'notlar/inceleme/n312/%s/' % hk
Image.open(d + 'tablo_%s_e_tam.png' % key).convert('RGB').save(d + 'tablo_%s_e.webp' % key, quality=85, method=4); print('webp', os.path.getsize(d + 'tablo_%s_e.webp' % key))
js = json.load(open(KO + 'notlar/inceleme/e_paketi_v2/%s/genislesme.json' % key, encoding='utf-8')); T = js['TABLO_oneri']
sp = json.load(open(KO + 'notlar/inceleme/n306/%s_yuva_son.json' % hk)); spots = 'spots: [' + ', '.join('b(%d, %d)' % (x, y) for x, y in sp) + '],'
src = open(KO + 'kaynak/oyun.js', encoding='utf-8').read(); L = src.split('\n'); o = list(L)
i0 = next(i for i, l in enumerate(L) if l == '  harita_%s: {' % key); i1 = next(i for i in range(i0, len(L)) if L[i] == '  },')
for i in range(i0, i1):
    if L[i].strip() == 'img: "tablo_%s_boyali",' % key: L[i] = L[i].replace('_boyali', '_e'); ii = i
    elif L[i].strip() == 'ey: 128,': L[i] = None
    elif L[i].strip() == 'ex: 192,': L[i] = None
    elif L[i].strip().startswith('spots: ['): L[i] = '    ' + spots
    elif L[i].strip() == 'sh: 1024,': ish = i
L[ish] = L[ish] + '\n    // N312 E v2: genisletilmis (3:2) tuval; merkez = DUZELTILMIS resim; ex/ey = genislesme.json TABLO_oneri; genis_resim/_y = her yana/ust-alta eklenen dunya birimi\n    ex: %s,\n    ey: %s,\n    genis_resim: %s,\n    genis_resim_y: %s,' % (T['ex'], T['ey'], js['yan_dunya'], js['dikey_dunya'])
L = [l for l in L if l is not None]
j = next(i for i, l in enumerate(L) if l.strip().startswith('tablo_%s_boyali: "assets/' % key)); L[j] = L[j] + '\n    tablo_%s_e: "assets/tablo_%s_e.webp",' % (key, key)
vk = next((i for i, l in enumerate(L) if l.strip().startswith('%s_boyali: ["canli/' % key)), None)
if vk is not None: L[vk] = L[vk] + '\n  %s_e: ["canli/tablo_%s_boyali.mp4", "canli/tablo_%s_boyali_maske.png"], // N312: E v2 (video+maske eski orta alanda, pad kadar iceri)' % (key, key, key)
new = '\n'.join(L); df = list(difflib.unified_diff(src.split('\n'), new.split('\n'), 'a/kaynak/oyun.js', 'b/kaynak/oyun.js', lineterm='', n=3))
open(d + '%s_tablo.patch' % hk, 'w', encoding='utf-8', newline='\n').write('diff --git a/kaynak/oyun.js b/kaynak/oyun.js\n' + '\n'.join(df) + '\n')
print(subprocess.run(['git', 'apply', '--check', d + '%s_tablo.patch' % hk], cwd=KO, capture_output=True, text=True))
