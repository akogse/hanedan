import cv2, numpy as np, sys
def kareler(p, ks=None):
    c = cv2.VideoCapture(p); L = []
    while True:
        ok, f = c.read()
        if not ok: break
        L.append(f)
    return L
if __name__ == '__main__':
    H = '../kizilay_ham_n156/kizilay_gelen/'
    for n in ['kizilay_hale', 'kizilay_isabet']:
        L = kareler(H + n + '.mp4')
        print(n, len(L), L[0].shape)
        print(' ilk-son fark', int(np.abs(L[0].astype(int) - L[-1].astype(int)).sum()), ' mean', np.abs(L[0].astype(int) - L[-1].astype(int)).mean())
        for i in (0, 1, 2, 3, 4, 5, 8, 15, len(L) // 2, len(L) - 1):
            f = L[i]; g = f.astype(int).max(2)
            m = g > 40
            ys, xs = np.nonzero(m)
            print(' kare', i, 'ort', round(float(f.mean()), 1), 'maks', int(f.max()), 'parlak alan', int(m.sum()), 'bbox', (xs.min(), ys.min(), xs.max(), ys.max()) if m.any() else None, 'ort renk BGR', f[m].mean(0).round(0) if m.any() else None)
