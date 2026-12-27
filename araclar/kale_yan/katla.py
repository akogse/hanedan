exec(open('/tmp/h/hd.py').read().split('\nwith sync_playwright()')[0])
OUT='/tmp/h/ek'
# KORU: kayıt yalnız ilk açılışta yazılır, katlama sonrası yeniden açılışta oyunun kendi kaydı kalır
import inspect
exec(open('/tmp/th/araclar/n388/tk5.py').read().split('def acik')[1].split('\n\n\ndef')[0].join(['def acik','']).replace('"localStorage.setItem(','"if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem(').replace(",%s)\"",",%s)}\""))
with sync_playwright() as p:
    br,pg,errs=acik(p,905,369)
    savas(pg,22); pg.wait_for_timeout(2000)
    print(pg.evaluate("()=>{const b=%s;b.gold=9000;for(const i of [0,3])b.build?.(i,'archer');return [b.waves.index,b.waves.running,b.gold,b.towers.filter(Boolean).length,Object.getOwnPropertyNames(Object.getPrototypeOf(b)).filter(k=>/build|kur/i.test(k)).join()]}"%B),flush=True)
    pg.evaluate("()=>{const b=%s;b.gold=4321;b.castleHp=17}"%B)
    pg.screenshot(path=OUT+'/k0.jpg',type='jpeg',timeout=120000)
    pg.set_viewport_size({'width':832,'height':750})
    pg.wait_for_timeout(1500)
    print(pg.evaluate("()=>[sessionStorage.getItem('hk-katla'),(localStorage.getItem('hanedan-kusatmasi-save-v1')||'').match(/.snapshot.:.{0,140}/)?.[0]]"),flush=True)
    for i in range(16):
        pg.wait_for_timeout(10000)
        try: r=pg.evaluate("()=>{const g=window.__game;if(!g)return 'yok';const b=g.scene.getScene('Battle');return [g.scene.getScenes(true).map(s=>s.scene.key).join(),g.scene.isActive('Battle')&&b.gold,b.castleHp,b.waves?.index,b.towers?.filter(Boolean).length,JSON.stringify(P()?.snapshot??null).slice(0,80)]}")
        except Exception as e: r=str(e)[:80]
        print(i,r,flush=True)
        if isinstance(r,list) and r[1]: break
    pg.wait_for_timeout(8000); pg.screenshot(path=OUT+'/k1.jpg',type='jpeg',quality=88,timeout=120000); print(errs[:4]); br.close()
