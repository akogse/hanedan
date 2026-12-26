"""yer.json + gecis_yer.txt -> TABLO.yan, yol kuyrugu, yuva ve kahraman yeri (kaynak/oyun.js). Yeniden calistirilabilir: once eski yan satiri silinir."""
import json,re,os,sys
KOK=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); KY=KOK+'/araclar/kale_yan/'; p=KOK+'/kaynak/oyun.js'; s=open(p,encoding='utf-8').read()
gc={l.split()[0]:l.split()[1:] for l in open(KY+'gecis_yer.txt')}; Y=json.load(open(KY+'yer.json')); sec=sys.argv[1:] or list(Y)
for k in sec:
    v=Y[k]; i=s.index(f'  harita_{k}: {{\n',s.index('var TABLO = {')); e=s.index('\n  },',i); q=s[i:e]; q=re.sub(r'\n    yan: \{[^\n]*','',q); x,y,w,h=gc[k]
    q=q.replace(f'  harita_{k}: {{\n',f'  harita_{k}: {{\n    yan: {{ x: {v["F"][0]}, y: {v["F"][1]}, g: {v["g"]}, ton: {v["ton"]}, gecis: {{ img: "gecis_{k}", x: {x}, y: {y}, w: {w}, h: {h} }} }},\n',1)
    for a,b,c,d in v.get('yuva',[]):
        if f'b({a}, {b})' in q: q=q.replace(f'b({a}, {b})',f'b({c}, {d})',1)
        else: assert f'b({c}, {d})' in q,(k,a,b)
    q,n=re.subn(r'kahraman: \{ x: [\d.]+, y: [\d.]+ \}','kahraman: { x: %d, y: %d }'%tuple(v['kah']),q)
    # yol kuyrugu: boyali yolun ortasindan elle isaretli noktalar
    m=re.search(r'\n    paths: \[(.*)\],?[^\n]*\n',q); ps=re.findall(r'\[((?:b\(-?[\d.]+, -?[\d.]+\)(?:, )?)+)\]',m[0]); K=v['kuyruk']; kn=[]
    for a,b in zip(K,K[1:]):
        L=((b[0]-a[0])**2+(b[1]-a[1])**2)**.5; r=max(1,round(L/24)); kn+=[(a[0]+(b[0]-a[0])*t/r,a[1]+(b[1]-a[1])*t/r) for t in range(r)]
    kn.append(K[-1]); sat=m[0]
    for P in ps:
        N=[(float(a),float(b)) for a,b in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',P)]; d=[((a-K[0][0])**2+(b-K[0][1])**2)**.5 for a,b in N]; j=min(range(len(N)),key=lambda t:d[t])
        if d[j]>70: print(k,'yol uzak',round(d[j])); continue
        o=N[:max(1,j-1)]; o+=kn; sat=sat.replace('['+P+']','['+', '.join('b(%d, %d)'%(round(a),round(b)) for a,b in o)+']',1)
    q=q.replace(m[0],sat); s=s[:i]+q+s[e:]; ad=f'    gecis_{k}: "assets/gecis_{k}.webp",\n'
    if ad not in s: s=s.replace('    kale_dik: "assets/kale_dik.webp",\n',ad+'    kale_dik: "assets/kale_dik.webp",\n',1)
    print(k,'yol',len(ps),'kahraman',n)
open(p,'w',encoding='utf-8').write(s)
