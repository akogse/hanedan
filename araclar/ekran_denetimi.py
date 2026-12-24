# N116: ekran bazında T12, T14–T22 denetimi (geçitle aynı ekran listesi). WebKit ile koşunca T11 (cihaz yakınlığı) da ölçülür.
# Kullanım: python araclar/ekran_denetimi.py [chrome|webkit] [tr,en] [durum,durum] [--kayit]   (--kayit: yalnız T17 eski/bozuk kayıt turu)
# Sonuç: notlar/inceleme/gecit/ekran_<motor>.json  {dil: {ekran: {T: [bulgu]}}}; T17 -> ekran_kayit.json
import json, os, sys, re, threading, functools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
import ek_denetim as E
from playwright.sync_api import sync_playwright

KAYIT = '--kayit' in argv
argv = [a for a in argv if a != '--kayit']
MOTOR = argv[1] if len(argv) > 1 else 'chrome'
DILLER = (argv[2] if len(argv) > 2 else 'tr,en').split(',')
SEC = argv[3].split(',') if len(argv) > 3 else None
CIKTI = os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit')

HZ_KUR = """()=>{const r=window.requestAnimationFrame.bind(window); window.__hz=0;
  window.requestAnimationFrame=cb=>window.__hz?setTimeout(()=>cb(performance.now()),1000/window.__hz-1):r(cb)}"""
# görünür yazılar (dünya değil arayüz): T12/T14 karşılaştırması ve T20/T21 metin taraması
YAZILAR = r"""()=>{const g=window.__game, L=[];
  for(const sc of g.scene.getScenes(true).filter(s=>!['Arka','Boot','Battle'].includes(s.scene.key))){
    const gez=(o,a)=>{ if(!o.visible||a*(o.alpha??1)<0.5) return; if(o.type==='Container'){o.list.forEach(c=>gez(c,a*(o.alpha??1))); return;}
      if(o.type==='Text'&&o.text.trim()){const b=o.getBounds(); if(b.right>0&&b.bottom>0&&b.x<g.scale.width&&b.y<g.scale.height) L.push([o.text,Math.round(b.centerX),Math.round(b.centerY),o.style.fontSize])}};
    sc.children.list.forEach(o=>gez(o,1)); }
  return L}"""
SAYIM = """()=>{const g=window.__game; let n=0,t=0,z=0; const gez=o=>{n++; if(o.list&&o.type==='Container') o.list.forEach(gez)};
  for(const sc of g.scene.getScenes(true).filter(s=>s.scene.key!=='Arka')){sc.children.list.forEach(gez); t+=sc.tweens.getTweens().length; z+=sc.time._active.length}
  return {nesne:n, tween:t, sayac:z, doku:g.textures.getTextureKeys().length}}"""
# dokunulabilir en üst hedeflerin ekran merkezleri (tam ekran perdeler hariç)
HEDEFLER = """()=>{const g=window.__game, cv=g.canvas.getBoundingClientRect(), K=cv.height/g.scale.height, H=[];
  for(const sc of g.scene.getScenes(true).filter(s=>!['Arka','Boot'].includes(s.scene.key))){const cam=sc.cameras.main, wv=cam.worldView;
    const gez=o=>{ if(!o.visible||(o.alpha??1)<0.3) return; if(o.input&&o.input.enabled){const m=o.getWorldTransformMatrix(), sb=o.scrollFactorX===0, z=cam.zoom;
        const x=(sb?m.tx:(m.tx-wv.x)*z)*K, y=(sb?m.ty:(m.ty-wv.y)*z)*K, w=(o.width||0)*Math.hypot(m.a,m.b)*K; if(x>4&&y>4&&x<cv.width-4&&y<cv.height-4&&w<cv.width*0.6) H.push([x,y])}
      if(o.list) o.list.forEach(gez)}; sc.children.list.forEach(gez)}
  const c=g.canvas.getBoundingClientRect(); return H.map(([x,y])=>[x+c.x,y+c.y])}"""
PARA = """()=>{const s=P(), o={}; for(const k of ['gold','treasure','diamonds','toz','hazine','elmas']) if(typeof s[k]==='number') o[k]=s[k]; const b=window.__game.scene.getScene('Battle'); if(window.__game.scene.isActive('Hud')) o.altin=b.gold; return o}"""
MODAL = "()=>{const g=window.__game, m=g.scene.getScene('Map'); return g.scene.isActive('Map')&&!g.scene.isActive('Hud')?(m.modal?.length??0):-1}"
# açık pencere sayısı = dokunulabilir tam ekran perde sayısı (modal.length pencerenin NESNE sayısıdır, pencere sayısı değil: yanlış bulgu veriyordu)
PERDE = "()=>{const m=window.__game.scene.getScene('Map'); return window.__game.scene.isActive('Map')?m.children.list.filter(o=>o.type==='Rectangle'&&o.width===6000&&o.input?.enabled).length:0}"
SESLER = "()=>window.__game.sound.sounds.filter(s=>s.isPlaying&&!s.isPaused&&(s.volume??1)>0).map(s=>s.key).slice(0,4)"

YASAK = re.compile(r'yakında|yapım aşamasında|\bsoon\b|coming|\btodo\b|lorem|\bbeta\b|\bdemo\b|\btest\b', re.I)
BOZUK = re.compile(r'undefined|\bNaN\b|\bnull\b|\[object|\{[a-zA-Z0-9_]+\}|^[a-z]+(\.[a-zA-Z0-9_]+)+$', re.M)
TR_HARF = re.compile(r'[ğşıİĞŞ]')

def metin_bulgu(yz, dil):
    t20, t21 = [], []
    for s, *_ in yz:
        if YASAK.search(s): t20.append('yarım ürün ifadesi: ' + s[:60])
        if BOZUK.search(s): t21.append('çözülmemiş metin: ' + s[:60])
        if dil == 'en' and TR_HARF.search(s) and s.strip() not in ('Türkçe',): t21.append('EN ekranda Türkçe: ' + s[:60])
        if re.search(r'(?<![\d.,])\d{5,}(?![\d.,])', s): t21.append('binlik ayraçsız sayı: ' + s[:60])
    return t20[:4], t21[:4]

def normal(yz):
    return sorted((re.sub(r'\d+', '#', s), x, y) for s, x, y, _ in yz)

def yerlesim_farki(a, b):
    a, b = normal(a), normal(b)
    kalan = list(b); eksik = []
    for s, x, y in a:
        i = next((i for i, (s2, x2, y2) in enumerate(kalan) if s2 == s and abs(x - x2) <= 12 and abs(y - y2) <= 12), None)
        if i is None: eksik.append(s[:30])
        else: kalan.pop(i)
    return eksik[:3] + [s[:30] for s, _, _ in kalan][:3]

def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    koken = f'http://127.0.0.1:{srv.server_address[1]}'
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    harita = [(a, j) for a, j in K.HARITA if not SEC or a in SEC]
    savas = [v for v in K.SAVAS if not SEC or v[0] in SEC]
    sonuc = {}
    with sync_playwright() as p:
        br = p.webkit.launch() if MOTOR == 'webkit' else p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])

        def baslat(ham_kayit, dis):
            ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page(); hata = []
            pg.on('pageerror', lambda e: hata.append(str(e)[:160]))
            def yol(r):
                if r.request.url.startswith(koken) or r.request.url.startswith(('data:', 'blob:')): r.continue_()
                else: dis.append(r.request.url[:100]); r.abort()
            pg.route('**/*', yol)
            pg.add_init_script('(%s)()' % HZ_KUR)
            pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(ham_kayit))
            pg.goto(koken + '/index.html')
            pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=180000)
            pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=240000)
            return ctx, pg, hata

        def haritaya(pg):
            pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
            pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=90000); pg.wait_for_timeout(3500)

        def ac_h(pg, js, bek=1800):
            if not pg.evaluate("()=>window.__game.scene.isActive('Map')&&!window.__game.scene.isActive('Hud')"): haritaya(pg)
            pg.evaluate(f"()=>{{const s={K.M}; for(let i=0;i<4&&s.modal?.length;i++) s.closeModal(); s.children.list.filter(o=>o.depth>=190&&o.active).forEach(o=>o.destroy()); {js}}}")
            pg.wait_for_timeout(bek)

        def ac_s(pg, sid, js, bek):
            pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=120000); pg.wait_for_timeout(3000)
            if js: pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; {js}}}")
            pg.wait_for_timeout(bek)

        def denetle(pg, hata, dis, ac, savasta, dil):
            r = {}
            def bitir(t, bulgu): r[t] = bulgu + ['sayfa hatası: ' + h for h in hata[:2]]; hata.clear()
            dis.clear(); ac(); yz = pg.evaluate(YAZILAR)
            bitir('T18', ['dış ağ isteği: ' + u for u in dis[:3]])  # ağ yokken de açılmalı: yerel olmayan her istek kesildi
            t20, t21 = metin_bulgu(yz, dil); bitir('T20', t20); bitir('T21', t21)
            # T12: aynı ekran 30 ve 120 Hz'de açılınca oturmuş yerleşim aynı olmalı
            pg.evaluate("()=>window.__hz=30"); ac(); a = pg.evaluate(YAZILAR)
            pg.evaluate("()=>window.__hz=120"); ac(); b = pg.evaluate(YAZILAR); pg.evaluate("()=>window.__hz=0")
            f = yerlesim_farki(a, b) if not savasta else []
            bitir('T12', ['30/120 Hz yerleşim farkı: ' + ' | '.join(f)] if f else [])
            # T14 kesinti + T15 arka planda ses
            ac(); once = pg.evaluate(YAZILAR)
            pg.evaluate(E.GIZLE, True); pg.wait_for_timeout(1500); calan = pg.evaluate(SESLER)
            pg.evaluate(E.GIZLE, False); pg.wait_for_timeout(1500); sonra = pg.evaluate(YAZILAR)
            bitir('T15', ['arka plandayken çalan ses: ' + ', '.join(calan)] if calan else [])
            f = yerlesim_farki(once, sonra) if not savasta else []
            bitir('T14', ['arka plandan dönünce ekran değişti: ' + ' | '.join(f)] if f else [])
            # T22: para eksiye düşmez, pencereden çıkış var
            m0 = pg.evaluate(MODAL)
            pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(900); m1 = pg.evaluate(MODAL)
            t22 = []
            if m0 > 0 and m1 >= m0: t22.append('Android geri pencereyi kapatmıyor')
            # T16: en çok 6 hedefe hızlı çift dokunuş
            ac(); hedef = pg.evaluate(HEDEFLER); adim = max(1, len(hedef) // 6); t16 = []
            for x, y in hedef[::adim][:6]:
                ac() if not savasta else None
                pg.mouse.click(x, y); pg.mouse.click(x, y); pg.wait_for_timeout(500)
                if pg.evaluate(PERDE) > 1: t16.append('çift dokunuşla üst üste pencere @%d,%d' % (x, y))
                neg = {k: v for k, v in pg.evaluate(PARA).items() if v < 0}
                if neg: t22.append('eksi bakiye: %s' % neg)
                if hata: t16.append('@%d,%d' % (x, y)); break
            bitir('T16', t16[:3]); bitir('T22', t22[:3])
            # T19: aç/kapa tekrarında nesne, tween, sayaç, doku birikmez
            for _ in range(2): ac()
            s0 = pg.evaluate(SAYIM)
            for _ in range(3 if savasta else 8): ac()
            s1 = pg.evaluate(SAYIM)
            art = {k: (s0[k], s1[k]) for k in s0 if s1[k] - s0[k] > max(6, 0.08 * s0[k])}
            bitir('T19', ['tekrarda birikme: %s' % art] if art else [])
            return r

        if KAYIT:  # T17: her eski/bozuk kayıtla her ekran açılır
            kaynak = open(os.path.join(K.KOK, 'araclar', 'kayit_denetimi.py'), encoding='utf-8').read()
            kayitlar = eval(kaynak[kaynak.index('KAYITLAR = {') + 11:kaynak.index('\nkalan = []')], {'json': json})
            tur = {a: {'T17': []} for a, _ in harita} ; tur.update({v[0]: {'T17': []} for v in savas})
            for ad, ham in kayitlar.items():
                ctx, pg, hata = baslat(ham, [])
                haritaya(pg)
                liste = [(a, functools.partial(ac_h, pg, j, 900)) for a, j in harita]
                if ad in ('bos_nesne', 'eski_surum', 'yanlis_tur'): liste += [(v[0], functools.partial(ac_s, pg, v[1], v[2], min(v[3], 1500))) for v in savas]
                for e, ac in liste:
                    hata.clear()
                    try: ac()
                    except Exception as x: tur[e]['T17'].append(f'{ad}: açılmadı {str(x)[:100]}')
                    panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,1)")
                    for h in hata[:1] + panel: tur[e]['T17'].append(f'{ad}: {h[:120]}')
                print('kayit', ad, sum(len(v['T17']) for v in tur.values()), flush=True); ctx.close()
            sonuc = {'tr': tur, 'en': tur}
        else:
            for dil in DILLER:
                dis = []
                ctx, pg, hata = baslat(json.dumps(dict(kayit, lang=dil)), dis)
                haritaya(pg)
                sonuc[dil] = {}
                durumlar = [(a, functools.partial(ac_h, pg, j), False) for a, j in harita] + [(v[0], functools.partial(ac_s, pg, v[1], v[2], v[3]), True) for v in savas]
                for ad, ac, savasta in durumlar:
                    hata.clear()
                    try: sonuc[dil][ad] = denetle(pg, hata, dis, ac, savasta, dil)
                    except Exception as x:
                        sonuc[dil][ad] = {'acilmadi': [str(x)[:200]]}; print(dil, ad, 'ACILMADI', str(x)[:120], flush=True)
                        try: haritaya(pg)
                        except Exception: ctx.close(); ctx, pg, hata = baslat(json.dumps(dict(kayit, lang=dil)), dis); haritaya(pg)
                        continue
                    print(dil, ad, {k: v for k, v in sonuc[dil][ad].items() if v}, flush=True)
                ctx.close()
                # her dil bitince kaydet: koşu yarıda kesilirse biten dil kaybolmasın
                ara = os.path.join(CIKTI, f'ekran_{MOTOR}.json')
                if not SEC:
                    try: eski = json.load(open(ara, encoding='utf-8'))
                    except Exception: eski = {}
                    json.dump({**eski, dil: sonuc[dil]}, open(ara, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        br.close()
    srv.shutdown()
    yol = os.path.join(CIKTI, 'ekran_kayit.json' if KAYIT else f'ekran_{MOTOR}.json')
    if SEC:  # kısmi koşu tam sonucu ezmesin
        try:
            eski = json.load(open(yol, encoding='utf-8'))
            sonuc = {d: {**eski.get(d, {}), **sonuc.get(d, {})} for d in set(eski) | set(sonuc)}
        except Exception: pass
    json.dump(sonuc, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('BULGU', sum(len(v) for d in sonuc.values() for e in d.values() for v in e.values()))

main()
