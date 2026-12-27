# düello: posta + intikam (sahte sunucu), GERÇEK fare sürüklemesi, duraklatma, muhafız kazanma oranı
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
import time,random,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; G=int(time.time()//86400); HF=(G+3)//7
S="window.__game.scene.getScene('Duello')"; HU="window.__game.scene.getScene('DuelloHud')"
def kur(d): R.urlopen(R.Request(SR+'/kur',json.dumps(d).encode(),method='POST')).read()
random.seed(4); T="aldric:%d,%d|sarya:%d,%d|velmora:%d,%d|thorgar:%d,%d"
u={'o%02d'%i:{'a':random.randrange(24),'b':random.randrange(24),'h':random.choice(['aldric','sarya','velmora','thorgar']),'w':random.randrange(2400,4600),'k':random.randrange(0,90),'t':T%(400,90,230,95,220,90,340,90),'g':{}} for i in range(12)}
kur({f'lig/{HF}-0-1-0':{'u':u}})
AD=lambda n,ms=33: "()=>{const s=%s,h=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time);for(let i=0;i<%d;i++){z+=%d;s.sys.step(z,%d);h.sys.settings.status===5&&h.sys.step(z,%d)}window.__zb=z}"%(S,HU,n,ms,ms,ms)
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H)
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    def bekle():
        for _ in range(90):
            pg.wait_for_timeout(700)
            if pg.evaluate("()=>!!%s.basladi"%S): break
    pg.evaluate("(d)=>{it(d);window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s'};localStorage.removeItem('hk-lig');const s=P();s.takvim={gun:1,son:gunTarih()};s.duello=null;s.lig=null;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%(SR,SR,SR),os.environ.get('DIL','tr')); pg.wait_for_timeout(9000)
    print(pg.evaluate("async()=>{duelloKayit().kupa=30;const l=await Lig.rakipler();window.__r=l[0];Lig.duelloYaz(l[0],true);await new Promise(r=>setTimeout(r,2500));return l.map(x=>[ligAd(x),x.w,x.k,x.t.length])}"),flush=True)
    d=json.loads(R.urlopen(SR+'/hepsi').read()); print('rakibin kutusu',{k:list(v['p'].values()) for k,v in d.items() if k.startswith('posta')},flush=True)
    ben=pg.evaluate("()=>JSON.parse(localStorage['hk-lig']).uid"); q=dict(u['o05']); kur({'posta/'+ben:{'p':{'o05':{**{k:q[k] for k in 'abhwtk'},'y':1,'z':1},'o06':{**{k:u['o06'][k] for k in 'abhwtk'},'y':0,'z':1}}}})
    print(pg.evaluate("async()=>{const l=await Lig.posta();const k=duelloKayit();return JSON.stringify([l.map(x=>[ligAd(x),x.y]),k.kupa,k.intikam.map(ligAd),(await Lig.posta()).length])}"),flush=True)
    pg.evaluate("()=>{const s=%s;s.closeModal();s.etkinlikler('duello')}"%M); pg.wait_for_timeout(5000); pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time+500;for(let i=0;i<40;i++){z+=33;s.sys.step(z,33)}}"%M); c('du_intikam')
    pg.evaluate("()=>{const s=%s;s.closeModal();s.scene.start('Duello',{rakip:window.__r})}"%M); bekle(); pg.evaluate(AD(75))
    yer="()=>{const b=%s,c=b.cameras.main,h=b.kahr[1],r=b.game.canvas.getBoundingClientRect(),k=r.width/b.scale.width;const f=(x,y)=>[r.left+(x-c.worldView.x)*c.zoom*k,r.top+(y-c.worldView.y)*c.zoom*k];return [f(h.x,h.y-100),f(1300,1600),[h.x,h.y]]}"%S
    a=pg.evaluate(yer); pg.mouse.move(*a[0]); pg.mouse.down(); pg.wait_for_timeout(900); pg.mouse.move((a[0][0]+a[1][0])/2,(a[0][1]+a[1][1])/2); pg.wait_for_timeout(900); pg.mouse.move(*a[1]); pg.wait_for_timeout(900); c('du_surukle'); pg.mouse.up(); pg.wait_for_timeout(900)
    print('surukle',a[2],pg.evaluate("()=>{const h=%s.kahr[1];return [Math.round(h.hx),Math.round(h.hy),%s.secili.id]}"%(S,S)),flush=True)
    pp=pg.evaluate("()=>{const b=%s,r=b.game.canvas.getBoundingClientRect();return [r.right-r.width*76/T,r.top+r.height*80/w]}"%S); pg.mouse.click(*pp); pg.wait_for_timeout(2500); print('duraklat',pg.evaluate("()=>[%s.dur,%s.sure.toFixed(1)]"%(S,S))); pg.wait_for_timeout(3000); print(pg.evaluate("()=>%s.sure.toFixed(1)"%S)); c('du_dur')
    # kazanma oranı: oyuncu büyüleri hemen yapar, işaretten %60 kaçar
    BOT="""()=>{const b=%s;b.dur=!1;b.tweens.resumeAll();b.time.paused=!1;let z=window.__game.loop.time+1e5,n=0;b.cameras.main.shake=()=>{};while(!b.bitti&&n++<2600){z+=40;b.sys.step(z,40);for(const o of b.uyarilar){if(o.hedefTaraf!==0)continue;o.__k??=Math.random()<.6;if(!o.__k||o.t<.3)continue;for(const h of b.kahr)if(h.sag&&b.icinde(o,h))h.git(h.x+(h.x<o.x?-1:1)*(o.rx+80),h.y)}for(const h of b.kahr)if(h.buyuT<=0)b.buyu(h)}return [b.oran(0)>b.oran(1)?1:0,b.sure.toFixed(0)]}"""%S
    for i in (0,1,2):
        L=[]
        for _ in range(4): pg.evaluate("(i)=>{const g=window.__game;duelloKayit().kul=0;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Duello',{rakip:duelloMuhafiz(i)})}",i); pg.wait_for_timeout(600); bekle(); L.append(pg.evaluate(BOT))
        print('muhafiz',i,L,flush=True)
    print(R.urlopen(SR+'/say').read().decode(),errs[:4]); br.close()
