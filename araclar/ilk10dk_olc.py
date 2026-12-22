# G1: yeni oyuncunun ilk 10 dakikasını gerçek akıştan ölçer (headless Chrome, 932x430, boş kayıt, gerçek tıklamalar).
# Kayıt: her 150 ms'de ekrandaki görünür yazılar ve sahneler izlenir; değişim anları zamanlanır. Çıktı: notlar/inceleme/gecit/ilk10dk.json
# Kullanım: python araclar/ilk10dk_olc.py [tr|en] [en_cok_saniye]   (oyun kodu DEĞİŞMEZ; yalnız okur ve tıklar)
import sys, os, json, threading, functools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); argv = sys.argv; sys.argv = ['x']
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
DIL = argv[1] if len(argv) > 1 else 'tr'; SINIR = int(argv[2]) if len(argv) > 2 else 600
srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
IZLE = r"""(()=>{ window.__iz=[]; let onceki='';
 const oku=()=>{ const g=window.__game; if(!g||!g.scene) return;
  const sah=g.scene.getScenes(true).map(s=>s.scene.key).filter(k=>k!=='Arka'); const yaz=[];
  for(const sc of g.scene.getScenes(true)){ if(sc.scene.key==='Arka') continue;
   const gez=(o,a)=>{ if(!o.visible) return; const al=a*(o.alpha??1); if(al<0.3) return; if(o.type==='Container'){o.list.forEach(c=>gez(c,al));return}
     if(o.type==='Text'&&o.text&&o.text.trim()) yaz.push(o.text.replace(/\s+/g,' ').trim()); };
   sc.children.list.forEach(o=>gez(o,1)); }
  const s=sah.join('+')+'|'+yaz.join('¦'); if(s!==onceki){ onceki=s; window.__iz.push({t:Math.round(performance.now()), sah, yaz:[...new Set(yaz)]}); } };
 setInterval(oku,150); })()"""
DURUM = r"""()=>{ const g=window.__game, B=g.scene.getScene('Battle'), H=g.scene.getScene('Hud'), M=g.scene.getScene('Map');
 const r=document.querySelector('canvas').getBoundingClientRect(), k=r.width/g.scale.width;
 const nok=(o)=>o?{x:r.left+o.x*k, y:r.top+o.y*k, v:!!o.visible}:null;
 const t=H&&H.tut&&H.tut.i>=0?H.tut:null, st=t?t.steps[t.i]:null;
 const hb=H&&H.children?H.children.list.filter(o=>o.type==='Container'&&o.depth>=100&&o.visible).length:0;
 const dlg=(()=>{let f=false;const gez=(o)=>{if(!o.visible||f)return;if(o.type==='Text'&&/^\d+ \/ \d+$/.test((o.text||'').trim())&&o.getBounds().centerY>g.scale.height*0.55)f=true;o.list&&o.list.forEach(gez)};(H&&H.children?H.children.list:[]).forEach(gez);return f})();
 let kis=null; try{ kis=(H&&H.tutSecenek)?H.tutSecenek('barracks'):null }catch(e){}
 const modal=!!((g.scene.isActive('Hud')&&H&&H.modal&&(H.modal.length??H.modal))||(g.scene.isActive('Map')&&M&&M.modal&&(M.modal.length??M.modal)));
 return { modal, kisla:kis?{x:r.left+kis.x*k,y:r.top+kis.y*k}:null, dlg, sah:g.scene.getScenes(true).map(s=>s.scene.key).filter(x=>x!=='Arka'), t:performance.now(),
   tutI:t?t.i:-1, tutBekle:st?st.waitFor:null, marker:t?nok(t.marker):null, dalgaDugme:H&&H.waveBtn?nok(H.waveBtn):null,
   battle:B&&g.scene.isActive('Battle')&&B.stage&&B.waves?{gold:B.gold,dalga:B.waves.index,spawning:!!B.waves.spawning,ended:!!B.ended,can:B.castleHp,max:B.castleMax,spots:B.stage.buildSpots.length,bos:B.stage.buildSpots.map((s,i)=>B.towers[i]?0:1).join(''),stage:B.stage.id,speed:B.gameSpeed??null}:null,
   harita:!!(M&&g.scene.isActive('Map')), hudKutu:hb, elmas:(P().diamonds??0), hazine:(P().treasure??0), yildiz:JSON.stringify(P().bestStars||{}) } }"""
TIKMETIN = r"""(re)=>{ const g=window.__game, R=new RegExp(re,'i'), r=document.querySelector('canvas').getBoundingClientRect(), k=r.width/g.scale.width; let bul=null;
 for(const sc of g.scene.getScenes(true)){ const gez=(o,a)=>{ if(bul||!o.visible||(a*(o.alpha??1))<0.3) return; if(o.type==='Container'){o.list.forEach(c=>gez(c,a*(o.alpha??1)));return}
   if(o.type==='Text'&&R.test((o.text||'').trim())){ const b=o.getBounds(); bul={x:r.left+(b.x+b.width/2)*k,y:r.top+(b.y+b.height/2)*k,t:o.text.trim()} } };
  sc.children.list.forEach(o=>gez(o,1)) } return bul }"""
KAPAT = r"""()=>{ const h=window.__game.scene.getScene('Hud'); const d=[]; const gez=(o)=>{ if(!o.visible) return; if(o.zone&&o.zone.input) d.push(o); o.list&&o.list.forEach(gez) };
 h.children.list.forEach((o)=>o.depth>=100&&gez(o)); if(d.length){ d[d.length-1].zone.emit('pointerup'); return d.length } return 0 }"""
SON_TUR = {}
def main():
    olay = []; hata = []
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block'); pg = ctx.new_page()
        pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
        pg.add_init_script(IZLE)
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.clear();localStorage.setItem('hk-dil','%s')}" % DIL)
        t_bas = time.time(); pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.baslaGor===true", timeout=180000)
        t_hazir = pg.evaluate("performance.now()")
        bayt = pg.evaluate("()=>{const r=performance.getEntriesByType('resource');return {n:r.length, kb:Math.round(r.reduce((a,x)=>a+(x.encodedBodySize||0),0)/1024)}}")
        olay.append(('acilis_hazir_ms', round(t_hazir), bayt))
        pg.wait_for_timeout(1500)
        def an(): return round(pg.evaluate("performance.now()"))
        def tik(x, y, ad):
            olay.append(('dokun', an(), ad)); print('TIK', round(x), round(y), ad, flush=True); pg.mouse.click(x, y)
        # akış: kopya koordinatlar akis_perf.py'den (BAŞLA, kimlik kartı, ileri...)
        # G1 (N171 Kol D): BAŞLA doğrudan ilk savaşa götürür; kimlik/ad/kahraman ekranları İLK ZAFERDEN SONRA (döngüde 'Intro' işlenir)
        xy = pg.evaluate("()=>{const g=window.__game,o=g.scene.getScene('Opening'),b=o.gecT.getBounds(),r=document.querySelector('canvas').getBoundingClientRect(),k=r.width/g.scale.width;return [r.left+(b.x+b.width/2)*k,r.top+(b.y+b.height/2)*k]}")
        tik(xy[0], xy[1], 'BASLAMAK_ICIN_DOKUN_video_ustu'); pg.wait_for_timeout(1500); intro_adim = set()
        t_son_ilerleme = time.time(); bitti_t = None; gordu_tut = False; t_savas = None; bitenler = []; son_panel = 0; tut_anahtar = None; tut_t0 = time.time(); son_kule = 0; son_dalga = 0
        while time.time() - t_bas < SINIR:
            pg.wait_for_timeout(350)
            d = pg.evaluate(DURUM); SON_TUR.update(d); print(round(d['t']/1000), d['sah'], d['tutI'], d['battle'] and (d['battle']['gold'], d['battle']['dalga']), d['tutBekle'], d['marker'], flush=True)
            b = d['battle']
            if d['tutI'] >= 0 and not gordu_tut: gordu_tut = True; olay.append(('ogretici_basladi', an(), ''))
            if b and t_savas is None: t_savas = an(); olay.append(('savas_sahnesi', t_savas, ''))
            if gordu_tut and d['tutI'] < 0 and 'ogretici_bitti' not in [o[0] for o in olay]: olay.append(('ogretici_bitti', an(), ''))
            if d['dlg']: tik(466, 300, 'konusma_ileri'); pg.wait_for_timeout(1000); continue
            if d['tutBekle'] == 'built:barracks' and d['kisla']:
                tik(d['kisla']['x'], d['kisla']['y'], 'ogretici_kisla_secenegi'); pg.wait_for_timeout(500); continue
            if d['marker'] and d['marker']['v'] and d['tutBekle'] in ('buildMenu', 'built:archer', 'built:barracks'):
                tik(d['marker']['x'], d['marker']['y'] - 12, 'ogretici_isaret:' + str(d['tutBekle'])); pg.wait_for_timeout(500); continue
            if d['tutBekle'] == 'waveStarted' and d['dalgaDugme']:
                tik(d['dalgaDugme']['x'], d['dalgaDugme']['y'], 'dalga_borusu'); pg.wait_for_timeout(800); continue
            if b and not b['ended'] and d['tutI'] < 0 and (gordu_tut or (t_savas and an() - t_savas > 70000)):
                # oyuncu gibi: parası yettikçe bir sonraki boş yere kule; dalga bitince sonraki dalga
                if b['gold'] >= 100 and time.time() - son_kule > 2.5 and '1' in b['bos']:
                    i = b['bos'].index('1'); pg.evaluate("([i,id])=>{const B=window.__game.scene.getScene('Battle'); B.build(i,id)}", [i, 'archer' if i % 2 == 0 else 'barracks']); son_kule = time.time(); olay.append(('kule', an(), i))
                if not b['spawning'] and time.time() - son_dalga > 3 and d['tutI'] < 0:
                    pg.evaluate("()=>{const B=window.__game.scene.getScene('Battle'); if(!B.waves.spawning) B.startNextWave()}"); son_dalga = time.time(); olay.append(('dalga_baslat', an(), b['dalga']))
            if d['tutI'] >= 0 and d['tutBekle'] not in ('buildMenu', 'built:archer', 'built:barracks', 'waveStarted'):
                if tut_anahtar != (d['tutI'], d['tutBekle'], b and b['stage']): tut_anahtar = (d['tutI'], d['tutBekle'], b and b['stage']); tut_t0 = time.time()
                elif time.time() - tut_t0 > 12:
                    at = pg.evaluate(TIKMETIN, '^Atla$')
                    if at: olay.append(('ogretici_atlandi_bot', an(), str(tut_anahtar))); tik(at['x'], at['y'], 'ogretici_atla'); tut_t0 = time.time(); continue
            # --- savaş bitti: sonuç ekranı -> Harita
            sonuc = bool(b and (b['ended'] or pg.evaluate(TIKMETIN, '^(ZAFER|YEN[İI]LG[İI]|YENILGI)$')))
            if b and sonuc:
                if b['stage'] not in bitenler: bitenler.append(b['stage']); olay.append(('savas_bitti', an(), {'bolum': b['stage'], 'can': b['can'], 'dalga': b['dalga']}))
                hd = pg.evaluate(TIKMETIN, '^harita$')
                if hd: tik(hd['x'], hd['y'], 'sonuc_harita'); pg.wait_for_timeout(1500)
                elif d['modal']: pg.evaluate(KAPAT); pg.wait_for_timeout(700)
                else: tik(866, 380, 'sonuc_harita_koordinat'); pg.wait_for_timeout(1200)
                continue
            # --- ilk zaferden sonra: kimlik, krallık adı, kahraman (Intro sahnesi)
            if 'Intro' in d['sah'] and not b:
                if not any(o[0] == 'intro_basladi' for o in olay): olay.append(('intro_basladi', an(), len(bitenler)))
                for ad_, re_, eylem in (('kimlik', 'K.m olarak|Who will you', [(240, 250, 'kimlik_karti'), (466, 398, 'kimlik_ileri')]),
                                        ('ad', 'ad.n. yaz|Name your kingdom', [(466, 394, 'kralik_adi_ileri')]),
                                        ('kahraman', 'Konseyden b.r kahraman|hero from the council', [(190, 250, 'kahraman_karti'), (466, 403, 'kahraman_ileri')])):
                    if ad_ not in intro_adim and pg.evaluate(TIKMETIN, re_):
                        intro_adim.add(ad_); olay.append(('intro_' + ad_, an(), ''))
                        for x_, y_, n_ in eylem: tik(x_, y_, n_); pg.wait_for_timeout(1200)
                        break
                pg.wait_for_timeout(1500); continue
            # --- harita
            if d['harita'] and not b:
                if 'haritada:%d' % len(bitenler) not in [o[0] for o in olay]: olay.append(('haritada:%d' % len(bitenler), an(), ''))
                gz = pg.evaluate(TIKMETIN, 'Devam için dokun|Rehberi geç')
                if gz: tik(466, 300, 'harita_rehberi_ileri'); pg.wait_for_timeout(1000); continue
                if d['modal']:
                    bs = pg.evaluate(TIKMETIN, 'SAVAŞA BAŞLA|Savaşa başla')
                    if bs: olay.append(('savasa_basla_dugmesi', an(), len(bitenler) + 1)); tik(bs['x'], bs['y'], 'savasa_basla'); pg.wait_for_timeout(2500); continue
                    pg.evaluate("()=>window.__game.scene.getScene('Map').closeModal()"); pg.wait_for_timeout(700); continue
                if len(bitenler) >= 1 and time.time() - son_panel > 6:
                    nxt = len(bitenler) + 1; son_panel = time.time()
                    pg.evaluate("(n)=>{const M=window.__game.scene.getScene('Map'); M.stagePanel(ce.find(q=>q.id===n))}", nxt); olay.append(('brifing_acildi', an(), nxt)); pg.wait_for_timeout(2500)
                continue
            if not b and not d['harita'] and d['sah'] and d['sah'][0] not in ('Opening',): tik(466, 300, 'konusma_ileri'); pg.wait_for_timeout(900)
            if b and d['modal'] and d['tutI'] < 0 and not d['dlg']: pg.evaluate(KAPAT); pg.wait_for_timeout(600)
        iz = pg.evaluate("window.__iz"); son = pg.evaluate(DURUM)
        pg.screenshot(path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notlar', 'inceleme', 'gecit', f'ilk10dk_son_{DIL}.png'))
    # ilk savaştan ÖNCE görülen ekran (sahne anahtarı) sayısı: Opening dışındakiler (G1: <=1 ekran; Opening'in kendisi 1 sayılır)
    onceki = []
    for e_ in iz:
        ks = [k for k in e_['sah'] if k not in ('Hud',)]
        if 'Battle' in ks: break
        for k in ks:
            if k not in onceki: onceki.append(k)
    t_ilk = next((o[1] for o in olay if o[0] == 'dokun'), None); t_bat = next((o[1] for o in olay if o[0] == 'savas_sahnesi'), None)
    ozet = dict(acilis_hazir_ms=olay[0][1], ilk_dokunus_ms=t_ilk, savas_sahnesi_ms=t_bat, savas_oncesi_ekranlar=onceki,
                ilk_zafer_ms=next((o[1] for o in olay if o[0] == 'savas_bitti'), None), intro_ms=[o for o in olay if str(o[0]).startswith('intro_')])
    print('OZET', json.dumps(ozet, ensure_ascii=False), flush=True)
    cikti = dict(dil=DIL, olay=olay, iz=iz, son=son, hata=hata, ozet=ozet)
    json.dump(cikti, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'gecit', f'ilk10dk_{DIL}.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('olay sayısı', len(olay), 'iz', len(iz), 'hata', hata[:3])
main()
