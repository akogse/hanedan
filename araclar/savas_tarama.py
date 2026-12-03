import os,asyncio,sys,json
from playwright.async_api import async_playwright
DEN=open('/tmp/denetim.js').read()+';'+open('/home/claude/hanedan/araclar/sus_denetimi.js').read()
SUS=1
async def main():
  lang=sys.argv[1]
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
    await pg.screenshot(path=f"/tmp/tara/{lang}{os.environ.get("VW","")}_acilis.png")
    print("== acilis", await pg.evaluate(DEN+";denetle()"))
    stars=json.dumps({str(i):3 for i in range(1,21)})
    def kur(sid): return """(()=>{localStorage.clear();it('%s');let s=P();s.lang='%s';s.identity='commander';s.kingdom='Kuzeyhan';s.sefer=2;s.bestStars=%s;s.secim={3:1,7:3,11:5,19:9};s.hero='velmora';s.heroYildiz={velmora:5};s.heroXp={velmora:3000};s.ezeli={tur:'wolf',ad:2,hasar:5,bolum:18,donus:20};s.runTak={archer:[{t:'simsek',s:2}]};s.ustalik={archer:2300};s.mapSeen=22;s.rehber={ilk:1,z1:1,z2:1,z3:1,z8:1,hz:1,el:1};s.seenTowers=Object.keys(oe);s.tutorialDone={basics:1,hero:1,spell:1,rally:1,branch:1,combo:1,burn:1,mine:1,flying:1,fusion:1};s.perdeGor={1:1,2:1,3:1,4:1,5:1,6:1};j();seferKur();const g=window.__g;g.scene.getScenes(true).forEach(x=>g.scene.stop(x.scene.key));g.scene.start('Battle',{stageId:%d});return 1})()"""%(lang[:2],lang[:2],stars,sid)
    B="window.__g.scene.getScene('Battle')"; H="window.__g.scene.getScene('Hud')"
    adim=[("diyalog",kur(20),6000),
     ("hud","(()=>{for(let i=0;i<8;i++){const h="+H+";if(h.modalOpen&&h.input){h.input.emit('pointerup',{x:900,y:500})}}return 1})()",500),
     ("hud2",None,0),
     ("kuleserit","(()=>{const b="+B+";b.events.emit('towerPreview','archer');return 1})()",1200),
     ("kulebilgi","(()=>{const h="+H+";h.hideStrip&&h.hideStrip();const b="+B+";b.placeTower(0,'archer',3,void 0,!0);h.towerInfo(b.towers[0]);return 1})()",1200),
     ("dalga","(()=>{const h="+H+";h.closeInfo();const b="+B+";b.startNextWave();return 1})()",3000),
     ("zincir","(()=>{const h="+H+";h.zincirGoster({n:10,altin:25});return 1})()",400),
     ("boss","(()=>{const h="+H+";h.showBoss({def:Te.iskar,hp:100,maxHp:100,alive:true});return 1})()",1800),
     ("duraklat","(()=>{const h="+H+";h.openPause();return 1})()",1200),
     ("ikinci","(()=>{const h="+H+";h.modalKapat&&h.modalKapat();h.modalOpen=!1;h.pauseC&&h.pauseC.destroy();h.children.list.filter(o=>o.depth>=50&&o.type==='Container').forEach(o=>o.destroy());const b="+B+";b.paused=!1;h.ikinciSansSor(()=>{});return 1})()",1500),
     ("zafer","(()=>{const g=window.__g;window.__g.scene.getScene('Hud').children.list.filter(o=>o.depth>=50).forEach(o=>o.destroy());const b="+B+";const h="+H+";b.ended=true;h.endSequence({victory:true,stars:3,hpPct:66,stageId:20,rapor:{puan:9120,once:8000,yeni:true,kule:{id:'archer',n:42},zMax:17,enAz:{dalga:5,yuzde:66}},meydan:220});return 1})()",14000),
     ("yenilgi",kur(12)+"||1",6000)]
    for ad,js,bek in adim:
      if js:
        try: await pg.evaluate("()=>{"+js+"}")
        except Exception as e: print(ad,"HATA",str(e)[:200])
      if ad=="hud2":
        for _ in range(8): await pg.mouse.click(int(os.environ.get("VW","932"))-60,78); await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1500)
      if ad=="yenilgi":
        for _ in range(8): await pg.mouse.click(int(os.environ.get("VW","932"))-60,78); await pg.wait_for_timeout(400)
        for _ in range(8): await pg.mouse.click(300,300); await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{const b="+B+";const h="+H+";b.ended=true;h.endSequence({victory:false,stars:0,hpPct:0,stageId:12,rapor:{puan:0,kalan:12,sonDalga:true,tehdit:'armoredBandit'}});}")
        await pg.wait_for_timeout(9000)
      await pg.wait_for_timeout(bek)
      r=await pg.evaluate(DEN+";denetle(['Battle','Hud']).concat(susDenetle(['Hud']))")
      await pg.screenshot(path=f"/tmp/tara/{lang}{os.environ.get("VW","")}_s_{ad}.png")
      print(f"== {ad}: {len(r)}"); [print("  ",x) for x in r]
    print("SAYFA HATALARI",hata)
    await b.close()
asyncio.run(main())
