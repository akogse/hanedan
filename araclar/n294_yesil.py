import sys, os, json, re, math
sys.path.insert(0,'araclar')
import yuva_yarar as Y, harita_denetim as HD, bplus_bant as B, e_paketi_uret as E, bplus_model as M, n280_kapsama as NK
mr=Y.menziller(); r=mr['archer'][0]; DD=HD.veri(); yas=json.load(open('araclar/tablo_yasak.json',encoding='utf8')); T=E.tablo()
def pip(p,poly):
    x,y=p; c=False
    for i in range(len(poly)):
        a,b=poly[i],poly[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
def yakin(x,y,qx,qy):
    if ((x-qx)/250.0)**2+((y-qy)/126.0)**2<1: return True
    dx=abs(x-qx); return dx<60 and abs(y-qy)<150-24*dx/60
def poli(m):
    t=M.veri(T,'harita_'+m)['tb']['t']; g=re.search(r'poli:\s*(\[\[.*?\]\])',t,re.S)
    return json.loads(g.group(1)) if g else []
def bplus_bad(m,sp,idx,dikey):
    os.environ['BPLUS_DIKEY']=str(dikey); o=B.kontrol(m,[tuple(s) for s in sp],dikey=dikey); return [(a,b) for ek,v in o.items() for a,c,b in v['bad'] if a==idx+1]
KORU=set()
VETO={'stage15_donus':[(811,566,200),(600,620,220),(900,700,150)],'stage7_donus':[(2203,398,140),(2035,206,140),(1891,158,150),(1700,400,160)]}
cikti={}
for m in sys.argv[1:]:
    k='harita_'+m; d=DD[k]; sp=[tuple(s) for s in d['spots']]
    pts=Y.yol_noktalari(d,8.0); hesap=json.load(open(f'hesap_{m}.json'))
    kap=hesap['yuva_kapsama_pct']; kir=sorted(hesap['kirmizi'],key=lambda i:kap[i-1]); pol=poli(m); yc=yas.get(k,[])
    hucre={}
    for x,y,pi in pts: hucre.setdefault(Y._hucre(x,y),(x,y))
    def say(spl): return {c:sum(1 for sx,sy in spl if NK.kapsar(sx,sy,x,y,r)) for c,(x,y) in hucre.items()}
    cx,cy=d['castle']; moves=[]; cur=list(sp); removed=set(); kalan=[]
    for rem_no in kir:
        if rem_no in KORU: continue
        rem=rem_no-1; base=[s for i,s in enumerate(sp) if i not in removed and i!=rem]+[g for _,g,_ in moves]; cnt=say(base); sonuc=[]
        for x in range(115,2209,24):
            for y in range(-10,960,24):
                if any(yakin(x,y,qx,qy) for qx,qy in base): continue
                if math.hypot(x-sp[rem][0],y-sp[rem][1])<170: continue
                if any(math.hypot(x-a,y-b)<rr for a,b,rr in VETO.get(m,[])): continue
                if math.hypot(x-cx,(y-cy)*0.9)<260: continue
                if pol and any(pip(p,pol) for p in [(x,y+24),(x-115,y+24),(x+115,y+24),(x,y+24-53),(x,y+24+53)]): continue
                if any(math.hypot(x-a,y-b)<rr for a,b,rr in yc): continue
                du=min(math.hypot(x-px,(y+24-py)) for px,py,_ in pts[::2])
                if du<70 or du>150: continue
                g=sum(1 for c,(px,py) in hucre.items() if cnt[c]<=1 and NK.kapsar(x,y,px,py,r))
                if g>=8: sonuc.append((g,x,y))
        sonuc.sort(reverse=True); sec=None; ok=[]
        for g,x,y in sonuc[:120]:
            if any(math.hypot(x-a,y-b)<110 for _,a,b in ok): continue
            s2=list(base)+[(x,y)]; i=len(s2)-1
            if bplus_bad(m,s2,i,0) or bplus_bad(m,s2,i,264.9): continue
            sec=(g,x,y); break
        if sec: removed.add(rem); moves.append((rem_no,(sec[1],sec[2]),sec[0]))
        else: kalan.append(rem_no)
    cikti[m]=dict(tasi=[dict(yuva=a,yeni=list(b),yeni_hucre=c) for a,b,c in moves],kalan_kirmizi=kalan)
    print(m,json.dumps(cikti[m],ensure_ascii=False),flush=True)
json.dump(cikti,open('yesil_coklu.json','w'),ensure_ascii=False)
