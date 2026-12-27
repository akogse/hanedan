# hesap: bağla (yeni) -> yedek -> ikinci telefon (seçim) -> buluttan al -> başka telefonda ilerleme -> sil
exec(open('/tmp/h/hd_s.py').read().split('\nwith sync_playwright()')[0])
import time,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; DL=os.environ.get('DIL','tr')
hepsi=lambda: json.loads(R.urlopen(SR+'/hepsi').read())
FB="window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s',apple:{authorize:async()=>({response:{identityToken:'apple1',authorizationCode:'kod'}})}}"%(SR,SR,SR)
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H); pg.add_init_script(FB)
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DL}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    def adim(n=40): pg.evaluate("(n)=>{const s=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time+300);for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)}window.__zb=z}"%M,n)
    TX=lambda k: pg.evaluate("(k)=>m(k)",k)
    def bas(yz):
        q=pg.evaluate("""(yz)=>{const s=%s,r=s.game.canvas.getBoundingClientRect(),k=r.width/s.scale.width;let o=null;const gez=(c)=>{for(const x of c.list??c.children.list){if(x.text&&x.text.includes(yz)){const m=x.getWorldTransformMatrix();o=[r.left+m.tx*k,r.top+m.ty*k]}if(x.list)gez(x)}};gez(s);return o}"""%M,yz)
        print('bas',yz,q,flush=True); q and pg.mouse.click(*q); pg.wait_for_timeout(9000)
    harita="(d)=>{it(d);%s;const s=P();s.takvim={gun:1,son:gunTarih()};s.hesapSoruldu=0;s.lig=null;s.ittifak=null;j();const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%FB
    pg.evaluate("()=>{P().bestStars={1:3,2:2};P().diamonds=777;j()}")
    print(pg.evaluate("async()=>{%s;const r=await Hesap.baglan();return [r,localStorage['hk-bulut']]}"%FB))
    print('ikinci telefon', pg.evaluate("async()=>{localStorage.removeItem('hk-lig');localStorage.removeItem('hk-bulut');P().diamonds=5;P().bestStars={1:1};j();return 1}"))
    pg.reload(wait_until='commit'); pg.wait_for_function("()=>window.__game&&window.__game.scene.isActive('Arka')",timeout=120000)
    print('elinde',pg.evaluate("()=>P().diamonds"), pg.evaluate("async()=>{const r=await Hesap.baglan();window.__uz=r;setTimeout(()=>Hesap.uygula(r),300);return [r.n,r.y,r.e]}"),flush=True)
    pg.wait_for_timeout(4000); pg.wait_for_function("()=>window.__game&&window.__game.scene.isActive('Arka')",timeout=120000)
    print('sonra (777, {1:3,2:2})',pg.evaluate("()=>[P().diamonds,P().bestStars,localStorage['hk-bulut'],JSON.parse(localStorage['hanedan-kusatmasi-save-v1-onceki']).diamonds]"),flush=True)
    # yeniden baglanan yeni oyuncu + iki telefon: eski surumlu telefon yazamaz
    print('eski telefon yazimi',pg.evaluate("async()=>{localStorage['hk-bulut']=JSON.stringify({bagli:true,n:0,son:'x',z:0});try{await Hesap.gonder();return 'YAZDI'}catch(e){return e.message}}"))
    print('sil',pg.evaluate("async()=>{await Hesap.sil();return [localStorage['hk-lig'],localStorage['hk-bulut']]}"),{k:v for k,v in hepsi().items()})
    print(R.urlopen(SR+'/say').read().decode(),errs[:5]); br.close()
