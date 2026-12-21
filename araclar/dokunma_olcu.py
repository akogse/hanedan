"""N152-7: dokunma >= 110 birim karşı ölçüsü. Düğmeyi büyütmek (dokunma alanı >= 110) süslü uçları GERER ya da görseli bozar.
Bu betik YALNIZ ÖLÇER (düzeltmeyi arayüz takımı yapar). Kalite geçidindeki her ekran/durum açılır (932x430, tr); etkin sahnelerin
görüntü listesindeki (iç içe kaplar dahil):
  (a) dokunulabilir her nesnenin dünya sınırı (birim) < 110 x 110 ise listelenir (en yakın metin/ad ile);
  (b) düğme görselleri (dg_*, dugme_*, ui_dugme_*, brf_dugme_*): NineSlice ise üç parça mı (sol/sağ uç > 0) ve dünya ölçeği
      x/y oranı 1'den sapıyor mu (uçlar gerilmiş), Image ise gösterim oranı doku oranından %6'dan fazla sapıyor mu (gerilmiş) ölçülür.
Statik taraf: assets/dg_* üç parçalı mı (600 genişlik, 250/100/250) ve Dugme() çıkış kuralı (kod).
Kullanım: python araclar/dokunma_olcu.py [durum,durum] [--kati]  (çıktı: notlar/inceleme/kural_denetimi/dokunma_olcu.json; --kati: bulgu varsa çıkış 1)"""
import functools, json, os, re, sys, threading
sys.argv, _a = sys.argv[:1], sys.argv[1:]
KATI = '--kati' in _a
SEC = [a for a in _a if not a.startswith('--')]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K
from playwright.sync_api import sync_playwright
from PIL import Image
sys.stdout.reconfigure(encoding='utf-8')
ESIK = 110

OLC = """() => {
  const g = window.__game, out = { kucuk: [], dugme: [], sayi: 0 };
  const DG = /^(dg_|dugme_|ui_dugme_|brf_dugme_)/;
  const ad = (o) => { let p = o; for (let i = 0; i < 4 && p; i++, p = p.parentContainer) { const t = p.list?.find?.(c => c.type === 'Text' && c.text); if (t) return t.text.slice(0, 24); } return ''; };
  const gez = (o, ust) => {
    if (!o.visible || (o.alpha ?? 1) < 0.05) return;
    if (o.type === 'Container') { o.list.forEach(c => gez(c, o)); }
    if (o.input && o.input.enabled && o.input.hitArea) {
      const m = o.getWorldTransformMatrix?.(), sx = m ? Math.hypot(m.a, m.b) : 1, sy = m ? Math.hypot(m.c, m.d) : 1;
      const ha = o.input.hitArea, w = (ha.width ?? o.width) * sx, h = (ha.height ?? o.height) * sy;
      out.sayi++;
      if (w < 110 - 0.5 || h < 110 - 0.5) { const b = o.getWorldTransformMatrix(); out.kucuk.push({ tur: o.type, w: Math.round(w), h: Math.round(h), x: Math.round(b.tx), y: Math.round(b.ty), ad: ad(o) || ad(o.parentContainer ?? o) }); }
    }
    const key = o.texture?.key;
    if (key && DG.test(key) && (o.type === 'Image' || o.type === 'NineSlice')) {
      const m = o.getWorldTransformMatrix(), sx = Math.hypot(m.a, m.b), sy = Math.hypot(m.c, m.d);
      if (o.type === 'NineSlice') out.dugme.push({ key, tur: 'NineSlice', ucSol: o.leftWidth, ucSag: o.rightWidth, ustU: o.topHeight, altU: o.bottomHeight, oran: +(sx / sy).toFixed(3), w: Math.round(o.width * sx), h: Math.round(o.height * sy), ad: ad(o) });
      else { const fr = o.frame, doku = fr.realWidth / fr.realHeight, gor = (o.width * sx) / (o.height * sy); out.dugme.push({ key, tur: 'Image', oran: +(gor / doku).toFixed(3), w: Math.round(o.width * sx), h: Math.round(o.height * sy), ad: ad(o) }); }
    }
  };
  for (const sc of g.scene.getScenes(true).filter(s => !['Arka', 'Boot'].includes(s.scene.key))) sc.children.list.forEach(o => gez(o, null));
  return out;
}"""

def statik():
    s = []
    for n in ('dg_ana', 'dg_ikincil', 'dg_tehlike', 'dg_pasif'):
        im = Image.open(f'assets/{n}.webp'); s.append((n, im.size, 'üç parça (600 = 250 + 100 + 250)' if im.size[0] == 600 else 'ÜÇ PARÇA DEĞİL (genişlik %d)' % im.size[0]))
    src = open('kaynak/arayuz.js', encoding='utf-8').read()
    # Dugme(): dokunma bölgesi alt sınırı
    m = re.search(r'Math\.max\(a \+ 10, (\d+)\), Math\.max\(i \+ 14, (\d+)\)', src)
    s.append(('Dugme dokunma bölgesi alt sınırı', m.groups() if m else None, 'ok' if m and min(map(int, m.groups())) >= ESIK else 'ESİK ALTI'))
    # dar düğmede (W < enAz) uçlar yatayda daraltılır: sx = sy * W / enAz -> uç oranı < 1
    s.append(('Dugme dar düğmede uç oranı', 'sx = (sy * W) / enAz' in src, 'W < enAz iken uçlar yatayda SIKIŞIR (sx < sy)'))
    return s

def main():
    os.chdir(K.KOK)
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    kayit = json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    sonuc = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=1, service_workers='block'); pg = ctx.new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(dict(kayit, lang='tr'))))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
        for ad, js in K.HARITA:
            if SEC and ad not in SEC: continue
            try: pg.evaluate(f"()=>{{const s={K.M}; if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal(); {js}}}")
            except Exception as e: print(ad, 'ACILMADI', str(e)[:100]); continue
            pg.wait_for_timeout(2500); sonuc[ad] = pg.evaluate(OLC)
            print(ad, 'dokunulabilir', sonuc[ad]['sayi'], '<110:', len(sonuc[ad]['kucuk']), 'düğme görseli', len(sonuc[ad]['dugme']), flush=True)
        for ad, sid, js, bek in K.SAVAS:
            if SEC and ad not in SEC: continue
            try:
                pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
                pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
                if js: pg.evaluate(f"()=>{{const h={K.H}, b={K.B}; {js}}}")
                pg.wait_for_timeout(min(bek, 4000)); sonuc[ad] = pg.evaluate(OLC)
                print(ad, 'dokunulabilir', sonuc[ad]['sayi'], '<110:', len(sonuc[ad]['kucuk']), 'düğme görseli', len(sonuc[ad]['dugme']), flush=True)
            except Exception as e: print(ad, 'ACILMADI', str(e)[:100])
        br.close()
    srv.shutdown()
    # özet
    kucuk, gerilmis = {}, {}
    for ad, d in sonuc.items():
        for k in d['kucuk']: kucuk.setdefault((k['tur'], k['w'] // 10 * 10, k['h'] // 10 * 10, k['ad']), []).append(ad)
        for k in d['dugme']:
            if k['tur'] == 'NineSlice' and (not (k['ucSol'] > 0 and k['ucSag'] > 0) or abs(k['oran'] - 1) > 0.03): gerilmis.setdefault((k['key'], 'NineSlice', k['oran'], k['ucSol'], k['ucSag']), []).append(ad)
            if k['tur'] == 'Image' and abs(k['oran'] - 1) > 0.06: gerilmis.setdefault((k['key'], 'Image', k['oran']), []).append(ad)
    print('\nSTATİK:'); [print('  ', *x) for x in statik()]
    print(f'\n(a) < {ESIK} birim dokunulabilir: {len(kucuk)} farklı nesne türü/boyutu')
    for k, v in sorted(kucuk.items(), key=lambda kv: -len(kv[1]))[:40]: print('  ', k, 'ekranlar:', sorted(set(v))[:6])
    print(f'\n(b) gerilmiş / üç parçasız düğme görseli: {len(gerilmis)}')
    for k, v in sorted(gerilmis.items(), key=lambda kv: -len(kv[1]))[:40]: print('  ', k, 'ekranlar:', sorted(set(v))[:6])
    json.dump({'durum': sonuc, 'statik': [list(map(str, x)) for x in statik()]}, open(os.path.join(K.KOK, 'notlar', 'inceleme', 'kural_denetimi', 'dokunma_olcu.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if KATI and (kucuk or gerilmis) else 0)
main()
