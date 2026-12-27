exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
import time,random,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; G=int(time.time()//86400); HF=(G+3)//7; gi=lambda g:str((g+3)%7)
random.seed(4)
u={'o%02d'%i:{'a':random.randrange(24),'b':random.randrange(24),'h':random.choice(['aldric','sarya','velmora','thorgar']),'w':random.randrange(2400,4600),'g':{gi(d):random.randrange(300,9000) for d in range(HF*7-3,G+1) if random.random()<.8}} for i in range(int(os.environ.get('KISI','34')))}
def kur(d): R.urlopen(R.Request(SR+'/kur',json.dumps(d).encode(),method='POST')).read()
kur({f'lig/{HF}-0-1-0':{'u':u}})
def adim(pg,n=30): pg.evaluate("(n)=>{const s=%s; let z=window.__z2=Math.max(window.__z2??0,window.__game.loop.time); for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)} window.__z2=z}"%M,n)
with sync_playwright() as p:
    br,pg,errs=acik(p,*map(int,BB.split('x'))); print('G',G,gi(G))
    def c(ad): pg.wait_for_timeout(900); pg.screenshot(path=f"{OUT}/{ad}_{BB}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    pg.evaluate("(d)=>{it(d);window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s'};localStorage.removeItem('hk-lig');const s=P();s.takvim={gun:1,son:gunTarih()};s.lig=null;s.bekci=null;bekciKayit().bugun=4200;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%(SR,SR,SR),os.environ.get('DIL','tr')); pg.wait_for_timeout(9000)
    print(pg.evaluate("async()=>{await Lig.puanYaz(4200);const v=await Lig.bugun(true);return JSON.stringify([v.sira,v.t.length,v.rakip&&[ligAd(v.rakip),v.rakip.p,v.rakip.w],v.sampiyon&&ligAd(v.sampiyon),P().lig])}"),flush=True)
    pg.evaluate("()=>{const s=%s;s.closeModal();s.etkinlikler('bekci')}"%M); pg.wait_for_timeout(5000); adim(pg,40); c('lig_sekme')
    pg.evaluate("()=>{const s=%s;ligPanel(s)}"%M); pg.wait_for_timeout(5000); adim(pg,40); c('lig_tablo')
    # biri geçer, sonra dünün sonucu
    d=json.loads(R.urlopen(SR+'/hepsi').read()); k=f'lig/{HF}-0-1-0'; L=sorted(d[k]['u'].items(),key=lambda q:-q[1]['g'].get(gi(G),0)); i=[q[0][:3] for q in L].index('ben'); d[k]['u'][L[i+1][0]]['g'][gi(G)]=8999; kur(d)
    print(pg.evaluate("async()=>{const v=await Lig.bugun(true);return [v.sira,v.gecen.map(ligAd)]}"),flush=True)
    me=[q for q in d[k]['u'] if q[:3]=='ben'][0]; d[k]['u'][me]['g'][gi(G-1)]=7000; kur(d)
    print(pg.evaluate("async()=>{const l=P().lig;l.sonGun=ligGun()-1;l.rakip={g:ligGun()-1,uid:'o03'};window.__s=await Lig.hesap();return JSON.stringify([window.__s,await Lig.hesap()])}"),flush=True)
    pg.evaluate("()=>{const s=%s;s.closeModal();const q=window.__s;q.haftaSon={sira:3,yon:1,kad:1};ligSonuc(s,q)}"%M); pg.wait_for_timeout(3000); adim(pg,40); c('lig_sonuc')
    print(R.urlopen(SR+'/say').read().decode(),errs[:4]); br.close()
