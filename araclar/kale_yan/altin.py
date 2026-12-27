"""Altin Kale (Kral Naibi) halleri: hava tonu ve hasar, ayni siluetli asil kalenin hallerinden oranla tasinir. python3 araclar/kale_yan/altin.py"""
import cv2,numpy as np,os,sys
from PIL import Image
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A=KOK+'/assets/'; KY=KOK+'/araclar/kale_yan/altin/'
def oku(p,n=None):
    i=Image.open(p).convert('RGBA'); i=i.resize((n,n),Image.LANCZOS) if n and i.width!=n else i; return np.array(i)[...,[2,1,0,3]].astype(np.float32)
def yaz(p,i): Image.fromarray(i.clip(0,255).astype(np.uint8)[...,[2,1,0,3]]).save(p,quality=92,method=6)
def isik(x): return cv2.GaussianBlur(x[...,0]*.114+x[...,1]*.587+x[...,2]*.299,(0,0),1.2)[...,None]
for on,asil,cik in (('altin_kale_on','kale_buyuk','kale_altinbuyuk'),('altin_kale_yan','kale_yan','kale_altinyan')):
    n=Image.open(A+asil+'.webp').width; au=oku(KY+on+'.webp',n); g=oku(A+asil+'.webp'); 
    for h in ('','_gece','_firtina','_kis'):
        if not os.path.exists(A+asil+h+'.webp'): continue
        b=au.copy()
        if h:
            t=oku(A+asil+h+'.webp',n); R=(cv2.GaussianBlur(t[...,:3]*t[...,3:]/255,(0,0),16)+8)/(cv2.GaussianBlur(g[...,:3]*g[...,3:]/255,(0,0),16)+8)
            sic=np.clip((au[...,2]-au[...,0]-120)/60,0,1)*np.clip((au[...,2]-225)/25,0,1); sic=cv2.GaussianBlur(sic,(0,0),2)[...,None]; b[...,:3]=au[...,:3]*(R*(1-sic)+np.maximum(R,.95)*sic)
        yaz(A+cik+h+'.webp',b)
        for q in ('_hasar_hafif','_hasar'):
            d=oku(A+asil+q+'.webp',n); f=cv2.GaussianBlur(np.abs(d[...,:3]-g[...,:3]).max(-1),(0,0),2.5); m=np.clip((f-16)/22,0,1)[...,None]
            ates=np.clip((d[...,2]-d[...,0]-95)/60,0,1)*np.clip((d[...,2]-170)/50,0,1)*np.clip((np.abs(d[...,:3]-g[...,:3]).max(-1)-30)/30,0,1); ates=cv2.GaussianBlur(ates,(0,0),1.5)[...,None]
            o=b.copy(); r=np.clip((isik(d)+6)/(isik(g)+6),.12,1.35); o[...,:3]=b[...,:3]*(1-m)+b[...,:3]*r*m; o[...,:3]=o[...,:3]*(1-ates)+d[...,:3]*ates; o[...,3]=np.minimum(b[...,3],d[...,3]) if q=='_hasar' else b[...,3]; yaz(A+cik+q+h+'.webp',o)
# kopru korkulugu parcasi (kale_dik*): altin kaleden ayni yer, ayni maske
for f in sorted(os.listdir(A)):
    if not f.startswith('kale_dik') or 'kizilay' in f: continue
    ek=f[8:-5]; ek={'_kis_hasar':'_hasar_kis','_kis_hafif':'_hasar_hafif_kis'}.get(ek,ek); d=oku(A+f); k=oku(A+'kale_altinbuyuk'+ek+'.webp')[948:948+d.shape[0],204:204+d.shape[1]].copy(); k[...,3]=np.minimum(d[...,3],k[...,3]); yaz(A+'kale_altindik'+f[8:-5]+'.webp',k)
