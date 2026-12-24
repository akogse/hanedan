# N334: avlu takimi bayragi acik/kapali ESLESTIRILMIS bot kosusu (bot32'nin JS'i aynen; ayni strateji, ayni 3 tohum). Ek sayac: kaleye varan yer/ucan dusman ve verdigi hasar. Oyun verisi degismez.
# python -u -X utf8 -E araclar/n334_bot.py <harita_stage10_tam> <1|0 takim> <cikti.json>   (ortak bot kilidi disaridan alinir)
import sys, os, json, threading, functools; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bot32; from playwright.sync_api import sync_playwright
KEY, TK, CIKTI = sys.argv[1], sys.argv[2] == '1', sys.argv[3]
def deg(s, a, b): assert s.count(a) == 1, (s.count(a), a); return s.replace(a, b)
JS = deg(bot32.JS, "const ILK = {}, DOGUM = new WeakMap();", "const ILK = {}, DOGUM = new WeakMap(), KAC = { yer: 0, ucan: 0, hasarYer: 0, hasarUcan: 0, tur: {} }, erc = sc.enemyReachedCastle; sc.enemyReachedCastle = function (e) { const u = !!e.def.flying, h = e.def.castleDamage; KAC[u ? 'ucan' : 'yer']++; KAC[u ? 'hasarUcan' : 'hasarYer'] += h; KAC.tur[e.def.id] = (KAC.tur[e.def.id] || 0) + 1; return erc.call(this, e); };")
JS = deg(JS, "    ilk: ILK, yolUz:", "    kacak: KAC, harita: haritaTam(sc.stage), takim: !!sc.n325, zor: sc.stage.tablo?.zor, ilk: ILK, yolUz:")
if 'stage99' in KEY:   # N338: Sonsuz Kusatma: dalga listesi yok, 32 bolumun kazanimiyla baslanir; olcut ulasilan dalga (gecti hep False). N334_ADIM = en cok adim (20 adim = 1 sn)
    JS = deg(JS, 'for (let i = 1; i < sid; i++) {', 'for (let i = 1; i < Math.min(sid, 33); i++) {'); JS = deg(JS, 'const flying = ce[sid - 1].waves.some(w => w.groups.some(q => Te[q.enemy]?.flying));', 'const flying = true;')
    JS = deg(JS, 'i < sid; i++) s.heroXp[h] += xpB[i]', 'i < Math.min(sid, 33); i++) s.heroXp[h] += xpB[i]')
    JS = deg(JS, 'while (step < 120000', 'while (step < %s' % os.environ.get('N334_ADIM', '60000'))
srv = bot32.Srv(('127.0.0.1', 0), functools.partial(bot32.Sessiz, directory=bot32.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
kayit = json.load(open(os.path.join(bot32.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8')); hata, R = [], []
with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization']); pg = br.new_context(viewport={'width': 932, 'height': 430}, service_workers='block').new_page()
    pg.on('pageerror', lambda e: hata.append(str(e.stack or e)[:300])); pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(kayit)))
    pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/index.html?avlutakim={'1' if TK else '0'}{os.environ.get('N334_SORGU', '')}")
    pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000); pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
    sid = pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{if(haritaTam(bolumBul(i))===key) return i}catch(x){}} return null}", KEY)
    for kip, st in (('usta', bot32.STRATEJILER[0]), ('orta', bot32.ORTA_DENEME[0])):
        if os.environ.get('N334_KIP', kip) != kip: continue   # N338: yalniz bir kip (usta|orta)
        for no in range(int(os.environ.get('N334_TOHUM', '3'))):
            r = pg.evaluate(JS, [sid, {**st, 'zorK': 1.0, 'no': no}]); panel = pg.evaluate("()=>{const d=document.getElementById('hataKutu'),t=d?.textContent||'';d?.remove();return t}")
            r.update(kip=kip, tohum=no, sid=sid, bayrak=TK, panel=panel[:300]); R.append(r); print(json.dumps(r, ensure_ascii=False), flush=True); json.dump({'kosu': R, 'pageerror': hata}, open(CIKTI, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    br.close()
srv.shutdown(); print('pageerror', len(hata), hata[:3])
