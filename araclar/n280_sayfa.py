# N280: kule yerleri sayfasi (B+ 844x390 gorunum, yol kapsama isisi, yuva kapsama %, kirmizi gereksiz, yesil eksik). python -X utf8 -E araclar/n280_sayfa.py harita...   (anahtar: stage2_tam ...)
import os, sys, json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
import e_paketi_uret as E, bplus_model as M, duzeltme2_genel as D, harita_paket_f78 as H
KOK = E.KOK; MENZIL = 300; ZD, ZE = 1.0, 0.16; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'n280')
FONT = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 22); FB = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 24)
def gorunum(T, key, spots, castle):
    v = M.veri(T, 'harita_' + key); tb = v['tb']; gx = 0.0
    r = M.acilis(tb, spots, castle, v['alan'], 1080.0 * 844 / 390, 1080.0, 0.0)
    z0 = r['z0']; a = min(q[1] + 22 - M.HEAD for q in spots); b = max(q[1] + 22 + M.PH for q in spots); W, Hh = 1080.0 * 844 / 390, 1080.0
    cy = (a + b) / 2 + (M.MA - M.MU) / 2 / z0 if (b - a) * z0 <= Hh - M.MU - M.MA + 1 else b - (Hh - M.MA) / z0 + Hh / 2 / z0
    return z0, cy
def sayfa(key, sahne=''):
    T = E.tablo(); tb = T['harita_' + key]; v = M.veri(T, 'harita_' + key); spots = v['spots']; castle = v['castle']
    src = os.path.join(KOK, 'assets', tb['img'] + '.webp')
    if not os.path.exists(src): print(key, 'resim yok'); return
    I = Image.open(src).convert('RGB'); Wi = I.size[0] // 2; k, Gx, Gy, Gw, s = D.geom(tb, Wi); Wb = I.size[0]; Hb = I.size[1]
    z0, cy = gorunum(T, key, spots, castle); W, Hh = 1080.0 * 844 / 390, 1080.0
    vl = M.RE_ / 2 - W / 2 / z0; vt = cy - Hh / 2 / z0; vw = W / z0; vh = Hh / z0
    sc = I.size[0] / Gw   # 2x doku px / dunya
    x0, y0 = (vl - Gx) * sc, (vt - Gy) * sc; ow, oh = 1688, 780; f = ow / (vw * sc)
    M_ = np.array([[f, 0, -x0 * f], [0, f, -y0 * f]], np.float32); im = cv2.warpAffine(cv2.cvtColor(np.asarray(I), cv2.COLOR_RGB2BGR), M_, (ow, oh), flags=cv2.INTER_AREA, borderValue=(20, 20, 20))
    u = ow / vw; P = lambda p: (int((p[0] - vl) * u), int((p[1] - vt) * u))
    yol = [D.sik(c) for c in D.yollar(tb['t'])]; sp = np.array(spots, float)
    cnt = []; tot = sum(len(y) for y in yol)
    for y in yol: cnt.append(np.array([int(np.sum(np.hypot(sp[:, 0] - p[0], (sp[:, 1] - p[1]) * 1.15) <= MENZIL)) for p in y]))
    renk = lambda c: (60, 60, 230) if c == 0 else (40, 160, 255) if c == 1 else (60, 230, 230) if c == 2 else (80, 220, 80)
    ov = im.copy()
    for y, c in zip(yol, cnt):
        for i in range(len(y) - 1): cv2.line(ov, P(y[i]), P(y[i + 1]), renk(int(c[i])), 9)
    im = cv2.addWeighted(ov, 0.75, im, 0.25, 0)
    cov = []
    for i, q in enumerate(spots):
        n = sum(int(np.sum(np.hypot(y[:, 0] - q[0], (y[:, 1] - q[1]) * 1.15) <= MENZIL)) for y in yol); cov.append(100.0 * n / max(1, tot))
    allc = np.concatenate(cnt) if cnt else np.array([0]); ally = np.concatenate(yol)
    # gereksiz: kapsama dusuk (<%12) ya da katkisi (yalniz onun kapsadigi nokta) ~0 ve kapsama <%25
    uniq = []
    for i, q in enumerate(spots):
        m = np.array([np.hypot(p[0] - q[0], (p[1] - q[1]) * 1.15) <= MENZIL for p in ally]); uniq.append(100.0 * float(np.sum(m & (allc <= 1))) / max(1, tot))
    kirmizi = []
    for i, q in enumerate(spots):
        m = np.array([np.hypot(p[0] - q[0], (p[1] - q[1]) * 1.15) <= MENZIL for p in ally]); yog = float(np.mean(allc[m] >= 4)) if m.any() else 0
        if cov[i] < 6 or yog > 0.8: kirmizi.append(i)
    # eksik: kapsami <=1 olan yol noktalarini en cok kazandiracak (yola 72-125 px-esdeger) zemin; imaj siniri icinde
    eks = []; cand = []
    sx_, sy_ = Gx + 120, Gy + 120; ex_, ey_ = Gx + Gw - 120, Gy + Wi * 0 + (I.size[1] / sc) - 120
    for xx in np.arange(sx_, ex_, 24):
        for yy in np.arange(sy_, ey_, 24):
            d = float(np.min(np.hypot(ally[:, 0] - xx, ally[:, 1] - yy)))
            if 70 <= d <= 130 and not any(H.yakin_mi(xx, yy, q[0], q[1]) for q in spots) and not (castle and abs(xx - castle[0]) < 250 and abs(yy - castle[1]) < 250):
                g = float(np.sum((np.hypot(ally[:, 0] - xx, (ally[:, 1] - yy) * 1.15) <= MENZIL) & (allc <= 1)))
                cand.append((g, xx, yy))
    arr = np.asarray(I); gry = cv2.cvtColor(arr, cv2.COLOR_RGB2GRAY); kenar = cv2.Canny(gry, 60, 140) > 0; lab = cv2.cvtColor(arr, cv2.COLOR_RGB2LAB).astype(float)
    def yama(xx, yy, rx_, ry_):
        a, b = int((xx - Gx) * sc), int((yy - Gy) * sc); rx, ry = int(rx_ * sc), int(ry_ * sc)
        if a - rx < 0 or b - ry < 0 or a + rx >= arr.shape[1] or b + ry >= arr.shape[0]: return None
        return lab[b - ry:b + ry, a - rx:a + rx].reshape(-1, 3), kenar[b - ry:b + ry, a - rx:a + rx]
    refs = []
    for q in spots:   # zemin referansi: plakalarin cevresindeki halka (plaka disi) medyan Lab
        r1 = yama(q[0], q[1] + 22, 210, 110); r2 = yama(q[0], q[1] + 22, 130, 70)
        if r1 is not None: refs.append(np.median(r1[0], 0))
    ref = np.median(np.array(refs), 0) if refs else np.array([128., 128., 128.]); sd = np.array([18., 10., 12.])
    def zemin(xx, yy):
        y_ = yama(xx, yy, 70, 40)
        if y_ is None: return 9.0, 9.0
        return float(np.abs((np.median(y_[0], 0) - ref) / sd).max()), float(y_[1].mean())
    if os.environ.get('N280_DEBUG'): print(key, 'ref', ref.round(), 'aday', [(round(a), round(b), tuple(round(v, 2) for v in zemin(a, b))) for g, a, b in cand[:6]])
    cand = [c for c in cand if vl - 40 <= c[1] <= vl + vw + 40 and vt - 40 <= c[2] <= vt + vh + 40 and (lambda z: z[0] <= ZD and z[1] <= ZE)(zemin(c[1], c[2]))]
    cand.sort(reverse=True); secili = []
    if os.environ.get('N280_DEBUG'): print(key, 'ZEMIN', [(round(a), round(b), tuple(round(v, 2) for v in zemin(a, b))) for g, a, b in cand[:8]])
    for g, xx, yy in cand:
        if g < 14: break
        if all(math.hypot(xx - a, yy - b) > 250 for _, a, b in secili): secili.append((g, xx, yy))
        if len(secili) >= 3: break
    ELE = json.load(open(os.path.join(OUT, 'yesil_ele.json'), encoding='utf-8')).get(key, []) if os.path.exists(os.path.join(OUT, 'yesil_ele.json')) else []
    secili = [c for i, c in enumerate(secili) if i not in ELE]
    for i, q in enumerate(spots):
        c = P((q[0], q[1] + 22)); col = (0, 0, 255) if i in kirmizi else (255, 255, 255)
        cv2.ellipse(im, c, (int(115 * u), int(53 * u)), 0, 0, 360, col, 4 if i in kirmizi else 2)
        cv2.putText(im, '%d%%' % round(cov[i]), (c[0] - 28, c[1] + 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 5); cv2.putText(im, '%d%%' % round(cov[i]), (c[0] - 28, c[1] + 8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        if i in kirmizi: cv2.line(im, (c[0] - 100, c[1] - 44), (c[0] - 70, c[1] - 24), (0, 0, 255), 6); cv2.line(im, (c[0] - 100, c[1] - 24), (c[0] - 70, c[1] - 44), (0, 0, 255), 6)
    for g, xx, yy in secili: c = P((xx, yy)); cv2.circle(im, c, int(70 * u), (0, 255, 0), 5); cv2.putText(im, '+%d' % round(100 * g / max(1, tot)), (c[0] - 22, c[1] + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    if castle: cv2.drawMarker(im, P(castle), (255, 160, 0), cv2.MARKER_DIAMOND, 30, 3)
    # sayfa: ust bant sahne okumasi
    pil = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)); import textwrap; sahne = [w for l in sahne for w in textwrap.wrap(l, 118)]; basl = Image.new('RGB', (ow, 50 + 26 * len(sahne) if sahne else 56), (24, 24, 28)); d = ImageDraw.Draw(basl)
    ort = 100.0 * float(np.mean(allc >= 1)); d.text((10, 8), f'{key}  |  yuva {len(spots)}  |  yol >=1 kule: %{ort:.0f}  |  >=2 kule: %{100*float(np.mean(allc>=2)):.0f}  |  kirmizi {len(kirmizi)}  yesil {len(secili)}  |  B+ 844x390 z={z0}', font=FB, fill=(255, 255, 255))
    if sahne:
        yy = 42
        for ln in sahne:
            d.text((10, yy), ln, font=FONT, fill=(230, 230, 200)); yy += 26
    page = Image.new('RGB', (ow, basl.size[1] + oh)); page.paste(basl, (0, 0)); page.paste(pil, (0, basl.size[1]))
    os.makedirs(OUT, exist_ok=True); page.save(os.path.join(OUT, key + '.jpg'), quality=82)
    veri = dict(harita=key, yuva=len(spots), yuva_kapsama_pct=[round(c, 1) for c in cov], yuva_essiz_pct=[round(c, 1) for c in uniq], kirmizi=[i + 1 for i in kirmizi], yesil=[dict(x=round(a), y=round(b), kazanc_pct=round(100 * g / max(1, tot), 1)) for g, a, b in secili], yol_ge1=round(ort, 1), yol_ge2=round(100 * float(np.mean(allc >= 2)), 1), menzil=MENZIL, z0=z0)
    json.dump(veri, open(os.path.join(OUT, key + '.hesap.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(key, veri['yol_ge1'], veri['yol_ge2'], 'kirmizi', veri['kirmizi'], 'yesil', veri['yesil'])
if __name__ == '__main__':
    sj = os.path.join(OUT, 'sahne.json'); S = json.load(open(sj, encoding='utf-8')) if os.path.exists(sj) else {}
    for k in sys.argv[1:]: sayfa(k, S.get(k, []))
