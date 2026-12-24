import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
lib.URL='http://127.0.0.1:8796/index.html'
with sync_playwright() as p:
  br,pg,errs=acik(p,844,390); savas(pg,2); pg.wait_for_timeout(4000)
  print(pg.evaluate("""()=>{const g=window.__game,h=g.scene.getScene('Hud'),wp=h.wavePreview; const c=g.canvas.getBoundingClientRect();
   return {vis:wp.visible,alpha:wp.alpha,x:wp.x,y:wp.y,scale:[wp.scaleX,wp.scaleY],cam:[h.cameras.main.zoom,h.cameras.main.scrollX],n:wp.list.length,
    ch:wp.list.map(o=>({t:o.type,key:o.texture?.key,a:o.alpha,vis:o.visible,x:o.x,y:o.y,w:o.displayWidth,mask:!!o.mask,tex:o.texture?o.texture.key!=='__MISSING':null})),
    prev:g.scene.getScene('Battle').waves.preview(0), gates:h.gates.map(s=>({x:s.c.x,y:s.c.y,v:s.c.visible,path:s.path}))}}"""),errs[:2])
  br.close()
