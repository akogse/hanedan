import shutil,json,re,subprocess,numpy as np,cv2
from PIL import Image
P='/home/user/hanedan/notlar/inceleme/n361/'
# 1) ot katmani: paketteki avlu - depodaki avlu = yalniz h01t katmani
for f,ad in (('avlu_on','zemin_on_cimen'),('avlu_arka','zemin_arka_cimen')):
    a=np.array(Image.open(f'assets/{f}.webp').convert('RGBA'),float); b=np.array(Image.open(P+f+'.webp').convert('RGBA'),float)
    d=((np.abs(a*a[:,:,3:]/255-b*b[:,:,3:]/255).max(2)>14)).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_OPEN,np.ones((2,2)))
    m=np.clip(cv2.GaussianBlur(cv2.dilate(d,np.ones((3,3))).astype(np.float32),(0,0),1)*1.4,0,1)
    out=b.copy(); out[:,:,3]*=m; out[out[:,:,3]==0]=0
    Image.fromarray(out.astype(np.uint8)).save(f'assets/{ad}.webp',quality=92,method=6); print(ad,round(float((m>.5).mean()),3))
# 2) harita resmi ve video maskesi
old=np.hstack([cv2.imread(f'assets/tablo_stage1_tam_e_{x}.webp') for x in 'ab'])
for x in 'ab': shutil.copy(P+f'tablo_stage1_tam_e_{x}.webp',f'assets/tablo_stage1_tam_e_{x}.webp')
new=np.hstack([cv2.imread(f'assets/tablo_stage1_tam_e_{x}.webp') for x in 'ab'])
Z=cv2.resize(new,(1536,1024),interpolation=cv2.INTER_AREA); I=cv2.resize(old,(1536,1024),interpolation=cv2.INTER_AREA)
dd=cv2.morphologyEx((cv2.absdiff(Z,I).max(2)>12).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))); dd=cv2.dilate(dd,np.ones((41,41)))
p='canli/tablo_stage1_tam_genis_maske.png'; k=cv2.imread(p,-1); c=cv2.resize(dd[111:913,166:1370],(k.shape[1],k.shape[0]),interpolation=0)
k=k.copy(); once=(k[:,:,3]>30).mean(); k[c>0]=0; cv2.imwrite(p,k); print('video maske',round(float(once),3),'->',round(float((k[:,:,3]>30).mean()),3))
shutil.copy(P+'kale_buyuk.webp','assets/kale_buyuk.webp')
# 3) kod ve TABLO
s=open('kaynak/oyun.js','rb').read().decode(); crlf='\r\n' in s; s=s.replace('\r\n','\n')
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
j=s.index('var KTXT'); e=s.index('\n',j); t=s[j:e]; t,nn=re.subn(r'"assets/kale_buyuk\.webp\?v=\w+":\["assets/ktx/kale_buyuk\.ktx2[^\]]*\],','',t); print('ktx kale_buyuk',nn); s=s[:j]+t+s[e:]
rep('if (TB?.plakaBoyali) y.setAlpha(0.55);','if (TB?.plakaBoyali) y.setAlpha(0); // N366: boyali plakada eski isaret cift tas deseni yapiyordu')
rep('kis = (py, cy) => (N270AVLU.turEski ? cy : Math.max(py - H / 2 / z + hi + 0, Math.min(py + H / 2 / z - lo, cy)));',
    '// N366: dalga basi kamera turu kalenin tepesini kesmez\n      kUst = this.castle ? this.castle.y - this.castle.originY * this.castle.displayHeight - 14 / z + H / 2 / z : 1 / 0,\n      kis = (py, cy) => (N270AVLU.turEski ? cy : Math.min(Math.max(kUst, home[1]), Math.max(py - H / 2 / z + hi + 0, Math.min(py + H / 2 / z - lo, cy))));')
rep('let hy = N270AVLU.turEski ? home[1] : Math.min(','let hy = N270AVLU.turEski ? home[1] : Math.min(Math.max(kUst, home[1]), ')
rep('...(n325Doku(e, (k) => !!zt[k]) ?? []), ','...(n325Doku(e, (k) => !!zt[k]) ?? []), ...(AVLUTAKIM.acikMi(tb) && tb.takim?.zemin ? ["zemin_arka_", "zemin_on_"].map((q) => q + tb.takim.zemin).filter((k) => zt[k]) : []), ')
rep('    avlu_arka: "assets/avlu_arka.webp",\n','    avlu_arka: "assets/avlu_arka.webp",\n    zemin_arka_cimen: "assets/zemin_arka_cimen.webp", // N359(a) katman yuvasi: TABLO.takim.zemin\n    zemin_on_cimen: "assets/zemin_on_cimen.webp",\n')
rep('this.n325 = { arka, on, dir, F, KF, ayna, son: Math.hypot(D.x - F.x, D.y - F.y) * 0.15 };\n',
    'this.n325 = { arka, on, dir, F, KF, ayna, son: Math.hypot(D.x - F.x, D.y - F.y) * 0.15 };\n        for (let q of ["arka", "on"]) { let k = "zemin_" + q + "_" + TB.takim?.zemin; if (M(k)) this.n325["z" + q] = this.add.image(F.x, F.y, k).setFlipX(ayna); }\n')
rep('(T.arka.setDepth(this.castle.depth - 2), T.dir.setDepth(this.castle.depth + 0.5), T.on.setDepth(Y.dOn), T.dik?.setDepth(Y.dOn - 0.1));\n',
    '(T.arka.setDepth(this.castle.depth - 2), T.dir.setDepth(this.castle.depth + 0.5), T.on.setDepth(Y.dOn), T.dik?.setDepth(Y.dOn - 0.1));\n    for (let k of ["arka", "on"]) T["z" + k]?.setPosition(Y.x, Y.y).setOrigin(Y[k].ox, Y[k].oy).setDisplaySize(Y[k].w, Y[k].h).setDepth(T[k].depth + 0.05);\n')
i=s.index('\n  harita_stage1_tam: {'); e=s.index('\n  },',i); t=s[i:e]
yv=json.load(open(P+'yuva.json')); spots=', '.join('b(%d, %d)'%tuple(b) for a,b in yv if b)
t=re.sub(r'\n    spots: \[.*?\],',f'\n    spots: [{spots}], // N366: inceleyen paketi n361/yuva.json\n    takim: {{ acik: 1, x: 1925, y: 698, g: 1050, ust: 1, eski: [], zemin: "cimen", kahraman: {{ x: 1950, y: 972 }} }},',t,count=1)
m=re.search(r'paths: \[\[',t); a=t.index(']]',m.end()); pt=[tuple(map(float,q)) for q in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)',t[m.end():a])]
ys=json.load(open(P+'yolson.json')); n=min(range(len(pt)),key=lambda n:(pt[n][0]-ys[0][0])**2+(pt[n][1]-ys[0][1])**2)
pt=pt[:n]+[tuple(q) for q in ys]; t=t[:m.end()]+', '.join('b(%d, %d)'%(round(x),round(y)) for x,y in pt)+t[a:]
print('yol sonu',pt[-2:],'yuva',len(yv)-1 if any(b is None for a,b in yv) else len(yv))
s=s[:i]+t+s[e:]
open('kaynak/oyun.js','wb').write((s.replace('\n','\r\n') if crlf else s).encode())
