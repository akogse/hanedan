exec(open('/tmp/h/plan2.py').read().split("if __name__=='__main__'")[0])
import zipfile
BOYA=open(R+'/notlar/inceleme/n346/boya_yama_degil.txt').read().strip(); O='/tmp/h/paket2'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O)
def egri(p,n=80):
    p=np.array(p,float); q=np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; o=[]
    for i in range(1,len(q)-2):
        for t in np.linspace(0,1,14,endpoint=False): o.append(.5*((2*q[i])+(q[i+1]-q[i-1])*t+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*t*t+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*t**3))
    return np.array(o+[p[-1]])
J=[dict(no='26',k='stage14_tam',hv='',F=(2110,670),g=760,kutu=(-560,-700,3679),yol=[(1400,830),(1560,832),(1740,820),(1900,785),(2020,735),(2078,712),(2110,670)],
 sp=[(240,0),(240,300),(240,600),(612,150),(612,440),(612,735),(985,60),(985,370),(1010,690),(1270,470),(1300,688),(1570,560)],
 konu='a frozen northern cliff above an icy sea in a cold blue snow dusk with warm golden light from the left: a serpentine earth road on yellow winter grass, a round altar of the four elements with fire, wind, stone and water, a wrecked dragon ship between ice floes',
 ana="""ENLARGE THE SCENE. The old painting occupies the rectangle x {0} to {1}, y {2} to {3}. Paint the plain GREY border on all four sides as a natural continuation of the same place: left: more icy sea and cliff; right: the grassy plateau goes on, then snowy fir forest and rocks; top: snowy mountains, fir forest and night sky; bottom: more ice floes, dark water and cliff. The road at the top left goes on straight to the upper edge. Everything that is cut by the old edge is completed. No seam, no change of light, colour, sharpness or scale at the former edge. No mirrored or repeated parts.
   THE PLATEAU AT THE LOWER RIGHT grows: from x = 940 to the right the cliff edge runs lower (about y = 700 to 730), so that the whole castle stands safely on grass with ground in front of its wall. The dark smear near (1300,650) disappears.""",
 eski='The old last piece of road that turns up to the right and ends near (1015,532) disappears completely under grass.'),
 dict(no='19',k='stage9_donus',hv='',F=(1720,640),g=884,kutu=None,yol=[(850,806),(1000,806),(1180,792),(1370,765),(1530,728),(1640,690),(1690,672),(1720,640)],
 sp=[(830,420),(1080,350),(1330,340),(1565,385),(960,645),(1205,635),(1440,585),(700,905),(1080,925),(1460,890)],
 konu='a volcanic wasteland under a burning red sky: an erupting volcano, rivers and falls of glowing lava, black basalt cliffs, a cracked grey stone road over a natural rock bridge',
 ana="""NEW GROUND FOR THE CASTLE. The castle moves to the right, onto the dark basalt plain. The lava canyon that starts near (980,560) and runs down to the right to about (1230,690) closes completely and becomes level dark basalt; the lava rivers farther right and below (from about x = 1330, and everything below y = 760) stay. The plain left of the castle and the ledge between the road and the big lava river in the foreground stay solid ground; here and there you see oval, blurred, slightly different coloured spots of an old retouching on them (for example near (520,690), (830,690), (640,520)): repaint them as real cracked basalt with fine ember lines, small stones and ash.""",
 eski='The old last piece of road that turns up to the right between about (520,650) and (690,520) disappears completely under basalt.')]
kont=[]
for j in J:
    D=f"{O}/Bolum_{j['no']}"; os.makedirs(D); T=tab(j['k']); im=resim(T['img'])
    if j['kutu']:
        NX,NY,NW=j['kutu']; q=1536/NW; c=np.full((1024,1536,3),128,np.uint8); w,h=round(T['W']*q),round(T['H']*q); ox,oy=round((T['X0']-NX)*q),round((T['Y0']-NY)*q); c[oy:oy+h,ox:ox+w]=cv2.resize(im,(w,h),interpolation=3); ana=j['ana'].format(ox,ox+w,oy,oy+h)
    else: NX,NY,NW=T['X0'],T['Y0'],T['W']; q=1536/NW; c=cv2.resize(im,(1536,1024),interpolation=3); ana=j['ana']
    X=lambda x,y:(round((x-NX)*q),round((y-NY)*q)); cv2.imwrite(D+'/1_sablon.png',c); F=X(*j['F']); sc=j['g']/912*q
    cas=takim(j['hv']).resize((round(1536*sc),round(1024*sc)),1); L=Image.new('RGBA',(1536,1024)); L.paste(cas,(round(F[0]-375*sc),round(F[1]-868*sc))); A=np.array(L)[:,:,3]
    B=np.array([X(*p) for p in egri(j['yol'])],float); d=np.gradient(B,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]+1e-9; m1=(round(F[0]-63*sc),round(F[1]-30*sc)); m2=(round(F[0]+63*sc),round(F[1]+25*sc))
    u=np.linspace(0,1,len(B)); hw=np.where(u<.75,44*q,44*q+(np.hypot(m1[0]-m2[0],m1[1]-m2[1])/2-44*q)*(u-.75)/.25)[:,None]; n=np.c_[-d[:,1],d[:,0]]; pol=np.int32(np.r_[B+n*hw,(B-n*hw)[::-1]])
    pv=c.copy(); cv2.fillPoly(pv,[pol],(96,132,168) if j['no']=='26' else (78,74,88)); v=Image.fromarray(pv[:,:,::-1]).convert('RGBA'); v.alpha_composite(L); t=KU.resize((round(222*q),round(355*q)),1)
    for x,y in sorted(j['sp'],key=lambda z:z[1]): a_,b_=X(x,y); dd=Image.new('RGBA',(1536,1024)); dd.paste(t,(round(a_-111*q),round(b_-280*q))); v.alpha_composite(dd)
    v.convert('RGB').save(D+'/2_oyunda_boyle_duracak.png')
    a=c.copy(); bl=cv2.dilate((A>60).astype(np.uint8),cv2.getStructuringElement(2,(91,61))); bl[:int(F[1]-395*sc)]=0; cs,_=cv2.findContours(bl,0,2); cv2.drawContours(a,cs,-1,(255,80,0),3); cv2.polylines(a,[pol],True,(255,255,0),3); cv2.line(a,m1,m2,(0,140,255),6); cv2.putText(a,'F',(m1[0]-34,m1[1]+4),0,1,(0,140,255),3); S=[]
    for i,(x,y) in enumerate(j['sp']): z=X(x,y+25); S.append(z); cv2.ellipse(a,z,(round(126*q),round(68*q)),0,0,360,(0,230,0),3); cv2.putText(a,str(i+1),(z[0]-10,z[1]+9),0,.8,(0,0,0),5); cv2.putText(a,str(i+1),(z[0]-10,z[1]+9),0,.8,(255,255,255),2)
    cv2.imwrite(D+'/3_isaretli.png',a)
    s0=open('/tmp/th/notlar/inceleme/n388/istem_Bolum_24.txt').read(); s0=re.sub(r'view: .*?\.\n',lambda m:'view: '+j['konu']+'.\n',s0,1); s0=re.sub(r'1\. MAIN REPAIR\..*?\n2\. ',lambda m:'1. '+ana+'\n2. ',s0,1,re.S)
    s0=re.sub(r'(ORANGE line from ).*?( it is exactly)',lambda m:f"{m[1]}{m1} to {m2}{m[2]}",s0); s0=re.sub(r' Rests of the old, blunt road end.*?\n',lambda m:' '+j['eski']+'\n',s0); s0=re.sub(r'At the GREEN ellipses 1 .*? and about 10 px',lambda m:'At the GREEN ellipses '+', '.join(f'{i+1} {z}' for i,z in enumerate(S))+' and about 10 px',s0)
    s0=s0.replace('harita24_yuvasiz',f"harita{j['no']}_yeni")
    if j['no']=='19': s0=re.sub(r'2\. REMOVE ALL ROUND.*?\n3\. ','2. ',s0,1,re.S).replace('\n4. LEVEL','\n3. LEVEL').replace('\n5. FREE','\n4. FREE')
    if j['kutu']: s0=s0.replace('the current painting. Size, framing and position of everything stay exactly like this.','the current painting, already placed at its final size and position in the new, larger picture. The plain GREY border around it is EMPTY and must be painted.').replace('FORBIDDEN: any castle','FORBIDDEN: leftover grey border; any castle')
    open(D+'/istem.txt','w').write(s0); kont+=[cv2.resize(a,(1000,667),interpolation=3),cv2.resize(cv2.imread(D+'/2_oyunda_boyle_duracak.png'),(1000,667),interpolation=3)]; json.dump({q_:j[q_] for q_ in('F','g','kutu','yol','sp')},open(f"{R}/notlar/inceleme/n388/plan_{j['no']}.json",'w'))
cv2.imwrite('/tmp/h/pk3.jpg',np.vstack([np.hstack(kont[:2]),np.hstack(kont[2:])]),[1,87])
open(O+'/OKU.txt','w').write('DYNASTY SIEGE - 2 HARITA\nTwo folders = two separate jobs (Bolum_19, Bolum_26). ONE image per reply: read istem.txt, look at the three images, paint the image, go on with the next folder when I write "devam".\nEvery result: exactly 1536x1024 PNG, file name as given at the end of istem.txt.\nIf you have a better idea for a scene, use it inside the limits written in its istem.txt.\nWhen both are finished, give me one ZIP with the 2 PNG files.\n')
z=zipfile.ZipFile('/tmp/h/Harita_Paketi_19_26.zip','w',zipfile.ZIP_DEFLATED)
for r,_,f in os.walk(O):
    for x in sorted(f): z.write(r+'/'+x,os.path.relpath(r+'/'+x,O))
z.close()
