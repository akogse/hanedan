"""Kaynak plakasi ve isim cerceveleri: cubugun duz kisimlari (tac susunun iki yani) kisaltilir, susler ve madalyon oldugu gibi kalir.
Boylece ayni genislikte plaka daha iri durur. 1024x290 -> 864x290."""
import numpy as np,os
from PIL import Image
A=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/assets/'
KES=((433,80),(716,80)); Y=10
def kisalt(i):
    i=i.astype(np.float32); i[...,:3]*=i[...,3:]/255
    for x,n in sorted(KES,reverse=True):
        a=np.linspace(0,1,Y)[None,:,None]; dik=i[:,x-Y:x]*(1-a)+i[:,x-Y+n:x+n]*a; i=np.concatenate([i[:,:x-Y],dik,i[:,x+n:]],1)
    i[...,:3]/=np.maximum(i[...,3:]/255,1e-3); return i.clip(0,255).astype(np.uint8)
def dolgu(i):
    # madalyonun ici: hiz/duraklat dugmesinin kendi mavi cami, halkanin altindan (delik merkez 245,150 r 72; cam merkez 249,256 r 138)
    b=Image.open(A+'dugme_yuvarlak.webp').convert('RGBA'); r=137; c=b.crop((249-r,256-r,249+r,256+r)); R=79; c=np.array(c.resize((2*R,2*R),Image.LANCZOS)).astype(np.float32)
    y,x=np.mgrid[0:2*R,0:2*R]-R+.5; c[...,3]=np.clip(R-np.hypot(x,y),0,1)*255; z=np.zeros_like(i,dtype=np.float32); z[150-R:150+R,245-R:245+R]=c
    f=i.astype(np.float32); a=f[...,3:]/255; za=z[...,3:]/255; oa=a+za*(1-a); return np.dstack([(f[...,:3]*a+z[...,:3]*za*(1-a))/np.maximum(oa,1e-3),oa*255]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    for f in ('hud_kaynak_plakasi','isim_cerceve_hami','isim_cerceve_naip'): Image.fromarray(dolgu(kisalt(np.array(Image.open(A+f+'.webp').convert('RGBA'))))).save(A+f+'_kisa.webp',quality=94,method=6)
