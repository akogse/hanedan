# magaza/gizlilik.md + kosullar.md -> gizlilik.html, kosullar.html, destek.html (GitHub Pages). Yer tutucular araclar/yasal.json'dan.
# Yer tutucu kalirsa YAZMAZ, hangilerinin eksik oldugunu soyler. python3 araclar/yasal_uret.py [--taslak]
import json, os, re, sys, html
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = json.load(open(K + '/araclar/yasal.json', encoding='utf-8')); TASLAK = '--taslak' in sys.argv
STIL = re.search(r'<style>.*?</style>', open(K + '/gizlilik.html', encoding='utf-8').read(), re.S)[0]
def satir(s):
    s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s); s = re.sub(r'`([^`]+)`', r'\1', s)
    return re.sub(r'([\w.]+@[\w.]+\w)', r'<a href="mailto:\1">\1</a>', s)
def cevir(md):
    o, liste = [], False
    for l in md.strip().split('\n'):
        l = l.rstrip()
        if l.startswith('- '):
            if not liste: o.append('<ul>'); liste = True
            o.append('<li>' + satir(l[2:]) + '</li>'); continue
        if liste: o.append('</ul>'); liste = False
        if not l or l == '---': continue
        m = re.match(r'(#+) (.*)', l)
        o.append(f'<h{len(m[1])}>{satir(m[2])}</h{len(m[1])}>' if m else '<p>' + satir(l) + '</p>')
    if liste: o.append('</ul>')
    return '\n'.join(o)
def doldur(t, dil):
    v = D[dil]
    for a, b in v['degis']: t = re.sub(a, lambda m: b, t)
    return t
def sayfa(ad, baslik, tr, en):
    g = f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{baslik}</title>
{STIL}
</head>
<body>
<p><a href="#tr">Türkçe</a> · <a href="#en">English</a></p>
<section id="tr">
{cevir(tr)}
</section>
<hr>
<section id="en" lang="en">
{cevir(en)}
</section>
</body>
</html>
'''
    eksik = sorted(set(re.findall(r'&lt;[^&]*&gt;|EKSIK[^<]*', g)))
    if eksik: print(ad, 'EKSIK:', eksik)
    if eksik and not TASLAK: return False
    open(K + '/' + ad, 'w', encoding='utf-8').write(g); print(ad, 'yazildi', len(g)); return True
def bolum(s, bas, son): i = s.index(bas); return s[i:s.index(son, i + 5)]
G = open(K + '/magaza/gizlilik.md', encoding='utf-8').read()
def gizlilik(dil, A, B, sonA, sonB):
    a, b = bolum(G, A, sonA), bolum(G, B, sonB); a = a.split('\n', 1)[1]; b = b.split('\n', 1)[1]
    b = '\n'.join(l for l in b.split('\n') if l.startswith('- ')); v = D[dil]
    # A'nin cevrimdisi cumleleri yerine B: iki bolum tek metin olur
    for x, y in v['birlestir']:
        assert a.count(x) == 1, (dil, x, a.count(x)); a = a.replace(x, y)
    y = v['cevrimici_once']; assert a.count(y) == 1; a = a.replace(y, f"## {v['cevrimici_baslik']}\n{b}\n\n{y}")
    return f"# {v['gizlilik_baslik']}\n" + doldur(a, dil)
C = open(K + '/magaza/kosullar.md', encoding='utf-8').read()
def kosul(dil, bas, son):
    a = bolum(C + '\n# SON', bas, son).split('\n', 1)[1]
    return f"# {D[dil]['kosul_baslik']}\n" + doldur(a, dil)
ok = [sayfa('gizlilik.html', 'Dynasty Siege · Gizlilik Politikası / Privacy Policy', gizlilik('tr', '# TÜRKÇE — A.', '# TÜRKÇE — B.', '\n---', '\n---'), gizlilik('en', '# ENGLISH — A.', '# ENGLISH — B.', '\n---', '\n---')),
      sayfa('kosullar.html', 'Dynasty Siege · Kullanım Koşulları / Terms of Use', kosul('tr', '# TÜRKÇE', '\n# ENGLISH'), kosul('en', '# ENGLISH', '\n# SON')),
      sayfa('destek.html', 'Dynasty Siege · Destek / Support', D['tr']['destek'], D['en']['destek'])]
sys.exit(0 if all(ok) else 1)
