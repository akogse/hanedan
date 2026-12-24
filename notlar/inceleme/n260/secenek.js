const fs=require('fs');let src=fs.readFileSync('model.js','utf8');
src=src.split("const out=[],MU=110")[0]+"module.exports={T,V,cam,olc,span,SC,re,ue};";
fs.writeFileSync('m_lib.js',src);
const {T,V,cam,olc,span,SC}=require('./m_lib.js');
const hasVid=tb=>Object.keys(V).some(v=>('tablo_'+v)===tb.img);
const S=[['Mevcut',110,150],['C1 ince HUD (üst 70, alt 100)',70,100],['C2 çok ince (üst 50, alt 70)',50,70],['C3 yarı saydam (üst 30, alt 40)',30,40]];
const R={};
for(const [sn,w,h] of SC){const W=1080*w/h,H=1080;R[sn]={};
 for(const [ad,MU,MA] of S){let m1=0,m2=0,m3=0,hep=0,bs=0,hepB=0,gerek=[];
  for(const [key,tb] of Object.entries(T)){const c=cam(tb,W,H,MU,MA),b=olc(tb,c,W,H,MU,MA,c.vt),sp=span(tb,c.z0),band=(H-MU-MA)/c.z0;
   const ok1=!b.bad.length,ok2=!b.m2,ok3=b.m3<=0.5; m1+=ok1;m2+=ok2;m3+=ok3;hep+=ok1&&ok2&&ok3;
   const fit=sp.h<=band; bs+=fit; hepB+=fit&&ok3&&ok2; // B: tek kaydirma
   gerek.push(Math.max(0,sp.h-band)*c.z0*h/1080)}
  gerek.sort((a,b)=>a-b);
  R[sn][ad]={m1,m2,m3,hep,B_sigar:bs,B_hep:hepB,ort_eksik_px:+(gerek.reduce((a,b)=>a+b,0)/gerek.length).toFixed(1),p90:+gerek[Math.floor(gerek.length*0.9)].toFixed(1)}}}
let L=['# N260 seçenek analizi (tarayıcısız, analitik)','','Model: oyundaki `setupCamera` (tek tablo kolu) birebir koda dökülmüş (`n260/model.js`), 34 TABLO kaydı (onaylı + DENEME), tasarım alanı 1080 yüksek, W=1080*en/boy. Yuva modeli: plaka ±53 (yuva y+22), kule tepesi T=316 (en uzun kule, L3 fırtına/simyacı; N259 ile ±5 px kilitli). Kale tabanı = ankraj+58 (h09t/h11t 844+1050 ölçümüne göre uydurulmuş, ±7 px). Giriş = ilk yolun görünür sol kenarı. Maddeler: 1 = tüm plaka ve kafalar üst/alt HUD bandı ve ekran içinde, 2 = yol girişi bantta açılışta görünür, 3 = kale tabanı alt bandın üstünde.','',
'Doğrulama (model vs gerçek kare): h09t/h07t/h11t 844 ve 1050 için madde 1 yuva listesi birebir aynı (örn. h09t 844: model 1,2,6-11; gerçek kare 1,2 kafa + 6-11 plaka); madde 2 h07t giriş görünmüyor birebir; kale girişi model 34,5/69,6 px (h09t) gerçek 28,5/62,2 px, h11t 38,3/74,3 gerçek 32,3/66,9 (model 6-7 px fazla). Tablodaki tüm sayılar bu modelle, kare ölçümü DEĞİL.','',
'## 1. Mevcut durum ve seçeneklerin etkisi (34 harita; sayı = o maddeyi GEÇEN harita)','',
'| ekran | HUD senaryosu | madde 1 geçer | madde 2 geçer | madde 3 geçer | 1+2+3 hepsi (açılış) | B: tek kaydırma ile yuva sığar (madde 1) | ortalama eksik px | %90 eksik px |','|---|---|---|---|---|---|---|---|---|'];
for(const sn in R)for(const ad in R[sn]){const r=R[sn][ad];L.push(`| ${sn} | ${ad} | ${r.m1}/34 | ${r.m2}/34 | ${r.m3}/34 | ${r.hep}/34 | ${r.B_sigar}/34 | ${r.ort_eksik_px} | ${r.p90} |`)}
// A: resim
let A=[];const SW=['1050x450'];
for(const [key,tb] of Object.entries(T)){const W=1080*1050/450,H=1080,c=cam(tb,W,H,110,150),sp=span(tb,c.z0),band=(H-110-150)/c.z0;
 const c8=cam(tb,1080*844/390,H,110,150),sp8=span(tb,c8.z0),b8=(H-260)/c8.z0;
 A.push({key,video:hasVid(tb),spanW:Math.round(sp.h),band1050:Math.round(band),band844:Math.round(b8),sik:+(band/sp.h).toFixed(2),sik844:+(b8/sp8.h).toFixed(2),slot:tb.spots.length})}
const gerek=A.filter(a=>a.sik<1),g8=A.filter(a=>a.sik844<1);
L.push('','## 2. Seçenek A: resim/video yeniden (oyun alanını banda sıkıştır)','',`Resimde yuva dikey açıklığı (en üst kafa ile en alt plaka arası) bant yüksekliğinden büyük olan harita: 844x390'da ${g8.length}/34, 1050x450'de ${gerek.length}/34. Bunların video bağlı olanı: ${gerek.filter(a=>a.video).length}. Sıkıştırma gereken oran (bant/açıklık): ortalama ${(gerek.reduce((a,b)=>a+b.sik,0)/gerek.length).toFixed(2)}, en kötü ${Math.min(...gerek.map(a=>a.sik))}. Bu, yuvaların dikey aralığını %${Math.round((1-gerek.reduce((a,b)=>a+b.sik,0)/gerek.length)*100)} azaltmak demek ve SERT mesafe kuralı (156 birim) ile çelişir: dikey aralık 132-144'e düşmesi N249'da kule örtüşmesi yapar. Yani A tek başına uygulanamaz; yuva sayısını azaltmak gerekir.`,'','| harita | yuva | video | açıklık (dünya) | bant@1050 | bant@844 | sıkış oranı @1050 |','|---|---|---|---|---|---|---|');
for(const a of A.sort((x,y)=>x.sik-y.sik))L.push(`| ${a.key} | ${a.slot} | ${a.video?'var':'-'} | ${a.spanW} | ${a.band1050} | ${a.band844} | ${a.sik} |`);
fs.writeFileSync('tablo_ozet.md',L.join('\n'));fs.writeFileSync('R.json',JSON.stringify({R,A},null,1));
console.log(L.slice(0,22).join('\n'));console.log('A gerek1050',gerek.length,'video',gerek.filter(a=>a.video).length,'8:',g8.length);
