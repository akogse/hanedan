# N297: zafer ekrani yildiz satiri karesi (kale cani %96 -> 3 yildiz). Kullanim: python -X utf8 -E araclar/n297_zafer.py [harita] [lang]
import sys,os,json; sys.path.insert(0,os.environ.get('LIBDIR','C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w'))
import lib; from lib import *
KOK=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O=os.path.join(KOK,'notlar','inceleme','n297'); os.makedirs(O,exist_ok=True)
hm=sys.argv[1] if len(sys.argv)>1 else 'stage2_tam'; lang=sys.argv[2] if len(sys.argv)>2 else 'tr'
lib.URL='http://127.0.0.1:8796/index.html'
with sync_playwright() as p:
  for w,h in ((844,390),(667,375),(1050,450)):
    br,pg,errs=acik(p,w,h)
    if lang!='tr': pg.evaluate("(l)=>{const s=P(); s.lang=l; j();}",lang)
    sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",'harita_'+hm)
    savas(pg,sid); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.basarimSay=()=>{}; b.castleHp=Math.round(b.castleMax*0.96); b.finish(true)}")
    pg.wait_for_timeout(4500)
    pg.screenshot(path=os.path.join(O,f'zafer_{hm}_{lang}_{w}x{h}.jpg'),type='jpeg',quality=85); print(w,h,errs[:2],flush=True)
    br.close()
