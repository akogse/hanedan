# N334: plaka zemin skoru: acik/gri 'kemik-kaya' piksel orani + yuksek doku (elips x1.35). python -X utf8 -E araclar/n334_zemin.py <stage_key> "x,y;..."
import sys, os, cv2, numpy as np
from PIL import Image
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def yukle(key, asset=None):
    I = np.array(Image.open(os.path.join(KO, 'assets', (asset or 'tablo_%s' % key) + '.webp')).convert('RGB').resize((1536, 1024)))
    return I, cv2.cvtColor(I, cv2.COLOR_RGB2HSV), cv2.cvtColor(I, cv2.COLOR_RGB2GRAY)
def skor(I, hsv, g, x, y, esik=None):
    cx, cy = x * 2 / 3, (y + 22 + 240) * 2 / 3; m = np.zeros(g.shape, np.uint8); cv2.ellipse(m, (int(cx), int(cy)), (int(46 * 1.35), int(24 * 1.6)), 0, 0, 360, 1, -1)
    if m.sum() == 0: return 1.0, 1.0
    sel = m > 0; V = hsv[..., 2][sel].astype(float); S = hsv[..., 1][sel].astype(float)
    acik = float(((V > 120) & (S < 95)).mean()); gx = cv2.Sobel(g, cv2.CV_32F, 1, 0); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1); doku = float((np.hypot(gx, gy)[sel] > 90).mean())
    Hh = hsv[..., 0][sel].astype(float); lav = float((((Hh < 22) | (Hh > 172)) & (S > 140) & (V > 150)).mean())
    return (acik, doku, lav) if os.environ.get('N334_LAV') else (acik, doku)
if __name__ == '__main__':
    I, hsv, g = yukle(sys.argv[1], sys.argv[3] if len(sys.argv) > 3 else None)
    for s in sys.argv[2].split(';'):
        x, y = map(float, s.split(',')); print(s, 'acik %.2f doku %.2f' % skor(I, hsv, g, x, y))
