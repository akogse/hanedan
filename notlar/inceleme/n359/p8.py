import os,cv2,json,numpy as np,zipfile
from PIL import Image
A='/home/claude/hanedan/assets/'
def kale(h=''):
    s='_'+h if h else ''; C=Image.new('RGBA',(1536,1024),(0,0,0,0)); L=lambda f:Image.open(A+f+s+'.webp').convert('RGBA')
    k=L('kale_buyuk').resize((912,912),1); K=Image.new('RGBA',C.size,(0,0,0,0)); K.paste(k,(262,14))
    C.alpha_composite(L('avlu_arka'),(284,368)); arka=C.copy(); C.alpha_composite(K); C.alpha_composite(L('avlu_dir'),(308,640))
    d=L('kale_dik'); d=d.resize((round(d.width*.76*216/d.width),round(204*.76)),1); D=Image.new('RGBA',C.size,(0,0,0,0)); D.paste(d,(round(204*.76+262),round(948*.76+14))); C.alpha_composite(D); C.alpha_composite(L('avlu_on'),(492,620))
    return C,arka
C,arka=kale(); al=np.array(C.getchannel('A'))>60; ys,xs=np.where(al); print(xs.min(),ys.min(),xs.max(),ys.max())
bot={x:int(np.where(al[:,x])[0].max()) for x in range(xs.min(),xs.max()+1)}
out='/tmp/p7/out8'; os.system('rm -rf '+out)
p=json.load(open('/tmp/p6/plan.json'))['stage1_tam']; F=p['F']; s=p['s']; ox,oy=p['ox'],p['oy']; yv=p['yuva']; W=lambda x,y:(int(round(ox+x*s)),int(round(oy+y*s)))
# --- is 1: harita
o=out+'/1_Harita_01_Tam'; os.makedirs(o); im=cv2.imread('/tmp/p6/stage1_tam.png'); cv2.imwrite(o+'/1_sablon.png',im)
g=Image.fromarray(im[:,:,::-1]).convert('RGBA'); kd=Image.open('/tmp/v4/kaide.png').convert('RGBA'); kd=kd.crop(kd.getchannel('A').getbbox()); kd=kd.resize((90,round(90*kd.height/kd.width)),3)
for x,y in yv: g.alpha_composite(kd,(x-45,y-kd.height//2))
t=C.resize((round(1536*s),round(1024*s)),1); g2=Image.new('RGBA',g.size,(0,0,0,0)); g2.paste(t,(ox,oy)); g.alpha_composite(g2); g.convert('RGB').save(o+'/2_oyunda_boyle_duracak.png')
m=im.copy(); fp=np.zeros((1024,1536),np.uint8); q=np.array(g2.getchannel('A'))>60; fp[q]=255; fp[:W(0,560)[1]]=0
fp=cv2.dilate(fp,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(91,91))); fp[:W(0,470)[1]]=0
cn,_=cv2.findContours(fp,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(m,cn,-1,(255,90,0),4,cv2.LINE_AA); bx=cv2.boundingRect(max(cn,key=len)); print('mavi',bx)
cv2.putText(m,"LEVEL OPEN MEADOW",(1190,560),0,.8,(255,90,0),2,cv2.LINE_AA)
kt=p['kutu']; cv2.rectangle(m,(kt[0],kt[1]),(kt[2],kt[3]),(0,230,255),2)
l,r=W(312,838),W(438,893); c=((l[0]+r[0])//2,(l[1]+r[1])//2); print('agiz',l,r)
# yol: genisleyerek agza
fan=np.array([(985,640),(1025,634),(1052,612),l,r,(1118,628),(1090,655),(1040,672),(988,676)]); cv2.polylines(m,[fan.astype(np.int32)],True,(255,255,0),3,cv2.LINE_AA); cv2.line(m,l,r,(0,140,255),6,cv2.LINE_AA); cv2.putText(m,"F",(r[0]+8,r[1]+18),0,.9,(0,140,255),3,cv2.LINE_AA)
for n,(x,y) in enumerate(yv,1): cv2.ellipse(m,(x,y),(47,26),0,0,360,(0,200,0),4,cv2.LINE_AA); cv2.putText(m,f"G{n}",(x-15,y+7),0,.65,(0,230,0),2,cv2.LINE_AA)
for x,y in((1090,430),(1200,440),(1130,540)):
    for e in(1,-1): cv2.line(m,(x-19,y-19*e),(x+19,y+19*e),(20,20,230),6,cv2.LINE_AA)
cv2.imwrite(o+'/3_isaretli.png',m); G=", ".join(f"G{i} ({x},{y})" for i,(x,y) in enumerate(yv,1))
src=open('/tmp/p4/out/Harita_02_Tam/istem.txt',encoding='utf8').read(); PAINT=src[src.index('PAINT IT, DO NOT'):src.index('FORBIDDEN\n')]
open(o+'/istem.txt','w').write(f'''You are repainting the first battle map of a mobile tower-defense game. It is the first picture every new player sees, so it must be beautiful and completely clean. Painted fantasy illustration, top-down 3/4 view: a misty forest valley at golden sunrise, a watch tower on a rock at the left, a dirt road winding over a bright green meadow.

INPUTS (all 1536x1024, same pixel coordinates)
- Image 1 (1_sablon.png): the current painting.
- Image 2 (2_oyunda_boyle_duracak.png): PREVIEW of the game: the big castle and the round tower bases that the game itself puts on top of your painting. Look at it to understand what your ground has to carry. Do NOT paint the castle or the bases.
- Image 3 (3_isaretli.png): Image 1 with markings. ORANGE line F = the mouth of the castle bridge. CYAN shape = the last piece of road. BLUE outline = level open meadow for the castle. YELLOW frame = full size of the castle. GREEN ellipses = tower spots. RED X = things to remove. The markings must NOT appear in the result.

PAINT ONE IMAGE:
1. ROAD TO THE BRIDGE. The road stays as painted up to about ({985},{655}). From there it runs through the CYAN shape and widens smoothly like a trodden forecourt until, at the ORANGE line from {l} to {r}, it is exactly as wide as the bridge mouth. It meets this line straight on, over its full width, not only at one corner, and continues about 15 px beyond it (the bridge covers that part). Same earth, ruts and small pebbles as the road; soft grassy edges.
2. LEVEL GROUND UNDER THE CASTLE. Everything inside the BLUE outline (it reaches about 45 px beyond the outer castle wall) becomes one level, open, solid meadow in the same light as the rest of the clearing. No tree, no treetop, no fog bank, no slope, no rock, no bush in it. In Image 2 you can see that the right and lower right part of the wall now stands on dark treetops and mist: there the forest edge must move outwards, so that the wall stands on grass. The same on the far left of the castle and at its right end. Directly behind the castle, along its back wall, bushes and the first trees stand on firm ground; no fog bank touches the wall. Close to where the wall will stand the grass is a little shorter and more trodden, with some bare earth, as around an old castle.
3. REMOVE THE OLD CAMP at the RED X: the wooden palisade with flags, the stone wall with battlements, the crates, the round bare dirt plaza and the rock heap the camp leans on, also the parts left of the yellow frame. Meadow in front, natural forest with mist behind. Nothing of it may remain.
4. NO BUILD PLATES. Remove every round stone plate in the picture with rim, paving and shadow. At the GREEN ellipses ({G}) and about 30 px around them only plain open grass; the game draws the bases.
Everything else keeps its place and shape: the watch tower, the course of the road, the torches and glowing eyes in the forest, the smoke, the sun rays, the arrows.
Left of about x = 960 the picture must stay IDENTICAL to Image 1 in position, shape, light and colour, except for the removed plates: an existing animation of the sun rays, smoke and torches is laid over it and has to fit exactly.

{PAINT}FORBIDDEN: any castle, courtyard, wall, gate, bridge, build plate, stone ring; leftover coloured marks or text; people, soldiers, animals; logos, frames; zooming, cropping or moving the picture; transparency.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. If you have a better idea than the text above, richer light, better depth, more beautiful grass, a more natural way for the castle to stand there, USE IT.
LOCKED because the game code depends on it: the course of the road, the bridge mouth F, the places of the {len(yv)} tower spots, the level open ground inside the BLUE outline, the frame and scale, the size 1536x1024, the file name. If your idea needs a LOCKED item to change, do not apply it; describe it instead.
BEFORE YOU DELIVER compare with Image 2: would the castle stand on this ground without floating, all the way round (left side, both bridge pillars, front wall, right end, back), and would the road run fully into its bridge? If not, repaint.
AFTER THE IMAGE write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: harita01_t_duzeltilmis_e2.png (exactly 1536x1024)
''')
# --- is 2: zemin
ns={}; z=open('/tmp/p7/z.py').read(); i0=z.index("    open(o+'/istem.txt','w').write(f'''")+len("    open(o+'/istem.txt','w').write(f'''"); body=z[i0:z.index("''')",i0)]
n,scene,tuft,road='cimen',"a sunny misty green meadow: short bright grass with small white and yellow flowers, a brown dirt road with fine ruts","short green grass tufts, a few small white flowers, small mossy stones","brown packed dirt"
txt=f"""You are painting two transparent ground layers for a mobile tower-defense game (painted fantasy illustration, top-down 3/4 view). In the game a separate castle picture is placed on a painted landscape. Enlarged, one sees that it is a cut-out: the narrow strip of moss and pebbles at the wall foot ends in a knife-sharp line, there is no shadow on the ground, and the road only touches a corner of the bridge. Your two layers must make the castle look as if it had stood on this ground for a hundred years, ALL THE WAY ROUND.

INPUTS
- Image 1 (1_kale.png, 1536x1024, transparent): the castle exactly as the game shows it. Reference for position only.
- Image 2 (2_isaretli.png, same pixel coordinates as Image 1): the castle on grey with MARKINGS: MAGENTA line = every place where the castle meets the ground (VIOLET at the upper right: there the ground lies behind the wall); CYAN outline "APRON" = the ground in front of the bridge mouth. The markings must NOT appear in the result.
- Image 3 (3_zemin_ornegi.png): enlarged sample of the landscape these layers lie on: {scene}. Match its colour, light and brush style (ignore the round stone plate in it).

THE MAGENTA LINE HAS SIX PARTS. Treat every one of them, none may keep a cut edge:
 a) the outer wall at the far left, below the big pillar with the gold cap, about x 290-330, y 600-770
 b) the foot of the LEFT bridge end pillar, about (315,835)
 c) the foot of the RIGHT bridge end pillar, about (440-500,880)
 d) the inner corner between this pillar and the start of the front wall, about (500-530,870): dark, damp, overgrown
 e) the long front wall, from there past the lowest point (690,949) to the right
 f) the right end, about x 1150-1240, y 455-800, where the wall turns away to the back

MAKE TWO SEPARATE PNG FILES, both 1536x1024, real transparent background, in the pixel coordinates of Image 1. Paint NO castle, wall, bridge or stone paving in either of them.

FILE A = the layer BEHIND the castle (drawn first, the castle covers its inner part):
- Along the WHOLE magenta line, all six parts, a band of worn ground, 25 to 60 px wide outside the wall: trodden earth, thin grass, half-buried small stones. It also runs about 60 px inwards under the castle, so no gap can appear.
- Directly at the foot a soft dark contact shadow (8 to 15 px). The light comes from the upper left: on the left side the shadow is narrow, below the front wall and at the right end it is wider and falls softly to the lower right.
- At part f, going up to the back, low bushes and tall grass grow close behind the wall and are partly hidden by it.
- At the CYAN outline a rounded apron of {road}: at the bridge mouth it is exactly as wide as the mouth between the two end pillars (from about (312,838) to (438,893)) and reaches about 30 px under the bridge; outwards it becomes a rounded fan with light wheel ruts, about 80 px wide at its outer end, so that a road coming from the left, from the lower left or from below can join it.
- The outer edge of everything is irregular and fades softly to full transparency. No hard edge, no oval, no even stripe.

FILE B = the layer IN FRONT of the castle (drawn last):
- It hides the sharp lower line of the moss strip in ALL six parts: a low, irregular fringe of grass blades and pebbles, 6 to 14 px high, crosses the line everywhere; on top of it, in uneven groups, taller things: {tuft}, overlapping the lowest 15 to 30 px of the wall.
- Never cover the gold lilies on the banners or the bridge mouth. The APRON area stays empty in this file.

FORBIDDEN: castle, wall, bridge, paving, people, animals, trees, big rocks, text, marks, outlines, a filled background, a checkerboard, a halo of another colour around the edges, moving or scaling the coordinates.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director. If you have a better idea than the text above for how this castle should grow out of its ground, USE IT, as long as these LOCKED points stay: two files, size 1536x1024, transparency, the pixel coordinates of Image 1, the wall foot line, the place and width of the bridge mouth, the file names.
BEFORE YOU DELIVER: lay file A, Image 1 and file B on top of each other over the ground of Image 3 and zoom in on each of the six parts a) to f) and on the bridge mouth, one after the other; repaint until no cut edge can be seen anywhere.
AFTER THE IMAGES: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAMES: zemin_alt_cimen.png (file A) and zemin_on_cimen.png (file B)
"""; o=out+'/2_Kale_Zemini_Cimen'; os.makedirs(o); C.save(o+'/1_kale.png')
b=Image.new('RGBA',C.size,(150,150,150,255)); b.alpha_composite(C); m2=np.array(b.convert('RGB'))[:,:,::-1].copy()
cc,_=cv2.findContours(al.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cc=max(cc,key=len)[:,0]
prevp=None
for x,y in cc[::2]:
    renk=None
    if y>590 and not(312<=x<=430 and 836<=y<=893): renk=(255,0,255)
    elif x>1150 and 455<y<=590: renk=(255,0,160)
    if renk and prevp is not None and abs(prevp[0]-x)+abs(prevp[1]-y)<8: cv2.line(m2,prevp,(int(x),int(y)),renk,5,cv2.LINE_AA)
    prevp=(int(x),int(y))
fan=np.array([(312,838),(270,860),(238,900),(248,938),(300,952),(352,940),(402,918),(438,893)]); cv2.polylines(m2,[fan],True,(255,255,0),4,cv2.LINE_AA); cv2.putText(m2,"APRON",(270,908),0,.7,(255,255,0),2,cv2.LINE_AA); cv2.putText(m2,"WALL FOOT LINE",(760,1000),0,.8,(255,0,255),2,cv2.LINE_AA); cv2.imwrite(o+'/2_isaretli.png',m2)
cv2.imwrite(o+'/3_zemin_ornegi.png',cv2.resize(im[560:700,880:1130],None,fx=4,fy=4,interpolation=2)); open(o+'/istem.txt','w').write(txt)
open(out+'/OKU.txt','w').write('''This ZIP holds TWO jobs, together THREE PNG files:
1_Harita_01_Tam: 1 map image, 1536x1024, no transparency
2_Kale_Zemini_Cimen: 2 ground layers, 1536x1024, transparent background
Each folder has its own istem.txt (the full prompt) and its own images 1, 2 and 3. "Image 1/2/3" in a prompt always means the files in the SAME folder. Do folder 1 first, then folder 2. Every output is a SEPARATE file with the exact name given at the end of its istem.txt. No collage.
If you cannot make everything in one reply, continue with the next file when the user writes "devam".
When done, put the three PNG files at full size into one ZIP: Bolum_1_Teslim.zip
''')
os.chdir(out); Z=zipfile.ZipFile('Bolum_1_Paketi.zip','w',zipfile.ZIP_DEFLATED); Z.write('OKU.txt')
for d in sorted(x for x in os.listdir('.') if os.path.isdir(x)):
    for f in sorted(os.listdir(d)): Z.write(d+'/'+f)
Z.close(); print(zipfile.ZipFile('Bolum_1_Paketi.zip').testzip(),Z.namelist() if 0 else os.path.getsize('Bolum_1_Paketi.zip'))
v=lambda f:cv2.imread(f); e=v('1_Harita_01_Tam/2_oyunda_boyle_duracak.png'); cv2.imwrite('/tmp/p7/P8.jpg',np.vstack([np.hstack([m,e]),np.hstack([m2,cv2.copyMakeBorder(v('2_Kale_Zemini_Cimen/3_zemin_ornegi.png'),0,1024-560,0,536,0)])]),[1,90])
