import sys,os
OUT='/tmp/h/mg'; os.makedirs(OUT,exist_ok=True); sys.argv=['x',OUT,'8904']; BB=os.environ.get('BB','844x390'); os.environ['EK']=BB; os.chdir('/tmp/th')
s=open('araclar/n388/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i].replace('device_scale_factor=2','device_scale_factor=%s'%os.environ.get('DSF','2')))
import re
M=re.search(r'''^M *= *(["'])(.*)\1''',open('araclar/gerileme.py').read(),re.M)[2]
SV="window.__game.scene.getScenes(true).find(q=>q.magaza)"
IS=[("pazar",'s.magaza("pazar")'),("ayr",'s.magaza("ayricalik")'),("al",'P().magaza={}; s.magaza("hami"); s.satinAl("p6",0,0,s.modal.at(-1))'),('hazine','s.magaza("hazine")'),('hami','s.magaza("hami")'),('hamiAl','magazaTeslim("p6"); s.magaza("hami")'),('yildiz','P().heroYildiz={aldric:2}; P().bestStars={1:3,2:3}; s.heroDetay("aldric")')]
if os.environ.get('SEC'): IS=[q for q in IS if q[0] in os.environ['SEC'].split(',')]
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x'))); print('acik',pg.evaluate("()=>window.__game.scene.getScenes(true).map(q=>q.sys.settings.key).join()"),flush=True)
    if not pg.evaluate("()=>!!("+M+"?.magaza&&"+M+".sys.isActive())"): pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true)[0].scene.start('Map')}"); pg.wait_for_timeout(9000)
    for ad,js in IS:
        try:
            pg.evaluate("()=>{const s=%s; s.closeModal(); %s}"%(M,js)); pg.wait_for_timeout(5000); pg.evaluate("()=>{const s=%s; let z=window.__game.loop.time; for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}}"%M); pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=92,timeout=120000); print(ad,flush=True)
        except Exception as e: print('HATA',ad,str(e)[:300],flush=True)
    if 'al' in os.environ.get('SEC','al').split(','):
        pg.evaluate("()=>{const s=%s; s.closeModal(); P().magaza={}; P().heroYildiz={aldric:1}; s.magaza('hami')}"%M); pg.wait_for_timeout(3000)
        pg.evaluate("()=>{const s=%s; s._t=1; const e=s.modal.at(-1); const f=s.satinAl; const a0=F; s.satinAl('p6',0,0,e); const k=s.children.list.at(-1); const b=[]; const g=(o)=>{o.list?.forEach(g); o.text&&b.push(o.text)}; g(k); console.log(b.join('|')); window.__k=k}"%M); pg.wait_for_timeout(1500); pg.screenshot(path=f"{OUT}/onay_{BB}.jpg",type='jpeg',quality=92,timeout=120000)
        w_,h_=map(int,BB.split('x')); print(pg.evaluate("()=>{const c=window.__k.list.find(q=>q.list); const m=c.getWorldTransformMatrix(); const cam=window.__k.scene.cameras.main; return [m.tx-170*m.a,m.ty+130*m.d,cam.zoom,cam.scrollX,window.__game.scale.displaySize.width,window.__game.scale.width]}"))
        r=pg.evaluate("()=>{const c=window.__k.list.find(q=>q.list),k=c.getWorldTransformMatrix(),g=window.__game; const s=g.canvas.getBoundingClientRect(); const cam=window.__k.scene.cameras.main; return [s.left+(k.tx-170*k.a-cam.worldView.x)*cam.zoom*s.width/g.scale.width,s.top+(k.ty+130*k.d-cam.worldView.y)*cam.zoom*s.height/g.scale.height]}"); print('dokun',r); pg.mouse.move(*r); pg.wait_for_timeout(300); pg.mouse.down(); pg.wait_for_timeout(300); pg.mouse.up(); pg.wait_for_timeout(14000); pg.evaluate("()=>{const s=%s; let z=window.__game.loop.time; for(let i=0;i<60;i++){z+=33;s.sys.step(z,33)}}"%M); pg.wait_for_timeout(5000); pg.evaluate("()=>{const s=%s; let z=window.__game.loop.time; for(let i=0;i<60;i++){z+=33;s.sys.step(z,33)}}"%M); pg.wait_for_timeout(4000)
        pg.screenshot(path=f"{OUT}/alindi_{BB}.jpg",type='jpeg',quality=92,timeout=120000); print(pg.evaluate("()=>JSON.stringify([P().magaza,P().diamonds,P().taslar,pazarHazineSinir(),katlaSinir(),bedavaOnarim()])")); pg.evaluate("()=>%s.closeModal()"%M); pg.wait_for_timeout(3000); pg.screenshot(path=f"{OUT}/harita_{BB}.jpg",type='jpeg',quality=92,timeout=120000)
    print(errs[:4]); br.close()
