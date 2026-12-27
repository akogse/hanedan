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
if __name__=='__main__':
    for f in ('hud_kaynak_plakasi','isim_cerceve_hami','isim_cerceve_naip'): Image.fromarray(kisalt(np.array(Image.open(A+f+'.webp').convert('RGBA')))).save(A+f+'_kisa.webp',quality=94,method=6)
