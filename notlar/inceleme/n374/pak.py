import sys; sys.path.insert(0,'/tmp/p9')
import cv2,numpy as np,os,shutil,zipfile
from plan import *
O='/tmp/p9/cik'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O); R=k*.53333
GIR=[(0,556),(90,582),(175,632),(255,690),(335,724),(420,733)]
M={
'stage7_tam':dict(kl='1_Bolum_13',konu='a burnt battlefield at a smoky orange sunset: brown scorched earth, dead black trees, embers, a big ragged tent, green poison pools, glowing blue rune stones',
 X=[(350,290,'the whole old courtyard: round wall, stone floor, crates, stairs and bridge with the four gold-capped pillars, and the rocks it leans on'),(205,415,'the short piece of old road between F and the old stairs (the castle bridge now begins at F)'),(28,612,'every dead tree or stump that stands in the way of the new CYAN road'),(330,705,'the dead stump and fallen trunk'),(180,670,'the group of rocks (the new road entrance passes here)'),(1130,188,'the small rocks at tower spot 10'),(1185,705,'the lower end of the green poison trickle: it ends higher up, beside the cart'),(415,475,'the small stump')],
 GEN='left: more scorched plain and dead forest; right: more of the same beyond the rune stones and the road; top: smoky sunset sky, burning horizon; bottom: more dark burnt ground with stumps and embers'),
'stage7_donus':dict(kl='2_Bolum_15',konu='the same burnt battlefield at night: dark blue-grey ash ground, moonlit clouds, dead black trees, glowing embers, a collapsed tent, green poison pools, glowing blue rune stones',
 X=[(330,280,'the whole old courtyard: round wall, stone floor, crates, stairs and bridge with the four gold-capped pillars, and the rocks it leans on'),(205,415,'the short piece of old road between F and the old stairs (the castle bridge now begins at F)'),(28,612,'every dead tree or stump that stands in the way of the new CYAN road'),(355,690,'the dead stump and the embers around it'),(150,690,'the group of rocks (the new road entrance passes here)'),(1110,188,'the small rocks at tower spot 10'),(1075,697,'the loose planks at tower spot 8'),(405,458,'the small stump'),(208,548,'the stump and the rock beside it')],
 GEN='left: more dark plain and dead forest; right: more of the same beyond the rune stones and the road; top: more night clouds above the moon (exactly ONE moon, it stays where it is) and the small lantern road from the top goes on upwards to the upper edge at about x = 900; bottom: more dark burnt ground with stumps and embers'),
'stage9_tam':dict(kl='3_Bolum_17',konu='an old war cemetery in grey sleet: grey-brown muddy ground, dry yellow grass, leaning tombstones, torn black war banners, a broken grave mound glowing from inside, bare black trees, a chapel ruin',
 X=[(210,440,'the whole ruined fortress at the left: walls, round towers, blue banners, paved floor, the rocks below the wall, the bridge with the four gold-capped pillars and the short piece of old road between F and that bridge; the fortress does NOT continue in the new border at the left'),(450,455,'the market tent, its crates and the broken column'),(40,325,'the loose stones'),(470,560,'the tombstones and grave mounds that lie inside the BLUE outline or closer than 25 px to it'),(600,320,'the tombstones and mounds at tower spots 10 and 11 (between about x 600 and 830, y 330 and 395)'),(345,690,'the tombstones around tower spots 6 and 7')],
 GEN='left: the road at the top runs on straight to the left edge at y = 257, below it more muddy ground and bare trees; right: more cemetery ground, bare trees; top: more grey sleet sky; bottom: more dark muddy ground with rocks and dry grass')}
BOYA=open('/home/claude/hanedan/notlar/inceleme/n346/boya_yama_degil.txt').read().strip()
for key,p in P.items():
    m=M[key]; D=f"{O}/{m['kl']}"; os.makedirs(D); c=cv2.imread(f'/tmp/p9/{key}_s.png'); cv2.imwrite(D+'/1_sablon.png',c); cv2.imwrite(D+'/4_asil_resim.png',cv2.imread(f'/tmp/p6/{key}.png')[:1024])
    A_=np.load(f'/tmp/p9/{key}_a.npy'); s=p['s']*k; F=old(*p['F']); kor=lambda x,y:(F[0]+(x-375)*s,F[1]+(y-868)*s)
    # onizleme
    C=takim(p['h']).resize((round(1536*s),round(1024*s)),1); v=Image.fromarray(c[:,:,::-1]).convert('RGBA'); L=Image.new('RGBA',(1536,1024)); L.paste(C,(round(F[0]-367.2*s),round(F[1]-847.4*s))); v.alpha_composite(L); t=im.resize((round(222*R),round(355*R)),1)
    for x,y in sorted(p['spots'],key=lambda q:q[1]): X,Y=old(x,y); d=Image.new('RGBA',(1536,1024)); d.paste(t,(round(X-111*R),round(Y-305*R))); v.alpha_composite(d)
    v.convert('RGB').save(D+'/2_oyunda_boyle_duracak.png')
    # isaretli
    a=c.copy(); bl=cv2.dilate((A_>60).astype(np.uint8),cv2.getStructuringElement(2,(91,71))); bl[:int(F[1]-395*s)]=0; cs,_=cv2.findContours(bl,0,2); cv2.drawContours(a,cs,-1,(255,80,0),3); ys,xs=np.where(A_>60); kut=(xs.min(),ys.min(),xs.max(),ys.max()); cv2.rectangle(a,kut[:2],kut[2:],(0,255,255),2)
    m1,m2=[tuple(round(q) for q in kor(*z)) for z in((312,838),(438,893))]
    cy=(255,255,0)
    def bant(pts,g0,g1):
        q=np.array(pts,float); t_=np.linspace(0,1,40); u=np.linspace(0,1,len(q)); from numpy import polyfit
        X=np.interp(t_,u,q[:,0]); Y=np.interp(t_,u,q[:,1]); X=np.convolve(np.pad(X,4,'edge'),np.ones(9)/9,'valid'); Y=np.convolve(np.pad(Y,4,'edge'),np.ones(9)/9,'valid'); X[0],Y[0],X[-1],Y[-1]=q[0,0],q[0,1],q[-1,0],q[-1,1]; dX,dY=np.gradient(X),np.gradient(Y); n=np.hypot(dX,dY); w=np.linspace(g0,g1,40); l=np.stack([X-dY/n*w,Y+dX/n*w],1); r=np.stack([X+dY/n*w,Y-dX/n*w],1); cv2.polylines(a,[np.round(np.vstack([l,r[::-1]])).astype(np.int32)],True,cy,3)
    mid=((m1[0]+m2[0])/2,(m1[1]+m2[1])/2)
    if key=='stage9_tam': yo=[old(103,752),old(92,728),old(90,700),(mid[0]-6,mid[1]+20),mid]
    else: yo=[old(103,560),old(102,520),(mid[0]-8,mid[1]+22),mid]
    bant(yo,15,np.hypot(m1[0]-m2[0],m1[1]-m2[1])/2)
    if key!='stage9_tam': bant(GIR,15,15)
    cv2.line(a,m1,m2,(0,140,255),6); cv2.putText(a,'F',(m1[0]-34,m1[1]+4),0,1,(0,140,255),3)
    sp=[]
    for i,(x,y) in enumerate(p['spots']):
        X,Y=[round(q) for q in old(x,y)]; sp.append((X,Y)); cv2.ellipse(a,(X,Y),(round(126*R),round(62*R)),0,0,360,(0,230,0),3); cv2.putText(a,str(i+1),(X-10,Y+9),0,.9,(0,0,0),5); cv2.putText(a,str(i+1),(X-10,Y+9),0,.9,(0,255,0),2)
    xl=[]
    for x,y,n in m['X']: X,Y=[round(q) for q in old(x,y)]; xl.append(f'   - ({X},{Y}): {n}'); cv2.line(a,(X-16,Y-16),(X+16,Y+16),(0,0,255),6); cv2.line(a,(X+16,Y-16),(X-16,Y+16),(0,0,255),6)
    cv2.imwrite(D+'/3_isaretli.png',a); cv2.imwrite(f"/tmp/h/m_{key}.jpg",a,[1,90])
    giris='' if key=='stage9_tam' else """2. NEW ROAD ENTRANCE. In the finished picture the road no longer comes in at the left edge at y = 735 (there the game's buttons would hide it). It enters at the left edge at y = 556 and runs through the CYAN band with the points """+', '.join(map(str,GIR))+""" into the old road, same width (about 30 px), same earth and ruts. The old piece of road left of about x = 330 disappears completely under natural ground. The new road and the road loop below the castle stay two clearly separate roads with open ground between them.
"""
    n=2 if giris else 1
    T=f"""You are enlarging and repairing one battle map of a mobile tower-defense game. Painted fantasy illustration, top-down 3/4 view: {m['konu']}.

INPUTS
- Image 1 (1_sablon.png, 1536x1024): the current painting, already placed at its final size and position in the new, larger picture. The plain GREY border around it is EMPTY and must be painted.
- Image 2 (2_oyunda_boyle_duracak.png, same coordinates): PREVIEW of the game: the castle and the towers that the game itself puts on top of your painting. Use it to understand what your ground has to carry. Do NOT paint the castle or any tower.
- Image 3 (3_isaretli.png, same coordinates): Image 1 with markings. CYAN = new pieces of road. ORANGE line F = mouth of the castle bridge. BLUE outline = level open ground for the castle. YELLOW frame = full size of the castle. GREEN ellipses = tower spots. RED X = things to remove. The markings must NOT appear in the result.
- Image 4 (4_asil_resim.png): the same painting at its original size, only as a reference for detail, brushwork and colour.

PAINT ONE IMAGE, 1536x1024:
1. ENLARGE THE SCENE. The old painting occupies the rectangle x 167 to 1369, y 111 to 913. Paint the grey border on all four sides as a natural continuation of the same place: {m['GEN']}. Everything that is cut by the old edge (trees, rocks, roads, smoke, flags) is completed. No seam, no change of light, colour, sharpness or scale at the former edge; nobody may be able to tell where the old picture ended. No mirrored or repeated parts.
{giris}{n+1}. ROAD TO THE BRIDGE. The last piece of the road runs through the CYAN shape and widens smoothly like a trodden forecourt, until at the ORANGE line from {m1} to {m2} it is exactly as wide as the bridge mouth. It meets this line over its FULL width, not only at one corner, and goes on about 15 px beyond it (the bridge covers that part). Same earth, ruts and pebbles as the road, soft edges.
{n+2}. LEVEL GROUND UNDER THE CASTLE. Everything inside the BLUE outline becomes one level, open, solid piece of the ground of this scene. No tree, rock, wall, stone floor, fire, slope or thick smoke in it. Where the wall will stand the earth is a little more trodden, with small stones and thin grass, as around an old castle. Behind the BLUE outline the ground goes on naturally and rises to the background of the old painting, without any rest of the old buildings.
{n+3}. REMOVE at the RED X, completely, nothing of it may remain:
{chr(10).join(xl)}
   - ALL round stone build plates in the whole picture, with rim, paving and shadow
{n+4}. FREE TOWER SPOTS. At the GREEN ellipses {', '.join(f'{i+1} {q}' for i,q in enumerate(sp))} and about 10 px around them only plain open ground of the scene; the game draws the bases.
Everything else of the old painting keeps its exact place, shape, light and colour: an existing animation of smoke, fire and light is laid over it and has to fit. The roads outside the CYAN shapes stay exactly where they are.

{BOYA}

FORBIDDEN: any castle, courtyard, wall, gate, bridge, build plate, stone ring, tower; leftover grey border; leftover coloured marks or numbers; text; people, soldiers, animals; logos, frames; zooming, cropping or moving the old painting; transparency.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. If you have a better idea than the text above, richer light, better depth, a more beautiful border landscape, a more natural way for the castle to stand there, USE IT.
LOCKED because the game code depends on it: the course of the roads incl. the CYAN pieces, the bridge mouth F, the tower spots, the level open ground inside the BLUE outline, position and scale of the old painting, the size 1536x1024, the file name. If your idea needs a LOCKED item to change, do not apply it; describe it instead.
BEFORE YOU DELIVER compare with Image 2: does the castle stand on this ground without floating, all the way round (left side, both bridge pillars, front wall, right end, back), does the road run fully into its bridge, is every tower spot free, is there no seam? If not, repaint.
AFTER THE IMAGE write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: {p['ad']}_genis.png (exactly 1536x1024)
"""
    open(D+'/istem.txt','w',encoding='utf8').write(T)
open(O+'/OKU.txt','w',encoding='utf8').write("""This ZIP holds THREE jobs = THREE PNG files, each 1536x1024, no transparency:
1_Bolum_13 -> harita13_t_genis.png
2_Bolum_15 -> harita15_d_genis.png
3_Bolum_17 -> harita17_t_genis.png
Each folder has its own istem.txt (the full prompt) and its own images 1 to 4. "Image 1/2/3/4" in a prompt always means the files in the SAME folder. Work folder by folder, one image per step. Every output is a SEPARATE file with the exact name above. No collage.
If you cannot make everything in one reply, continue with the next file when the user writes "devam".
When done, put the three PNG files at full size into one ZIP: Bolum_13_15_17_Teslim.zip
""")
z=zipfile.ZipFile('/tmp/p9/Bolum_13_15_17_Paketi.zip','w',8)
for d,_,f in os.walk(O):
    for x in sorted(f): z.write(os.path.join(d,x),os.path.relpath(os.path.join(d,x),O))
z.close(); print(sorted(zipfile.ZipFile('/tmp/p9/Bolum_13_15_17_Paketi.zip').namelist()),os.path.getsize('/tmp/p9/Bolum_13_15_17_Paketi.zip')//1024)
