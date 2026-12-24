const fs=require('fs');const {T,cam,olc,SC,re}=require('./m_lib.js');
function bplus(tb,W,H,MU,MA,tab){const c=cam(tb,W,H,MU,MA);// z0 kodun yeni kuralina gore
  const k=re/tb.sw;let a=1/0,b=-1/0;for(const q of tb.spots){a=Math.min(a,q.y+22-316);b=Math.max(b,q.y+22+53)}
  // bplus acikken ex kosulu (W/G.w) kalkar: z0'i yeniden hesapla
  const G=c.G,zc=c.zc;let y0=c.y0,y1=c.y1;const sigZ=(H-MU-MA)/Math.max(1,y1-y0),kesik=1-sigZ/zc;
  let z0=kesik<=0.05?zc:Math.max(zc*0.8,sigZ,0);
  const zr=(H-MU-MA)/Math.max(1,b-a);z0=Math.min(z0,Math.max(zc*tab,Math.min(zc,zr)));
  let cy=(y1-y0)*z0>H-MU-MA+1?y0+(H/2-MU)/z0:(y0+y1)/2+(MA-MU)/2/z0;
  cy=(b-a)*z0<=H-MU-MA+1?(a+b)/2+(MA-MU)/2/z0:b-(H-MA)/z0+H/2/z0;
  return {...c,z0,vt:cy-H/2/z0}}
let L=['','## N261 (b) kod doğrulaması (node modeli; commit edilen N260 kodunun matematiği)','','Bayraklar: `?bplus=0.8` (zoom tabanı) ve `?c1=1`. Aşağıda kodun yeni z0 ve cy kuralları modele işlendi; sayı = açılışta o maddeyi GEÇEN harita (34 içinde). Madde 2 ve 3 açılış görüntüsüne göre (dalga başı kamera turu bunları ayrıca gösterir, modelde yok).','','| ekran | senaryo | madde 1 | madde 2 | madde 3 | 1+2+3 |','|---|---|---|---|---|---|'];
for(const [sn,w,h] of SC){const W=1080*w/h,H=1080;
 for(const [ad,MU,MA,tab] of [['Mevcut',110,150,0],['B+ 0,8',110,150,.8],['B+ 0,85',110,150,.85],['B+ 0,8 + C1',70,100,.8],['B+ 0,85 + C1',70,100,.85]]){
  let m=[0,0,0,0];for(const tb of Object.values(T)){const c=tab?bplus(tb,W,H,MU,MA,tab):cam(tb,W,H,MU,MA);const r=olc(tb,c,W,H,MU,MA,c.vt||c.vt);const o1=!r.bad.length,o2=!r.m2,o3=r.m3<=0.5;m[0]+=o1;m[1]+=o2;m[2]+=o3;m[3]+=o1&&o2&&o3}
  L.push(`| ${sn} | ${ad} | ${m[0]} | ${m[1]} | ${m[2]} | ${m[3]} |`)}}
fs.appendFileSync('e_hesap.md',L.join('\n'));console.log(L.join('\n'))
