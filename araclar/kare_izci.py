# H0 / N100: her karede (requestAnimationFrame) görünen nesnelerin ekran konumu, ölçeği ve saydamlığı kaydedilir; titreme ve sıçrama aranır.
# Kullanım: python araclar/kare_izci.py [tr|en] [durum,durum]
import os, sys, json, threading, functools
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv, sys.argv = sys.argv, ['x']
import kalite_gecidi as K
sys.argv = _argv

DIL = sys.argv[1] if len(sys.argv) > 1 else 'tr'
SEC = sys.argv[2].split(',') if len(sys.argv) > 2 else None
CIKTI = os.path.join(K.KOK, 'notlar', 'inceleme', 'bulgular')

KAYIT = r"""() => {
  window.__kare = []; window.__iz = true; let no = 0;
  const ids = new WeakMap(); let say = 0;
  const f = (t) => {
    if (!window.__iz) return;
    const g = window.__game, kare = { t, o: {} };
    for (const sc of g.scene.getScenes(true)) {
      if (['Arka', 'Boot', 'Battle'].includes(sc.scene.key)) continue;
      const gez = (o, a) => {
        if (!o.visible) return; const al = a * (o.alpha ?? 1); if (al < 0.02) return;
        if (o.type !== 'Zone' && o.getWorldTransformMatrix) {
          const m = o.getWorldTransformMatrix();
          if (!ids.has(o)) ids.set(o, ++say);
          const w = (o.width || 0) * Math.hypot(m.a, m.b);
          kare.o[ids.get(o)] = [m.tx, m.ty, w, al, o.type + ':' + (o.type === 'Text' ? o.text.slice(0, 24) : (o.texture?.key ?? ''))];
        }
        if (o.type === 'Container') o.list.forEach((c) => gez(c, al));
      };
      sc.children.list.forEach((o) => gez(o, 1));
    }
    window.__kare.push(kare); if (++no < 100) requestAnimationFrame(f);
  };
  requestAnimationFrame(f);
}"""

def coz(kareler):
    """titreme: aynı nesnede 2+ yön değişimi (>0.7 px); sıçrama: komşu karelerden en az 4 kat büyük tek adım (>3 px)"""
    iz = {}
    for i, k in enumerate(kareler):
        for n, v in k['o'].items(): (None if v[4].startswith(('Arc:', 'Image:duman', 'Image:parcacik', 'Image:kivilcim')) else iz.setdefault(n, []).append((i, v)))  # köz/duman parçacıkları sürekli hareket eder
    bulgu = []
    for n, seri in iz.items():
        for eks, ad in ((0, 'x'), (1, 'y'), (2, 'boy')):
            d = [seri[j + 1][1][eks] - seri[j][1][eks] for j in range(min(len(seri) - 1, 75))]
            isaret = [1 if v > 0 else -1 for v in d if abs(v) > 0.7]
            don = sum(1 for a, b in zip(isaret, isaret[1:]) if a != b)
            sic = [round(abs(v)) for j, v in enumerate(d) if abs(v) > 3 and abs(v) > 4 * max(abs(d[j - 1]) if j else 0, abs(d[j + 1]) if j + 1 < len(d) else 0, 0.5)]
            if don >= 2 or sic:
                bulgu.append({'oge': seri[0][1][4], 'eksen': ad, 'yon_degisimi': don, 'sicrama': sic[:4], 'genlik': round(max(s[1][eks] for s in seri) - min(s[1][eks] for s in seri))})
                break
    return bulgu

def main():
    os.makedirs(CIKTI, exist_ok=True)
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=K.KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    sv = dict(json.load(open(os.path.join(K.KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8')), lang=DIL)
    rapor = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        ctx = br.new_context(viewport={'width': 932, 'height': 430}, device_scale_factor=2, service_workers='block'); pg = ctx.new_page()
        pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(sv)))
        pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/index.html')
        pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
        pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
        def olc(ad, js):
            pg.evaluate(KAYIT); pg.evaluate(js); pg.wait_for_function('window.__kare.length>=100', timeout=20000)
            k = pg.evaluate('window.__kare'); pg.evaluate('window.__iz=false')
            b = coz(k); rapor[ad] = b
            print(DIL, ad, len(b), 'bulgu', b[:4], flush=True)
        pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
        pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
        for ad, js in K.HARITA[1:]:
            if SEC and ad not in SEC: continue
            pg.evaluate(f"()=>{{{K.M}.closeModal()}}"); pg.wait_for_timeout(600)
            olc(ad, f"()=>{{const s={K.M}; {js}}}")
        if not SEC or 'duraklat' in SEC:
            pg.evaluate("()=>{const s=P(); s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:5});}")
            pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
            olc('duraklat', f"()=>{{{K.H}.openPause()}}")
        br.close()
    srv.shutdown()
    json.dump(rapor, open(os.path.join(CIKTI, f'titreme_{DIL}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__': main()
