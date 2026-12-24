# her kulenin sprite alfa siluetinden ekranda ne kadarinin onundeki kulelerce ortuldugu
import re
s=open('/tmp/ipw/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
J="""()=>{const b=window.__game.scene.getScene('Battle');return b.towers.map((t,i)=>{if(!t)return null;const c=[t.sprite,t.img,t.gorsel,t.body,t.image,t].find(q=>q&&q.getBounds&&q.texture);const o=c?c.getBounds():(t.getBounds?t.getBounds():null);return{i,anah:Object.keys(t).slice(0,60),tip:t.type||t.id||t.kind,x:t.x,y:t.y,b:o&&[o.x,o.y,o.width,o.height],tex:c&&c.texture.key,fr:c&&c.frame.name}})}"""
with sync_playwright() as p:
    br,pg,errs=acik(p,844,390); key='stage1_tam'
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
    pg.evaluate("([k,t])=>{TABLO['harita_'+k].takim=t;}",[key,json.loads(os.environ['TK'])[key]]); savas(pg,sid); pg.wait_for_timeout(60000)
    pg.screenshot(path=f"{OUT}/{key}_844_bos.jpg",type="jpeg",quality=92,timeout=180000)
    pg.evaluate("()=>{window.__m=1;const b=window.__game.scene.getScene('Battle');b.meydanMesaj=()=>{}}")
    for tip in os.environ['TIP'].split(','):
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle');b.towers.slice().forEach(t=>{try{t&&t.destroy&&t.destroy()}catch(e){}});b.towers.length=0}") if tip!=os.environ['TIP'].split(',')[0] else 0
        print(tip,pg.evaluate("(tp)=>{const b=window.__game.scene.getScene('Battle');b.gold=99999;b.basarimSay=()=>{};b.stage.buildSpots.forEach((q,i)=>{b.build(i,tp)});return b.towers.map(t=>{if(!t)return 0;t.insaBitir&&t.insaBitir();t.level=3;t.applyArt();return t.sprite.texture.key})}",tip),flush=True)
        pg.wait_for_function("()=>{const b=window.__game.scene.getScene('Battle');return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=150000); pg.wait_for_timeout(110000)
        pg.screenshot(path=f"{OUT}/{key}_844_{tip}3.jpg",type="jpeg",quality=92,timeout=180000)
    print(errs); br.close()
