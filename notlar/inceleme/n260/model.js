const T=require('./tablo_x.js'),V=require('./video_x.js');
const re=2304,ue=1296,SC=[['844x390',844,390],['667x375',667,375],['1050x450',1050,450]];
const HEAD=316,PH=53,KALE_ALT=58;
function cam(tb,W,H,MU,MA){
  const k=re/tb.sw,exw=(tb.ex||0)*k,eyw=(tb.ey||0)*k;
  const G={x:-exw,y:-tb.y0*k-eyw,w:re+2*exw,h:(tb.sh+(tb.ey||0)+(tb.eyb??tb.ey??0))*k};
  const zc=Math.max(W/G.w,H/G.h);
  let y0=1/0,y1=-1/0;
  for(const P of tb.paths)for(const q of P){if(q.x>0&&q.x<re&&q.y>-90&&q.y<ue+60){y0=Math.min(y0,q.y-70);y1=Math.max(y1,q.y+30)}}
  for(const q of tb.spots){y0=Math.min(y0,q.y-120);y1=Math.max(y1,q.y+60)}
  if(tb.alan)[y0,y1]=tb.alan;
  const sigZ=(H-MU-MA)/Math.max(1,y1-y0),kesik=1-sigZ/zc;
  const z0=kesik<=0.05?zc:Math.max(zc*0.8,sigZ,tb.ex?W/G.w:0);
  const cy=(y1-y0)*z0>H-MU-MA+1?y0+(H/2-MU)/z0:(y0+y1)/2+(MA-MU)/2/z0;
  return {G,z0,vt:cy-H/2/z0,zc,y0,y1};
}
function olc(tb,c,W,H,MU,MA,vt){ // vt: dunya ust y
  const z=c.z0,sy=y=>(y-vt)*z,top=MU,bot=H-MA; let bad=[],off=[];
  const vl=re/2-W/2/z,vr=re/2+W/2/z;
  tb.spots.forEach((s,i)=>{const p=sy(s.y+22),pb=p+PH*z,pt=p-PH*z,hd=p-HEAD*z;
    const xo=s.x-115<vl||s.x+115>vr;
    if(pb>bot||pt<top||hd<top||pb>H||hd<0||xo)bad.push(i+1)});
  const ka=tb.castle?sy(tb.castle.y+KALE_ALT):null;
  const m3=ka!=null&&ka>bot?ka-bot:0;
  // giris: ilk yol, sol kenari kesen nokta
  const P=tb.paths[0];let ent=null;for(const q of P){if(q.x>=vl){ent=sy(q.y);break}}
  const m2=!(ent!=null&&ent>=top&&ent<=bot);
  return {bad,m3,m2,ent};
}
function span(tb,z){ // plaka+kafa dikey acikligi (dunya)
  let a=1/0,b=-1/0;for(const s of tb.spots){a=Math.min(a,s.y+22-HEAD);b=Math.max(b,s.y+22+PH)}return {a,b,h:b-a}}
const out=[],MU=110,MA=150;
for(const [key,tb] of Object.entries(T)){
  const vid=Object.keys(V).some(v=>tb.img&&tb.img.endsWith(v.replace(/^stage/,'stage'))||('tablo_'+v)===tb.img);
  for(const [sn,w,h] of SC){
    const W=1080*w/h,H=1080,c=cam(tb,W,H,MU,MA),b0=olc(tb,c,W,H,MU,MA,c.vt);
    const sp=span(tb,c.z0),ekran=(H-MU-MA)/c.z0; // bant yuksekligi (dunya)
    // B: sabit zoom, en iyi tek kaydirma ile madde1: span<=bant
    const B1=sp.h<=ekran, fazla=Math.max(0,sp.h-ekran)*c.z0; // px (tasarim birimi) kaybi
    // B madde2/3: kaydirma ile ulasilabilir mi (sinirlar G icinde)
    const vmin=c.G.y,vmax=c.G.y+c.G.h-H/c.z0; const kale=tb.castle?tb.castle.y+KALE_ALT:0;
    const ent=tb.paths[0].find(q=>q.x>=re/2-W/2/c.z0);
    const B3=tb.castle?(kale-(H-MA)/c.z0>=vmin-1e-6&&kale-(H-MA)/c.z0<=vmax+300):true;
    // C: gereken toplam HUD kazanci tasarim birimi (bant yetmiyorsa)
    const gerek=Math.max(0,fazla);
    out.push({key,sn,w,h,vid,z0:+c.z0.toFixed(3),m1:b0.bad,m2:b0.m2,m3:+b0.m3.toFixed(1),spanW:Math.round(sp.h),bantW:Math.round(ekran),B1,fazlaDU:Math.round(fazla),fazlaPx:Math.round(fazla*h/1080)});
  }
}
require('fs').writeFileSync('model_sonuc.json',JSON.stringify(out,null,1));
// dogrulama h09t/h07t/h11t
for(const k of ['harita_stage9_tam','harita_stage7_tam','harita_stage11_tam'])for(const r of out.filter(r=>r.key===k&&r.sn!=='667x375'))console.log(k,r.sn,'m1',r.m1.join(),'m3px',(r.m3*r.h/1080).toFixed(1),'m2fail',r.m2,'z0',r.z0);
