# N340: firtina kalesinin yagmur perdesini siler (yalniz alfa; tas/sancak boyanmaz). Depo kokunden: python -X utf8 araclar/n340_firtina_perde.py; sonra yeni.png -> assets/kale_buyuk_firtina.webp (q95)
import numpy as np, cv2
from PIL import Image
O='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n340/'
import subprocess,io
s=Image.open(io.BytesIO(subprocess.run(['git','show','91a9a52b:assets/kale_buyuk_firtina.webp'],capture_output=True).stdout)).convert('RGBA');A=np.array(s);H,W=A.shape[:2]
day=np.array(Image.open('assets/kale_buyuk.webp').convert('RGBA'))[...,3].astype(np.float32)/255
KEEP=[(838,120),(852.5,118),(870,111),(885,107.5),(897.5,109),(906,115),(914,126),(922.5,136),(935,141),(947.5,142.5),(960,140.5),(972.5,135),(985,130),(995,127.5),(1003,129),(1008,136),(1012,160),(1012,400),(975,382),(966,384),(965.5,335),(970,322),(970,290),(973.7,282),(965,270),(955,255),(948.7,245),(948,240),(946,230),(944,224),(943,215),(941.7,224),(937.5,230.5),(939.5,236),(937,247),(934,254),(930,261),(928,258),(929,240),(920,236),(911,232.5),(907.5,236),(907.5,210),(908.7,200),(900,187.5),(892.5,176),(889,170),(888,165),(885.5,160),(888,155),(884.5,149),(883,140.5),(881,149),(877,154.5),(879.5,160),(877,165),(876.5,171),(871,177.5),(857.5,160),(847.5,149),(844,142.5),(838,129),(836,122.5)]
T2=[(540,367.5),(552.5,365),(562.5,357.5),(571,356),(580,360.5),(589,362.5),(597.5,359.5),(607.5,356),(615,357.5),(622,362),(634,370),(644,387),(640,389),(633.7,386),(626,389.5),(624,392.5),(612,393),(603.7,399),(600,401),(600,411),(597.5,420),(603.7,421),(603.7,440),(602,446),(597.5,444),(590,442.5),(584.5,446),(581,441),(572.5,439.5),(565.5,442.5),(569.5,427.5),(572.5,407.5),(572.5,405),(566,402.5),(555,397),(549,389),(542.5,381),(541,376),(537.5,370)]
T1=[(247.5,514),(260,510),(272.5,502.5),(282.5,499),(291,500),(299,506),(305,514),(315,519),(322.5,520),(330,520),(346,523),(350,526),(336,532.5),(334.5,540),(325,539),(314,544.5),(312.5,552),(302.5,550),(290.5,556),(289.5,561),(284,560),(276,564),(267.5,554),(260,545),(252,537.5),(251,532.5),(247,524),(246,519)]
YARIK=[[(833,69),(836.5,73),(838.5,88),(838,101),(834,114),(832.5,112),(832.5,90)],[(244.5,491),(247.5,494),(248.5,503),(246,510),(244.5,509)],[(539.5,347),(541.5,350),(541.5,358),(539.5,363),(538.5,362)]]
def pol(P):
    m=np.zeros((H*4,W*4),np.uint8);cv2.fillPoly(m,[np.round(np.array(P)*4).astype(np.int32)],255);return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
sil=np.zeros((H,W),np.float32)
rgb=A[...,:3][...,::-1].copy()
for P in(KEEP,T2,T1):
    p=pol(P)>.5;k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))
    ic=cv2.erode(p.astype(np.uint8),k);dis=cv2.dilate(p.astype(np.uint8),k)
    x0,y0=[int(min(q[i] for q in P))-25 for i in(0,1)];x1,y1=[int(max(q[i] for q in P))+25 for i in(0,1)]
    t=np.where(ic>0,cv2.GC_BGD,np.where(dis==0,cv2.GC_FGD,np.where(p,cv2.GC_PR_BGD,cv2.GC_PR_FGD))).astype(np.uint8)
    t[(A[...,3]<40)]=cv2.GC_BGD
    c=t[y0:y1,x0:x1].copy();cv2.grabCut(rgb[y0:y1,x0:x1].copy(),c,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    b=((c==0)|(c==2)).astype(np.uint8);d2=dis[y0:y1,x0:x1]
    b=cv2.medianBlur(b*255,5);b=np.where(ic[y0:y1,x0:x1]>0,255,np.where(d2>0,b,0)).astype(np.uint8)
    b=cv2.dilate(b,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))   # 1 px iceri: perde renkli kenar kalmasin
    sil[y0:y1,x0:x1]=np.maximum(sil[y0:y1,x0:x1],cv2.GaussianBlur(b,(0,0),.8).astype(np.float32)/255)
# kule alemleri (ince altin uc): cokgen ici kesin korunur, yoksa duzlestirme uclarini yiyor
ALEM=[[(882.8,139),(884.2,143),(885.3,150),(888.5,154),(889,157),(886.5,160.5),(889,164.5),(889.5,172),(876,172),(876,165),(879,160.5),(876.3,156),(877,152.5),(880.3,149.5),(881.3,143)],
      [(942.8,213.5),(944.3,218),(945.3,225),(948.2,229),(948.5,232),(946,236),(949,241),(949.5,250),(936,250),(936.5,241),(939.5,236),(936.3,231),(937,227.5),(940.3,225),(941.3,218)]]
ALEM+=[[(898,186),(904,194),(909,200),(908,204),(900,209)],[(962,268),(974,281),(973,285),(964,290)]]   # sacak uclari
YARIK.append([(912.5,127),(921,135.2),(931,140.3),(928,143),(915,137)])   # bayrak altinda kalan perde kirintisi
for P in ALEM: sil*=1-pol(P)
for P in YARIK: sil=np.maximum(sil,pol(P))
# sol kule + kaya: gunduz kalesinin dis hatti
sol=np.zeros((H,W),np.float32);yy=np.arange(H)
g=np.clip((yy-585)/12,0,1)*np.clip((992-yy)/6,0,1);sol[:,:215]=g[:,None]
sil=np.maximum(sil,sol*(1-cv2.GaussianBlur(np.clip((day-.8)/.15,0,1),(0,0),.8)))
B=A.copy();B[...,3]=np.round(A[...,3]*(1-sil)).astype(np.uint8)
# kopuk kirinti temizligi: ana parcaya bagli olmayan adalar
n,l,st,_=cv2.connectedComponentsWithStats((B[...,3]>60).astype(np.uint8));ana=1+np.argmax(st[1:,4]);ada=cv2.dilate(((l!=ana)&(l>0)).astype(np.uint8),np.ones((5,5)))
print('ada',n-2,int(ada.sum()));B[(ada>0)&(l!=ana)&(sil>0.02),3]=0
print('silinen px',int((A[...,3]>128).sum()-(B[...,3]>128).sum()))
Image.fromarray(B).save(O+'yeni.png')
for ad,bg in(('mor',(255,0,255,255)),('sahne',(92,78,104,255))):
    b=Image.new('RGBA',(W,H),bg);b.alpha_composite(Image.fromarray(B));b=b.convert('RGB');b.save(O+'yeni_%s.png'%ad)
    P=[(820,40,1070,420),(490,320,680,480),(200,460,380,620),(80,560,300,1000)]
    for i,(x,y,X,Y) in enumerate(P): b.crop((x,y,X,Y)).resize(((X-x)*4,(Y-y)*4) if i<3 else ((X-x)*3,(Y-y)*3),Image.LANCZOS).save(O+'y%d_%s.png'%(i,ad))
a=[Image.open(O+'y%d_sahne.png'%i) for i in range(4)]
im=Image.new('RGB',(1000+770+670,1520));im.paste(a[0],(0,0));im.paste(a[1],(1005,0));im.paste(a[2],(1005,650));im.paste(a[3],(1775,0));im.save(O+'ozet.png')
