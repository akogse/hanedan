"""N152-6: KTX2 sıkıştırma karşı ölçüsü. Her KTX2 sayfası/tek görseli orijinal webp'nin (oyundaki aynı kırpma + ön-çarpılmış alfa
paketlemesi, basis_deneme.hazirla) karşısına konur: PSNR (siyah ve gri zeminde), SSIM (8x8 düzgün pencere), blok izi (4x4 sınırlarında
ek gradyan), bant izi (asıl yumuşak degrade düz basamağa döndü mü). En kötü 10 sayfa listelenir, 1:1 kırpıkları yan yana kaydedilir.
Kullanım: python araclar/ktx_olcum.py [--sinir N] [--yaz klasor]   (depo kökünden; node gerekir; çözücü RGBA32, UASTC->ASTC/ETC2'ye yakındır)
Eşikler (tüm 1105 dosyanın dağılımına bakılıp konuldu; medyan PSNR 38 dB, UASTC için olağan alt sınır ~32): PSNR < 32 dB, SSIM < 0.975,
blok izi > 1.15 ve asıldan +0.08, bant > 0.04. Eşik aşan varsa çıkış 1. --ad parça,parça: yalnız adında parça geçen dosyalar."""
import json, os, re, subprocess, sys, struct
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'araclar'))
os.chdir(KOK)
sys.stdout.reconfigure(encoding='utf-8')
from basis_deneme import hazirla, kirp_tablosu
E_PSNR, E_SSIM, E_BLOK, E_BANT = 32.0, 0.975, 1.15, 0.04

def tablolar():
    s = open('kaynak/oyun.js', encoding='utf-8').read()
    ktx = json.loads(re.search(r'var KTX = (.*?);\n// KTX-SON', s, re.S).group(1))
    tek = json.loads(re.search(r'var KTXT = (.*?);\n// KTXT-SON', s, re.S).group(1))
    return ktx, {a: v[0] for a, v in tek.items()}

def psnr(a, b):
    m = np.mean((a - b) ** 2)
    return 99.0 if m < 1e-9 else 10 * np.log10(255.0 ** 2 / m)

def ssim(a, b, w=8):
    a, b = a.mean(2), b.mean(2)
    mu_a, mu_b = uniform_filter(a, w), uniform_filter(b, w)
    saa = uniform_filter(a * a, w) - mu_a ** 2; sbb = uniform_filter(b * b, w) - mu_b ** 2; sab = uniform_filter(a * b, w) - mu_a * mu_b
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    s = ((2 * mu_a * mu_b + c1) * (2 * sab + c2)) / ((mu_a ** 2 + mu_b ** 2 + c1) * (saa + sbb + c2))
    return float(s.mean())

def blok(a, mask):
    """4x4 blok sınırındaki ortalama yatay+dikey gradyanın sınır dışındakine oranı (1 = iz yok)"""
    g = a.mean(2)
    def oran(d, ax):
        k = np.abs(np.diff(g, axis=ax)); m = mask[:, 1:] & mask[:, :-1] if ax == 1 else mask[1:] & mask[:-1]
        idx = np.arange(k.shape[ax]); sn = (idx % 4 == 3)
        sel = (lambda z: z[:, sn]) if ax == 1 else (lambda z: z[sn])
        sel2 = (lambda z: z[:, ~sn]) if ax == 1 else (lambda z: z[~sn])
        a1, a2 = (k * m), m
        n1, n2 = sel(a2).sum(), sel2(a2).sum()
        return (sel(a1).sum() / max(n1, 1)) / max(sel2(a1).sum() / max(n2, 1), 1e-6)
    return float((oran(g, 1) + oran(g, 0)) / 2)

def bant(o, d, mask):
    """asılda yumuşak (komşu farkı 1..3) olup çözülmüşte tam düz (fark 0) olan piksel oranı"""
    go, gd = o.mean(2), d.mean(2)
    fo = np.maximum(np.abs(np.diff(go, axis=1))[:-1], np.abs(np.diff(go, axis=0))[:, :-1])
    fd = np.maximum(np.abs(np.diff(gd, axis=1))[:-1], np.abs(np.diff(gd, axis=0))[:, :-1])
    m = mask[:-1, :-1]
    yum = m & (fo > 0.2) & (fo <= 3)
    return float(((fd < 0.05) & yum).sum() / max(m.sum(), 1))

def coz_acik():
    return subprocess.Popen(['node', os.path.join('araclar', 'ktx_coz.js')], stdin=subprocess.PIPE, stdout=subprocess.PIPE, cwd=KOK)

def oku(p):
    h = p.stdout.read(12)
    w, hh, n = struct.unpack('<3I', h)
    if not n: return None
    return np.frombuffer(p.stdout.read(n), np.uint8).reshape(hh, w, 4)

import tempfile
_GEC = tempfile.mkdtemp(prefix='ktx_asil_')
def asil_yol(asil):
    """N85'te webp'ler depodan kalktı (yalnız KTX2 kaldı): silindikleri işlemden bir önceki sürümden alınır"""
    if os.path.exists(asil): return asil
    ek = os.path.join(os.environ.get('KAYNAK', ''), asil)  # Actions: kaynak-gorseller dali (etc1s_olcum.yml)
    if os.environ.get('KAYNAK') and os.path.exists(ek): return ek
    c = subprocess.run(['git', 'log', '--diff-filter=D', '--format=%H', '-1', '--', asil], capture_output=True, text=True).stdout.strip()
    if not c: return None
    b = subprocess.run(['git', 'show', f'{c}^:{asil}'], capture_output=True).stdout
    y = os.path.join(_GEC, asil.replace('/', '__'))
    open(y, 'wb').write(b)
    return y

def olc(asil, ktx, tab, p):
    anim = asil.split('/')[-1].startswith('anim_')
    yol = asil_yol(asil)
    if not yol: return None
    ref = np.asarray(hazirla(yol, tab, asil if anim else None), np.float32)
    p.stdin.write((ktx + '\n').encode()); p.stdin.flush()
    d = oku(p)
    if d is None: return None
    d = d[:ref.shape[0], :ref.shape[1]].astype(np.float32)
    a = ref[..., 3:4] / 255
    mask = ref[..., 3] > 8
    zor = {}
    for ad, zem in (('siyah', 0), ('gri', 128)):
        zo = ref[..., :3] + (1 - a) * zem; zd = d[..., :3] + (1 - d[..., 3:4] / 255) * zem
        zor[ad] = (zo, zd)
    ps = min(psnr(zor['siyah'][0], zor['siyah'][1]), psnr(zor['gri'][0], zor['gri'][1]))
    pa = psnr(ref[..., 3], d[..., 3])
    ss = ssim(*zor['gri'])
    if mask.sum() < 64: return dict(ad=asil, psnr=ps, psnr_a=pa, ssim=ss, blok=1.0, blok0=1.0, bant=0.0, w=ref.shape[1], h=ref.shape[0], zo=zor['gri'])
    bo, bd = blok(ref[..., :3], mask), blok(d[..., :3], mask)
    return dict(ad=asil, psnr=ps, psnr_a=pa, ssim=ss, blok=bd, blok0=bo, bant=bant(ref[..., :3], d[..., :3], mask), w=ref.shape[1], h=ref.shape[0], zo=zor['gri'])

def kirpik(r, yol):
    """en büyük hatalı 256x256 pencere: yan yana (asıl | çözülmüş | hata x4), 1:1"""
    zo, zd = r['zo']; e = np.abs(zo - zd).mean(2)
    S = 256; h, w = e.shape
    if h < S or w < S: S = min(h, w)
    ii = uniform_filter(e, S, mode='constant')
    y, x = np.unravel_index(np.argmax(ii[S // 2:h - S // 2 + 1, S // 2:w - S // 2 + 1]), (h - S + 1, w - S + 1))
    k = lambda z: z[y:y + S, x:x + S]
    sag = np.clip(k(e) * 4, 0, 255); sag = np.stack([sag] * 3, 2)
    Image.fromarray(np.concatenate([k(zo), k(zd), sag], 1).clip(0, 255).astype(np.uint8)).save(yol, quality=90)

def main():
    args = sys.argv[1:]
    sinir = int(args[args.index('--sinir') + 1]) if '--sinir' in args else 0
    yaz = args[args.index('--yaz') + 1] if '--yaz' in args else None
    ktx, tek = tablolar(); tab = kirp_tablosu()
    liste = sorted({**ktx, **tek}.items())
    if '--ad' in args: ap = args[args.index('--ad') + 1].split(','); liste = [x for x in liste if any(a in x[0] for a in ap)]
    if sinir: liste = liste[::max(1, len(liste) // sinir)][:sinir]
    p = coz_acik(); sonuc = []
    for i, (asil, k) in enumerate(liste):
        try: r = olc(asil, k, tab, p)
        except Exception as e: r = None; print('HATA', asil, e)
        if r: sonuc.append(r)
        if i % 100 == 0: print(i, '/', len(liste), flush=True)
    p.stdin.close()
    print(f'{len(sonuc)} sayfa ölçüldü ({len(ktx)} anim + {len(tek)} tek)')
    ps = np.array([r['psnr'] for r in sonuc]); ss = np.array([r['ssim'] for r in sonuc])
    print(f'PSNR  ort {ps.mean():.1f} min {ps.min():.1f} medyan {np.median(ps):.1f} dB | SSIM ort {ss.mean():.4f} min {ss.min():.4f}')
    sira = sorted(sonuc, key=lambda r: (r['psnr'] - 80 * (1 - r['ssim'])))
    print('EN KÖTÜ 10 (PSNR dB, SSIM, blok izi [asıl], bant):')
    for r in sira[:10]: print(f"  {r['ad']:55s} {r['psnr']:5.1f} {r['ssim']:.4f} blok {r['blok']:.2f} [{r['blok0']:.2f}] bant {r['bant']:.3f} {r['w']}x{r['h']}")
    asan = [r for r in sonuc if r['psnr'] < E_PSNR or r['ssim'] < E_SSIM or (r['blok'] > E_BLOK and r['blok'] - r['blok0'] > 0.08) or r['bant'] > E_BANT]
    print(f'EŞİK AŞAN: {len(asan)}')
    for r in asan[:40]: print('  ', r['ad'], round(r['psnr'], 1), round(r['ssim'], 4), 'blok', round(r['blok'], 2), 'bant', round(r['bant'], 3))
    if yaz:
        os.makedirs(yaz, exist_ok=True)
        for r in asan[:8]: kirpik(r, os.path.join(yaz, 'ktx_esik_%s.jpg' % os.path.basename(r['ad']).replace('.webp', '')))
        for n, r in enumerate(sira[:10]): kirpik(r, os.path.join(yaz, 'ktx_en_kotu_%02d_%s.jpg' % (n + 1, os.path.basename(r['ad']).replace('.webp', ''))))
        json.dump([{k: (v if isinstance(v, (str, int)) else float(v)) for k, v in r.items() if k != 'zo'} for r in sira], open(os.path.join(yaz, 'ktx_olcum.json'), 'w'), ensure_ascii=False)
    sys.exit(1 if asan else 0)
if __name__ == '__main__': main()
