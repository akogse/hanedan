# harita turu: KEY, BOY listesi; bos, dalga basi kale tepesi, dusman yolda, butun kuleler L3, dokunma
import cv2
s=open('/tmp/ipw/tk5.py').read(); i=s.index('with sync_playwright()'); exec(s[:i])
key=os.environ['KEY']; BB="window.__game.scene.getScene('Battle')"; T=os.environ.get('TUR','abc')
def cek(pg,ad): pg.screenshot(path=f"{OUT}/{key}_{ad}.jpg",type="jpeg",quality=92,timeout=180000)
with sync_playwright() as p:
    for e in os.environ['EK'].split(','):
        w,h=map(int,e.split('x')); br,pg,errs=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+key)
        savas(pg,sid); pg.wait_for_timeout(2500); cek(pg,f'{w}_bos'); print(sid,w,json.dumps(pg.evaluate(KALE)),errs[:2],flush=True)
        if 'b' in T:
            N=pg.evaluate("()=>{const b="+BB+";b.n260Tur=1;b.gold=99999;b.basarimSay=()=>{};b.mey=null;b.startNextWave();return b.paths.length}"); pg.wait_for_function("()=>{const b="+BB+";return b.enemies.length>0}",timeout=100000); im=[]
            for n,f in enumerate((.3,.88,.92,.96)):
                pg.evaluate("([f,q])=>{const b="+BB+";const e=b.enemies[0];if(e.alive){e.hp=e.maxHp;e.path=b.paths[q];e.dist=b.paths[q].length*f}}",[f,n%N]); pg.wait_for_timeout(3500)
                xy=pg.evaluate("()=>{const b="+BB+",e=b.enemies[0],c=b.cameras.main;return e&&[(e.x-c.worldView.x)*c.zoom,(e.y-c.worldView.y)*c.zoom,b.scale.gameSize.width]}"); cek(pg,'e')
                if xy: r=cv2.imread(f'{OUT}/{key}_e.jpg'); q=r.shape[1]/xy[2]; x,y=int(xy[0]*q),int(xy[1]*q); a=cv2.copyMakeBorder(r,200,200,200,200,cv2.BORDER_CONSTANT); c=a[max(0,y+90):y+280,max(0,x+60):x+340]; im.append(cv2.resize(c,(700,475)))
            while len(im)%2: im.append(im[-1]*0)
            cv2.imwrite(f'{OUT}/{key}_dusman.jpg',np.vstack([np.hstack(im[j:j+2]) for j in range(0,len(im),2)]))
        if 'c' in T:
            pg.evaluate("()=>{const b="+BB+";b.gold=99999;b.basarimSay=()=>{};b.mey=null;const T=['archer','frost','fire','ballista','storm'];b.stage.buildSpots.forEach((q,i)=>{b.build(i,T[i%5]);const t=b.towers[i];if(t){t.insaBitir?.();t.level=3;t.applyArt()}})}")
            pg.evaluate("()=>{const b="+BB+";b.tweens.timeScale=25;b.time.timeScale=25;b.anims.globalTimeScale=4}")
            pg.wait_for_function("()=>{const b="+BB+";return b.towers.every(t=>!t||(!t.insaGr&&!b.tweens.isTweening(t.sprite)))}",timeout=170000); pg.wait_for_timeout(int(os.environ.get('BEK','9000'))); cek(pg,f'{w}_kule')
            print('orta dokunma',pg.evaluate("()=>{const b="+BB+";return b.towers.map((t,n)=>{const o=b.hitTower(t.x,t.y-40);return (typeof o=='number'?o:b.towers.indexOf(o))===n}).every(Boolean)}"),errs[:2],flush=True)
        br.close()
