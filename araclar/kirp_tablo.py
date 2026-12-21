"""N33-G: animasyon sayfalarının saydam kenar kırpma tablosu (dosyalara DOKUNMAZ).
Oyun sayfayı indirdikten sonra kareleri sıkı paketleyip ekran kartına öyle yükler.
kullanım: python araclar/kirp_tablo.py   (depo kökünden; sayfa eklenince/değişince yeniden çalıştır)"""
import json, re, os
from PIL import Image

s = open('kaynak/oyun.js', encoding='utf-8').read()
ASGARI_MB, ASGARI_KAZANC = 1.5, 0.15
sayfalar = {}   # url -> (fw, fh, kare sayısı)
kare = {}       # anahtar -> kare sayısı
for m in re.finditer(r'(?m)^\s*"?(\w+)"?: \{\s*url: "([^"]+\.webp)",\s*frameWidth: (\d+),\s*frameHeight: (\d+),\s*(?:endFrame: \d+,\s*)?frames: (\d+)', s):
    k, u, fw, fh, n = m.groups()
    kare[k] = int(n)
    sayfalar[u] = (int(fw), int(fh), int(n))
for blok in ('KUCUK', 'KUCUKL'):
    govde = s[s.index('// %s-BAS' % blok):s.index('// %s-SON' % blok)]
    for k, u, fw, fh in re.findall(r'"?(\w+)"?: \["([^"]+)", (\d+), (\d+)\]', govde):
        if k in kare:
            sayfalar[u] = (int(fw), int(fh), kare[k])

def paketle(w_h, W):
    """oyundaki JS ile birebir aynı raf paketleme (yüksekten alçağa, eşitte sıra korunur)"""
    x = y = h = 0
    for i in sorted(range(len(w_h)), key=lambda i: -w_h[i][1]):
        w, hh = w_h[i]
        if x + w > W:
            y += h + 2; x = 0; h = 0
        x += w + 2; h = max(h, hh)
    return y + h

tablo, once, sonra = {}, 0, 0
# webp'si depodan kalkmis (yalniz KTX2) sayfanin kaydi YENIDEN HESAPLANAMAZ: eskisi korunur.
_eski = json.loads(re.search(r'(?m)^var KIRP = (.*);\r?$', s).group(1))
for _u, _k in _eski.items():
    if _u in sayfalar and not os.path.isfile(_u):
        tablo[_u] = _k
for u, (fw, fh, n) in sorted(sayfalar.items()):
    if not os.path.isfile(u):
        continue
    im = Image.open(u)
    mb = im.width * im.height * 4 / 1048576
    if mb < ASGARI_MB:
        continue
    a = im.convert('RGBA').getchannel('A').point(lambda v: 255 if v else 0)
    sutun = im.width // fw
    kutu = []
    for i in range(n):
        x, y = i % sutun * fw, i // sutun * fh
        kutu.append(a.crop((x, y, x + fw, y + fh)).getbbox() or (0, 0, 1, 1))
    wh = [(b[2] - b[0], b[3] - b[1]) for b in kutu]
    en = None
    for W in range(max(w for w, _ in wh) + 2, 4097, 16):
        H = paketle(wh, W)
        if H <= 4096 and (en is None or W * H < en[0] * en[1]):
            en = (W, H)
    if not en or en[0] * en[1] > im.width * im.height * (1 - ASGARI_KAZANC):
        continue
    once += mb; sonra += en[0] * en[1] * 4 / 1048576
    tablo[u] = [fw, fh, im.width, en[0], en[1], [v for b in kutu for v in (b[0], b[1], b[2] - b[0], b[3] - b[1])]]

blok = '// KIRP-BAS (araclar/kirp_tablo.py üretir)\nvar KIRP = ' + json.dumps(tablo, separators=(',', ':'), sort_keys=True) + ';\n// KIRP-SON'
s2 = re.sub(r'// KIRP-BAS.*?// KIRP-SON', lambda m: blok, s, flags=re.S)
open('kaynak/oyun.js', 'w', encoding='utf-8', newline='').write(s2)
print(len(tablo), 'sayfa |', round(once), 'MB ->', round(sonra), 'MB | tablo', len(blok) // 1024, 'KB')
