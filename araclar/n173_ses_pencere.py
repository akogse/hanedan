# N173: pencere açılış/kapanışında çalınan ses anahtarlarını kaydeder ve her birinin ses önbelleğinde olduğunu doğrular.
# Kullanım: N173_KOK=<derleme klasörü> python araclar/n173_ses_pencere.py
import json, os, sys, functools, threading
argv = sys.argv; sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kalite_gecidi as K, n173_ek_ekranlar as N, ek_denetim as E
from playwright.sync_api import sync_playwright
def main():
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(K.Sessiz, directory=os.environ.get('N173_KOK', K.KOK))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'; out = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'])
        S = N.Sayfa(br, 'tr', '932x430', N.KAYIT, adres); pg = S.pg
        pg.evaluate(N.HARITA_REH); pg.wait_for_function(N.HARITA_HAZIR, timeout=60000); pg.wait_for_timeout(4000); pg.evaluate(E.SES_KUR)
        out['kilit'] = pg.evaluate("()=>[window.__game.sound.locked, window.__game.sound.context?.state]")
        for ad, js in [x for x in K.HARITA if x[1] and x[0] in ('magaza_hazine','brifing_5','canta','kahraman','ayarlar','tac_agaci','takvim','vakayiname','etkinlik','basarim')]:
            pg.evaluate("()=>{window.__ses.length=0}")
            pg.evaluate(f"()=>{{{N.KAPAT} const s={K.M}; {js}}}"); pg.wait_for_timeout(2500)
            ac = pg.evaluate("()=>window.__ses.slice()"); pg.evaluate("()=>{window.__ses.length=0}")
            pg.evaluate(f"()=>{{{N.KAPAT}}}"); pg.wait_for_timeout(1200)
            kap = pg.evaluate("()=>window.__ses.slice()")
            out[ad] = {'acilis': ac, 'kapanis': kap}
        for sid, ad, js in [(5, 'duraklat', 'h.openPause()')]:
            pg.evaluate(N.SAVAS_AC, sid); pg.wait_for_function(N.SAVAS_HAZIR, timeout=90000); pg.wait_for_timeout(2500); pg.evaluate("()=>{window.__ses.length=0}")
            pg.evaluate(f"()=>{{const h={K.H}; h.tut=null; {js}}}"); pg.wait_for_timeout(2500); ac = pg.evaluate("()=>window.__ses.slice()")
            out[ad] = {'acilis': ac}
        anah = sorted({k for v in out.values() if isinstance(v, dict) for l in v.values() for k in l})
        out['onbellekte_yok'] = [k for k in anah if not pg.evaluate("(k)=>window.__game.cache.audio.exists(k)", k)]
        out['hata'] = S.hata + S.konsol + pg.evaluate(N.PANEL)
        br.close()
    srv.shutdown(); json.dump(out, open(os.path.join(N.CIK, 'n173_ses_pencere_' + os.path.basename(os.environ.get('N173_KOK', 'ana')) + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(out, ensure_ascii=False)[:3000])
if __name__ == '__main__': main()
