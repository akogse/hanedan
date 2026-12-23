import sys,os,subprocess,time; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from n258 import *
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n258/notlar/inceleme/n260/kareler/'
OPT={'mevcut':'','bplus':'?bplus=force','bplusc1':'?bplus=force&c1=1','bplusc1e':'?bplus=force&c1=1'}
LIM=int(os.environ.get('RAMLIM','85'))
def ram():
    r=subprocess.run(['powershell','-NoProfile','-c','$o=Get-CimInstance Win32_OperatingSystem; [math]::Round(100*(1-$o.FreePhysicalMemory/$o.TotalVisibleMemorySize))'],capture_output=True,text=True).stdout.strip(); return int(r or 0)
AYNA="""()=>{const b=window.__game.scene.getScene('Battle'),TB=b.stage.tablo; const m=b.children.list.filter(o=>o.texture&&o.texture.key===TB.img&&o.type==='Image').sort((a,c)=>c.displayWidth*c.displayHeight-a.displayWidth*a.displayHeight)[0]; if(!m) return 'harita nesnesi yok';
 const mk=(dx)=>{const q=b.add.image(m.x+dx,m.y,TB.img).setOrigin(m.originX,m.originY).setDisplaySize(m.displayWidth,m.displayHeight).setDepth(m.depth-1); q.setFlipX(true); return q}; mk(-m.displayWidth); mk(m.displayWidth); return [m.x,m.y,m.displayWidth,m.displayHeight]}"""
OLCU="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cam=b.cameras.main,k=cam.zoom*c.width/g.scale.width,hud=g.scene.getScene('Hud'),f=c.height/g.scale.height;
 const t=b.towers.filter(Boolean).map(x=>x.sprite.displayHeight*k); const r={zoom:+cam.zoom.toFixed(3),k:+k.toFixed(3),kule_px_ort:Math.round(t.reduce((a,x)=>a+x,0)/Math.max(1,t.length)),kule_px_max:Math.round(Math.max(0,...t))};
 try{const ids=Object.keys(Te); const nb=ids.find(i=>!Te[i].boss&&!Te[i].flying&&!Te[i].sampiyon); const bs=ids.find(i=>Te[i].boss&&!Te[i].flying);
  const a=b.spawnEnemy(nb,0,null,0,300), d=b.spawnEnemy(bs,0,null,0,600); a.hp=a.maxHp=1e9; d.hp=d.maxHp=1e9; a.speed=0; d.speed=0;
  r.dusman_px=Math.round(a.view.getBounds().height*k); r.boss_px=Math.round(d.view.getBounds().height*k); r.dusman_id=nb; r.boss_id=bs; window.__AB=[a,d]}catch(e){r.hata=String(e).slice(0,80)}
 try{r.kahraman_px=Math.round(b.hero.view.getBounds().height*k)}catch(e){}
 r.hud_rakam_px=[hud.hpText,hud.goldText,hud.waveText].filter(Boolean).map(o=>Math.round(o.displayHeight*f));
 return r}"""
def hucre(p,hm,e,op):
    w,h=BIC[e]; lib.URL='http://127.0.0.1:8794/index.html'+OPT[op]
    br,pg,errs=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=32;i++){const e=bolumBul(i); if(haritaTam(e)===key) return i} return null}",HARITA[hm]); br.close()
    R=dict(ram_basi=ram())
    br,pg,errs=acik(p,w,h); savas(pg,sid); pg.wait_for_timeout(2500)
    if op.endswith('e'): R['ayna']=pg.evaluate(AYNA)
    G=pg.evaluate(GEO); R['m1']=olc1(G); R['hudz_min_css']=sorted(min(z[2]-z[0],z[3]-z[1]) for z in G['hudz'])[:6]
    cs=G['castle']
    if cs: R['kale_alt_girdi']=round(max(0,cs[3]-(G['h']-G['MA'])),1); R['kale_ust_girdi']=round(max(0,G['MU']-cs[1]),1)
    R['giris_gorunur']=[bool(0<=p0[0]<=G['w'] and G['MU']<=p0[1]<=G['h']-G['MA']) for p0,q in G['paths']]
    os.makedirs(KD,exist_ok=True); ad=f'{hm}_{e}_{op}'
    def shot(n):
        pg.screenshot(path=KD+'_t.png'); Image.open(KD+'_t.png').convert('RGB').save(KD+f'{ad}_{n}.jpg',quality=70); os.remove(KD+'_t.png')
    shot('a_acilis')
    pg.evaluate(RASTER,[MIX,3])
    for _ in range(80):
        if pg.evaluate(YUKLENDI): break
        pg.wait_for_timeout(500)
    pg.wait_for_timeout(800); pg.evaluate("()=>{window.__game.scene.getScene('Battle').closeMenu()}"); shot('b_dolu')
    pg.screenshot(path=KD+'_t.png'); im=Image.open(KD+'_t.png').convert('RGB'); im.crop((0,0,w,70)).save(KD+f'{ad}_e_hud_ust.jpg',quality=85); im.crop((0,h-100,w,h)).save(KD+f'{ad}_e_hud_alt.jpg',quality=85); os.remove(KD+'_t.png')
    R['olcu']=pg.evaluate(OLCU); pg.wait_for_timeout(400); shot('c_okunur')
    pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.enemies.forEach(a=>{a.alive=false;try{a.view.destroy()}catch(e){}}); b.enemies.length=0; b.waves.index=-1; b.n260Tur=false; b.startNextWave(true)}")
    kam=[];T=0
    for i,t in enumerate([300,900,1500,1500,1500]):
        pg.wait_for_timeout(t); T+=t; c=pg.evaluate(GEO)
        kam.append(dict(t=round(T/1000,1),kale_alt_hud=round(max(0,c['castle'][3]-(c['h']-c['MA'])),1) if c['castle'] else None,giris=[bool(0<=q[0][0]<=c['w']) for q in c['paths']]))
        if i in (0,2,4): shot(f'd_dalga{i}')
    R['dalga_kamera']=kam; R['hata']=errs[:2]; R['ram_sonu']=ram(); br.close(); return R
if __name__=='__main__':
    maps=sys.argv[1].split(','); ekr=sys.argv[2].split(','); ops=sys.argv[3].split(','); tag=sys.argv[4]
    os.makedirs(KD,exist_ok=True); S={}; ds=KD+f'../sonuc_{tag}.json'
    with sync_playwright() as p:
        for hm in maps:
            for e in ekr:
                for op in ops:
                    r0=ram()
                    if r0>LIM: print('RAM',r0,'>',LIM,': dur',flush=True); json.dump(S,open(ds,'w'),ensure_ascii=False,indent=1); sys.exit(3)
                    try: R=hucre(p,hm,e,op)
                    except Exception as ex: R=dict(hata=str(ex)[:300])
                    S[f'{hm}_{e}_{op}']=R; print(hm,e,op,'ram',r0,json.dumps(R,ensure_ascii=False)[:500],flush=True)
                    json.dump(S,open(ds,'w'),ensure_ascii=False,indent=1)
