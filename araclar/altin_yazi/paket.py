import sys; sys.path.insert(0,'/tmp/h/harf'); from kabart import *; import os,shutil
P='/tmp/h/harf/paket'; shutil.rmtree(P,ignore_errors=True); os.makedirs(P)
SET={'2_sablon_BUYUK':"ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ!?&()-'…",'3_sablon_kucuk':'abcçdefgğhıijklmnoöpqrsştuüvwxyz.,:·’“”•'}
for ad,S in SET.items():
    ro=5; co=8; W,H=3072,2048; cw,ch=W//co,H//ro; can=np.full((H,W,3),255,np.float32); assert len(S)==40,len(S)
    for i,c in enumerate(S):
        m,tb,fs=metin(c,200); x=np.where(m.max(0)>.3)[0]; m=m[:,max(0,x.min()-6):x.max()+7]; assert m.shape[1]<cw-30,(c,m.shape); cx=m.shape[1]//2; X=(i%co)*cw+cw//2-cx; Y=(i//co)*ch+int(ch*.70)-tb
        y0=max(0,-Y); m=m[y0:]; Y=max(0,Y); h=min(m.shape[0],H-Y); m=m[:h]; assert X>=0 and X+m.shape[1]<=W,(c,X)
        r=can[Y:Y+h,X:X+m.shape[1]]; g=kabart(m,200); a=g[...,3:]/255; r[:]=g[...,:3]*a+r*(1-a)
    cv2.imwrite(f'{P}/{ad}.png',can.astype(np.uint8))
d=AT.astype(np.float32); a=d[...,3:]/255; z=d[...,:3]*a+255*(1-a); cv2.imwrite(P+'/1_altin_rakamlar.png',cv2.resize(z.astype(np.uint8),None,fx=1.6,fy=1.6,interpolation=2))
B=cv2.imread('/tmp/h/cam_yok.png')
s1=cv2.resize(B[60:170,970:1290],(1500,516),interpolation=2); s2=cv2.resize(B[1330:1510,2560:3300],(1500,365),interpolation=2)
cv2.imwrite(P+'/4_cam_girecek_yerler.png',np.vstack([s1,np.zeros((40,1500,3),np.uint8),s2]))
shutil.copy('/tmp/h/cam/Altin_harf_ornek.jpg',P+'/6_oyunda_istenen_sonuc.jpg')
# cam sablonu: siyah zemin, beyaz bolge
import cv2
g=np.zeros((2048,3072,3),np.uint8)
def hap(x,y,w,h,r): cv2.rectangle(g,(x+r,y),(x+w-r,y+h),(255,)*3,-1); cv2.rectangle(g,(x,y+r),(x+w,y+h-r),(255,)*3,-1); [cv2.circle(g,(u,v),r,(255,)*3,-1,cv2.LINE_AA) for u in (x+r,x+w-r) for v in (y+r,y+h-r)]
hap(286,220,2500,700,330); hap(286,1180,2500,620,250); cv2.imwrite(P+'/5_sablon_cam.png',g)
