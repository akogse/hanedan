"""İngilizce kahraman repliklerini hazırlar (N108): iki örnekten Türkçe repliğin süresine yakın ve
kırpılmamış olanı seçer, sessizliği kırpar, yüksekliği Türkçe karşılığına eşitler, tepe ≤ -1 dBFS.
Kullanım: python araclar/ses_isle_en.py <ham_klasor>"""
import glob, os, re, sys
import numpy as np, soundfile as sf
from ses_isle import KOK, kirp, sinirla, lufs

def main(ham):
    adlar = sorted({re.sub(r'__v\d+\.mp3$', '', os.path.basename(f)) for f in glob.glob(os.path.join(ham, '*.mp3')) if os.path.getsize(f)})  # 0 bayt: kota yetmeyip üretilemeyen
    for ad in adlar:
        ad = ad[:-4] if ad.endswith('.mp3') else ad
        tr, rt = sf.read(os.path.join(KOK, 'ses', ad.removesuffix('_en') + '.mp3'), always_2d=True)
        sure_tr, hedef = len(kirp(tr, rt, -45)) / rt, lufs(tr, rt)
        aday = []
        for f in sorted(glob.glob(os.path.join(ham, ad + '*__v*.mp3'))):
            if not os.path.getsize(f) or not re.fullmatch(re.escape(ad) + r'(\.mp3)?__v\d+\.mp3', os.path.basename(f)): continue
            d, r = sf.read(f, always_2d=True)
            d = kirp(d, r, -45)
            kirpik = float((np.abs(d) >= 0.999).mean())
            g = np.abs(d).max(axis=1); sessiz = float((g < g.max() * 0.01).mean())  # iç boşluk
            aday.append((abs(len(d) / r - sure_tr) / sure_tr + kirpik * 100 + sessiz, os.path.basename(f), d, r, len(d) / r))
        puan, sec, d, r, sure = min(aday, key=lambda a: a[0])
        a, b = int(r * 0.002), int(r * 0.03)
        d[:a] *= np.linspace(0, 1, a)[:, None]; d[-b:] *= np.linspace(1, 0, b)[:, None]
        d = sinirla(d * 10 ** ((hedef - lufs(d, r)) / 20), r)
        sf.write(os.path.join(KOK, 'ses', ad + '.mp3'), d, r, format='MP3')
        c, _ = sf.read(os.path.join(KOK, 'ses', ad + '.mp3'), always_2d=True)
        print(f'{ad:36s} {sec[-6:-4]} {sure:5.2f} sn (TR {sure_tr:4.2f})  {lufs(c, r):6.1f} LUFS (TR {hedef:5.1f})  tepe {20 * np.log10(np.abs(c).max()):5.1f}')

if __name__ == '__main__': main(sys.argv[1])
