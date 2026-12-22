# N208: resim_genislet_hizala.py sentetik testi (orijinalden kucultup kenar ekleme simulasyonu). Kullanim: python -X utf8 -E araclar/resim_genislet_hizala_test.py
import os, tempfile, sys, numpy as np, cv2, json
sys.path.insert(0,'araclar')
from PIL import Image
import resim_genislet_hizala as R
F=np.asarray(Image.open('notlar/inceleme/paket11/s1t/harita01_tam.png').convert('RGB'))  # 1536x1024 "gercek genis sahne"
# orijinal = F'nin merkez %60'i, 1536x1024'e buyutulmus; yeni = F, renk kaymali (+kazanc/+gurultu) = "zoom out"
cw,ch=922,614; x0=(1536-cw)//2; y0=(1024-ch)//2
O=cv2.resize(F[y0:y0+ch,x0:x0+cw],(1536,1024),interpolation=cv2.INTER_CUBIC)
N=np.clip(F.astype(np.float32)*np.array([1.04,1.0,0.96])+np.random.RandomState(1).normal(0,2,F.shape)+3,0,255).astype(np.uint8)
out,rap=R.hizala(O,N,None,24,True,'sift')
print(json.dumps(rap,ensure_ascii=False))
# gercek: F'nin O olcegine buyutulmusu (tuval = O koordinati); tuvalin ofseti
ox,oy=rap['orijinal_ofset']; W,H=rap['tuval']
s=1/ (1536/ cw)   # beklenen yeni px/birim = 0.6
GT=cv2.resize(F,(round(1536/ s * 0 + 1536/0.6),round(1024/0.6)),interpolation=cv2.INTER_CUBIC)
print('GT',GT.shape,'out',out.shape,'beklenen olcek',cw/1536)
# ofset beklenen: (1536/0.6-1536)/2 = 512
hh=min(GT.shape[0]-1,out.shape[0]); ww=min(GT.shape[1]-1,out.shape[1])
d=np.abs(out[:hh,:ww].astype(float)-GT[1:hh+1,1:ww+1].astype(float)).mean(2)
m=np.ones((hh,ww),bool); m[oy:oy+1024,ox:ox+1536]=False
print('yan serit ort |fark| (renk kaymasi sonrasi)',round(d[m].mean(),2))
print('orta alan (orijinalle) fark',round(np.abs(out[oy:oy+1024,ox:ox+1536].astype(float)-O.astype(float)).mean(),3))
# dikis bandi (orijinal kenarindan 30 px disarida/icinde)
Image.fromarray(out).save(os.path.join(tempfile.gettempdir(),'rgh_sentetik_cikti.png'))
# dikis kare: sag kenar +-80px
Image.fromarray(np.hstack([out[oy+300:oy+700, ox+1536-120:ox+1536+120]])).resize((480,800)).save(os.path.join(tempfile.gettempdir(),'rgh_sentetik_dikis.png'))

# 21:9 kirpma
out2,rap2=R.hizala(O,N,1.96,24,True,"sift",None,None); print('oran2.333',rap2['tuval'],rap2['oran'],rap2['orijinal_ofset'],rap2['orta_alan_birebir'])
# dikis seridi: ham (feather 0) vs 24: kenar siddeti = orijinal kenarindan 1 px farki
for f in (0,24):
    o,_=R.hizala(O,N,None,f,True,'sift'); ox,oy=_['orijinal_ofset']
    a=o[oy+300:oy+700,ox+1536-1].astype(float); b=o[oy+300:oy+700,ox+1536].astype(float)
    print('feather',f,'dikis komsu piksel |fark|',round(np.abs(a-b).mean(),2))
a=O[300:700,1535].astype(float); print('orijinalin kendi komsu fark',round(np.abs(O[300:700,1535].astype(float)-O[300:700,1534]).mean(),2))
