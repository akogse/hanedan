# python3 bagla2.py <cfg.py> <depo koku>: paketi dala baglar
import sys,os,re,json,cv2,numpy as np,subprocess
from PIL import Image
C={}; exec(open(sys.argv[1]).read(),C); W=sys.argv[2].rstrip('/')+'/'; ad,key=C['AD'],C['KEY']; O=f'/tmp/h/cik/{ad}/'
IMG=C.get('IMG',f'{key}_e'); src=f'assets/tablo_{IMG}.webp'; I=np.array(Image.open('/home/claude/hanedan/'+src).convert('RGB'))[:,:,::-1]; H,Ww=I.shape[:2]; h0=int(round(H*1024/(1025 if H==2618 else 1024)))
Z=cv2.imread(O+'zemin_tutam.png'); J=I[:h0]; lo=cv2.resize(J,(3072,2048),interpolation=cv2.INTER_AREA); m=(cv2.absdiff(lo,Z).max(2)>7).astype(np.uint8); m=cv2.morphologyEx(m,2,np.ones((3,3))); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))).astype(np.float32),(0,0),4); m=cv2.resize(m,(Ww,h0))[:,:,None]
N=I.copy(); N[:h0]=np.clip(J*(1-m)+cv2.resize(Z,(Ww,h0),interpolation=cv2.INTER_CUBIC)*m,0,255).astype(np.uint8); Image.fromarray(N[:,:,::-1]).save(W+src,quality=90,method=5)
z=np.load(O+'on.npz'); M=np.float32([[z['s'],0,z['ox']],[0,z['s'],z['oy']]]); f=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP; al=cv2.warpAffine(z['a'],M,(1536,1024),flags=f); pr=cv2.warpAffine((z['c'].astype(np.float32)*(z['a'][:,:,None]/255.)),M,(1536,1024),flags=f)
for n,(x,y,w,h) in {'on':(492,620,752,332),'arka':(284,368,960,588)}.items():
    a=al[y:y+h,x:x+w].astype(np.float32); c=pr[y:y+h,x:x+w]/np.maximum(a[:,:,None]/255,1e-3); q=np.dstack([c[:,:,::-1],a]).clip(0,255).astype(np.uint8); q[a<2]=0; Image.fromarray(q).save(W+f'assets/zemin_{n}_{ad}.webp',quality=92,method=5)
s=open(W+'kaynak/oyun.js','rb').read().decode(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
# video maskesi
mv=re.search(r'\n  %s: \["([^"]+)", "([^"]+)"\]'%IMG,s)
if mv:
    p=mv.group(2); k=cv2.imread('/home/claude/hanedan/'+p,-1); Zs=cv2.resize(N[:h0],(1536,1024),interpolation=3); Is=cv2.resize(J,(1536,1024),interpolation=3); dd=cv2.dilate(cv2.morphologyEx((cv2.absdiff(Zs,Is).max(2)>8).astype(np.uint8),2,np.ones((5,5))),np.ones((41,41)))
    X0,Y0,S=int(z['ox'])/2,int(z['oy'])/2,float(z['s'])/2; dd[max(0,int(Y0+10*S)):int(Y0+960*S),max(0,int(X0+270*S)):int(X0+1250*S)]=1; c=cv2.resize(dd[111:913,167:1370],(k.shape[1],k.shape[0]),interpolation=0); once=(k[:,:,3]>30).mean(); k[c>0]=0; cv2.imwrite(W+p,k); print('video maske',round(float(once),3),'->',round(float((k[:,:,3]>30).mean()),3))
if f'zemin_on_{ad}:' not in s: s=s.replace('    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n',f'    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n    zemin_arka_{ad}: "assets/zemin_arka_{ad}.webp",\n    zemin_on_{ad}: "assets/zemin_on_{ad}.webp",\n',1)
i=s.index(f'\n  harita_{key}: {{'); e=s.index('\n  },',i); t=s[i:e]; sp=', '.join('b(%d, %d)'%tuple(b) for b in json.load(open(O+'yuva.json'))); K=C['KAHRAMAN']
t=re.sub(r'\n    takim: \{.*?\} \},','',t); t=re.sub(r'\n    spots: \[.*?\],',f'\n    spots: [{sp}], // N368: inceleyen paketi ({ad})\n    takim: {{ acik: 1, x: {C["F"][0]}, y: {C["F"][1]}, g: {C["G"]}, ust: 1, eski: [], zemin: "{ad}", kahraman: {{ x: {K[0]}, y: {K[1]} }} }},',t,count=1)
t=re.sub(r'\n    alan: \[[^\]]*\]','\n    alan: [%d, %d]'%C['ALAN'],t,count=1) if 'ALAN' in C else t
t=re.sub(r'\n    kamera: \{\},','\n    kamera: { acik: 1 },',t,count=1) if C.get('KAMERA') else t
t=re.sub(r'\n    eyUst: \d+,','',t) if C.get('EYUSTYOK') else t
t=re.sub(r'\n    (castle|ankraj): b\([^)]*\)',lambda m:'\n    %s: b(%d, %d)'%(m.group(1),*C['F']),t)
if C.get('KAMERA') and '\n    kamera:' not in t: t=t.replace('\n    y0:','\n    kamera: { acik: 1 },\n    y0:',1)
ys=json.load(open(O+'yolson.json')); mm=re.search(r'paths: \[\[',t); a=mm.end(); b=t.index(']],',a); yo=t[a:b].split('], ['); yn=[]
for y_ in yo:
    pt=[tuple(map(float,q)) for q in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',y_)]; n=min(range(len(pt)),key=lambda n:(pt[n][0]-ys[0][0])**2+(pt[n][1]-ys[0][1])**2); pt=pt[:n]+[tuple(q) for q in ys]; yn.append(', '.join('b(%d, %d)'%(round(x),round(y)) for x,y in pt))
t=t[:a]+'], ['.join(yn)+t[b:]; s=s[:i]+t+s[e:]; open(W+'kaynak/oyun.js','wb').write((s.replace('\n','\r\n') if crlf else s).encode())
print(subprocess.run(['python3','kaynak/derle.py'],cwd=W,capture_output=True,text=True).stdout[-60:],len(yn),'yol')
