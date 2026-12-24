# her kulenin sprite alfa siluetinden ekranda ne kadarinin onundeki kulelerce ortuldugu
import re
s=open('/tmp/ipw/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
J="""()=>{const b=window.__game.scene.getScene('Battle');return b.towers.map((t,i)=>{if(!t)return null;const c=[t.sprite,t.img,t.gorsel,t.body,t.image,t].find(q=>q&&q.getBounds&&q.texture);const o=c?c.getBounds():(t.getBounds?t.getBounds():null);return{i,anah:Object.keys(t).slice(0,60),tip:t.type||t.id||t.kind,x:t.x,y:t.y,b:o&&[o.x,o.y,o.width,o.height],tex:c&&c.texture.key,fr:c&&c.frame.name}})}"""
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390); key='stage1_tam'
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
    pg.evaluate("([k,t])=>{TABLO['harita_'+k].takim=t;}",[key,json.loads(os.environ['TK'])[key]]); savas(pg,sid); pg.wait_for_timeout(60000)
    pg.screenshot(path=f"{OUT}/{key}_844_bos.jpg",type="jpeg",quality=92,timeout=180000)
    KU=KULE.replace("o[i%5]","(window.__tip||o[i%5])"); tip=os.environ.get('TIP')
    if tip: pg.evaluate("t=>{window.__tip=t}",tip)
    pg.evaluate(KU); pg.wait_for_function("()=>{const b=window.__game.scene.getScene(\"Battle\");return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=150000); pg.wait_for_timeout(45000); pg.screenshot(path=f"{OUT}/{key}_844_kule{tip or ''}.jpg",type="jpeg",quality=92,timeout=180000)
    if os.environ.get('MAXS'):
        print(pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');return b.towers.map(t=>{for(let k=0;k<2;k++){try{b.gold=99999;t.upgrade();t.insaBitir()}catch(e){return String(e).slice(0,80)}}return [t.level,t.sprite.texture.key]})}")); pg.wait_for_timeout(60000)
        pg.screenshot(path=f"{OUT}/{key}_844_maks{tip or ''}.jpg",type="jpeg",quality=92,timeout=180000)
    r=pg.evaluate(J); print(json.dumps(r[:1])); [print(q and {k:q[k] for k in q if k!='anah'}) for q in r]; print(errs)
    br.close()
