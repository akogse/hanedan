# N310: Dalgayi Baslat SABIT yer adaylari x 34 harita x 3 ekran (statik, tarayicisiz). python -X utf8 -E araclar/n310_dalga.py -> n310/dalga_adaylar.json + dalga_dugmesi.md
import sys,os,json,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bplus_model as BM, e_paketi_uret as E, harita_denetim as HD
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=os.path.join(KOK,'notlar','inceleme','n310')
T=E.tablo(); D=HD.veri(); GS=json.load(open(os.path.join(KOK,'notlar/inceleme/n299/g_sabit.json')))
BW,BH,CW,CH=490,120,330,90   # dugme, onizleme karti (dugmenin yaninda)
KF=(0.115,0.915); BB=(0.0333,0.0258,0.9942,0.96); KK=(0.3,0.77)
def adaylar(W,H=1080):
    # (ad, x0,y0,x1,y1) dugme + kart birlikte (tasarim birimi, H=1080)
    def blok(cx,cy,kart):  # kart: 'ust'|'alt'
        x0=cx-BW/2; x1=cx+BW/2
        if kart=='ust': return (x0,cy-BH/2-CH,x1,cy+BH/2)
        return (x0,cy-BH/2,x1,cy+BH/2+CH)
    return {
     'g_mevcut sag-alt': blok(W-282,988,'ust'),
     'a ust-orta (ust cubuk alti)': blok(W/2,110+BH/2,'alt'),
     'b alt-orta': blok(max(W/2,1060),988,'ust'),
     'c sag-kenar-orta': blok(W-282,540,'ust'),
     'd sol-kenar-orta (portre ustu)': blok(300,540,'ust'),
     'e sag-ust (hiz/duraklat alti)': blok(W-282,150+BH/2,'alt'),
     'f ust-bant sag (110 icinde, hiz/duraklat saginda; dugme genisligi W-1630-37 ile sinirli)': (W-37-min(490,W-1630-37),5,W-37,105),
     'g alt-bant orta (kart dugme icinde)': (max(W/2,1190)-245,940,max(W/2,1190)+245,1050),
    }
def hud(W):
    return {'portre':(10,793,296,1076),'buyu':(301,909,933,1067),'ust sayac+hiz/duraklat':(0,0,1586,110),'hiz/duraklat':(1304,12,1586,144)}
def kes(a,b): return a[0]<b[2] and a[2]>b[0] and a[1]<b[3] and a[3]>b[1]
def kesim_alan(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
def kamera(hk,W,H=1080):
    v=BM.veri(T,hk); d=D[hk]; r=BM.acilis(v['tb'],d['spots'],d['castle'],d['alan'] if d.get('alan') else None,W,H); return r
def sahne(hk,W):
    d=D[hk]; r=kamera(hk,W); z=r['z0r']; vl,vt=r['vl'],r['vt']
    S=lambda x,y:((x-vl)*z,(y-vt)*z)
    G=GS.get(hk.replace('harita_',''),{}).get('G_sabit') or 813; F=d['ankraj'] or d['castle']
    L=F[0]-KF[0]*G; Tp=F[1]-KF[1]*G
    a=S(L+BB[0]*G,Tp+BB[1]*G); b=S(L+BB[2]*G,Tp+BB[3]*G); kale=(a[0],a[1],b[0],b[1]); kapi=S(L+KK[0]*G,Tp+KK[1]*G)
    plaka=[]; 
    for (x,y) in d['spots']:
        a=S(x-70,y+22-316); b=S(x+70,y+22+53); a2=S(x-62,y+22-35); b2=S(x+62,y+22+35); plaka.append((a[0],a[1],b[0],b[1],a2[0],a2[1],b2[0],b2[1]))
    yol=[];yol_son=[]
    for P in d['paths']:
        for q in P:
            p=S(*q); (yol_son if math.hypot(q[0]-F[0],q[1]-F[1])<350 else yol).append(p)
    return dict(z=z,G=G,kale=kale,kapi=kapi,plaka=plaka,yol=yol,yol_son=yol_son)
def degerlendir(sc,rect,W,H=1080):
    x0,y0,x1,y1=rect; o={}
    o['kale']=round(100*kesim_alan(rect,sc['kale'])/max(1,(sc['kale'][2]-sc['kale'][0])*(sc['kale'][3]-sc['kale'][1])),1)
    kx,ky=sc['kapi']; o['kapi']=bool(x0-50<kx<x1+50 and y0-50<ky<y1+50)
    o['plaka']=sum(1 for p in sc['plaka'] if kes(rect,p[4:]))
    o['kule_basi']=sum(1 for p in sc['plaka'] if kes(rect,p[:4]))
    inf=(x0-14,y0-14,x1+14,y1+14)
    o['yol']=any(inf[0]<=p[0]<=inf[2] and inf[1]<=p[1]<=inf[3] for p in sc['yol'])
    o['yol_son']=any(inf[0]<=p[0]<=inf[2] and inf[1]<=p[1]<=inf[3] for p in sc['yol_son'])
    h=hud(W); o['hud']=[k for k,r in h.items() if kes(rect,r)]
    cx,cy=(x0+x1)/2,(y0+y1)/2; dist=math.hypot(cx-(W-170),cy-(H-230))/H; o['basparmak']='kolay' if dist<0.45 else ('orta' if dist<0.8 else 'zor')
    o['temiz']=o['kale']==0 and not o['kapi'] and o['plaka']==0 and not o['yol_son'] and not o['hud']
    return o
if __name__=='__main__':
    R={}
    for hk in sorted(D):
        for ad,w,h in BM.SC:
            W=1080.0*w/h; sc=sahne(hk,W); R.setdefault(hk,{})[ad]={'z':round(sc['z'],3),'G':sc['G'],'adaylar':{n:degerlendir(sc,r,W) for n,r in adaylar(W).items()}}
    json.dump(R,open(os.path.join(OUT,'dalga_adaylar.json'),'w'),indent=1,ensure_ascii=False,default=str)
    names=list(adaylar(1921))
    print('aday: temiz harita sayisi (/34) 667x375 | 844x390 | 1050x450')
    for n in names: print(n,'temiz',[sum(1 for hk in R if R[hk][s]['adaylar'][n]['temiz']) for s in ('667x375','844x390','1050x450')],'yolsuz',[sum(1 for hk in R if R[hk][s]['adaylar'][n]['temiz'] and not R[hk][s]['adaylar'][n]['yol']) for s in ('667x375','844x390','1050x450')])
