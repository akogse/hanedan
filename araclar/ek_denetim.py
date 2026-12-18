# N110: kalite_gecidi her durumda ayrıca T4 (giriş), T5 (durum/çıkış), T6 (ses), T9 (platform) sorar. EK=1 ile açılır.
# T4: en üstte olan dokunma hedefleri 40 CSS px'ten küçük olamaz, birbirinin merkezini örtemez.
# T5: Android geri / kapatma sonrası ekran takılı kalmaz (tam ekran perde ya da bilgi kartı geride kalmaz).
# T6: durum açılırken ya da kapanırken en az bir ses çalar.
# T9: uygulama arka plana alınıp dönünce hata olmaz, savaş duraklar, pencere yerinde kalır.
SES_KUR = """()=>{const M=window.__game.sound; if(M.__izli)return; M.__izli=1; window.__ses=[]; const e=M.add.bind(M); M.add=(k,c)=>{window.__ses.push(k); return e(k,c)}; const p=M.play.bind(M); M.play=(k,c)=>{window.__ses.push(k); return p(k,c)}}"""

HEDEF = r"""()=>{const g=window.__game, cv=g.canvas.getBoundingClientRect(), K=cv.height/g.scale.height, H=[];
  for (const sc of g.scene.getScenes(true).filter(s=>!['Arka','Boot'].includes(s.scene.key))) {
    const cam=sc.cameras.main, wv=cam.worldView;
    const gez=(o)=>{ if(!o.visible||(o.alpha??1)<0.08) return; 
      if(o.input&&o.input.enabled){ const m=o.getWorldTransformMatrix(), sbt=o.scrollFactorX===0, z=cam.zoom;
        const sx=Math.hypot(m.a,m.b)*(sbt?1:z), sy=Math.hypot(m.c,m.d)*(sbt?1:z), ha=o.input.hitArea;
        let w=ha&&ha.width?ha.width:ha&&ha.radius?ha.radius*2:o.width, h=ha&&ha.height?ha.height:ha&&ha.radius?ha.radius*2:o.height;
        const cx=sbt?m.tx:(m.tx-wv.x)*z, cy=sbt?m.ty:(m.ty-wv.y)*z;
        H.push({x:cx*K,y:cy*K,w:w*sx*K,h:h*sy*K,an:sc.tweens.getTweensOf(o).some(t=>t.data&&t.data.some(d=>/^scale/.test(d.key)&&d.duration<=400)),sahne:sc.scene.key,ad:(o.texture&&o.texture.key!=='__DEFAULT'&&o.texture.key!=='__MISSING')?o.texture.key:o.type}); }
      if(o.list) o.list.forEach(gez); };
    [...sc.children.list].map((o,i)=>[o,i]).sort((a,b)=>(a[0].depth-b[0].depth)||(a[1]-b[1])).forEach(([o])=>gez(o));
  }
  const W=cv.width, HH=cv.height;
  const perde=a=>a.w>=W*0.95&&a.h>=HH*0.95;
  const ust=(px,py)=>{for(let i=H.length-1;i>=0;i--){const a=H[i]; if(Math.abs(px-a.x)<=a.w/2&&Math.abs(py-a.y)<=a.h/2) return i;} return -1};
  const kucuk=[], ortu=[]; let acik=0, son=-1; H.forEach((a,i)=>{ if(perde(a)) son=i; });
  H.forEach((a,i)=>{ if(perde(a)||i<son||a.w>=W*0.6) return; /* perdenin altındaki hedefler zaten erişilemez */ if(a.x<0||a.y<0||a.x>W||a.y>HH) return; const t=ust(a.x,a.y);
    if(t!==i){ const b=H[t]; if(b&&!perde(b)&&b.w<W*0.6&&!(a.w>b.w*1.5&&a.h>b.h*1.5)&&!(Math.abs(b.x-a.x)<6&&Math.abs(b.y-a.y)<6)) ortu.push(a.ad+' @'+Math.round(a.x)+','+Math.round(a.y)+' '+Math.round(a.w)+'x'+Math.round(a.h)+' <- '+b.ad+' '+Math.round(b.w)+'x'+Math.round(b.h)+' @'+Math.round(b.x)+','+Math.round(b.y)); return; }
    acik++; if(Math.min(a.w,a.h)<40&&!a.an) kucuk.push(a.ad+' '+Math.round(a.w)+'x'+Math.round(a.h)+' @'+Math.round(a.x)+','+Math.round(a.y)); });
  return {kucuk, ortu, acik, perde:H.filter(perde).length};
}"""

GIZLE = """(g_)=>{const d=document; Object.defineProperty(d,'hidden',{configurable:true,get:()=>g_}); Object.defineProperty(d,'visibilityState',{configurable:true,get:()=>g_?'hidden':'visible'}); d.dispatchEvent(new Event('visibilitychange')); window.dispatchEvent(new Event(g_?'blur':'focus'))}"""

DURUM = """()=>{const g=window.__game, m=g.scene.getScene('Map'), h=g.scene.getScene('Hud'), b=g.scene.getScene('Battle');
  const harita=g.scene.isActive('Map'), savas=g.scene.isActive('Hud');
  return {harita, savas, modal:harita?(m.modal?.length??0):0, kart:savas?!!h.infoCard?.active:false, menu:savas?!!b.menu:false,
    duraklat:savas?!!h.duraklatKapat:false, sonuc:savas?!!h.sonucEkrani:false, modalOpen:savas?!!h.modalOpen:false}}"""

# ---- T24: derinlik/sıralama. Çizim sırasında bir yazının ÜSTÜNE, onu büyük bölümüyle örten opak bir görsel/şekil çizilmişse yazı kaybolmuştur. ----
DERINLIK = r"""()=>{const g=window.__game, cv=g.canvas.getBoundingClientRect(), K=cv.height/g.scale.height, W=cv.width, HH=cv.height, L=[];
  let kok=0; const gez=(o,sc,cam)=>{ if(!o.visible||(o.alpha??1)<=0.02) return; if(o.list&&o.type==='Container'){ o.list.forEach(c=>gez(c,sc,cam)); return; }
    let a=o.alpha??1, p=o.parentContainer; while(p){ if(!p.visible) return; a*=p.alpha??1; p=p.parentContainer; }
    if(a<=0.02||!o.getBounds) return; const b=o.getBounds(); if(!b||!isFinite(b.width)||b.width<=0) return;
    const sb=o.scrollFactorX===0, z=cam.zoom, x=(sb?b.x:(b.x-cam.worldView.x)*z)*K, y=(sb?b.y:(b.y-cam.worldView.y)*z)*K, w=b.width*(sb?1:z)*K, h=b.height*(sb?1:z)*K;
    L.push({kok,cr:!!o.isCropped||!!o.mask,t:o.type,a,x,y,w,h,txt:o.type==='Text'?o.text:'',tex:o.texture?.key||'',sce:sc.scene.key}); };
  for(const sc of g.scene.getScenes(true).filter(s=>!['Arka','Boot'].includes(s.scene.key))){ sc.children.depthSort?.(); sc.children.list.forEach(o=>{ kok=sc.scene.key+':'+(sc.children.list.indexOf(o)); gez(o,sc,sc.cameras.main); }); }
  const out=[];
  L.forEach((a,i)=>{ if(a.t!=='Text'||!a.txt||a.a<0.5||a.w<4||a.h<4||a.x>W||a.y>HH||a.x+a.w<0||a.y+a.h<0) return;
    for(let j=i+1;j<L.length;j++){ const b=L[j]; if(b.t==='Text'||b.cr||b.kok!==a.kok||/dunya_kus|efx_/.test(b.tex)||b.a<0.9||b.w>=W*0.6&&b.h>=HH*0.6) continue; if(!/Image|Sprite|Graphics|Rectangle|NineSlice|TileSprite/.test(b.t)) continue;
      const ox=Math.max(0,Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x)), oy=Math.max(0,Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y)); if(ox*oy>=0.7*a.w*a.h){ out.push(JSON.stringify(a.txt.slice(0,24))+' örtülü: '+b.t+(b.tex?'('+b.tex+')':'')+' '+Math.round(b.w)+'x'+Math.round(b.h)); break; } } });
  return out.slice(0,6); }"""

def denetle_ek(pg, hata, ad=''):
    """Açık durumu yoklar; döner {sınıf: [bulgu]} (boş liste = geçti)."""
    r = {'T4': [], 'T5': [], 'T6': [], 'T9': [], 'T24': []}
    h = pg.evaluate(HEDEF)
    r['T24'] = pg.evaluate(DERINLIK)
    r['T4'] = ['küçük hedef ' + x for x in h['kucuk']][:6] + ['örtülü hedef ' + x for x in h['ortu']][:6]
    acilis_sesi = pg.evaluate("()=>window.__ses.length")
    d0 = pg.evaluate(DURUM)
    pg.evaluate(GIZLE, True); pg.wait_for_timeout(400); pg.evaluate(GIZLE, False); pg.wait_for_timeout(900)
    d1 = pg.evaluate(DURUM)
    if d0['modal'] and not d1['modal']: r['T9'].append('arka plandan dönünce pencere kayboldu')
    if d0['savas'] and not d0['sonuc'] and not d0['modalOpen'] and not d1['duraklat']: r['T9'].append('arka plana alınınca savaş duraklamadı')
    r['T9'] += ['hata: ' + e for e in hata[:2]]
    if d1['duraklat'] and not d0['duraklat']:
        pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(600)
    pg.evaluate("()=>{window.__ses.length=0}")
    if not d0['sonuc']:
        pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(900)
        d2 = pg.evaluate(DURUM); h2 = pg.evaluate(HEDEF)
        if d0['modal'] and d2['modal']:  # üstte ikinci katman olabilir (rün seçimi, reklam): bir kez daha geri
            pg.evaluate("()=>window.geriTusu()"); pg.wait_for_timeout(900); d2 = pg.evaluate(DURUM); h2 = pg.evaluate(HEDEF)
            if d2['modal']: r['T5'].append('geri tuşu pencereyi kapatmadı')
        if d2['harita'] and not d2['modal'] and h2['perde']: r['T5'].append('geri tuşundan sonra tam ekran perde geride kaldı')
        if d0['kart'] and d2['kart'] and d2['duraklat']: r['T5'].append('geri tuşu bilgi kartını kapatmadan duraklat açtı')
        if d2['harita'] is False and d2['savas'] and not h2['acik']: r['T5'].append('ekranda dokunulacak düğme yok (çıkışsız)')
    if not h['acik'] and not h['perde']: r['T5'].append('dokunulacak hedef yok (çıkışsız)')
    kapanis_sesi = pg.evaluate("()=>window.__ses.length")
    calan = pg.evaluate("()=>window.__game.sound.sounds.some(x=>x.isPlaying)")
    if not acilis_sesi and not kapanis_sesi and not (calan and d0['savas'] and ad in ('savas', 'sonsuz')): r['T6'].append('açılışta ve kapanışta ses yok')
    return r


# ---- N110 / T3 + T8: kare izci (hareket ve performans), her durumda 2 + 2,5 sn ----
# Aşama A yalnız kare zamanlarını tutar (T8). Aşama B her karede sahne nesnelerinin konumunu karşılaştırır (T3):
# bir nesne iki ardışık karede görünür ve opak kalıp tek karede ATLAMA kadar yer değiştirdiyse "ışınlanma" sayılır.
PERF_JS = """async ([sureA, sureB, ATLAMA])=>{
  const g=window.__game;
  const kare=(ms)=>new Promise(r=>{const t=[]; const t0=performance.now(); const f=(n)=>{t.push(n); if(n-t0<ms) requestAnimationFrame(f); else r(t)}; requestAnimationFrame(f)});
  const a=await kare(sureA); const d=[]; for(let i=1;i<a.length;i++) d.push(a[i]-a[i-1]); d.sort((x,y)=>x-y);
  const q=p=>d.length?d[Math.min(d.length-1,Math.floor(d.length*p))]:0;
  const m={kare:a.length, fps:+(a.length/(sureA/1000)).toFixed(1), p50:+q(.5).toFixed(1), p95:+q(.95).toFixed(1), maks:+(d.length?d[d.length-1]:0).toFixed(1), uzun:d.filter(x=>x>100).length};
  const onc=new WeakMap(); const ihlal=[]; let n=0;
  const gor=(o)=>{ for(let c=o;c;c=c.parentContainer){ if(!c.visible||c.alpha===0) return false } return true };
  const dunya=(o)=>{ const mt=o.getWorldTransformMatrix?o.getWorldTransformMatrix():null; return mt?[mt.tx,mt.ty]:[o.x,o.y] };
  const tara=()=>{ for(const sc of g.scene.getScenes(true)){ const L=sc.children?sc.children.list:[]; for(const o of L){ if(!o.active||o.type==='Zone'||o.type==='Graphics') continue; if(o.texture&&/^sv_durum_/.test(o.texture.key)) continue; /* havuzdaki durum rozeti her karede başka düşmana atanır: ışınlanma değil */ const v=gor(o)&&o.alpha>0.05; const p=dunya(o); const e=onc.get(o); if(e&&e.v&&v){ const dx=Math.abs(p[0]-e.p[0]), dy=Math.abs(p[1]-e.p[1]); if(Math.max(dx,dy)>ATLAMA&&ihlal.length<40) ihlal.push([sc.scene.key,o.type,o.texture?.key||(o.text||'').slice(0,18)||o.name||'',Math.round(dx),Math.round(dy)]) } onc.set(o,{p,v}) } } n++ };
  await new Promise(r=>{const t0=performance.now(); const f=(t)=>{ tara(); if(t-t0<sureB) requestAnimationFrame(f); else r() }; requestAnimationFrame(f)});
  return {m, ihlal, taranan:n};
}"""
def perf_baslat(pg, sureA=2000, sureB=2500, atlama=260):
    pg.evaluate('(a)=>{window.__perf=(%s)(a)}' % PERF_JS, [sureA, sureB, atlama])  # beklemeden: ölçüm sürerken gerçek fare verilebilir
def perf_olc(pg, sureA=2000, sureB=2500, atlama=260, hazir=False):
    if not hazir: perf_baslat(pg, sureA, sureB, atlama)
    r = pg.evaluate('()=>window.__perf'); m = r['m']; T3 = []; T8 = []
    sey = {}
    for x in r['ihlal']: sey['%s:%s %s' % (x[0], x[1], x[2])] = x
    for k, x in list(sey.items())[:6]: T3.append('ışınlanma %s (%d,%d px)' % (k, x[3], x[4]))
    if m['maks'] > 400: T8.append('kare takılması %d ms' % m['maks'])
    if m['p95'] > 66: T8.append('p95 kare süresi %.0f ms' % m['p95'])
    if m['fps'] < 15: T8.append('ortalama %.0f kare/sn' % m['fps'])
    return {'T3': T3, 'T8': T8, 'olcum': m}
