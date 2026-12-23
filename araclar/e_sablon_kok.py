"""E sablon KOK KONTROL (N282): sablonun ortasindaki resim (genislesme.json img = oyundaki asset) ile gelen/ icindeki SON ONAYLI resim SIFT eslemesi ASSERT.
Esik: inlier/eslesme >= %90, olcek 1+-0.02, donme <0.1 derece, dikey kayma 0 (tam) veya ~103 (21:9 kirpik). Basarisizsa e_paketi_v2.uret ZIP uretmez.
Kullanim: python -X utf8 -E araclar/e_sablon_kok.py [anahtar...]  -> notlar/inceleme/e_paketi_v2/e_sablon_kok.md (+ .json)"""
import os, sys, re, json, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resim_genislet_hizala import esle
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GELEN = os.environ.get('GELEN', os.path.join(KOK, 'notlar', 'inceleme', 'paket11', 'gelen'))
ESIK = 0.90
def adaylar(key):
    m = re.match(r'stage(\d+)_(tam|donus)$', key)
    if not m: return []
    b = 'harita%02d_%s' % (int(m.group(1)), m.group(2)); r = []
    for f in glob.glob(os.path.join(GELEN, b + '*.png')):
        n = os.path.basename(f)[:-4]
        if n == b: r.append((1, f))
        else:
            v = re.fullmatch(re.escape(b) + r'_v(\d+)', n)
            if v: r.append((int(v.group(1)), f))
    return sorted(r)
def yukle_asset(js):
    I = Image.open(os.path.join(KOK, 'assets', js['img'] + '.webp')).convert('RGB')
    if I.width >= 2400: I = I.resize((I.width // 2, I.height // 2), Image.LANCZOS)
    return np.array(I)
def esle_rapor(A, C):
    M, nes, inl = esle(C, A, 'sift'); s = float(np.hypot(M[0, 0], M[1, 0])); ang = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    W = cv2.warpAffine(A, M, (C.shape[1], C.shape[0]), flags=cv2.INTER_LANCZOS4)
    mask = cv2.warpAffine(np.ones(A.shape[:2], np.uint8), M, (C.shape[1], C.shape[0]), flags=cv2.INTER_NEAREST).astype(bool)
    mask = cv2.erode(mask.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
    fark = float(np.abs(W[mask].astype(int) - C[mask].astype(int)).mean()) if mask.any() else -1
    return dict(eslesme=nes, inlier=inl, oran=round(inl / nes, 3), olcek=round(s, 4), donme=round(ang, 3), kayma=[round(float(M[0, 2]), 1), round(float(M[1, 2]), 1)], piksel_fark=round(fark, 2))
def kontrol(key, img=None):
    p = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'); js = json.load(open(p, encoding='utf-8'))
    if img: js = dict(js, img=img)
    A = yukle_asset(js); ad = adaylar(key)
    if key in ('stage1_tam', 'stage12_donus'):   # sablon ortasi = onayli E v1 genis resim (gelen/ kokunde haritaNN_x_genis.png)
        b = 'harita%02d_%s_genis.png' % (int(re.match(r'stage(\d+)', key).group(1)), key.split('_')[1]); f = os.path.join(GELEN, b)
        if os.path.exists(f): ad = [(1, f)]
    if not ad: return dict(anahtar=key, ok=None, neden='KAYNAK YOK: gelen/ icinde onayli resim yok; TABLO asset onayli kabul edildi (kok dogrulanamaz)', img=js['img'])
    sonuc = []
    for v, f in ad:
        r = esle_rapor(A, np.array(Image.open(f).convert('RGB'))); r['dosya'] = os.path.basename(f); r['surum'] = v; sonuc.append(r)
    son_hw = Image.open(ad[-1][1]).size[::-1]; son = sonuc[-1]; kirpik = abs(son['kayma'][1] - 103) < 4 and A.shape[0] < 900
    buyuk = A.shape[0] > son_hw[0] + 6 or A.shape[1] > son_hw[1] + 6   # asset onayli resimden buyuk
    ok = (not buyuk) and son['oran'] >= ESIK and abs(son['olcek'] - 1) <= 0.02 and abs(son['donme']) < 0.1 and (abs(son['kayma'][1]) < 4 or kirpik) and abs(son['kayma'][0]) < 4
    return dict(anahtar=key, img=js['img'], asset_px=list(A.shape[1::-1]), son_onayli=son['dosya'], ok=bool(ok), kirpik_21_9=bool(kirpik), son=son, hepsi=sonuc, **(dict(neden='sablon ortasi onayli resimden BUYUK (eski E genis doku %dx%d, onayli icinde kayma %s): orta eski E v1 icerigi' % (A.shape[1], A.shape[0], son['kayma'])) if buyuk else {}))
def ASSERT(key, img=None):
    r = kontrol(key, img)
    if r['ok'] is None: print('UYARI', key, r['neden']); return r
    if not r['ok']: raise SystemExit('E SABLON KOK KONTROL BASARISIZ %s: ortadaki resim (%s) son onayli %s ile eslesmiyor: %s' % (key, r.get('img'), r.get('son_onayli'), json.dumps(r.get('son') or r.get('neden'))))
    return r
if __name__ == '__main__':
    ks = sys.argv[1:] or sorted(d for d in os.listdir(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2')) if os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', d, 'genislesme.json')))
    R = []
    for k in ks:
        try: R.append(kontrol(k))
        except SystemExit as e: R.append(dict(anahtar=k, ok=False, neden=str(e)))
        r = R[-1]; print(k, 'ATLA' if r['ok'] is None else ('OK' if r['ok'] else 'RED'), (r.get('son') or {}).get('oran'), r.get('neden', ''), flush=True)
    d = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2'); json.dump(R, open(os.path.join(d, 'e_sablon_kok.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = ['# E sablon kok kontrol (N282): sablon ortasi <-> gelen/ son onayli resim (SIFT, esik inlier/eslesme >= %90, olcek 1+-0.02)', '', '| harita | sablon ortasi (asset) | son onayli (gelen/) | eslesme | inlier | oran | olcek | kayma (x,y) | piksel fark | sonuc |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in R:
        s = r.get('son') or {}; L.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (r['anahtar'], r.get('img', ''), r.get('son_onayli', '-'), s.get('eslesme', '-'), s.get('inlier', '-'), s.get('oran', '-'), s.get('olcek', '-'), s.get('kayma', '-'), s.get('piksel_fark', '-'), ('ATLA ' + r.get('neden', '') if r['ok'] is None else ('OK' if r['ok'] else 'RED ' + r.get('neden', ''))) + (' (21:9 kirpik)' if r.get('kirpik_21_9') else '')))
    L += ['', 'Tum surumler (bilgi): her haritada gelen/ icindeki haritaNN_x.png, _v2, _v3 icin ayri eslesme `e_sablon_kok.json` icinde.']
    open(os.path.join(d, 'e_sablon_kok.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
