# zafer kuklasi: govde + ust kol + on kol + silah (30 Ara teslimi). Eklem noktalari 1536'lik cizim koordinati; ayni sayilar oyunda ZAFER_KUKLA'da.
import cv2,numpy as np,math,sys
D='/tmp/h/kht/'
K=dict(
 aldric=dict(omuz=(612,425),ust=((425,320),(318,500)),on=((262,985),(478,985)),silah=(1093,398),kes=[(260,231,247,322),(216,921,307,125),(981,287,226,941)],
   poz=[(140,20,0),(235,-85,180)]),
 sarya=dict(omuz=(925,430),ust=((362,300),(428,480)),on=((258,995),(500,995)),silah=(1128,735),kes=[(265,230,194,280),(214,940,326,113),(966,43,238,1450)],
   poz=[(60,20,0),(-38,-78,8)]),
 velmora=dict(omuz=(585,440),ust=((385,300),(388,520)),on=((258,990),(515,980)),silah=(1095,560),kes=[(304,223,158,323),(210,938,348,119),(946,38,298,1460)],
   poz=[(125,235,0),(205,-105,-4)]),
 thorgar=dict(omuz=(455,455),ust=((315,300),(400,520)),on=((215,1005),(490,1005)),silah=(1068,940),kes=[(205,195,268,374),(139,921,419,190),(904,290,448,956)],
   poz=[(120,250,60),(215,-82,-8)]))
def R(a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); return np.array([[c,-s],[s,c]])
def al(ad): i=cv2.imread(D+ad+'.png',-1).astype(np.float32)/255; i[...,:3]*=i[...,3:]; return i
def koy(cv,img,kes,piv,pos,a):
    x,y,w,h=kes; p=img[max(0,y-3):y+h+3,max(0,x-3):x+w+3]; M=R(a); q=np.array(piv,float)-(max(0,x-3),max(0,y-3)); t=np.array(pos)-M@q
    w_=cv2.warpAffine(p,np.hstack([M,t[:,None]]),(cv.shape[1],cv.shape[0]),flags=cv2.INTER_LINEAR); cv[:]=w_+cv*(1-w_[...,3:])
def yon(a,b): return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
def ciz(h,ua,fa,wa,arka=True,O=(900,900)):
    k=K[h]; g=al(h+'_govde'); kol=al(h+'_kol'); cv=np.zeros((1536+900,1536+1500,4),np.float32); o=np.array(k['omuz'],float)+O
    r1=ua-yon(*k['ust']); el=o+R(r1)@(np.array(k['ust'][1],float)-k['ust'][0]); r2=fa-yon(*k['on']); f=el+R(r2)@(np.array(k['on'][1],float)-k['on'][0])
    def kolu():
        koy(cv,kol,k['kes'][2],k['silah'],f,wa); koy(cv,kol,k['kes'][0],k['ust'][0],o,r1); koy(cv,kol,k['kes'][1],k['on'][0],el,r2)
    if arka: kolu()
    r=cv[O[1]:,O[0]:O[0]+1536]; r[:]=g+r*(1-g[...,3:])
    if not arka: kolu()
    return ((cv[...,:3]+np.array((58,90,74))/255*(1-cv[...,3:])).clip(0,1)*255).astype(np.uint8)
if __name__=='__main__':
    s=[]
    for h in K:
        s.append(np.vstack([cv2.resize(ciz(h,*K[h]['poz'][1],arka=a),None,fx=.27,fy=.27,interpolation=cv2.INTER_AREA)[:,60:700] for a in (True,False)]))
    cv2.imwrite('/tmp/h/ek/zk.jpg',np.hstack(s))
