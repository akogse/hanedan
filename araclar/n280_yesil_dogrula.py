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
cikti={}
for m in sys.argv[1:]:
    k='harita_'+m; d=DD[k]; sp=[tuple(s) for s in d['spots']]; mines=set(d.get('mines') or [])
    pts=Y.yol_noktalari(d,8.0); hesap=json.load(open(f'hesap_{m}.json'))
    kir=hesap['kirmizi']; pol=poli(m); yc=yas.get(k,[])
    hucre={}
    for x,y,pi in pts: hucre.setdefault(Y._hucre(x,y),(x,y))
    def say(spl): return {c:sum(1 for sx,sy in spl if NK.kapsar(sx,sy,x,y,r)) for c,(x,y) in hucre.items()}
    cx,cy=d['castle']; sonuc=[]
    # cikarilacak plaka: kirmizi listesinin ilki (yoksa en dusuk kapsama)
    rem=(kir[0]-1) if kir else None
    base=[s for i,s in enumerate(sp) if i!=rem]; cnt=say(base)
    adaylar=[(x,y) for x in range(115,2209,24) for y in range(-10,960,24)]
    gz={(g['x'],g['y']) for g in hesap['yesil']}
    for x,y in adaylar:
        # kural filtreleri
        if any(yakin(x,y,qx,qy) for qx,qy in base): continue
        if math.hypot(x-cx,(y-cy)*0.9)<260: continue
        if pol and any(pip(p,pol) for p in [(x,y+24),(x-115,y+24),(x+115,y+24),(x,y+24-53),(x,y+24+53)]): continue
        if any(math.hypot(x-a,y-b)<rr for a,b,rr in yc): continue
        du=min(math.hypot(x-px,(y+24-py)) for px,py,_ in pts[::2])
        if du<70 or du>150: continue
        g=sum(1 for c,(px,py) in hucre.items() if cnt[c]<=1 and NK.kapsar(x,y,px,py,r))
        if g<8: continue
        sonuc.append((g,x,y))
    sonuc.sort(reverse=True); gecerli=[]
    for g,x,y in sonuc[:80]:
        if any(math.hypot(x-a,y-b)<110 for _,a,b in gecerli): continue
        s2=list(base)+[(x,y)]; i=len(s2)-1
        b0=bplus_bad(m,s2,i,0); b1=bplus_bad(m,s2,i,264.9)
        if b0 or b1: continue
        gecerli.append((g,x,y))
        if len(gecerli)==4: break
    # arm yesilleri hangi kuralda eleniyor
    arm=[]
    for gg in hesap['yesil']:
        x,y=gg['x'],gg['y']; why=[]
        if x<115: why.append('x<115 kenar')
        if x>2208: why.append('x>tuval')
        if y<10: why.append('y kenar')
        if any(yakin(x,y,qx,qy) for qx,qy in base): why.append('plaka cakisir')
        if pol and pip((x,y+24),pol): why.append('avlu icinde')
        if math.hypot(x-cx,(y-cy)*0.9)<260: why.append('kale yakin')
        if any(math.hypot(x-a,y-b)<rr for a,b,rr in yc): why.append('yasak alan')
        du=min(math.hypot(x-px,(y+24-py)) for px,py,_ in pts[::2])
        if du<70: why.append('yola binmis')
        if not why:
            s2=list(base)+[(x,y)]
            bb=bplus_bad(m,s2,len(s2)-1,0)+bplus_bad(m,s2,len(s2)-1,264.9)
            if bb: why.append('B+ '+str(sorted({n for _,ns in bb for n in ns})))
        arm.append(dict(x=x,y=y,kazanc=gg['kazanc_pct'],gecerli=not why,neden=why))
    cikti[m]=dict(cikar=kir[:1],arm=arm,gecerli=[dict(x=x,y=y,yeni_hucre=g) for g,x,y in gecerli])
    print(m,json.dumps(cikti[m],ensure_ascii=False)[:900],flush=True)
json.dump(cikti,open('yesil_sonuc.json','w'),ensure_ascii=False)
