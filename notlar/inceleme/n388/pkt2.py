import sys; sys.argv=['x']; exec(open('/tmp/h/pkt.py').read().split("if __name__")[0])
from plan import takim
KU=Image.open(R+'/assets/kule_gozcu_3.webp').convert('RGBA')
BOYA=open(R+'/notlar/inceleme/n346/boya_yama_degil.txt').read().strip() if os.path.exists(R+'/notlar/inceleme/n346/boya_yama_degil.txt') else re.search(r'PAINT IT, DO NOT PATCH IT.*?\n\n',open(R+'/notlar/inceleme/n374/1_Bolum_13/istem.txt').read(),re.S)[0].strip()
M=[('10','stage6_tam','h06t','_firtina','a misty green swamp at a pale golden dawn: wooden plank road on posts over dark water, reeds, dead mossy trees, an alchemist tower with scaffolding, a herb-drying deck with braziers and a green steaming cauldron',
 'The castle now stands on a dark green blob with a hard, cut-out edge (top edge from about (1010,340) to (1536,230), bottom edge likewise). Repaint it as a real, slightly raised grassy island in this swamp: irregular natural shore, mud, roots, reeds, moss stones and shallow water fading into the mist, all the way round.'),
('12','stage6_donus','h06d','_kis','the same swamp in a blue frozen night: snowy plank road on posts, cracked dark ice, frosted reeds, dead trees with icicles, an alchemist tower, a snowy herb-drying deck with a green steaming cauldron',
 'The castle now stands on a pale grey blob with a hard, cut-out edge. Repaint it as a real snow-covered island in the frozen swamp: irregular shore, snow drifts, icy stones, frosted reeds, cracked ice at the rim, all the way round. Several places of the ice are blurred, swirly smears (around (505,455), (430,555), (445,600)): repaint them as clear, sharp, cracked dark ice with reeds.'),
('18','stage10_tam','h10t','','a ruined ancient sanctuary in a glowing red-orange autumn: a huge fallen stone face, broken columns, winged gargoyles on pedestals, a giant footprint in the earth, a compass mosaic, maple trees',
 'At the right there is still an old painted courtyard (round low wall, paved floor, gold-capped pillars, blue flags). Remove it completely and continue the natural autumn ground there.'),
('20','stage10_donus','h10d','_kis','the same ancient sanctuary under deep snow: a huge fallen stone face, broken columns, winged gargoyles, a frozen giant footprint, burnt enemy camps with red torn banners, snowy fir trees',
 'The ground at the right, where the castle will stand, is a flat, smeared, featureless snow blob with a hard edge. Repaint it as real trodden snow with drifts, stones, dry grass tips and small bushes at its rim.'),
('21','stage11_tam','h11t','_gece','an old cemetery on a teal moonlit night: leaning gravestones, a glowing mausoleum, open graves with shovels, lantern posts with teal light, a wrought-iron gate, black bare trees, ground mist',
 'The dark ground at the right, where the castle will stand, is a flat empty blob. Repaint it as real night grass with moss, a few flat stones and thin mist at its rim. The mausoleum stays exactly as it is. Near the bottom edge there are pure black, empty holes (around (555,945) and (980,950)): repaint them as rocks, moss and mist like their surroundings.'),
('24','stage12_donus','h12d','_kis','a snowy war front in a dark blue dusk: a winding road with a small wooden bridge over an icy river, three deep spiked trenches with cold blue light and torn banners, a covered wagon, broken catapults, fir forest, one beam of light through black clouds',
 'The whole area at the right is a grey-brown BLURRED smear with a cut-out edge, with rests of an old campfire glow and a half stone plate at its left rim. Repaint all of it as clear, sharp, natural trodden snow with drifts, stones and small bushes, and the hills and fir forest behind it as in the rest of the picture. No smear, no glow, no half object may remain.'),
('28','stage14_donus','h14d','_firtina','the shattered plain between the worlds in a purple lightning storm: violet cracked ground, jagged purple peaks, four giant element crystals in the corners (red, blue, yellow, green), one violet crystal cluster where the roads cross',
 'The middle of this picture is EMPTY and boring: a flat dark plain without a single detail. Give it a scene worthy of one of the last battles, in the ground BESIDE roads, tower spots and castle: glowing violet cracks, thin veins of coloured light that run from each of the four corner crystals towards the crystal at the crossing, broken obsidian slabs, half-sunken ruins of an old rune circle, splintered statues, bones and torn banners, floating stone splinters near the rims, thin ground mist. Everything low and flat enough that towers and enemies stay easy to see. Remove the light round glow at about (1080,280) of the ground.'),
('30','stage16_tam','h16t','_gece','the bone valley of the last enemy in violet night mist: a giant throne of bones and horns with purple fire bowls, a rib-cage arch, bone pillars, a huge dragon skeleton, dark violet crags',
 'The ground at the right, where the castle will stand, is a flat grey-violet blob with a hard edge. Repaint it as real violet-grey earth with cracks, bone splinters and thin mist at its rim. The throne, the rib-cage arch, the big bone gate with its flags and the dragon skeleton stay exactly as they are. Near the bottom edge there are flat, dark, empty blotches (around (500,928) and (760,928)): repaint them as violet crags and mist like their surroundings.')]
kont=[]
for no,k,h,hv,konu,ozel in M:
    T=tab(k); D=f'{O}/Bolum_{no}'; os.makedirs(D); q=1536/T['W']; g=T['g']; im=cv2.resize(resim(T['img']),(1536,1024),interpolation=cv2.INTER_AREA); cv2.imwrite(D+'/1_sablon.png',im)
    X=lambda x,y:(round((x-T['X0'])*q),round((y-T['Y0'])*1024/T['H']))
    F=X(*AG[h]); sc=g/912*q; CC=C if h not in('h06t','h06d','h14d') else {h:{}}; sp=[(x+CC[h].get(str(i+1),[0,0])[0],y+CC[h].get(str(i+1),[0,0])[1]) for i,(x,y) in enumerate(T['sp'])]
    cas=takim(hv); cas=cas.resize((round(1536*sc),round(1024*sc)),1); L=Image.new('RGBA',(1536,1024)); L.paste(cas,(round(F[0]-375*sc),round(F[1]-868*sc)))
    A=np.array(L)[:,:,3]; v=Image.fromarray(im[:,:,::-1]).convert('RGBA'); v.alpha_composite(L); r=.53333*q/ .53333
    t=KU.resize((round(222*q),round(355*q)),1)
    for x,y in sorted(sp,key=lambda z:z[1]):
        a,b=X(x,y); d=Image.new('RGBA',(1536,1024)); d.paste(t,(round(a-111*q),round(b-(280)*q))); v.alpha_composite(d)
    v.convert('RGB').save(D+'/2_oyunda_boyle_duracak.png')
    a=im.copy(); bl=cv2.dilate((A>60).astype(np.uint8),cv2.getStructuringElement(2,(91,61))); bl[:int(F[1]-395*sc)]=0; cs,_=cv2.findContours(bl,0,2); cv2.drawContours(a,cs,-1,(255,80,0),3)
    m1=(round(F[0]-63*sc),round(F[1]-30*sc)); m2=(round(F[0]+63*sc),round(F[1]+25*sc)); mid=((m1[0]+m2[0])/2,(m1[1]+m2[1])/2)
    p=[X(*z) for z in T['P'][0]]; son=[z for z in p if np.hypot(z[0]-mid[0],z[1]-mid[1])<150]; bas=None
    # son 130 px: yumusak kavisle agzin ortasina, dis yone dik giris
    yol=[z for z in p if np.hypot(z[0]-mid[0],z[1]-mid[1])>=95]; bas=yol[-1]; on=yol[-3] if len(yol)>3 else yol[0]
    if no=='28':
        cr=X(1120,540); bas=(cr[0]+30,cr[1]+2); on=cr
    e=np.array([m2[1]-m1[1],-(m2[0]-m1[0])],float); e=e/np.hypot(*e); e=e if e[1]>0 else -e      # agza dik, disari
    y1=np.array(bas,float)-np.array(on,float); y1=y1/max(1,np.hypot(*y1)); L_=np.hypot(mid[0]-bas[0],mid[1]-bas[1])
    u=np.linspace(0,1,40)[:,None]; c0=np.array(bas,float); c3=np.array(mid); c1=c0+y1*L_*.4; c2=c3+e*L_*.38
    B=(1-u)**3*c0+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*c3; d=np.gradient(B,axis=0); d/=np.hypot(d[:,0],d[:,1])[:,None]; w=np.linspace(45*q,np.hypot(m1[0]-m2[0],m1[1]-m2[1])/2,40)[:,None]; nn=np.c_[-d[:,1],d[:,0]]
    pol=np.int32(np.r_[B+nn*w,(B-nn*w)[::-1]]); cv2.polylines(a,[pol],True,(255,255,0),3)
    cv2.line(a,m1,m2,(0,140,255),6); cv2.putText(a,'F',(m1[0]-34,m1[1]+4),0,1,(0,140,255),3); S=[]
    for i,(x,y) in enumerate(sp):
        z=X(x,y+25); S.append(z); cv2.ellipse(a,z,(round(126*q),round(68*q)),0,0,360,(0,230,0),3); cv2.putText(a,str(i+1),(z[0]-10,z[1]+9),0,.8,(0,0,0),5); cv2.putText(a,str(i+1),(z[0]-10,z[1]+9),0,.8,(255,255,255),2)
    cv2.imwrite(D+'/3_isaretli.png',a)
    plak='' if no=='28' else """2. REMOVE ALL ROUND STONE BUILD PLATES in the whole picture (the low stone rings with paved floor lying on the ground), every one of them, with rim, paving and shadow. The ground, grass, snow, ice, water or stones of the scene run on through these places as if a plate had never been there. The game draws its own plates.
"""
    n=3 if plak else 2
    kose=" The old piece of road between the crossing and F with its hard corner disappears; the CYAN curve replaces it." if no=='28' else ' Rests of the old, blunt road end outside the CYAN shape disappear.'
    tx=f"""You are repairing one battle map of a mobile tower-defense game. Painted fantasy illustration, top-down 3/4 view: {konu}.

INPUTS
- Image 1 (1_sablon.png, 1536x1024): the current painting. Size, framing and position of everything stay exactly like this.
- Image 2 (2_oyunda_boyle_duracak.png, same coordinates): PREVIEW of the game: the castle and the towers that the game itself puts on top of your painting. Use it to understand what your ground has to carry. Do NOT paint the castle or any tower.
- Image 3 (3_isaretli.png, same coordinates): Image 1 with markings. CYAN = last piece of the road. ORANGE line F = mouth of the castle bridge. BLUE outline = level open ground for the castle. GREEN ellipses = future tower spots. The markings must NOT appear in the result.

PAINT ONE IMAGE, 1536x1024:
1. MAIN REPAIR. {ozel}
{plak}{n}. ROAD TO THE BRIDGE. The last piece of the road runs through the CYAN shape as one soft curve and widens like a trodden forecourt, until at the ORANGE line from {m1} to {m2} it is exactly as wide as the bridge mouth. It meets this line over its FULL width, not only at one corner, and goes on about 15 px beyond it (the bridge covers that part). Same material and ruts as the road, soft natural edges.{kose}
{n+1}. LEVEL GROUND UNDER THE CASTLE. Everything inside the BLUE outline is one level, open, solid piece of the ground of this scene. No tree, rock, wall, stone floor, fire, slope or thick smoke in it, and no dark arc or shadow of an old wall. Where the wall will stand the ground is a little more trodden, with small stones. Around the outline it blends into the scenery without any visible border.
{n+2}. FREE TOWER SPOTS. At the GREEN ellipses {', '.join(f'{i+1} {z}' for i,z in enumerate(S))} and about 10 px around them only plain, fairly level open ground of the scene. If a small object stands in such an ellipse, remove it completely or move it whole to the side; never cut it.
Everything else keeps its exact place, shape, light and colour: an existing animation of smoke, fire, water and light is laid over it and has to fit. The roads outside the CYAN shape stay exactly where they are.

{BOYA}

FORBIDDEN: any castle, courtyard, wall ring, bridge to the castle, build plate, stone ring, tower at the marked spots; leftover coloured marks or numbers; text; people, soldiers, living animals; logos, frames; zooming, cropping or moving the painting; transparency.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. If you have a better idea than the text above, richer light, better depth, a more natural way for the castle to stand there, USE IT.
LOCKED because the game code depends on it: the course of the roads incl. the CYAN piece, the bridge mouth F, the tower spots, the level open ground inside the BLUE outline, position and scale of the painting, the size 1536x1024, the file name. If your idea needs a LOCKED item to change, do not apply it; describe it instead.
BEFORE YOU DELIVER compare with Image 2: does the castle stand on this ground without floating, all the way round, does the road run fully into its bridge, is every tower spot free, is no old plate left? If not, repaint.
AFTER THE IMAGE write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: harita{no}_yuvasiz.png (exactly 1536x1024)
"""
    open(D+'/istem.txt','w').write(tx); kont.append(np.hstack([cv2.resize(cv2.imread(D+'/3_isaretli.png'),(900,600),interpolation=3),cv2.resize(cv2.imread(D+'/2_oyunda_boyle_duracak.png'),(900,600),interpolation=3)]))
for i in range(0,8,4): cv2.imwrite(f'/tmp/h/pk{i//4}.jpg',np.vstack(kont[i:i+4]),[1,86])

open(O+'/OKU.txt','w').write('''DYNASTY SIEGE - 8 HARITA, TEK SEFERLIK DUZELTME
You get 8 folders (Bolum_10, 12, 18, 20, 21, 24, 28, 30). Each folder is one separate job with its own istem.txt and three images.
Work through the folders in this order, ONE image per reply: read istem.txt, look at the three images, paint the image, then go on with the next folder when I write "devam".
Every result: exactly 1536x1024 PNG, file name as given at the end of istem.txt. Never mix the scenes of two folders.
If you have a better idea for a scene, use it inside the limits written in its istem.txt.
When all 8 are finished, give me one ZIP with the 8 PNG files.
''')
import zipfile
z=zipfile.ZipFile('/tmp/h/Harita_Paketi_8.zip','w',zipfile.ZIP_DEFLATED)
for r,_,f in os.walk(O):
    for q in sorted(f): z.write(r+'/'+q,os.path.relpath(r+'/'+q,O))
z.close()
cv2.imwrite('/tmp/h/pk2.jpg',np.vstack([kont[0],kont[1],kont[6]]),[1,86])
