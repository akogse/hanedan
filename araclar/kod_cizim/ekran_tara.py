exec(open('/tmp/h/kc.py').read().split('\ndef tara')[0])
import sys
OUT='/tmp/h/tam'; os.makedirs(OUT,exist_ok=True)
bas,son=int(sys.argv[1]),int(sys.argv[2])
KOD="""()=>{const R={};const g=window.__game;const W=g.scale.width,H=g.scale.height;const dosya=k=>!!(zt[k]||et[k]||(typeof KOZ_DOSYA!=='undefined'&&KOZ_DOSYA[k]));
for(const sc of g.scene.getScenes(true)){if(sc.scene.key==='Arka')continue;const c=sc.cameras.main;const gez=(o,al)=>{if(!o.visible)return;const a=al*(o.alpha??1);if(a<.05)return;if(o.list&&o.type==='Container'){o.list.forEach(q=>gez(q,a));return}
let b;try{b=o.getBounds?.()}catch{return}
let ad=null;if(o.texture&&o.type!=='Text'&&o.type!=='Video'){const k=o.texture.key;if(!dosya(k)&&!/_eski$|^__|_maske$/.test(k))ad='doku:'+k}
else if(o.type==='Graphics'&&o.commandBuffer.length)ad='Graphics<'+(o.__iz||'?').slice(0,70);
else if(['Rectangle','Arc','Ellipse','Triangle','Star','Polygon'].includes(o.type)&&(o.isFilled&&o.fillAlpha>.05||o.isStroked)){if(b&&b.width*c.zoom>W*.9&&b.height*c.zoom>H*.6)return;ad=o.type+'<'+(o.__iz||'?').slice(0,70)}
if(!ad)return;if(b&&b.width){const v=c.worldView,z=c.zoom,x=(b.x-v.x)*z,y=(b.y-v.y)*z;if(x>W||y>H||x+b.width*z<0||y+b.height*z<0)return;ad+=' '+Math.round(b.width*z)+'x'+Math.round(b.height*z)}
(R[sc.scene.key+'|'+ad]??=0);R[sc.scene.key+'|'+ad]++};sc.children.list.forEach(o=>gez(o,1))}return R}"""
with sync_playwright() as p:
    br,pg,errs=acik(p,932,430); pg.evaluate(YAMA)
    pg.evaluate("()=>{%s for(let i=21;i<=32;i++)s.bestStars[i]=3;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%hazir); pg.wait_for_timeout(14000)
    for ad,js in HARITA[bas:son]:
        try:
            pg.evaluate("()=>{const S=%s;while(S.modal?.length)S.closeModal();duyuruSira.length=0;%s;}"%(MP,js)); pg.wait_for_timeout(7000)
            pg.screenshot(path=f'{OUT}/{ad}.jpg',type='jpeg',quality=80,timeout=120000); print('##',ad,json.dumps(pg.evaluate(KOD),ensure_ascii=False),flush=True)
        except Exception as e: print('##',ad,'HATA',str(e)[:120],flush=True)
    print('hata',errs[:3]); br.close()
