import sys,os,json
root=sys.argv[1]; os.chdir(root); sys.path.insert(0,'araclar')
import numpy as np
import e_paketi_uret as E, bplus_model as M, duzeltme2_genel as D
MEN=300.0
T=E.tablo(); TS=json.load(open('../ko10/notlar/inceleme/n280/yesil_tasima.json')); out={}
for k in sys.argv[2:]:
    tb=T['harita_'+k]; v=M.veri(T,'harita_'+k); sp=[list(s) for s in v['spots']]; yol=[D.sik(c) for c in D.yollar(tb['t'])]
    def olc(spots):
        S=np.array(spots,float); cnt=[]
        for y in yol: cnt.append(np.array([int(np.sum(np.hypot(S[:,0]-p[0],(S[:,1]+22-p[1])*1.15)<=MEN)) for p in y]))
        a=np.concatenate(cnt); tot=sum(len(y) for y in yol)
        cov=[100*sum(int(np.sum(np.hypot(y[:,0]-q[0],(y[:,1]-(q[1]+22))*1.15)<=MEN)) for y in yol)/tot for q in spots]
        return dict(yol_ge1=round(100*float((a>=1).mean()),1),yol_ge2=round(100*float((a>=2).mean()),1),yol_ge4=round(100*float((a>=4).mean()),1),min_plaka=round(min(cov),1),n=len(spots),menzil_disi=[i+1 for i,c in enumerate(cov) if c<3])
    s2=[list(s) for s in sp]
    for m in TS.get(k,{}).get('tasi',[]): s2[m['yuva']-1]=list(m['yeni'])
    out[k]=dict(once=olc(sp),sonra=olc(s2)); print(k,out[k]['once'],'->',out[k]['sonra'],flush=True)
json.dump(out,open(f'../ko10/notlar/inceleme/n280/kontrol_n294_{os.path.basename(root)}.json','w'),indent=1)
