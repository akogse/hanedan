# ittifak: boş diyar -> kur; dolu diyar -> katıl, eşleş, puan, rakip; hafta dönüşü -> sandık; ayrıl
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
import time,random,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; G=int(time.time()//86400); HF=(G+3)//7; DL=os.environ.get('DIL','tr')
def kur(d): R.urlopen(R.Request(SR+'/kur',json.dumps(d).encode(),method='POST')).read()
def hepsi(): return json.loads(R.urlopen(SR+'/hepsi').read())
random.seed(7)
def itt(a,b,c,n,mx,h=HF):
    u={f'u{a}{b}{i}':{'a':random.randrange(24),'b':random.randrange(24),'h':random.choice(['aldric','sarya','velmora','thorgar']),'w':random.randrange(900,9000),'k':random.randrange(90),'v':h,'p':random.randrange(0,mx),'pv':0,'pp':0} for i in range(n)}
    return {'a':a,'b':b,'c':c,'s':HF*100+(n if n<30 else 0),'u':u}
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H)
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DL}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    def hazir():
        for _ in range(40):
            pg.wait_for_timeout(1500)
            if pg.evaluate('''()=>{const s=%s;let o=0;const g=(c)=>{for(const x of c.list??c.children.list){if(x.text===m("lig.bekle"))o=1;if(x.list)g(x)}};g(s);return !o}'''%M): return
        print('TAKILDI')
    def ac(ek=''):
        pg.evaluate("()=>{const s=%s;%s;s.modal?.length&&s.closeModal();s.etkinlikler('ittifak')}"%(M,ek)); hazir()
        pg.evaluate("()=>{const s=%s;let z=window.__game.loop.time+500;for(let i=0;i<30;i++){z+=33;s.sys.step(z,33)}}"%M)
    def bas(yazi):
        q=pg.evaluate("""(yz)=>{const s=%s,r=s.game.canvas.getBoundingClientRect(),k=r.width/s.scale.width;let o=null;const gez=(c)=>{for(const x of c.list??c.children.list){if(x.text===yz||x.text===yz.toUpperCase()){const m=x.getWorldTransformMatrix();o??=[r.left+m.tx*k,r.top+m.ty*k]}if(x.list)gez(x)}};gez(s);return o}"""%M,yazi)
        print('bas',yazi,q,flush=True); q and pg.mouse.click(*q); pg.wait_for_timeout(1500); hazir()
    pg.evaluate("(d)=>{it(d);window.__iz=[];const F0=window.fetch;window.fetch=async(...a)=>{const t=performance.now(),r=await F0(...a);window.__iz.push([Math.round(performance.now()-t),r.status,String(a[0]).slice(-70)]);return r};window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s'};localStorage.removeItem('hk-lig');const s=P();s.takvim={gun:1,son:gunTarih()};s.ittifak=null;s.lig=null;s.diamonds=500;const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%(SR,SR,SR),DL); pg.wait_for_timeout(10000)
    TX=lambda k,**a: pg.evaluate("([k,a])=>m(k,a)",[k,a])
    ac(); c('it_ilk'); bas(TX('itt.kur')); c('it_kur'); bas(TX('itt.kurTamam')); c('it_kuruldu')
    d=hepsi(); print({k:v for k,v in d.items() if k[:3] in('itt','sav')},flush=True)
    bas(TX('itt.ayril')); bas(TX('itt.ayril')); print('ayrildi',pg.evaluate("()=>JSON.stringify(P().ittifak)"),flush=True)
    kur({'ittifak/A':itt(3,1,2,23,700),'ittifak/B':itt(8,3,5,12,500),'ittifak/C':itt(15,0,0,29,600),'ittifak/D':itt(5,6,3,30,600),f'savas/s{HF}-1-0':{'a':'D'}})
    ac(); c('it_liste'); bas(TX('itt.katil')); c('it_savas'); print(pg.evaluate("()=>JSON.stringify(P().ittifak)"),flush=True)
    pg.evaluate("()=>{Ittifak.puan(ittBekciPuan(.4));Ittifak.puan(30);for(let i=0;i<3;i++)Ittifak.puan(30)}"); pg.wait_for_timeout(4000); ac(); c('it_puan')
    id=pg.evaluate("()=>P().ittifak.id"); d=hepsi(); ben=pg.evaluate("()=>JSON.parse(localStorage['hk-lig']).uid"); print('satirim',d['ittifak/'+id]['u'][ben],'sv',d['ittifak/'+id].get('sv'),{k:v for k,v in d.items() if k.startswith('savas')},flush=True)
    # hafta dönüşü: saat bir hafta ileri
    pg.evaluate("()=>{const f=Date.now.bind(Date);Date.now=()=>f()+7*864e5;const s=%s;s.modal?.length&&s.closeModal();s.scene.start('Map')}"%M); pg.wait_for_timeout(12000); c('it_sonuc'); print(pg.evaluate("()=>JSON.stringify([P().ittifak,P().diamonds])"))
    print(pg.evaluate('()=>window.__iz.length'),pg.evaluate('()=>window.__iz.filter(x=>x[1]>=400||x[0]>1500)'))
    print(R.urlopen(SR+'/say').read().decode(),errs[:5]); br.close()
