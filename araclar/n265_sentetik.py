import sys,os; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from n258 import *; from n260 import ram,OPT
import olc as OL
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n258/notlar/inceleme/n265/'
LIM=int(os.environ.get('RAMLIM','85'))
TUR="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cam=b.cameras.main,v=cam.worldView,k=cam.zoom*c.width/g.scale.width,h=c.height;
 const S=(x,y)=>[c.x+(x-v.x)*k,c.y+(y-v.y)*k]; const tb=b.stage.tablo,ka=tb.castle; const P=b.paths[0]; const gr=(P.pts||[]).find(q=>q.x>60)||P.at(0);
 const kp=S(ka.x,ka.y+58),gp=S(gr.x,gr.y); return {ky:Math.round(kp[1]),kx:Math.round(kp[0]),gx:Math.round(gp[0]),gy:Math.round(gp[1]),MU:110*h/1080,MA:150*h/1080,h,w:c.width}}"""
BOSS="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),k=b.cameras.main.zoom*c.width/g.scale.width,v=b.cameras.main.worldView;
 const S=(x,y)=>[c.x+(x-v.x)*k,c.y+(y-v.y)*k]; const bo=b.enemies.find(e=>e.alive&&e.boss); if(!bo) return null; const r=bo.view.getBounds(); const a=S(r.x,r.y),d=S(r.right,r.bottom);
 let oran=0,kim=null; const ba=Math.max(1,(d[0]-a[0])*(d[1]-a[1]));
 b.towers.filter(Boolean).forEach((t,i)=>{ if(t.sprite.depth<=bo.view.depth) return; const sp=t.sprite,hw=Math.min(0.46*sp.displayWidth,105),top=sp.y-sp.originY*sp.displayHeight+0.06*sp.displayHeight;
  const x0=S(t.x-hw,top),x1=S(t.x+hw,t.y+70); const ix=Math.max(0,Math.min(d[0],x1[0])-Math.max(a[0],x0[0])),iy=Math.max(0,Math.min(d[1],x1[1])-Math.max(a[1],x0[1])); const o=ix*iy/ba; if(o>oran){oran=o;kim=i}});
 return {oran:+oran.toFixed(3),kim,bbox:[a[0],a[1],d[0],d[1]].map(Math.round),dist:Math.round(bo.dist)}}"""
def hucre(p,hm,e,ad,sid,spots,tag):
    w,h=BIC[e]; lib.URL='http://127.0.0.1:8794/index.html?bplus=0.8'
    br,pg,errs=acik(p,w,h)
    pg.evaluate("""([k])=>{const T=TABLO[k],q=2304/T.sw,Gw=2304+2*(T.ex||0)*q,gx=Math.ceil(1.05*(0.25*Gw+40)/2),gy=0.665*gx; T.genis_resim=gx; T.genis_resim_y=gy; T.ex=(T.ex||0)+gx/q; T.ey=(T.ey||0)+gy/q; if(T.eyb!=null)T.eyb+=gy/q}""",[HAR[hm][0]])
    savas(pg,sid,spots); pg.wait_for_timeout(2500)
    G=pg.evaluate(GEO); R=dict(m1=olc1(G),ram=ram())
    os.makedirs(KD+hm,exist_ok=True); n=f'{KD}{hm}/{hm}_{e}'
    def shot(x):
        pg.screenshot(path=KD+'_t.png'); Image.open(KD+'_t.png').convert('RGB').save(f'{n}_{x}.jpg',quality=72); os.remove(KD+'_t.png')
    shot('a_acilis'); pg.evaluate(RASTER,[MIX,3])
    for _ in range(80):
        if pg.evaluate(YUKLENDI): break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(800); r=pg.evaluate(OLC); out=r['out']; pg.evaluate("()=>window.__game.scene.getScene('Battle').closeMenu()"); shot('b_dolu')
    cal=[]
    for o in out:
        c0=pg.evaluate(W2C,[o['x'],o['y']+22]); ct=pg.evaluate(W2C,[o['x'],o['tepe_y']]); cb=pg.evaluate(W2C,[o['x'],o['tepe_y']+o['yuk']]); kk=c0[2]
        cal.append(dict(i=o['i']+1,tepe_fark=round(c0[1]-316*kk-ct[1],1),taban_fark=round(c0[1]+53*kk-cb[1],1),gercek_ust_girdi=round(max(0,G['MU']-ct[1]),1),gercek_alt_girdi=round(max(0,cb[1]-(G['h']-G['MA'])),1),model_ust=round(max(0,G['MU']-(c0[1]-316*kk)),1),model_alt=round(max(0,c0[1]+53*kk-(G['h']-G['MA'])),1)))
    R['bant_kal']=cal
    # madde 5: kule sec (halka), hasar yazisi: dusmana vur
    t=out[len(out)//2]; cx,cy,k=pg.evaluate(W2C,[t['x'],t['y']+22-40]); pg.mouse.click(cx,cy); pg.wait_for_timeout(500)
    pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'); const nb=Object.keys(Te).find(i=>!Te[i].boss&&!Te[i].flying&&!Te[i].sampiyon); const t=b.towers.filter(Boolean)[%d]; const d=b.spawnEnemy(nb,0,null,0,0); d.x=t.x+60; d.y=t.y-30; d.speed=0; d.hp=d.maxHp=1e9; window.__D=d; try{b.combat.hit(d,200,{kind:'physical',element:'none'}); b.combat.hit(d,350,{kind:'magic',element:'fire'})}catch(e){}}"""%(len(out)//2))
    pg.wait_for_timeout(250)
    x0=max(0,int(cx-260)); y0=max(0,int(cy-230)); pg.screenshot(path=KD+'_t.png',clip=dict(x=x0,y=y0,width=min(520,w-x0),height=min(330,h-y0))); Image.open(KD+'_t.png').convert('RGB').save(f'{n}_f_halka_hasar_1x1.jpg',quality=85); os.remove(KD+'_t.png')
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.closeMenu(); try{window.__D.alive=false;window.__D.view.destroy()}catch(e){}; b.enemies.length=0}")
    # tur zaman serisi
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.waves.index=-1; b.n260Tur=false; b.startNextWave(true)}")
    ser=[]
    for i in range(24):
        pg.wait_for_timeout(250); q=pg.evaluate(TUR); ser.append([i*250+250,q['kx'],q['ky'],q['gx'],q['gy']])
        if i in (3,9,16): shot(f'd_tur{i}')
    R['tur']=dict(MU=round(q['MU'],1),MA=round(q['MA'],1),h=q['h'],w=q['w'],seri=ser)
    # boss: POZITIF KONTROL (boss kulenin arkasina konur, orti > 0 beklenir)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.enemies.forEach(a=>{a.alive=false;try{a.view.destroy()}catch(e){}}); b.enemies.length=0; const id=Object.keys(Te).find(k=>Te[k].boss&&!Te[k].flying); const d=b.spawnEnemy(id,0,null,0,0); d.hp=d.maxHp=1e9; d.speed=0; const t=b.towers.filter(Boolean)[%d]; d.x=t.x; d.y=t.y-20; d.view.setPosition(d.x,d.y); window.__PB=d}"%(len(out)//3))
    pg.wait_for_timeout(1200); pk=pg.evaluate(BOSS); R['boss_pozitif']=pk; shot('e_boss_pozitif')
    # boss
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.enemies.forEach(a=>{a.alive=false;try{a.view.destroy()}catch(e){}}); b.enemies.length=0; const id=Object.keys(Te).find(k=>Te[k].boss&&!Te[k].flying); const d=b.spawnEnemy(id,0,null,0,0); d.hp=d.maxHp=1e9; try{b.setSpeed(2)}catch(e){}}")
    pg.wait_for_timeout(7000); bs=[]; best=0
    for i in range(70):
        pg.wait_for_timeout(450); q=pg.evaluate(BOSS)
        if q is None: break
        bs.append(q)
        if q['oran']>best: best=q['oran']; shot('e_boss_orti')
    R['boss']=dict(n=len(bs),maks_orti=best,ort_orti=round(sum(q['oran'] for q in bs)/max(1,len(bs)),3),orti_gt_0_3=sum(q['oran']>0.3 for q in bs),orti_gt_0_6=sum(q['oran']>0.6 for q in bs))
    R['hata']=errs[:2]; br.close(); return R
HAR={'h06d':('harita_stage6_donus',None),'h16t':('harita_stage16_tam',None),'h14dv2':('harita_stage14_donus','V2'),'h09t':('harita_stage9_tam',None),'h07t':('harita_stage7_tam',None),'h11t':('harita_stage11_tam',None),'h12t':('harita_stage12_tam',None)}
if __name__=='__main__':
    maps=sys.argv[1].split(','); ekr=sys.argv[2].split(','); tag=sys.argv[3]; os.makedirs(KD,exist_ok=True); S={}; ds=KD+f'sonuc_{tag}.json'
    with sync_playwright() as p:
        for hm in maps:
            for e in ekr:
                if ram()>LIM: print('RAM>',LIM,'dur',flush=True); json.dump(S,open(ds,'w'),ensure_ascii=False,indent=1); sys.exit(3)
                try:
                    w,h=BIC[e]; key,v=HAR[hm]; lib.URL='http://127.0.0.1:8794/index.html'
                    br,pg,_=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===key) return i} return null}",key); br.close()
                    R=hucre(p,hm,e,hm,sid,getattr(OL,v) if v else None,tag)
                except Exception as ex: R=dict(hata=str(ex)[:300])
                S[f'{hm}_{e}']=R; print(hm,e,json.dumps(R,ensure_ascii=False)[:420],flush=True); json.dump(S,open(ds,'w'),ensure_ascii=False,indent=1)
