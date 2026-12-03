import os,asyncio,sys,json
from playwright.async_api import async_playwright
DEN=open('/tmp/denetim.js').read()+';'+open('/home/claude/hanedan/araclar/sus_denetimi.js').read()
SUS=1
async def main():
  lang=sys.argv[1]; only=sys.argv[2:] 
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--use-gl=swiftshader","--enable-webgl","--ignore-gpu-blocklist"])
    pg=await b.new_page(viewport={"width":int(os.environ.get("VW","932")),"height":430},device_scale_factor=2)
    hata=[]
    pg.on("pageerror",lambda e: hata.append(str(e)[:200])); pg.on("console",lambda m: m.type=="error" and "GL" not in m.text and hata.append("CONSOLE "+m.text[:200]))
    await pg.add_init_script("""Object.defineProperty(window,'Phaser',{configurable:true,set(v){this._P=v;const G=v.Game;v.Game=function(...a){const g=new G(...a);window.__g=g;return g};v.Game.prototype=G.prototype;},get(){return this._P}});""")
    await pg.goto("http://localhost:8765/index.html")
    for _ in range(80):
      await pg.wait_for_timeout(500)
      if await pg.evaluate("()=>!!window.__g && !window.__g.scene.isActive('Boot') && window.__g.scene.getScenes(true).length>0"): break
    await pg.evaluate(DEN)
    stars=json.dumps({str(i):3 for i in range(1,21)})
    await pg.evaluate("""()=>{localStorage.clear();it('%s'.slice(0,2));let s=P();s.lang='%s';s.identity='commander';s.kingdom='Kuzeyhan';s.sefer=2;s.bestStars=%s;s.secim={3:1,7:3,11:5,19:9};s.treasure=900;s.diamonds=5000;s.heroXp={aldric:2500,sarya:400};s.katilan=['aldric','sarya','velmora','thorgar'];s.heroYildiz={aldric:3};s.agac={aldric:{saldiri:2,savunma:1,buyu:0}};s.runler=[{t:'ates',s:1},{t:'ates',s:1},{t:'ates',s:1},{t:'ayaz',s:2},{t:'zehir',s:4}];s.runTak={archer:[{t:'simsek',s:2}]};s.ustalik={archer:2300,fire:640};s.emanetler=['kuzgun_tuyu','kurt_disi','haydut_muhru'];s.emanetTakili=['kurt_disi'];s.mektup=[0,1,2];s.basarimlar=['ilk_zafer','kusursuz'];s.takvim={gun:3,son:'x'};s.mapSeen=22;s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1};s.seenTowers=Object.keys(oe);s.tutorialDone={basics:1,hero:1,spell:1,rally:1,branch:1,combo:1,burn:1,mine:1,flying:1,fusion:1};s.perdeGor={1:1,2:1,3:1,4:1,5:1,6:1};j();seferKur();}"""%(lang,lang[:2],stars))
    M="window.__g.scene.getScene('Map')"
    def harita(): return "(()=>{const g=window.__g;g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key));g.scene.start('Map');return 1})()"
    ekr=[("harita",harita(),4500),
     ("takvim",M+".takvimAc()",1500),
     ("brifing1",M+".stagePanel(bolumBul(1))",2000),("brifing12",M+".stagePanel(bolumBul(12))",2000),("brifing20",M+".stagePanel(bolumBul(20))",2000),("brifing21",M+".stagePanel(bolumBul(21))",2000),
     ("secim",M+".secimPanel(bolumBul(23))",2000),
     ("kahraman",M+".heroPanel()",3500),("kahdetay",M+".heroDetay('aldric')",2000),
     ("emanet",M+".sanSalonu('emanet')",2000),("run",M+".sanSalonu('run')",2000),("usta",M+".sanSalonu('usta')",2000),("basarim",M+".sanSalonu('basarim')",2000),
     ("magaza",M+".magaza()",2500),("magaza2",M+".magaza('elmas')",2000),("ayarlar",M+".settings()",1500),("tac",M+".tacAgaci()",2500),
     ("vaka",M+".vakayiname(1)",3500),("vakadonus",M+".vakayiname(4)",2500),("mektup",M+".vakayiname('m1')",2500),("guc",M+".gucPanel()",2000),("tacdal",M+".tacAgaci()",2500,(int(os.environ.get("VW","932"))*0.1,140)),("tacdal2",M+".tacAgaci()",2500,(760,165))]
    for ad,js,bek,*tik in ekr:
      if only and ad not in only and ad!="harita": continue
      try:
        if ad!="harita": await pg.evaluate("()=>{const s=window.__g.scene.getScene('Map');s.closeModal&&s.closeModal();}")
        await pg.evaluate("()=>{"+js+"}")
      except Exception as e: print(ad,"HATA",str(e)[:200]); continue
      await pg.wait_for_timeout(bek)
      if tik: await pg.mouse.click(*tik[0]); await pg.wait_for_timeout(1200)
      r=await pg.evaluate("()=>denetle(['Map']).concat(susDenetle(['Map']))")
      await pg.screenshot(path=f"/tmp/tara/{lang}{os.environ.get("VW","")}_{ad}.png")
      print(f"== {ad}: {len(r)}"); [print("  ",x) for x in r]
    print("SAYFA HATALARI",hata)
    await b.close()
asyncio.run(main())
