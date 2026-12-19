"""assets/ktx/ altındaki dosyalardan kaynak/oyun.js içindeki KTX tablosunu yazar (boşsa oyun webp kullanır).
Sayfalar değişince sırayla: kirp_tablo.py, ktx_uret.py (Actions), bu betik, derle.py."""
import glob, json, os, re
from PIL import Image
t, tek = {}, {}
for f in sorted(glob.glob('assets/ktx/**/*.ktx2', recursive=True)):
    f = f.replace(os.sep, '/')
    asil = f.replace('assets/ktx/', 'assets/').replace('.ktx2', '.webp')
    if os.path.basename(asil).startswith('anim_'):
        t[asil] = f
    else:
        # tek görsel: ktx2 4'ün katına dolgulu; asıl boyu oyuna verilir (webp depoda kalır)
        tek[asil] = [f, *Image.open(asil).size]
p = 'kaynak/oyun.js'; s = open(p, encoding='utf-8').read()
s, n = re.subn(r'// KTX-BAS\nvar KTX = .*?;\n// KTX-SON', lambda m: '// KTX-BAS\nvar KTX = %s;\n// KTX-SON' % json.dumps(t, separators=(',', ':')), s, flags=re.S)
assert n == 1
s, n = re.subn(r'// KTXT-BAS\nvar KTXT = .*?;\n// KTXT-SON', lambda m: '// KTXT-BAS\nvar KTXT = %s;\n// KTXT-SON' % json.dumps(tek, separators=(',', ':')), s, flags=re.S)
assert n == 1
open(p, 'w', encoding='utf-8').write(s); print(len(t), 'sayfa,', len(tek), 'tek görsel')
