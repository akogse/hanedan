# yeni görseller oyunda: harita düğmeleri, düello (kart, savaş, sonuç), lig, ittifak
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
import time,random,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; G=int(time.time()//86400); HF=(G+3)//7; DL=os.environ.get('DIL','tr')
def kur(d): R.urlopen(R.Request(SR+'/kur',json.dumps(d).encode(),method='POST')).read()
random.seed(4); T_="aldric:400,90|sarya:230,95|velmora:220,90|thorgar:340,90"; hz=lambda: random.choice(['aldric','sarya','velmora','thorgar'])
u={'o%02d'%i:{'a':random.randrange(24),'b':random.randrange(24),'h':hz(),'w':random.randrange(2400,4600),'k':random.randrange(0,90),'t':T_,'g':{str((G+3)%7):random.randrange(500,9000)}} for i in range(24)}
def itt(a,b,c,n,mx): 
    q={f'u{a}{b}{i}':{'a':random.randrange(24),'b':random.randrange(24),'h':hz(),'w':random.randrange(900,9000),'k':3,'v':HF,'p':random.randrange(0,mx),'pv':0,'pp':0} for i in range(n)}; return {'a':a,'b':b,'c':c,'s':HF*100+(n if n<30 else 0),'u':q}
kur({f'lig/{HF}-2-0-0':{'u':u},'ittifak/A':itt(3,1,2,23,700),'ittifak/B':itt(8,3,5,12,500),'ittifak/C':itt(15,0,0,28,600),'ittifak/D':itt(5,6,3,30,600),f'savas/s{HF}-1-0':{'a':'D'}})
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H)
    def c(ad): pg.wait_for_timeout(900); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DL}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    def adim(n=40): pg.evaluate("(n)=>{const s=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time+300);for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)}window.__zb=z}"%M,n)
    SF="g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key))"
    pg.evaluate("(d)=>{it(d);window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s'};localStorage.removeItem('hk-lig');const s=P();s.takvim={gun:1,son:gunTarih()};s.duello=null;s.ittifak=null;s.hesapSoruldu=1;s.lig={kad:2,hafta:0,id:null,a:3,b:4,g:{},sonGun:0};const g=window.__game;%s;g.scene.start('Map')}"%(SR,SR,SR,SF),DL); pg.wait_for_timeout(9000); adim(); c('y_harita')
    pg.evaluate("async()=>{duelloKayit().kupa=31;duelloKayit().intikam=[{uid:'o05',a:3,b:5,h:'velmora',w:3400,k:44,t:'%s'}];await Lig.puanYaz(5200);await Ittifak.katil('C');Ittifak.puan(110);await Ittifak.bugun()}"%T_)
    for ad,js,bek in (('y_lig','ligPanel(s)',9000),('y_duello',"s.etkinlikler('duello')",7000),('y_ittifak',"s.etkinlikler('ittifak')",14000)):
        pg.evaluate("()=>{const s=%s;s.modal?.length&&s.closeModal();%s}"%(M,js)); pg.wait_for_timeout(bek)
        for _ in range(30):
            if not pg.evaluate('''()=>{const s=%s;let o=0;const g=(c)=>{for(const x of c.list??c.children.list){if(x.text===m("lig.bekle"))o=1;if(x.list)g(x)}};g(s);return o}'''%M): break
            pg.wait_for_timeout(1500)
        adim(); pg.wait_for_timeout(1200); c(ad)
    for gal in (1,0):
        pg.evaluate("()=>{const g=window.__game;%s;duelloKayit().kul=0;g.scene.start('Duello',{rakip:duelloMuhafiz(1)})}"%SF)
        for _ in range(90):
            pg.wait_for_timeout(700)
            if pg.evaluate("()=>!!window.__game.scene.getScene('Duello').basladi"): break
            
        AD="(n)=>{const s=window.__game.scene.getScene('Duello'),h=window.__game.scene.getScene('DuelloHud');let z=window.__zc=Math.max(window.__zc??0,window.__game.loop.time);for(let i=0;i<n;i++){z+=33;s.sys.step(z,33);h.sys.settings.status===5&&h.sys.step(z,33)}window.__zc=z}"
        pg.evaluate(AD,120 if gal else 60); gal and c('y_savas')
        gal and pg.evaluate("()=>{const h=window.__game.scene.getScene('DuelloHud');}"); pg.evaluate("(g)=>{const b=window.__game.scene.getScene('Duello');b.bitir(!!g)}",gal); pg.evaluate(AD,60); pg.wait_for_timeout(2500); pg.evaluate(AD,30); c('y_zafer' if gal else 'y_yenilgi')
    print(errs[:5]); br.close()
