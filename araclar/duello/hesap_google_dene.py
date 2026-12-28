# hesap: bağla (yeni) -> yedek -> ikinci telefon (seçim) -> buluttan al -> başka telefonda ilerleme -> sil
exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
import time,urllib.request as R
OUT='/tmp/h/ek'; SR='http://127.0.0.1:8911'; DL=os.environ.get('DIL','tr')
hepsi=lambda: json.loads(R.urlopen(SR+'/hepsi').read())
FB="window.__FB={proje:'x',anahtar:'y',kok:'%s',giris:'%s',jeton:'%s',google:{giris:async()=>({jeton:'google1'})},istemci:'x'}"%(SR,SR,SR)
with sync_playwright() as p:
    W,H=map(int,BB.split('x')); br,pg,errs=acik(p,W,H); pg.add_init_script(FB)
    def c(ad): pg.wait_for_timeout(700); pg.screenshot(path=f"{OUT}/{ad}_{BB}_{DL}.jpg",type='jpeg',quality=90,timeout=120000); print(ad,flush=True)
    def adim(n=40): pg.evaluate("(n)=>{const s=%s;let z=window.__zb=Math.max(window.__zb??0,window.__game.loop.time+300);for(let i=0;i<n;i++){z+=33;s.sys.step(z,33)}window.__zb=z}"%M,n)
    TX=lambda k: pg.evaluate("(k)=>m(k)",k)
    def bas(yz):
        q=pg.evaluate("""(yz)=>{const s=%s,r=s.game.canvas.getBoundingClientRect(),k=r.width/s.scale.width;let o=null;const gez=(c)=>{for(const x of c.list??c.children.list){if(x.text&&x.text.includes(yz)){const m=x.getWorldTransformMatrix();o=[r.left+m.tx*k,r.top+m.ty*k]}if(x.list)gez(x)}};gez(s);return o}"""%M,yz)
        print('bas',yz,q,flush=True); q and pg.mouse.click(*q); pg.wait_for_timeout(9000)
    harita="(d)=>{it(d);%s;const s=P();s.takvim={gun:1,son:gunTarih()};s.hesapSoruldu=0;s.lig=null;s.ittifak=null;j();const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}"%FB
    pg.evaluate(harita,DL); pg.wait_for_timeout(9000); adim(130); pg.wait_for_timeout(1500); adim(30); c('gg_oneri')
    bas(TX('hesap.google')); c('gg_guvende'); d=hepsi(); print({k:{q:(v[q] if q!='v' else len(v[q])) for q in v} for k,v in d.items() if k.startswith('kayit')},pg.evaluate("()=>localStorage['hk-bulut']"))
    # ilerleme -> yeni yedek
    print(pg.evaluate("async()=>{P().diamonds=777;j();Hesap.iste(!0);await new Promise(r=>setTimeout(r,6000));return localStorage['hk-bulut']}"),flush=True)
    # ikinci telefon: yeni anonim kimlik, farklı ilerleme
    pg.evaluate("()=>{localStorage.removeItem('hk-lig');localStorage.removeItem('hk-bulut');P().diamonds=5;j();const s=%s;s.closeModal()}"%M)
    pg.reload(wait_until='commit'); pg.wait_for_function("()=>window.__game&&window.__game.scene.isActive('Arka')",timeout=120000); pg.wait_for_timeout(4000)
    pg.evaluate("(d)=>{it(d);const g=window.__game;g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key));g.scene.start('Map')}",DL); pg.wait_for_timeout(9000); adim(20)
    pg.evaluate("()=>{const s=%s;s.modal?.length&&s.closeModal();s.settings()}"%M); pg.wait_for_timeout(1500); adim(30); c('gg_ayar')
    bas(TX('hesap.dugme')); adim(20); c('gg_ac'); bas(TX('hesap.google')); adim(20); c('gg_sec')
    print('uid',pg.evaluate("()=>JSON.parse(localStorage['hk-lig']).uid"),list(d))
    q=pg.evaluate("()=>{const s=%s;let l=[];const gez=(c)=>{for(const x of c.list??c.children.list){if(x.text===m('hesap.surdur'))l.push(x.getWorldTransformMatrix().tx);if(x.list)gez(x)}};gez(s);return l}"%M); print(q)
    # buluttakini seç: sayfa yenilenir
    pg.evaluate("async()=>{const u=Lig.belge(await Lig.ist('GET','kayit/'+await Lig.uid()));setTimeout(()=>Hesap.uygula(u),300)}"); pg.wait_for_timeout(9000); pg.wait_for_function("()=>window.__game&&typeof P==='function'",timeout=120000)
    print('elmas (777 olmali)',pg.evaluate("()=>JSON.parse(localStorage['hanedan-kusatmasi-save-v1']).diamonds"),pg.evaluate("()=>localStorage['hk-bulut']"),flush=True)
    pg.wait_for_function("()=>window.__game.scene.isActive('Arka')",timeout=120000)
    print('gonder ayni kayit',pg.evaluate("async()=>{const a=localStorage['hk-bulut'];await Hesap.gonder();return a===localStorage['hk-bulut']}"))
    print('iptal',pg.evaluate("async()=>{const e=__FB.google;__FB.google={giris:async()=>({iptal:true})};const r=[await Hesap.baglan(),await Hesap.sil()];__FB.google=e;return r}"));print('sil',pg.evaluate("async()=>{await Hesap.sil();return [localStorage['hk-lig'],localStorage['hk-bulut']]}"),{k:v for k,v in hepsi().items()})
    print(R.urlopen(SR+'/say').read().decode(),errs[:5]); br.close()
