import numpy as np, cv2, random
random.seed(3); np.random.seed(3)
im=cv2.imread('teslim/tek/h10d/1_resim.png'); g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(float)
hp=np.abs(g-cv2.GaussianBlur(g,(0,0),3))
B=36; O=8
# kaynak havuzu: temiz kar bloklari (koyu iplik/tas yok, kenar enerjisi dusuk, mavimsi)
pool=[]; blue=im[...,0].astype(float)-im[...,2]; cand=[]
for y in range(200,900,6):
    for x in range(30,1300,6):
        w=g[y:y+B,x:x+B]
        if w.mean()>150 and w.min()>95 and blue[y:y+B,x:x+B].mean()>26 and np.percentile(blue[y:y+B,x:x+B],4)>6: cand.append((hp[y:y+B,x:x+B].mean(),x,y))
cand.sort(); pool=[(x,y) for _,x,y in cand[:400]]
print('havuz',len(pool))
def quilt(out,x0,y0,w,h,mask):
    # out: goruntu (float), mask: bool (h,w) doldurulacak yer; blok blok doldur (soldan sagdan, ustten alta)
    for by in range(y0,y0+h,B-O):
        for bx in range(x0,x0+w,B-O):
            if not mask[by-y0:by-y0+B,bx-x0:bx-x0+B].any(): continue
            tgt=out[by:by+B,bx:bx+B]
            best=None
            for (sx,sy) in random.sample(pool,min(300,len(pool))):
                s=im[sy:sy+B,sx:sx+B].astype(float); e=0
                if bx>x0: e+=((s[:,:O]-tgt[:,:O])**2).mean()
                if by>y0: e+=((s[:O]-tgt[:O])**2).mean()
                if best is None or e<best[0]: best=(e,s)
            s=best[1]; a=np.ones((B,B),np.float32)
            if bx>x0: a[:,:O]*=np.linspace(0,1,O)[None,:]
            if by>y0: a[:O]*=np.linspace(0,1,O)[:,None]
            a=a[...,None]; out[by:by+B,bx:bx+B]=tgt*(1-a)+s*a

import json
_y=json.load(open('../yd/yol_h10d.json'))
ROAD=np.zeros(im.shape[:2],np.uint8)
for P in _y['paths']:
    pts=np.array([[(a+687.4)/2.395,(b+698)/2.395] for a,b in P],np.int32); cv2.polylines(ROAD,[pts],False,255,10)
