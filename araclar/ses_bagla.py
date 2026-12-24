"""ses/ klasöründe olup oyunun ses tablosunda (tt) olmayan dosyaları tabloya ekler. Kullanım: python araclar/ses_bagla.py"""
import io, os, re

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(KOK, 'kaynak', 'oyun.js')
s = io.open(p, encoding='utf-8', newline='').read()
cipa = '    balista: "ses/balista.mp3",'
assert s.count(cipa) == 1
nl = '\r\n' if cipa + '\r\n' in s else '\n'
yeni = [f[:-4] for f in sorted(os.listdir(os.path.join(KOK, 'ses'))) if f.endswith('.mp3') and f'"ses/{f}"' not in s]
s = s.replace(cipa, ''.join(f'    {a}: "ses/{a}.mp3",{nl}' for a in yeni) + cipa)
io.open(p, 'w', encoding='utf-8', newline='').write(s)
print(len(yeni), 'ses eklendi:', ' '.join(yeni))
