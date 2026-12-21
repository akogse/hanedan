# T28 animasyon bütünlüğü: her sayfa ızgarası kare sayısını karşılıyor mu, boş kare / kenarda kesilen kare / zemin zıplaması var mı.
# Kullanım: python araclar/anim_denetimi.py [asıl webp kökü]  -> notlar/inceleme/T28_animasyon.md
import os, re, sys
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
js = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()
tanim = re.findall(r'(\w+): \{\s*url: "(assets/anim_[\w]+\.webp)",\s*frameWidth: (\d+),\s*frameHeight: (\d+),\s*frames: (\d+),', js)
ASIL = sys.argv[1] if len(sys.argv) > 1 else KOK
satir, sorun = [], 0
for k, url, w, h, n in tanim:
    w, h, n = int(w), int(h), int(n)
    yol = os.path.join(KOK, url)
    if not os.path.exists(yol): yol = os.path.join(ASIL, url)  # KTX2'ye geçişte kaldırılan asıllar (git a3b74a5^)
    if not os.path.exists(yol):
        satir.append(f'| {k} | {n} | kaynak webp yok | |'); continue
    a = Image.open(yol).convert('RGBA').split()[3].point(lambda p: 255 if p > 40 else 0)
    sut, sat = a.width // w, a.height // h
    b = []
    if sut * sat < n: b.append(f'ızgara {sut}x{sat} < {n} kare')
    bos, kesik, alt = [], [], []
    for i in range(min(n, sut * sat)):
        x, y = (i % sut) * w, (i // sut) * h
        kutu = a.crop((x, y, x + w, y + h)).getbbox()
        if not kutu: bos.append(i); continue
        # sıkı kırpılmış sayfada kenara 1-2 piksel değmek doğaldır; kesik = kenar boyunca uzun dolu şerit
        k2 = a.crop((x, y, x + w, y + h))
        kenar = max(sum(1 for v in k2.crop(c).getdata() if v) for c in ((0, 0, 1, h), (w - 1, 0, w, h), (0, 0, w, 1)))
        if kenar >= 24: kesik.append((i, kenar))
        alt.append(kutu[3])
    if bos and not (k.endswith('_olum') and bos[-1] == n - 1): b.append(f'boş kare {bos}')  # ölümün son boş kareleri solma
    if kesik: b.append(f'kesik kenar: {len(kesik)} kare, en uzun {max(c for _, c in kesik)} px (kare {max(kesik, key=lambda t: t[1])[0]})')
    sorun += bool(b)
    satir.append(f'| {k} | {n} | {"; ".join(b) or "tamam"} | {max(alt) - min(alt) if alt else "-"} |')
o = ['# T28 animasyon bütünlüğü (araclar/anim_denetimi.py)', '', f'{len(tanim)} sayfa; bulgulu {sorun}. "Alt oynama": karelerin en alt dolu pikseli arasındaki fark (px; ölüm/saldırıda doğal).', '',
     '| animasyon | kare | sonuç | alt oynama |', '|---|---|---|---|'] + satir
open(os.path.join(KOK, 'notlar', 'inceleme', 'T28_animasyon.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(len(tanim), 'sayfa, bulgulu', sorun); print('\n'.join(s for s in satir if '| tamam |' not in s)[:3000])
