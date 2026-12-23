# N303 madde 8 ek kural: kirmizi X'li HER plaka icin istemde 'doldur' cumlesi (boyali plaka tabani kodla kaldirilamaz). Idempotent; ZIP'i yeniden yazar.
import os, re, glob, zipfile
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TEK = os.path.join(KO, 'teslim', 'tek')
ADD = 'Repaint that painted plate pad as plain ground matching the surrounding terrain (soil, grass, snow, rubble, road edge: whatever is around it), so no stone ring, base or shadow of the pad is left. '
tot = 0
for d in sorted(glob.glob(os.path.join(TEK, 'h*'))):
    if not os.path.isdir(d): continue
    p = os.path.join(d, 'istem.txt'); t = open(p, encoding='utf-8').read(); h = os.path.basename(d)
    n = len(re.findall(r'is REMOVED completely: paint natural ground in its place', t)) + t.count(ADD) * 0
    if ADD not in t: t = re.sub(r'(Plate R\d+ \(RED X.{0,120}?is REMOVED completely: )', lambda m: m.group(1) + ADD, t)
    t = re.sub(r'(is left\.) paint natural ground in its place, matching the surroundings[^.;]*?(\.|;)', lambda m: m.group(1) + (' ' if m.group(2) == '.' else '; '), t)
    t = t.replace('left.;  it gets', 'left; it gets'); _a = ADD.strip()[:-1]
    while (_a + '. ' + _a) in t: t = t.replace(_a + '. ' + _a, _a)
    n_red = len(re.findall(r'Plate R\d+ \(RED X', t)); n_fill = t.count(ADD.strip()[:-1])
    ok = n_red == n_fill; open(p, 'w', encoding='utf-8').write(t)
    r = os.path.join(d, 'kontrol_raporu.md')
    if os.path.exists(r) and not open(r, encoding='utf-8').read().startswith('# N303 kontrol'): os.replace(r, os.path.join(d, 'kol_a_olcum_notu.md'))   # kol C raporu (N303 kontrol) yerinde kalir
    r = os.path.join(d, 'kol_a_olcum_notu.md'); m = open(r, encoding='utf-8').read(); m = re.sub(r'\n\nDoldur kuralı.*', '', m, flags=re.S)
    m += '\n\nDoldur kuralı (N303 madde 8): kırmızı X sayısı %d, istemde "repaint that plate pad as plain ground" cümlesi %d -> %s\n' % (n_red, n_fill, 'YESIL' if ok else 'KIRMIZI'); open(r, 'w', encoding='utf-8').write(m)
    z = zipfile.ZipFile(os.path.join(TEK, h + '.zip'), 'w', zipfile.ZIP_DEFLATED)
    for f in sorted(os.listdir(d)):
        if f.lower().endswith(('.png', '.jpg', '.jpeg')) or f == 'istem.txt': z.write(os.path.join(d, f), h + '/' + f)
    z.close(); print(h, n_red, n_fill, 'YESIL' if ok else 'KIRMIZI'); tot += (not ok)
print('kirmizi', tot)
