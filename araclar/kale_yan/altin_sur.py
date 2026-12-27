"""Dis surun flamalari Altin Kale'de kraliyet kirmizisi: maske gunduz resminden, ton her havanin kendi isigindan."""
import cv2,numpy as np,os
from PIL import Image
A=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/assets/'
for p in ('on','arka','dir'):
    g=np.array(Image.open(A+f'avlu_{p}.webp').convert('RGBA')); h=cv2.cvtColor(g[...,:3],cv2.COLOR_RGB2HSV); m=((h[...,0]>96)&(h[...,0]<128)&(h[...,1]>95)&(h[...,2]>25)&(g[...,3]>90)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[k for k in range(1,n) if s[k,4]>60]).astype(np.float32); M=cv2.GaussianBlur(m,(0,0),.8)[...,None]
    for q in ('','_gece','_firtina','_kis'):
        i=np.array(Image.open(A+f'avlu_{p}{q}.webp').convert('RGBA')).astype(np.float32); assert i.shape==g.shape,(p,q); L=i[...,:3].max(-1,keepdims=True); k=np.array([.86,.10,.13],np.float32) if q!='_gece' else np.array([.62,.09,.16],np.float32); i[...,:3]=i[...,:3]*(1-M)+L*k*M; Image.fromarray(i.clip(0,255).astype(np.uint8)).save(A+f'avlu_altin{p}{q}.webp',quality=92,method=6)
    print(p,round(float(m.mean())*100,2))
