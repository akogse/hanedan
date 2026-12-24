# N328(4): eski boyali avlu poligonu kale takimi halkasindan (sablon, G ve F serbest) ne kadar TASIYOR: en iyi F icin en az tasma (br, dunya birimi) ve disarida kalan alan orani.
import sys,os,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import n325_tablo as X
from scipy.spatial import cKDTree
for k in sys.argv[1:] or X.GE:
    old=np.array(json.load(open('C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n325/%s.json'%k))['avlu_poligon_dunya']); c0=old.mean(0)
    # eski poligonu yogun ornekle (kose + icerdeki izgara)
    mn,mx=old.min(0),old.max(0); gx,gy=np.meshgrid(np.arange(mn[0],mx[0],8),np.arange(mn[1],mx[1],8)); g=np.c_[gx.ravel(),gy.ravel()]; g=g[X.ic(old,g)]
    yaz=[]
    for G in (780,946,1100):
        en=None
        for dx in range(-300,301,20):
            for dy in range(-300,301,20):
                H=X.halka((c0[0]+dx,c0[1]+dy),G); dis=g[~X.ic(H,g)]
                if len(dis)==0: m=(0,0.0)
                else: m=(float(cKDTree(H).query(dis)[0].max()),len(dis)/len(g))
                if en is None or m[0]<en[0][0] or (m[0]==en[0][0] and m[1]<en[0][1]): en=(m,(c0[0]+dx,c0[1]+dy))
        yaz.append('G%d: en iyi tasma %.0f br, tasan alan %%%.0f, F(%.0f,%.0f)'%(G,en[0][0],100*en[0][1],en[1][0],en[1][1]))
    print('| %s | avlu bbox %dx%d br | '%(k,mx[0]-mn[0],mx[1]-mn[1])+' | '.join(yaz)+' |',flush=True)
