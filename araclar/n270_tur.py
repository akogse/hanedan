# N272 tur olcumu: kale (sprite ayak noktasi) + giris ekran y'si, tur boyunca band [MU+16, H-MA-16] ile; ?tur=eski karsilastirma
import sys,os,json; sys.path.insert(0,'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/n249_w')
import lib; from lib import *
KD='C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/t270/notlar/inceleme/n270/tur/'; os.makedirs(KD,exist_ok=True)
EKR={'844x390':(844,390),'667x375':(667,375),'1050x450':(1050,450)}
ANAHTAR={'s1':'harita_stage1_tam','s2':'harita_stage2_tam','s3':'harita_stage3_tam','s4':'harita_stage4_tam','s4d':'harita_stage4_donus','s10':'harita_stage10_tam','s10d':'harita_stage10_donus','s11':'harita_stage11_tam'}
OLC="""()=>{const g=window.__game,b=g.scene.getScene('Battle'),c=g.canvas.getBoundingClientRect(),cm=b.cameras.main,k=cm.zoom*c.width/g.scale.width,v=cm.worldView,h=c.height;
 const P=b.paths[0],gr=(P.pts||[]).find(q=>q.x>60)||P.at(0),ca=b.castle; const S=(x,y)=>[(x-v.x)*k,(y-v.y)*k];
 const kp=S(ca.x,ca.y),gp=S(gr.x,gr.y); return {ky:kp[1],kx:kp[0],gy:gp[1],gx:gp[0],MU:MENU_UST*h/1080,MA:MENU_ALT*h/1080,h:h,w:c.width,tur:!!b.n260Tur}}"""
sonuc={}
with sync_playwright() as p:
  for hm in sys.argv[1].split(','):
    for ad in sys.argv[2].split(','):
      for tag,q in (('eski','?tur=eski'),('yeni','')):
        w,h=EKR[ad]; lib.URL=f'http://127.0.0.1:8796/index.html{q}'
        br,pg,errs=acik(p,w,h); sid=pg.evaluate("(key)=>{for(let i=1;i<=200;i++){try{const e=bolumBul(i); if(haritaTam(e)===key) return i}catch(x){}} return null}",ANAHTAR[hm])
        savas(pg,sid); pg.wait_for_timeout(2500)
        pg.evaluate("()=>{const b=window.__game.scene.getScene('Battle'); b.n260Tur=false; b.waves.index=-1; b.startNextWave(true)}")
        ser=[]
        for i in range(34): pg.wait_for_timeout(150); ser.append(pg.evaluate(OLC))
        MU,MA,hh=ser[0]['MU'],ser[0]['MA'],ser[0]['h']; ust=MU+12; alt=hh-MA-12
        ky=[x['ky'] for x in ser]; gy=[x['gy'] for x in ser]
        ihlal=lambda a:[round(max(0,ust-min(a)),1),round(max(0,max(a)-alt),1)]
        # tur sonu = son olcum (ev konumu)
        sonuc[f'{hm}_{ad}_{tag}']=dict(bant=[round(ust),round(alt)],kale_y=[round(min(ky)),round(max(ky))],giris_y=[round(min(gy)),round(max(gy))],kale_ihlal_ust_alt=ihlal(ky),giris_ihlal_ust_alt=ihlal(gy),son=dict(ky=round(ky[-1]),gy=round(gy[-1])),hata=errs[:1])
        print(hm,ad,tag,sonuc[f'{hm}_{ad}_{tag}'],flush=True); br.close()
json.dump(sonuc,open(KD+'tur_'+sys.argv[3]+'.json','w'),indent=1)
