# araclar/hikaye32.py içeriğini oyun.js'ye işler (tekrar çalıştırılabilir: işaretler arası yeniden yazılır)
import json,re,sys
sys.path.insert(0,'araclar'); import hikaye32 as h
p='kaynak/oyun.js'; s=open(p).read()
def js(t): return json.dumps(t,ensure_ascii=False)
def blok(dil):
    o=[f'  // HIKAYE-{dil}-BAS (araclar/hikaye32.py)']
    for n,v in h.H.items():
        for kis in ('pre','post'):
            for i,(sp,tr,en) in enumerate(v[kis]): o.append(f'  "hy.{n}.{kis}.{i}": {js(tr if dil=="TR" else en)},')
    for n,(tr,en) in h.OLAY.items(): o.append(f'  "olay.{n}": {js(tr if dil=="TR" else en)},')
    o.append(f'  // HIKAYE-{dil}-SON')
    return '\n'.join(o)+'\n'
for dil,anc in (('TR','  "sandik.ad": "Haberci Sandığı",\n'),('EN','  "sandik.ad": "Herald\'s Chest",\n')):
    b=f'  // HIKAYE-{dil}-BAS'; e=f'  // HIKAYE-{dil}-SON\n'
    if b in s: i=s.index(b); j=s.index(e,i)+len(e); s=s[:i]+blok(dil)+s[j:]
    else: assert s.count(anc)==1; s=s.replace(anc,anc+blok(dil))
# HY nesnesi
hy='var HY = {\n'+''.join(f'  {n}: {{ pre: [{", ".join(f"{{ speaker: {js(sp)}, key: {js(f"hy.{n}.pre.{i}")} }}" for i,(sp,_,__) in enumerate(v["pre"]))}], post: [{", ".join(f"{{ speaker: {js(sp)}, key: {js(f"hy.{n}.post.{i}")} }}" for i,(sp,_,__) in enumerate(v["post"]))}] }},\n' for n,v in h.H.items())+'};'
s=re.sub(r'var HY = \{.*?\n?\};',lambda m:hy,s,count=1,flags=re.S)
# vaka metinleri
for n,(tr,en) in h.VAKA.items():
    k=f'"vaka.{n}.metin": '
    idx=[m.start() for m in re.finditer(re.escape(k),s)]; assert len(idx)==2,(n,len(idx))
    for pos,txt in zip(reversed(idx),(en,tr)):
        e=s.index('",\n',pos)+1; s=s[:pos]+k+js(txt)+s[e:]
open(p,'w').write(s); print('tamam')
