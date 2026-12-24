# N315 v2: F kopru ayagi = boyali yolun gorunen ucu (kol A olcumu, tol 15 px ~ 36 br); zemin = kol A'nin boyali zemin poligonu (n315/avlu_zemin_<h>.json, E tuval); G en buyuk (>=%90 ayak izi zemin icinde)
import sys,os,json,numpy as np; from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import n315_kilit as N
KOK=N.KOK; KF=N.KF
def w(x,y): return (2.395*x-687.4,2.395*y-722.0)
def kos(h,key,R=30.0,A='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n315a/'):
    z=json.load(open(A+h+'.json')); poly=np.array([w(*q) for q in z['zemin_poligon_E_tuval']])
    kj=json.load(open(KOK+'/../ko10/notlar/inceleme/n299/kopru_ayagi/%s.json'%h)); Fk=np.array(w(*kj['kopru_ayagi_resim_px']))
    return poly,Fk
if __name__=='__main__':
    h,key=sys.argv[1:3]; R=float(sys.argv[3]) if len(sys.argv)>3 else 30
    poly,Fk=kos(h,key); P=N._P(poly)
    sp=np.asarray(Image.open(KOK+'/assets/kale_buyuk.webp').convert('RGBA'))[:,:,3]>40; ys,xs=np.nonzero(sp); sel=ys>1200*0.62; u=xs[sel][::29]/1200.0; v=ys[sel][::29]/1200.0
    gx,gy=np.meshgrid(np.arange(poly[:,0].min(),poly[:,0].max(),6),np.arange(poly[:,1].min(),poly[:,1].max(),6)); zp=np.c_[gx.ravel(),gy.ravel()]; zp=zp[P.contains_points(zp)]
    from scipy.spatial import cKDTree
    best=None
    for G in range(1200,300,-20):
        for dx in range(-int(R),int(R)+1,6):
            for dy in range(-int(R),int(R)+1,6):
                if np.hypot(dx,dy)>R: continue
                F=Fk+(dx,dy); L=F[0]-KF[0]*G; T=F[1]-KF[1]*G; fp=np.c_[L+u*G,T+v*G]; ic=P.contains_points(fp).mean()
                if ic>=0.90:
                    dol=(cKDTree(fp).query(zp)[0]<14).mean()
                    if best is None or dol>best[3]: best=(G,F,ic,dol)
        if best: break
    print(h,key,'kopru ayagi dunya (%.0f,%.0f)'%tuple(Fk),'-> G %d F (%.0f,%.0f) ic %.2f zemin dolu %.2f'%(best[0],best[1][0],best[1][1],best[2],best[3]) if best else 'YOK (R=%g)'%R)
