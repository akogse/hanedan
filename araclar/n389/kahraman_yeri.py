import json,sys,os,re,numpy as np,cv2
sys.path.insert(0,'/tmp/th/araclar/n389'); from nesne import B as NES
SAB=[(110,680,120,125),(335,712,130,68),(1465,720,215,78),(1485,640,115,46)]
AL={k:cv2.resize(cv2.imread(f'/tmp/th/assets/{k}.webp',-1)[:,:,3],(384,384),interpolation=3)>60 for k in('kale_buyuk','kale_yan')}
src=open('/tmp/th/kaynak/oyun.js',encoding='utf8').read()
YANL=[tuple(map(float,m)) for m in re.findall(r'yan: \{ x: (\d+), y: (\d+), g: (\d+)',src)]
ET=os.environ.get('ET','once'); C={}
def hazir(b):
    d=json.load(open(f'kah/{ET}_{b}_844x390.json')); vx,vy,z,W=d['v']; S=W/z/1688
    kx,ky,kw,kh=d['kale']; yan=any(abs(kx+66/1536*kw-x)<14 and abs(kw-g)<3 for x,y,g in YANL)
    al=AL['kale_yan' if yan else 'kale_buyuk']; ag=(kx+(.043 if yan else .128)*kw, ky+(.733 if yan else .92)*kh)
    Q=np.concatenate([(p[:-1]*(1-t)+p[1:]*t).reshape(-1,2) for p in [np.array(q,float) for q in d['yol'] if len(q)>1] for t in [np.linspace(0,1,8)[:,None,None]]])
    hp=((d['hero'][0]-vx)/S,(d['hero'][1]-vy)/S)
    NS=[e for e in (NES[b][3] if b in NES else []) if np.hypot(e[0]-hp[0],e[1]-hp[1])>45]
    def skor(x,y,ay=False):
        # govde: ±52, -165..+18
        n={}
        L,R,T0,A=x-52,x+52,y-165,y+18; al0=(R-L)*(A-T0)
        kul=0;on=0;yk=9
        for sx,sy in d['spots']:
            for hw,t,a in((108,-60,72),(80,-280,-60)):
                o=max(0,min(R,sx+hw)-max(L,sx-hw))*max(0,min(A,sy+a)-max(T0,sy+t))/al0
                if y<sy+25: kul+=o
                else: on+=o
            yk=min(yk,np.hypot((x-sx)/115.5,(y-sy-25)/64))
        yol=np.hypot(Q[:,0]-x,(Q[:,1]-y)*1.25).min()
        gx=((np.linspace(L+8,R-8,12)-kx)/kw*384).astype(int); gy=((np.linspace(T0+15,A,22)-ky)/kh*384).astype(int)
        X,Y=np.meshgrid(gx,gy); m=(X>=0)&(X<384)&(Y>=0)&(Y<384); kal=al[np.clip(Y,0,383),np.clip(X,0,383)][m].sum()/X.size
        px,py=(x-vx)/S,(y-vy)/S; h=55/S; 
        nes=sum(((px-e[0])/(e[2]+20))**2+((py-e[1])/(e[3]+10))**2<1 for e in NS); hud=sum(((px-e[0])/(e[2]+h))**2+((py-e[1])/(e[3]+h*.6))**2<1 for e in SAB)
        if not(60<px<1600 and 190<py<740): hud+=1
        n=dict(kule=round(kul,2),on=round(on,2),yuva=round(yk,2),yol=round(yol),kale=round(kal,2),nesne=nes,hud=hud,agiz=round(np.hypot(x-ag[0],y-ag[1])))
        c=kul*3000+on*900+max(0,1.8-yk)*3000+max(0,92-yol)*25+kal*4000+nes*500+hud*3000+n['agiz']*1.0+max(0,x-ag[0]-60)*2+.6*np.hypot(x-d['hero'][0],y-d['hero'][1])+(max(0,ag[1]-y-110))*1.0
        return c,n
    return d,ag,yan,skor
if __name__=='__main__':
    Y={}
    for b in map(int,sys.argv[1:] or range(1,33)):
        d,ag,yan,sk=hazir(b); h=d['hero'][:2]; c0,n0=sk(*h)
        en=min(((sk(x,y)[0],x,y) for x in range(int(ag[0]-620),int(ag[0]+260),12) for y in range(int(ag[1]-420),int(ag[1]+420),12)))
        c1,n1=sk(*en[1:]); kotu=n0['kule']>=.1 or n0['yuva']<1.7 or n0['nesne']>0
        if kotu: Y[b]=en[1:]
        print(b,'YAN' if yan else '   ','DEGIS' if kotu else 'kalsin',[round(v) for v in h],round(c0),n0,'->',en[1:],round(c1),n1)
    json.dump(Y,open('kahyeni.json','w'))
