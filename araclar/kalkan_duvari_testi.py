# N189: Kalkan Duvarı büyüsü (summons içinde düz nesne) hasar alınca can barı çizimi çökmemeli. Kök neden: drawBars tüm allFighters() için figurUstu(view, s.img) çağırır;
# duvarda `img` yoktu -> hp<maxHp olunca her karede TypeError ("reading 'texture'"; oyunda düşman duvara vurunca da olur, bot32 zorK yalnız sıklığı artırmıştı).
# Kullanım: python -E araclar/kalkan_duvari_testi.py (çıkış 1 = başarısız); gerileme.py t_kalkan_duvari aynı testi koşar. Negatif kontrol: img silinirse hata ÇIKMALI (test gerçekten ölçüyor).
import functools, json, os, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, zoom_olcum as Z
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
OLC = """()=>{const b=window.__game.scene.getScene('Battle'); const sp={id:'shieldWall',nameKey:'spell.shieldWall',cooldown:1,radius:140,duration:7};
 b.hero.def={...b.hero.def,spells:[sp,sp]}; b.hero.spellCd=[0,0];
 const p=b.paths[0].nearest(600,600); const n0=b.summons.length; b.castSpell(0,p.x,p.y); const w=b.summons[b.summons.length-1];
 const o={eklendi:b.summons.length-n0, imgVar:!!(w&&w.img&&w.img.texture)};
 let h1=null,h2=null; try{ w.takeHit(10); b.drawBars(); }catch(e){h1=String(e.message)}
 const img=w.img; try{ delete w.img; b.drawBars(); }catch(e){h2=String(e.message)}finally{ w.img=img; }  // N376: drawBars firlatinca img silik kaliyor, sonraki kare HATA paneli aciyordu (zamanlamaya bagli sahte kirmizi)
 return {...o,hasarliCizim:h1,negatifKontrol:h2, hp:w&&[w.hp,w.maxHp]}}"""
def degerlendir(pg, pe=()):
    hata = []
    pg.evaluate(Z.BASLAT, 24); pg.wait_for_function(Z.BEKLE, timeout=60000); pg.wait_for_timeout(1500)
    r = pg.evaluate(OLC)
    if r['eklendi'] != 1: hata.append(f'duvar summons\'a eklenmedi {r}')
    if not r['imgVar']: hata.append('duvarda img (can barı çıpası) yok')
    if r['hasarliCizim']: hata.append('hasarlı duvarda drawBars çöktü: ' + r['hasarliCizim'])
    if not r['negatifKontrol']: hata.append('negatif kontrol: img silinince hata beklenirdi (test ölçmüyor)')
    if pe: hata.append('pageerror: ' + pe[0])
    return hata
def calistir():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=1, service_workers='block'); pg = ctx.new_page(); pe = []
        pg.on('pageerror', lambda e: pe.append(str(e)[:150]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        hata = degerlendir(pg, pe); br.close()
    srv.shutdown()
    return hata, None
if __name__ == '__main__':
    h, _ = calistir(); [print('HATA', x) for x in h]; print('TAMAM' if not h else ''); sys.exit(1 if h else 0)
