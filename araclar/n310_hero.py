# N310: portre+buyu kumesi (HUD) konum adaylari x harita: giris yolu/plaka/kale ortusme. python -X utf8 -E araclar/n310_hero.py
import sys,os,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import n310_dalga as N, bplus_model as BM
KOK=N.KOK; OUT=N.OUT
def kume(W):
    return {'BL mevcut (sol-alt)':(10,793,933,1076),'BR (sag-alt, aynalama)':(W-933,793,W-10,1076),
            'BM (alt-orta)':(W/2-466,793,W/2+466,1076),'SU (sol-ust, ust cubugun alti)':(10,120,933,403)}
R={}
for hk in sorted(N.D):
    d=N.D[hk]
    for ad,w,h in BM.SC:
        W=1080.0*w/h; sc=N.sahne(hk,W); z=sc['z']; r=N.kamera(hk,W); vl,vt=r['vl'],r['vt']
        S=lambda x,y:((x-vl)*z,(y-vt)*z)
        giris=[]; 
        for P in d['paths']:
            x0,y0=P[0]
            for q in P:
                if math.hypot(q[0]-x0,q[1]-y0)<300: giris.append(S(*q))
        for n,rc in kume(W).items():
            inf=(rc[0]-14,rc[1]-14,rc[2]+14,rc[3]+14)
            gir=any(inf[0]<=p[0]<=inf[2] and inf[1]<=p[1]<=inf[3] for p in giris)
            yol=any(inf[0]<=p[0]<=inf[2] and inf[1]<=p[1]<=inf[3] for p in sc['yol'])
            plaka=sum(1 for p in sc['plaka'] if N.kes(rc,p[4:])); kale=N.kesim_alan(rc,sc['kale'])>0
            R.setdefault(hk,{}).setdefault(ad,{})[n]=dict(giris=gir,yol=yol,plaka=plaka,kale=kale)
json.dump(R,open(os.path.join(OUT,'portre_adaylar.json'),'w'),indent=1)
names=list(kume(1921)); print('kume | giris yolu kapaniyor (harita say) | plaka | kale  [667, 844, 1050]')
for n in names:
    print(n,[sum(1 for hk in R if R[hk][s][n]['giris']) for s in ('667x375','844x390','1050x450')],[sum(1 for hk in R if R[hk][s][n]['plaka']>0) for s in ('667x375','844x390','1050x450')],[sum(1 for hk in R if R[hk][s][n]['kale']) for s in ('667x375','844x390','1050x450')])
print('mevcut kumede giris kapanan:',{s:[hk[12:] for hk in R if R[hk][s]['BL mevcut (sol-alt)']['giris']] for s in ('667x375','844x390','1050x450')})
print('5 harita:',{hk[12:]:{s:{n:R[hk][s][n]['giris'] for n in names} for s in ('844x390',)} for hk in R if hk[12:] in ('2_tam','1_donus','2_donus','5_tam','1_tam')})
