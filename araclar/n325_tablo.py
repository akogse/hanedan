# N325(3): "avlu ayri parca" (kale takimi = arka katman + kale + on katman, ayni G/F; halka sablonu notlar/inceleme/n325/sablon.py, kanvas 1200 birimi): eski boyali avlu takimin altinda kalir mi,
# plaka/yol/HUD/ekran kenari cakisiyor mu, en buyuk G. Statik (tarayicisiz). python -X utf8 -E araclar/n325_tablo.py [harita...]
import sys,os,re,json,math,subprocess; import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import n315_kilit as N, bplus_model as BM, e_paketi_uret as E
KOK=N.KOK; KF=N.KF
def chaikin(p,c):
    o=[]
    for i in range(len(p)):
        x,y=p[i],p[(i+1)%len(p)]; o+=[x+(y-x)*c,y-(y-x)*c]
    return o
P=[np.array(p,float) for p in [(-50,880),(560,1285),(1375,880),(790,535)]]
r=chaikin(P,.16)
for _ in range(4): r=chaikin(r,.25)
q=[]
for i in range(len(r)):
    x,y=r[i],r[(i+1)%len(r)]; n=max(1,int(np.hypot(*(y-x))//6)); q+=[x+(y-x)*t/n for t in range(n)]
Q=np.array(q); HW=80.0
OPN=lambda p:118<p[0]<282 and p[1]>930
def halka(F,G):
    return np.c_[F[0]+(Q[:,0]/1200-KF[0])*G, F[1]+(Q[:,1]/1200-KF[1])*G]
def ic(poly,pts): return N._P(np.asarray(poly)).contains_points(np.asarray(pts,float))
GE=['stage10_tam','stage10_donus','stage11_tam','stage15_tam','stage4_donus','stage2_tam','stage3_tam','stage4_tam']
def hud(W):   # tasarim birimi (yukseklik 1080): (x0,y0,x1,y1)
    return [(0,0,W,110),(0,793,300,1080),(0,900,935,1080),(W-530,880,W,1080)]
def calis(k):
    A='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n325/%s.json'%k
    old=np.array(json.load(open(A))['avlu_poligon_dunya']); T=E.tablo(); v=BM.veri(T,'harita_'+k); spots=v['spots']
    s=open(os.path.join(KOK,'kaynak/oyun.js'),encoding='utf-8').read(); i=s.index('  harita_%s: {'%k); b=s[i:s.index('\n  },\n',i)]
    pm=re.search(r'paths: \[\[(.*?)\]\],',b,re.S).group(1); path=np.array([(float(x),float(y)) for P_ in re.split(r'\],\s*\[',pm) for x,y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)',P_)])
    scr=[]
    for ad,w,h in BM.SC:
        W=1080.0*w/h; a=BM.acilis(v['tb'],spots,v['castle'],v['alan'],W,1080.0); scr.append((ad,W,a['vl'],a['vt'],a['z0r']))
    lim=(-687.4,-698.0,2991.3,1754.5)   # E resmi dunya sinirlari (X=2.395x-687.4, Y=2.395y-698 (N339 goz8: oyun kodu y0 160+ey 305.5 x1.5 = 698.25); 1536x1024 px)
    c0=old.mean(0); sonuc=None; ned={}
    for G in range(1100,300,-20):
        for dx in range(-240,241,20):
            for dy in range(-240,241,20):
                F=(c0[0]+dx,c0[1]+dy+0.3*G*0); H=halka(F,G); neden=None
                gok=ic(H,old).mean()
                if gok<0.999: neden='eski avlu altta kalmiyor'
                if neden is None:
                    for sp in spots:
                        d=np.hypot(*(H-np.array(sp)).T).min()
                        if ic(H,[sp])[0] or d<70: neden='plaka'; break
                if neden is None:
                    cx=((path[:,0]-F[0])/G+KF[0])*1200; cy=((path[:,1]-F[1])/G+KF[1])*1200
                    ins=ic(H,path); ins=[j for j in range(len(path)) if ins[j] and not OPN((cx[j],cy[j]))]
                    if len(ins)>0: neden='yol halkanin icinde'
                if neden is None:
                    top=H.copy(); top[:,1]-=HW/1200*G*1.0
                    allp=np.vstack([H,top])
                    if allp[:,0].min()<lim[0] or allp[:,0].max()>lim[2] or allp[:,1].min()<lim[1] or allp[:,1].max()>lim[3]: neden='harita resmi disi'
                if neden is None:
                    for ad,W,vl,vt,z in scr:
                        sx=(allp[:,0]-vl)*z; sy=(allp[:,1]-vt)*z
                        if sx.min()<0 or sx.max()>W or sy.min()<0 or sy.max()>1080: neden='ekran kenari '+ad; break
                        for (x0,y0,x1,y1) in hud(W):
                            if ((sx>x0)&(sx<x1)&(sy>y0)&(sy<y1)).any(): neden='HUD '+ad; break
                        if neden: break
                if neden: ned[neden]=ned.get(neden,0)+1
                else:
                    sonuc=(G,F,gok); break
            if sonuc: break
        if sonuc: break
    return old,sonuc,ned
if __name__=='__main__':
    ks=sys.argv[1:] or GE; sat=[]
    for k in ks:
        old,so,ned=calis(k)
        if so: sat.append('| %s | %d | (%.0f,%.0f) | eski avlu %%%.0f halka altinda | - |'%(k,so[0],so[1][0],so[1][1],100*so[2]))
        else: sat.append('| %s | YOK | - | - | %s |'%(k,sorted(ned.items(),key=lambda a:-a[1])[:3]))
        print(sat[-1],flush=True)
