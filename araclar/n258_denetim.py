# N258 denetim: harita x ekran; maddeler 1,2,3,4,6,7,8 olculur (9: kareden bakilir, 10: assert ayri)
import sys, os; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
from olc import *
from gercek import W2C, dokun
from PIL import Image
OUTK='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n258/notlar/inceleme/n258/'
BIC={'844x390':(844,390),'667x375':(667,375),'1050x450':(1050,450)}
GEO="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),cam=b.cameras.main,c=g.canvas.getBoundingClientRect(),v=cam.worldView,k=cam.zoom*c.width/g.scale.width,h=c.height,w=c.width;
 const S=(x,y)=>[c.x+(x-v.x)*k,c.y+(y-v.y)*k];
 const sp=b.stage.buildSpots.map((s,i)=>{const p=S(s.x,s.y+22); return [i,p[0],p[1]]});
 const hud=g.scene.getScene('Hud'); const z=[]; const gez=(o)=>{ if(!o.visible||(o.alpha??1)<0.05)return; if(o.type==='Container')o.list.forEach(gez); if(o.input&&o.input.enabled){const r=o.getBounds(); const sx=c.width/g.scale.width,sy=c.height/g.scale.height; if(r.width*sx>20&&r.width*sx<w*0.9) z.push([Math.round(r.x*sx),Math.round(r.y*sy),Math.round((r.x+r.width)*sx),Math.round((r.y+r.height)*sy)])}}; hud.children.list.forEach(gez);
 const cs=b.castle? (()=>{const r=b.castle.getBounds(); const a=S(r.x,r.y),d=S(r.right,r.bottom); return [a[0],a[1],d[0],d[1]]})():null;
 const paths=b.paths.map(P=>{const p0=P.at(0),p1=P.at(P.length-1); return [S(p0.x,p0.y),S(p1.x,p1.y)]});
 return {w,h,k,MU:MENU_UST*h/1080,MA:MENU_ALT*h/1080,sp,hudz:z,castle:cs,paths,boss:!!(b.stage.bossName||b.stage.boss)}}"""
def olc1(G,mix_top=316,mix_bot=75):
    w,h,k,MU,MA=G['w'],G['h'],G['k'],G['MU'],G['MA']; r=dict(plaka_hud_alt=[],plaka_hud_ust=[],plaka_ekran_disi=[],kafa_ekran_disi=[],kafa_hud_ust=[],hud_dugme=[],yan_tasma=[])
    for i,x,y in G['sp']:
        pb=y+53*k; pt=y-53*k; head=y-mix_top*k
        if pb>h-MA: r['plaka_hud_alt'].append((i+1,round(pb-(h-MA),1)))
        if pt<MU and pb>0: r['plaka_hud_ust'].append((i+1,round(MU-pt,1)))
        if pb>h or pt<0 or x<0 or x>w: r['plaka_ekran_disi'].append(i+1)
        if x-115*k<0 or x+115*k>w: r['yan_tasma'].append(i+1)
        if head<0: r['kafa_ekran_disi'].append((i+1,round(-head,1)))
        elif head<MU: r['kafa_hud_ust'].append((i+1,round(MU-head,1)))
        for z in G['hudz']:
            if x+115*k>z[0] and x-115*k<z[2] and pb>z[1] and pt<z[3]: r['hud_dugme'].append((i+1,z)); break
    return r
MENU="""()=>{const b=window.__game.scene.getScene('Battle'),g=window.__game,c=g.canvas.getBoundingClientRect(),cam=b.cameras.main,v=cam.worldView,k=cam.zoom*c.width/g.scale.width; const m=b.menu; if(!m||!m.container) return null; let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9; m.container.list.forEach(o=>{ if(!o.getBounds||o.visible===false)return; const r=o.getBounds(); x0=Math.min(x0,r.x);y0=Math.min(y0,r.y);x1=Math.max(x1,r.right);y1=Math.max(y1,r.bottom)}); const S=(x,y)=>[c.x+(x-v.x)*k,c.y+(y-v.y)*k]; const a=S(x0,y0),d=S(x1,y1); return [a[0],a[1],d[0],d[1],c.width,c.height]}"""
def kamera_tara(pg,G):
    c0=pg.evaluate("()=>{const c=window.__game.scene.getScene('Battle').cameras.main; return [c.scrollX,c.scrollY,c.zoom,c.getBounds? 0:0]}")
    res=[]
    for dy in range(-400,401,40):
        pg.evaluate("(a)=>{const c=window.__game.scene.getScene('Battle').cameras.main; c.setScroll(a[0],a[1]+a[2])}",[c0[0],c0[1],dy]); pg.wait_for_timeout(120)
        g=pg.evaluate(GEO); r=olc1(g)
        sy=pg.evaluate("()=>window.__game.scene.getScene('Battle').cameras.main.scrollY")
        res.append(dict(dy=dy,scrollY=round(sy,1),alt_hud=[a[0] for a in r['plaka_hud_alt']],ekran_disi=r['plaka_ekran_disi'],kafa_ust=[a[0] for a in r['kafa_hud_ust']]+[a[0] for a in r['kafa_ekran_disi']],hud_dugme=[a[0] for a in r['hud_dugme']]))
    pg.evaluate("(a)=>{window.__game.scene.getScene('Battle').cameras.main.setScroll(a[0],a[1])}",c0)
    return dict(x0=c0[0],y0=c0[1],zoom=c0[2],tara=res)
def tum(pw,w,h,ad,sid,tipler,dalga=True):
    br,pg,errs=acik(pw,w,h); savas(pg,sid); pg.wait_for_timeout(2000)
    G=pg.evaluate(GEO); R=dict(ad=ad,sid=sid,m1_acilis=olc1(G),G={k:G[k] for k in('w','h','castle','paths','boss','hudz')})
    kd=OUTK+ad.split('_')[0]+'/'; os.makedirs(kd,exist_ok=True)
    def shot(n): pg.screenshot(path=kd+'_t.png'); Image.open(kd+'_t.png').convert('RGB').save(kd+f'{ad}_{n}.jpg',quality=78); os.remove(kd+'_t.png')
    shot('a_acilis')
    R['kamera_tara']=kamera_tara(pg,G)
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.cameras.main.setScroll(%s,%s)}"%(R['kamera_tara']['x0'],R['kamera_tara']['y0'])); pg.wait_for_timeout(300)
    # madde 3: kale / yol ucu
    cs=G['castle']; 
    if cs: R['m3_kale']=dict(kutu=[round(q) for q in cs],hud_alt_girdi=round(max(0,cs[3]-(G['h']-G['MA'])),1),hud_ust_girdi=round(max(0,G['MU']-cs[1]),1),ekran_disi=cs[0]<0 or cs[2]>G['w'])
    # madde 2 (ilk kontrol): yol giris/cikis noktasi gorunur mu
    R['m2_yol_uclari']=[dict(giris=[round(p[0]),round(p[1])],cikis=[round(q[0]),round(q[1])],giris_gorunur=0<=p[0]<=G['w'] and G['MU']*0.0<=p[1]<=G['h'],giris_hud=any(z[0]<=p[0]<=z[2] and z[1]<=p[1]<=z[3] for z in G['hudz'])) for p,q in G['paths']]
    # b) dolu karma
    n=pg.evaluate(RASTER,[tipler,3])
    for _ in range(80):
        if pg.evaluate(YUKLENDI): break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(800); pg.evaluate(YUKLENDI); r=pg.evaluate(OLC); out=r['out']
    R['m1_gorunen']=dict(ort=round(sum(o['gorunen'] for o in out)/len(out),3),min=min(o['gorunen'] for o in out),tepe_min=min(o['tepe_gorunen'] for o in out))
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.closeMenu()}"); shot('b_dolu_karma')
    cal=[]
    for o in out:
        c0=pg.evaluate(W2C,[o['x'],o['y']+22]); ct=pg.evaluate(W2C,[o['x'],o['tepe_y']]); cb=pg.evaluate(W2C,[o['x'],o['tepe_y']+o['yuk']]); kk=c0[2]
        mt=c0[1]-316*kk; mb=c0[1]+53*kk
        zon=[z for z in G['hudz'] if o['x'] is not None and c0[0]+60*kk>z[0] and c0[0]-60*kk<z[2] and cb[1]>z[1] and ct[1]<z[3]]
        cal.append(dict(i=o['i']+1,model_tepe=round(mt,1),gercek_tepe=round(ct[1],1),tepe_fark=round(mt-ct[1],1),model_taban=round(mb,1),gercek_taban=round(cb[1],1),taban_fark=round(mb-cb[1],1),
          gercek_ust_girdi=round(max(0,G['MU']-ct[1]),1),gercek_alt_girdi=round(max(0,cb[1]-(G['h']-G['MA'])),1),model_ust_girdi=round(max(0,G['MU']-mt),1),model_alt_girdi=round(max(0,mb-(G['h']-G['MA'])),1),gercek_hud_zon=bool(zon),px_bas=round(c0[0],1)))
    R['bant_kal']=cal
    # c) dokunma + d) menu
    tik=[];tasma=[]
    for o in out:
        gk=lambda wx,wy:dokun(pg,wx,wy)
        cx,cy,k=pg.evaluate(W2C,[o['x'],o['y']+22])
        m1,_=gk(o['x'],o['y']+22); m2,p2=gk(o['x'],o['tepe_y']+25)
        ok_p=bool(m1['sec'] and m1['sec'][0]=='tower' and m1['sec'][1]==m1['sahip']) 
        gec=p2[1]>=G['MU']*0.55 and 0<=p2[0]<=G['w']
        tik.append(dict(i=o['i'],plaka_sahip=ok_p,tepe_gecerli=bool(gec),tepe_dogru=bool(m2['sec'] and m2['sec'][0]=='tower' and m2['sec'][1]==m2['sahip'])))
        # menu taşma: gövdeye dokun
        pg.mouse.click(*pg.evaluate(W2C,[o['x'],o['y']+22-40])[:2]); pg.wait_for_timeout(450); mb=pg.evaluate(MENU)
        if mb: tasma.append((o['i']+1,[round(max(0,-mb[0]),1),round(max(0,-mb[1]),1),round(max(0,mb[2]-mb[4]),1),round(max(0,mb[3]-mb[5]),1)]))
        if o['i']==len(out)//2: shot('d_menu_orta')
        ex=[min(out,key=lambda q:q['x'])['i'],max(out,key=lambda q:q['x'])['i'],max(out,key=lambda q:q['y'])['i'],min(out,key=lambda q:q['y'])['i']]
        if o['i'] in ex and mb:
            R.setdefault('m4_uc',[]).append(dict(slot=o['i']+1,cember=[round(cx-333*k),round(cy-333*k),round(cx+333*k),round(cy+333*k)],menu=[round(q) for q in mb[:4]],ekran=[round(mb[4]),round(mb[5])])); shot(f'd_menu_uc{o["i"]+1}')
        pg.evaluate("()=>window.__game.scene.getScene('Battle').closeMenu()"); pg.wait_for_timeout(100)
    R['m6_dokunma']=dict(n=len(tik),plaka_gorunen_dogru=sum(t['plaka_sahip'] for t in tik),tepe_gecerli=sum(t['tepe_gecerli'] for t in tik),tepe_dogru=sum(1 for t in tik if t['tepe_gecerli'] and t['tepe_dogru']))
    R['m4_menu_tasma']=dict(en_cok=max([max(t[1]) for t in tasma],default=0),taşan=[t for t in tasma if max(t[1])>0.5][:12],not_='[sol,ust,sag,alt] px; menu bileşenlerinin sınırı, ekran dışına çıkan px')
    # e) dalga: boss dalgasina atla, dusman/kahraman/asker orneklemesi
    if dalga:
        R['m278']=dalga_oyna(pg,G,shot)
    R['hata']=errs[:3]; br.close(); return R
def dalga_oyna(pg,G,shot):
    pg.evaluate("""()=>{const b=window.__game.scene.getScene('Battle'); b.paused=false; b.gold=99999; try{b.setSpeed&&b.setSpeed(2)}catch(e){}; const t=b.waves.total; b.waves.index=Math.max(-1,t-2); b.startNextWave(true); try{b.setSpeed(4)}catch(e){}; const id=(b.stage.bossName&&Te[b.stage.bossName])?b.stage.bossName:Object.keys(Te).find(k=>Te[k].boss&&!Te[k].flying); if(id){const d=b.spawnEnemy(id,0,null,b.waves.index,0); d.hp=d.maxHp=1e9; window.__BOSS=d}}""")
    S=dict(ornek=0,hud=0,band=0,boss_ornek=0,boss_arkada=0,kahraman_plakada=0,asker_plakada=0,asker_ornek=0,boss_gorundu=False); t=0; bosskare=False
    SAMP="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cam=b.cameras.main,v=cam.worldView,k=cam.zzoom?0:cam.zoom*c.width/g.scale.width;
      const S=(x,y)=>[c.x+(x-v.x)*k,c.y+(y-v.y)*k]; const e=b.enemies.filter(q=>q.alive).map(q=>({p:S(q.x,q.y),boss:!!q.boss,d:q.view?.depth??0,big:(q.view?.displayHeight??0)>150}));
      const tdep=b.towers.filter(Boolean).map(t=>({p:S(t.x,t.y),d:t.sprite.depth,h:t.sprite.displayHeight*k,w:t.sprite.displayWidth*k}));
      const fighters=b.allFighters().map(f=>({p:S(f.x,f.y),hero:f===b.hero}));
      const spots=b.stage.buildSpots.map(s=>S(s.x,s.y+22)); return {e,tdep,fighters,spots,k,ended:b.ended,idx:b.waves.index,tot:b.waves.total,left:b.enemies.length}}"""
    SAMP=SAMP.replace("k=cam.zzoom?0:cam.zoom","k=cam.zoom").replace("cam.zzoom?0:","")
    for i in range(90):
        pg.wait_for_timeout(700); d=pg.evaluate(SAMP.replace("cam.zoom?0:cam.zoom","cam.zoom")); 
        if d is None: break
        k=d['k']
        for e in d['e']:
            S['ornek']+=1
            zz=[z for z in G['hudz'] if z[0]<=e['p'][0]<=z[2] and z[1]<=e['p'][1]<=z[3]]
            if zz: S['hud']+=1; kz=str(zz[0]); S.setdefault('hud_bolge',{}); S['hud_bolge'][kz]=S['hud_bolge'].get(kz,0)+1
            if e['p'][1]>G['h']-G['MA'] or e['p'][1]<G['MU']*0.5: S['band']+=1
            if e['boss'] or e['big']:
                S['boss_ornek']+=1; S['boss_gorundu']=True
                if any(abs(e['p'][0]-t['p'][0])<t['w']*0.45 and t['p'][1]-t['h']<e['p'][1]<t['p'][1]+20*k and t['d']>e['d'] for t in d['tdep']):
                    S['boss_arkada']+=1
                    if S['boss_arkada']==1: shot('e_boss_arka')
                if not bosskare: shot('e_boss'); bosskare=True
        for f in d['fighters']:
            inpl=any(abs(f['p'][0]-s[0])/(105*k)**1 <1 and ((f['p'][1]-s[1])/(48*k))**2+((f['p'][0]-s[0])/(105*k))**2<1 for s in d['spots'])
            if f['hero']: S['kahraman_plakada']+=inpl
            else: S['asker_ornek']+=1; S['asker_plakada']+=inpl
        if d['ended'] : break
        if i==25: shot('e_dalga_orta')
    S['son']=dict(idx=d['idx'],tot=d['tot'],kalan=d['left'],bitti=bool(d['ended']))
    return S
HARITA={'h09t':'harita_stage9_tam','h07t':'harita_stage7_tam','h11t':'harita_stage11_tam','h06d':'harita_stage6_donus','h16t':'harita_stage16_tam','h16d':'harita_stage16_donus','h14d':'harita_stage14_donus','h12t':'harita_stage12_tam','h08t':'harita_stage8_tam','h07d':'harita_stage7_donus','h15d':'harita_stage15_donus','h06t':'harita_stage6_tam','h14t':'harita_stage14_tam','h15t':'harita_stage15_tam'}
if __name__=='__main__':
    maps=sys.argv[1].split(','); ekr=sys.argv[2].split(','); tag=sys.argv[3]
    os.makedirs(OUTK,exist_ok=True); sonuc={}
    with sync_playwright() as p:
        for hm in maps:
            for e in ekr:
                w,h=BIC[e]
                br0=None
                try:
                    # sid bul
                    br,pg,errs=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===key) return i} return null}",HARITA[hm]); br.close()
                    if not sid: print(hm,'bolum yok',flush=True); continue
                    R=tum(p,w,h,f'{hm}_{e}',sid,MIX)
                except Exception as ex:
                    R=dict(hata=str(ex)[:300])
                sonuc[f'{hm}_{e}']=R; print(hm,e,json.dumps(R,ensure_ascii=False)[:1500],flush=True)
                json.dump(sonuc,open(OUTK+f'sonuc_{tag}.json','w'),ensure_ascii=False,indent=1)
