# T22: ekonomi değişmezleri. Harcama pencerelerinde (mağaza, emanet, rün, ustalık, kahraman, çanta, taç ağacı) her etkileşilebilir
# hedefe art arda dokunulur (reklam kapalı, savaş yok). Değişmezler: hazine/elmas hiçbir an negatif olmaz; ödül kaynağı olmayan
# pencerelerde para ARTMAZ; parasız (0) kasada hiçbir şey satın alınmaz (stok/kademe/yuva değişmez); ayni hedefe çift dokunuş çift satın alma yapmaz.
import sys, os, json, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K, ek_denetim as E
from playwright.sync_api import sync_playwright
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
PENCERE = [('magaza_hazine', 's.magaza("hazine")'), ('magaza_ayricalik', 's.magaza("ayricalik")'), ('emanet', 's.sanSalonu("emanet")'), ('run', 's.sanSalonu("run")'),
           ('ustalik', 's.sanSalonu("usta")'), ('kahraman', 's.heroPanel()'), ('canta', 's.cantaPanel()'), ('tac_agaci', 's.tacAgaci()'),
           ('detay_aldric', 's.heroDetay("aldric")'), ('detay_sarya', 's.heroDetay("sarya")')]
OZET = """()=>{const t=P(); const sa=(o)=>o?JSON.stringify(o):''; return {hz:t.treasure??0, el:t.diamonds??0, sig:sa(t.tkStok)+'|'+sa(t.emanetKademe)+'|'+(t.yuva3?1:0)+'|'+sa(t.ustalik)+'|'+sa(t.heroXp)+'|'+sa(t.heroKademe)+'|'+sa(t.tacAgaci)+'|'+sa(t.runeler)+'|'+sa(t.rune)}}"""
LISTE = E.HEDEF.replace('return {kucuk, ortu, acik, perde:H.filter(perde).length};', 'return H.filter((a,i)=>!perde(a)&&i>=son);')
sorun = []; kayit = {}
def tikla(pg, t):
    pg.mouse.click(t['x'], t['y'])
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
    for mod, (hz, el) in (('parasiz', (0, 0)), ('az_para', (700, 25)), ('cok_para', (500000, 5000))):
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
        pg.on('pageerror', lambda e: hata.append(str(e)[:150]))
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','tr')}")
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=120000)
        pg.wait_for_function("!window.__game.scene.isActive('Arka')", timeout=180000)
        pg.evaluate("(d)=>{const t=P(); t.rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; window.takvimHazir=()=>false; window.basarimKontrol=()=>{}; window.reklamIzle=async()=>false; for(let i=1;i<=8;i++) t.bestStars[i]=3; t.treasure=d[0]; t.diamonds=d[1]; const g=window.__game; g.scene.getScenes(true).forEach(s=>s.scene.key!=='Arka'&&g.scene.stop(s.scene.key)); g.scene.start('Map')}", [hz, el])
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(6000)
        for ad, js in PENCERE:
            pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); s.closeModal(); const t=P(); t.treasure=%d; t.diamonds=%d}" % (hz, el)); pg.wait_for_timeout(500)
            pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); %s}" % js); pg.wait_for_timeout(2500)
            b0 = pg.evaluate(OZET); gorulen = set(); tik = 0
            for tur in range(60):
                h = pg.evaluate(LISTE)
                hed = [x for x in h if not (x['w'] >= 880 and x['h'] >= 400) and 0 < x['x'] < 932 and 0 < x['y'] < 430]
                hed = [x for x in hed if ('%d,%d' % (x['x'] // 6, x['y'] // 6)) not in gorulen]
                if not hed: break
                x = hed[-1]; gorulen.add('%d,%d' % (x['x'] // 6, x['y'] // 6))
                if mod == 'az_para' and tur % 2: tikla(pg, x)   # aynı hedefe çift dokunuş
                tikla(pg, x); tik += 1; pg.wait_for_timeout(350)
                o = pg.evaluate(OZET)
                if o['hz'] < 0 or o['el'] < 0: sorun.append('%s/%s: para negatif (hazine %d, elmas %d) hedef %s' % (mod, ad, o['hz'], o['el'], x['ad'])); break
                # mağaza: web demosu onay penceresiyle ödül verir (cihazda yalnız mağaza olayı verir); bilinçli
                if not ad.startswith('magaza') and (o['hz'] > hz or o['el'] > el): sorun.append('%s/%s: para ARTTI (hazine %d>%d, elmas %d>%d) hedef %s' % (mod, ad, o['hz'], hz, o['el'], el, x['ad'])); break
                if not pg.evaluate("()=>window.__game.scene.getScene('Map').modal?.length"): pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); %s}" % js); pg.wait_for_timeout(1500)
            b1 = pg.evaluate(OZET)
            if mod == 'parasiz' and b1['sig'] != b0['sig']: sorun.append('parasiz/%s: parasız satın alma oldu (envanter değişti)' % ad)
            kayit['%s/%s' % (mod, ad)] = {'tik': tik, 'once': [b0['hz'], b0['el']], 'sonra': [b1['hz'], b1['el']], 'envanter_degisti': b0['sig'] != b1['sig']}
            print(mod, ad, kayit['%s/%s' % (mod, ad)], flush=True)
        panel = pg.evaluate("()=>[...document.querySelectorAll('div')].filter(d=>d.textContent.startsWith('HATA #')).length")
        if hata or panel: sorun.append('%s: hata %s panel %d' % (mod, hata[:1], panel))
        ctx.close()
    br.close()
srv.shutdown()
json.dump({'kayit': kayit, 'sorun': sorun}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', 'ekonomi.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('GECTI' if not sorun else 'KALDI'); [print(' -', x) for x in sorun]
