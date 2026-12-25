# N387: harita_denetim mandalini asan bulgularin (ayna, dokusuz, yapistirma) yakin kareleri tek sayfada.
# Kullanim: python araclar/harita_denetim_kareler.py <cikti.jpg>   (kare = o olcutun yol boyunca EN KOTU penceresi)
import sys, os, json
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_denetim as H

B = 1536  # olcum olcegi; kareler 3072'den kesilir

def en_kotu(d, kod):
    a = H.yukle(d['img'], B); g = a.mean(2); cz = H.yol_cizgisi(d, B)
    pts = []
    for c in cz:   # _ac ile ayni satir sirasi: yol boyunca 1 px adim
        P = np.array(c, np.float32)
        if len(P) < 3: continue
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; ss = np.arange(0, s[-1], 1.0)
        pts.append(np.stack([np.interp(ss, s, P[:, 0]), np.interp(ss, s, P[:, 1])], 1))
    pts = np.concatenate(pts)
    olcek = (3.2, 6.4) if kod == 'yapistirma' else (.8, 1.6)
    M = H._ac(H._dog(g, *olcek), cz); t = np.arange(-70, 71); ri = np.abs(t) <= 14; gi = np.abs(t) >= 45
    yuksek = kod == 'yapistirma' and H.doku_uyum(d)[2] > H.ESIK['uyum_ust']
    en = None
    for i in range(0, len(M) - 80, 10):
        r = M[i:i + 80][:, ri]; q = M[i:i + 80][:, gi]; r = r[~np.isnan(r)]; q = q[~np.isnan(q)]
        x, y = pts[min(i + 40, len(pts) - 1)]
        if len(r) < 500 or len(q) < 500 or not (60 < x < B - 60 and 60 < y < B * 2 / 3 - 60): continue
        v = float(np.sqrt(np.mean(r ** 2)) / (np.sqrt(np.mean(q ** 2)) + 1e-3))
        if en is None or (v > en[0] if yuksek else v < en[0]): en = (v, x, y)
    return en[1], en[2]

def kare(d, x, y, etiket, w=600, h=390):
    im = Image.fromarray(H.yukle(d['img'], 2 * B).astype(np.uint8))
    X = int(min(max(2 * x - w // 2, 0), im.width - w)); Y = int(min(max(2 * y - h // 2, 0), im.height - h))
    c = im.crop((X, Y, X + w, Y + h)).resize((400, 260), Image.LANCZOS); dr = ImageDraw.Draw(c)
    dr.rectangle([0, 0, 400, 13], fill=(0, 0, 0)); dr.text((3, 1), etiket, fill=(255, 255, 0)); return c

def main():
    olc = json.load(open(H.OLCUM, encoding='utf-8'))['sonuc']; V = H.veri(); hucre = []; no = 0
    for kod in ('ayna', 'dokusuz', 'yapistirma'):
        for k, r in olc.items():
            if kod not in H.bulgular(r): continue
            no += 1; d = V[k]; ad = k[7:]
            if kod == 'ayna':   # sahne olcusu: tum resim
                c = Image.fromarray(H.yukle(d['img'], 400).astype(np.uint8)).resize((390, 260), Image.LANCZOS); dr = ImageDraw.Draw(c)
                yon, eksen = r['ayna_yer'][0], r['ayna_yer'][1]
                if r['ayna'] >= H.ESIK['ayna'] and yon == 0: dr.line([(eksen * 390 // 768, 0), (eksen * 390 // 768, 260)], fill=(255, 0, 255), width=1)
                t = Image.new('RGB', (400, 260)); t.paste(c, (0, 0)); dr = ImageDraw.Draw(t)
                dr.rectangle([0, 0, 400, 13], fill=(0, 0, 0)); dr.text((3, 1), f"{no} {ad} ayna={r['ayna']} tekrar={r['tekrar_ayna']} sim={r['simetri']}", fill=(255, 255, 0)); hucre.append(t)
            else:
                x, y = en_kotu(d, kod)
                hucre.append(kare(d, x, y, f"{no} {ad} {kod} " + (f"dok={r['dokusuz']}" if kod == 'dokusuz' else f"uyum={r['uyum'][2]}")))
    S = 6; s = Image.new('RGB', (S * 400 + S, ((len(hucre) + S - 1) // S) * 261), (255, 255, 255))
    for i, c in enumerate(hucre): s.paste(c, ((i % S) * 401, (i // S) * 261))
    s.save(sys.argv[1], quality=90); print(len(hucre), s.size)

if __name__ == '__main__': main()
