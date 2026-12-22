# N186: N179 kapı-yol ölçümünün KALE VARYANTLARI ayağı. Ankraj (köprü ayağı) ve kapı noktası kale_buyuk için ölçüldü (yuvalar.json kale_buyuk/kale_kizilay);
# oyun hava/hasara göre kale_buyuk_{gece,kis,firtina,hasar,hasar_hafif} ve kale_kizilay dokularını kullanır. Bu araç her varyantın dokusunu temel (kale_buyuk) ile karşılaştırır:
# boyut/oran, alfa sınır kutusu, ve görsel kayma (phaseCorrelate, kale_buyuk'a göre) -> köprü ayağı/kapı kayması BİRİM (G=540 en kötü). Ölçüt <=12 birim. SADECE PIL+numpy+cv2 (tarayıcısız).
# Kullanım: python -E araclar/n186_kale_varyant.py [--yaz]   (--yaz: notlar/inceleme/kale_yol.md bölümü + araclar/n186_kale_varyant.json)
import json, os, sys
import numpy as np, cv2
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YUV = json.load(open(os.path.join(KOK, 'araclar', 'yuvalar.json'), encoding='utf-8'))
G = 540; TAVAN = 12.0
VARYANT = ['kale_buyuk', 'kale_buyuk_gece', 'kale_buyuk_kis', 'kale_buyuk_firtina', 'kale_buyuk_hasar', 'kale_buyuk_hasar_hafif', 'kozmetik/kale_kizilay']
def yukle(ad):
    im = Image.open(os.path.join(KOK, 'assets', ad + '.webp')).convert('RGBA'); return im
def olc():
    taban = yukle('kale_buyuk'); N = 512; out = {}
    def hazir(im):
        r = im.resize((N, N), Image.LANCZOS); a = np.asarray(r).astype(np.float32); al = a[..., 3] / 255.0
        g = cv2.GaussianBlur(a[..., :3].mean(2) * al, (0, 0), 1.2); return g, al
    gt, at = hazir(taban)
    for v in VARYANT:
        im = yukle(v); g, al = hazir(im); ys, xs = np.nonzero(al > 0.1)
        kutu = [round(float(v), 3) for v in (xs.min() / N, ys.min() / N, (xs.max() + 1) / N, (ys.max() + 1) / N)]
        (dx, dy), _ = cv2.phaseCorrelate(at.astype(np.float32), al.astype(np.float32))   # alfa maskesi: kenar/renk değişiminden bağımsız
        (gx, gy), resp = cv2.phaseCorrelate(gt, g)
        kn = np.abs(np.array([kutu[0], kutu[2], kutu[3]]) - np.array([out['kale_buyuk']['kutu'][i] for i in (0, 2, 3)])).max() * G if out else 0.0   # ayak/kapı için yan+alt kenar; üst kenar (duman/enkaz) ankrajı etkilemez, ayrı yazılır
        out[v] = dict(boyut=list(im.size), oran=round(im.size[0] / im.size[1], 4), kutu=kutu, alfa_kayma_birim=round(float(np.hypot(dx, dy)) / N * G, 1), gorsel_kayma_birim=round(float(np.hypot(gx, gy)) / N * G, 1),
                      kutu_fark_birim=round(float(kn), 1), ust_fark_birim=round(float(abs(kutu[1] - (out['kale_buyuk']['kutu'][1] if out else kutu[1])) * G), 1), eslesme=round(float(resp), 2), yuvalar_kaydi=('kale_kizilay' if 'kizilay' in v else 'kale_buyuk'))
    return out
def kontrol(o):
    b = []
    for v, r in o.items():
        if v == 'kale_buyuk': continue
        if abs(r['oran'] - 1.0) > 0.02 and v != 'kozmetik/kale_kizilay': b.append(f'{v}: oran {r["oran"]} (kare değil: ayak/kapı kesirleri kayar)')
        if 'kizilay' in v: continue   # Kızıl Ay ayrı yuvalar.json girdisiyle (N179 ölçüldü); farklı sanat, kayma anlamsız
        if max(r['alfa_kayma_birim'], r['gorsel_kayma_birim'], r['kutu_fark_birim']) > TAVAN: b.append(f'{v}: kale_buyuk\'a göre kayma {max(r["alfa_kayma_birim"], r["gorsel_kayma_birim"], r["kutu_fark_birim"])} > {TAVAN:g} birim (ayak/kapı kesirleri düzeltilmeli)')
    return b
def md(o):
    L = ['', '## N186: kale VARYANTLARI için kapı-yol (ayak/kapı kayması)', '',
         f'`python -E araclar/n186_kale_varyant.py --yaz`. Oyunun kullandığı kale dokuları: hava (`kale_buyuk_gece/kis/firtina`), hasar (`_hasar`, `_hasar_hafif`) ve Kızıl Ay (`kale_kizilay`). Ankraj ve kapı kesirleri (`yuvalar.json`) kale_buyuk ve kale_kizilay için ölçüldü; varyantlar için ÖLÇÜM yoktu. Burada her varyant kale_buyuk\'a göre görsel olarak hizalanır (alfa maskesi ve parlaklık faz korelasyonu, 512 px) ve kayma G={G} birimde yazılır; ölçüt <= {TAVAN:g} birim (aynı ayak/kapı kesirleri geçerli kalır, ankraj aynı).', '',
         '| doku | boyut | alfa kutusu (x0,y0,x1,y1) | alfa kayması (birim) | görsel kayma (birim) | yan+alt kutu farkı (birim) | üst kenar farkı (birim, bilgi) | yuvalar.json girdisi | sonuç |', '|---|---|---|---|---|---|---|---|---|']
    for v, r in o.items():
        mx = max(r['alfa_kayma_birim'], r['gorsel_kayma_birim'], r['kutu_fark_birim'])
        sonuc = 'temel' if v == 'kale_buyuk' else ('ayrı girdi (N179 ölçtü)' if 'kizilay' in v else ('<=12 TAMAM' if mx <= TAVAN else f'{mx} > 12 SAPMA'))
        L.append(f"| {v} | {r['boyut'][0]}x{r['boyut'][1]} | {r['kutu']} | {r['alfa_kayma_birim']} | {r['gorsel_kayma_birim']} | {r['kutu_fark_birim']} | {r['ust_fark_birim']} | {r['yuvalar_kaydi']} | {sonuc} |")
    b = kontrol(o)
    L += ['', 'Sapma: ' + ('YOK (tüm hava/hasar varyantları temelle <=12 birimde: aynı ankraj ve kapı kesirleri geçerli).' if not b else '; '.join(b)),
          'Hasarlı kale: `castleCracks` çatlakları kod grafiğidir (dokuya bağlı değil); köprü ayağı değişmez. Sınır: ölçü görsel hizalamadır; kapı eşiğinin PİKSEL-gözle yeri 1:1 kırpıkla (n179_kale_yol.py --kirpik) ayrıca doğrulanır (bu turda varyant başına kırpık alınmadı: KALAN).', '']
    return '\n'.join(L)
if __name__ == '__main__':
    o = olc(); print(json.dumps(o, ensure_ascii=False, indent=1)); b = kontrol(o); print('bulgu:', b)
    if '--yaz' in sys.argv:
        json.dump(o, open(os.path.join(KOK, 'araclar', 'n186_kale_varyant.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        p = os.path.join(KOK, 'notlar', 'inceleme', 'kale_yol.md'); t = open(p, encoding='utf-8').read(); i = t.find('\n## N186: kale VARYANTLARI')
        if i >= 0: t = t[:i]
        open(p, 'w', encoding='utf-8').write(t.rstrip('\n') + '\n' + md(o))
    sys.exit(1 if b else 0)
