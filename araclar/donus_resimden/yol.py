import cv2, numpy as np, json, sys
from scipy.ndimage import gaussian_filter1d
from scipy.interpolate import splprep, splev
W = {
 '01': {'ust': [(0,685),(150,690),(300,690),(450,688),(540,668),(610,620),(640,550),(645,470),(665,400),(710,345),(770,320),(830,320),(880,370),(900,440),(885,520),(895,590),(940,650),(1000,683),(1060,680),(1120,655),(1165,615),(1195,580)],
        'k1': [(0,312),(120,292),(250,266),(400,252),(560,250),(680,246),(750,265),(800,300),(830,320),(880,370),(900,440),(885,520),(895,590),(940,650),(1000,683),(1060,680),(1120,655),(1165,615),(1195,580)]},
 '02': {'ust': [(0,690),(120,705),(250,715),(390,715),(480,720),(560,690),(610,640),(640,570),(700,530),(780,500),(830,450),(850,380),(880,340),(930,320),(990,320),(1040,350),(1050,420),(1040,480),(1075,535),(1130,550),(1190,525),(1230,500)],
        'sol': [(0,545),(80,560),(160,600),(260,660),(340,700),(390,715)]},
 '03': {'ust': [(0,232),(120,255),(300,280),(500,285),(680,288),(760,310),(795,350),(760,420),(660,460),(500,470),(330,490),(220,540),(170,600),(190,680),(260,740),(400,765),(600,770),(800,772),(950,772),(1090,770),(1160,770)],
        'bati': [(0,350),(60,368),(115,410),(125,470),(70,530),(55,600),(95,680),(180,730),(260,755),(400,765)]},
 '13': {'ust': [(0,235),(140,250),(300,258),(430,270),(490,330),(530,410),(560,480),(640,530),(740,560),(780,620),(790,700),(830,775)],
        'alt': [(0,790),(150,790),(300,780),(500,772),(700,775),(830,775),(900,765),(960,720),(990,640),(1010,570),(1080,520),(1150,490),(1195,470)]},
}
# 13: ust kolu alt kola birlesir; ust kol bitisini alt kolun devamina bagla
W['10'] = {'ust': [(0,262),(100,262),(190,300),(270,370),(350,392),(430,360),(520,330),(620,312),(720,314),(800,350),(860,420),(900,490),(950,555),(1010,590),(1090,598),(1150,580),(1190,555)],
        'alt': [(0,398),(120,405),(210,430),(260,490),(290,560),(330,615),(400,640),(480,625),(540,585),(580,520),(620,460),(690,380),(760,330),(800,350),(860,420),(900,490),(950,555),(1010,590),(1090,598),(1150,580),(1190,555)]}
W['13']['ust'] += W['13']['alt'][7:]
def yoldan(img, pts):
    P = np.array(pts, np.float64)
    tck, u = splprep([P[:,0], P[:,1]], s=len(P)*40, k=3)
    L = np.sum(np.hypot(*np.diff(P, axis=0).T)); n = int(L/4)
    x, y = splev(np.linspace(0,1,n), tck); C = np.stack([x,y],1)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    ix = np.clip(C.astype(int),[0,0],[img.shape[1]-1,img.shape[0]-1])
    ref = np.median(lab[ix[:,1], ix[:,0]], axis=0)
    d = np.linalg.norm(lab - ref, axis=2)
    dd = d[ix[:,1], ix[:,0]]; thr = max(14, np.percentile(dd, 80) * 1.15)
    m = (d < thr).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3,3),np.uint8))
    T = np.gradient(C, axis=0); T /= np.maximum(np.hypot(T[:,0],T[:,1])[:,None],1e-6); N = np.stack([-T[:,1],T[:,0]],1)
    off = np.zeros(n); ok = np.zeros(n, bool); sw = 38
    for i in range(n):
        ts = np.arange(-sw, sw+1)
        pp = C[i] + N[i]*ts[:,None]
        px = np.clip(pp[:,0].round().astype(int),0,img.shape[1]-1); py = np.clip(pp[:,1].round().astype(int),0,img.shape[0]-1)
        v = m[py, px] > 0
        # merkeze en yakin kosu
        runs = []; s = None
        for k, b in enumerate(v):
            if b and s is None: s = k
            if (not b or k == len(v)-1) and s is not None:
                e = k-1 if not b else k; runs.append((s,e)); s = None
        runs = [(a,b) for a,b in runs if b-a >= 18]
        if runs:
            a,b = min(runs, key=lambda r: abs((r[0]+r[1])/2 - sw)); off[i] = (a+b)/2 - sw; ok[i] = True
    idx = np.arange(n)
    if ok.sum() > 5:
        off2 = np.interp(idx, idx[ok], off[ok])
        from scipy.ndimage import median_filter
        off2 = gaussian_filter1d(median_filter(off2, 9, mode='nearest'), 6)
    else: off2 = off
    Q = C + N*off2[:,None]
    return Q, float(ok.mean()), float(np.abs(off2).mean()), float(np.abs(off2).max())
if __name__ == '__main__':
    n = sys.argv[1]; img = cv2.imread('harita%s_donus.png' % n); out = {}; vis = img.copy()
    for k, pts in W[n].items():
        Q, cov, mo, mx = yoldan(img, pts); out[k] = Q.tolist(); print(n, k, 'kapsama %.2f ort_sapma %.1f azami %.1f' % (cov, mo, mx))
        cv2.polylines(vis, [Q.astype(np.int32)], False, (0,0,255) if k in('ust',) else (0,255,255), 2)
    json.dump(out, open('yol_%s.json' % n, 'w')); cv2.imwrite('yolov_%s.png' % n, vis)
