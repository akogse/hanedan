import sys; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
lib.URL='http://127.0.0.1:8796/index.html'
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_stage99_tam')
    savas(pg,sid); pg.wait_for_timeout(2500)
    r=pg.evaluate("""()=>{const g=window.__game,c=g.canvas.getBoundingClientRect(),k=c.width/g.scale.width;const out=[];
      for(const sc of g.scene.getScenes(true)){ if(!sc.children) continue; for(const o of sc.children.list){ const t=o.texture&&o.texture.key||''; if(/madalyon|dusman/i.test(t)||(o.list&&o.list.some&&o.list.some(q=>/madalyon/i.test(q.texture&&q.texture.key||'')))){const b=o.getBounds();out.push([sc.scene.key,t,o.type,c.left+b.x*k,c.top+b.y*k,b.width*k,b.height*k])}}}
      return out}""")
    print(r)
    if r:
        t=r[0]; x,y,w,h=t[3],t[4],t[5],t[6]; pad=14
        pg.screenshot(path='t270/notlar/inceleme/n289/madalyon_844.png',clip=dict(x=max(0,x-pad),y=max(0,y-pad),width=w+2*pad,height=h+2*pad))
    br.close()
