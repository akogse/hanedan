import sys,os,cv2,numpy as np,zipfile; sys.path.insert(0,'/tmp/avlu_gelen')
from PIL import Image,ImageDraw,ImageFont
import tak
N=tak.takim(); print(N.size)
def T(h): return Image.open(f'/tmp/hava/takim_{h}.png').convert('RGBA') if h else N
a=np.array(N.getchannel('A'))>60; ys,xs=np.where(a); print('kutu',xs.min(),ys.min(),xs.max(),ys.max())
bot={x:int(np.where(a[:,x])[0].max()) for x in range(xs.min(),xs.max()+1) if a[:,x].any()}
print({x:bot[x] for x in range(xs.min(),xs.max(),50)})
R={"1_Cimen":("cimen",None,"/tmp/p6/stage1_tam.png",(620,560,1020,790),"a sunny misty green meadow: short bright grass with small white and yellow flowers, a brown dirt road with fine ruts","short green grass tufts, a few small white flowers, small mossy stones","brown packed dirt"),
"2_Kar":("kar","kar","/tmp/p6/stage12_donus.png",(620,560,1020,790),"a blue-grey snow field at dusk: smooth snow, small bare bushes, a brown-grey frozen dirt road","small soft snow drifts, a few snow-capped stones and bare twigs","frozen brown-grey dirt with trodden snow"),
"3_Koyu_Islak":("islak","firtina","/tmp/p6/stage2_donus.png",(560,560,960,790),"a dark rainy night meadow: wet dark olive grass, puddles, a dark brown muddy road","dark wet grass tufts, a few reeds, small wet stones","dark wet brown mud"),
"4_Kurak":("kurak",None,"/tmp/p6/stage7_tam.png",(560,560,960,790),"a scorched dry land: bare dark brown earth with sparse dead grass, small stones, a brown dusty road","sparse dry dead grass tufts, small grey-brown stones, a little rubble","dusty brown dirt")}
os.system('rm -rf out'); os.makedirs('out'); prev=[]
for d,(n,h,mp,box,scene,tuft,road) in R.items():
    o='out/'+d; os.makedirs(o); t=T(h); assert t.size==N.size; t.save(o+'/1_kale.png')
    bg=Image.new('RGBA',t.size,(150,150,150,255)); bg.alpha_composite(t); m=cv2.cvtColor(np.array(bg.convert('RGB')),4).copy()
    pts=np.array([(x,bot[x]) for x in range(470,xs.max()+1,6)]); cv2.polylines(m,[pts],False,(255,0,255),5,cv2.LINE_AA)
    fan=np.array([(312,838),(270,860),(238,900),(248,938),(300,946),(352,930),(402,908),(438,893)]); cv2.polylines(m,[fan],True,(255,255,0),4,cv2.LINE_AA)
    cv2.putText(m,"APRON",(276,905),0,.7,(255,255,0),2,cv2.LINE_AA); cv2.putText(m,"WALL FOOT LINE",(760,1000),0,.8,(255,0,255),2,cv2.LINE_AA)
    cv2.imwrite(o+'/2_isaretli.png',m); prev.append(m)
    i=cv2.imread(mp); x0,y0,x1,y1=box; cv2.imwrite(o+'/3_zemin_ornegi.png',cv2.resize(i[y0:y1,x0:x1],None,fx=2.4,fy=2.4,interpolation=2))
    open(o+'/istem.txt','w').write(f'''You are painting two transparent ground layers for a mobile tower-defense game (painted fantasy illustration, top-down 3/4 view). In the game a separate castle picture is placed on a painted landscape. At the moment the outer wall ends in a knife-sharp edge without shadow or dirt, so the castle looks like a sticker, and the road only touches a corner of the bridge. Your two layers must make the castle look as if it had stood on this ground for a hundred years.

INPUTS
- Image 1 (1_kale.png, 1536x1024, transparent): the castle exactly as the game shows it. Reference for position only.
- Image 2 (2_isaretli.png, same pixel coordinates as Image 1): the castle on grey with MARKINGS: MAGENTA line = the foot of the outer front wall; CYAN outline "APRON" = the ground in front of the bridge mouth. The markings must NOT appear in the result.
- Image 3 (3_zemin_ornegi.png): enlarged sample of the landscape these layers lie on: {scene}. Match its colour, light and brush style exactly.

MAKE TWO SEPARATE PNG FILES, both 1536x1024, real transparent background, in the pixel coordinates of Image 1. Paint NO castle, wall, bridge or stone paving in either of them.

FILE A = the layer BEHIND the castle (drawn first, the castle covers its inner part):
- Along the whole MAGENTA line a band of worn ground, about 25 to 60 px wide below and outside the wall: trodden earth, thin vegetation, a few half-buried small stones. It must also run about 60 px inwards under the wall, so no gap can appear.
- Directly at the wall foot a soft dark contact shadow, 8 to 15 px, and a wider very soft shadow falling to the lower right.
- At the CYAN outline a rounded apron of {road}: at the bridge mouth it is exactly as wide as the mouth between the two end pillars (from about (312,838) to (438,893)) and reaches about 30 px under the bridge; outwards it becomes a rounded fan with light wheel ruts, about 80 px wide at its outer end, so that a road coming from the left, from the lower left or from below can join it.
- The outer edge of everything is irregular and fades softly to full transparency (grass or snow eating into the earth). No hard edge, no oval, no even stripe.

FILE B = the layer IN FRONT of the castle (drawn last):
- Only small loose things growing or lying against the wall foot along the MAGENTA line: {tuft}. They overlap the lowest 8 to 25 px of the wall and grow outwards onto the ground, in uneven groups with free gaps (about half of the line stays free).
- Never cover the gold lilies on the banners, the end pillars of the bridge or the bridge mouth. The APRON area stays empty in this file.

FORBIDDEN: castle, wall, bridge, paving, people, animals, trees, big rocks, text, marks, outlines, a filled background, a checkerboard, a halo of another colour around the edges, moving or scaling the coordinates.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director. If you have a better idea than the text above for how this castle should grow out of its ground, USE IT, as long as these LOCKED points stay: two files, size 1536x1024, transparency, the pixel coordinates of Image 1, the wall foot line, the place and width of the bridge mouth, the file names.
BEFORE YOU DELIVER: lay file A, Image 1 and file B on top of each other over the ground of Image 3 and zoom in on the bridge mouth and on the wall foot; repaint until no cut edge can be seen.
AFTER THE IMAGES: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAMES: zemin_alt_{n}.png (file A) and zemin_on_{n}.png (file B)
''')
open('out/OKU.txt','w').write('''This ZIP holds FOUR separate jobs, one folder per ground type: 1_Cimen, 2_Kar, 3_Koyu_Islak, 4_Kurak. Each job gives TWO PNG files, together EIGHT.
Each folder has its own istem.txt (the full prompt) and its own images 1, 2 and 3. "Image 1/2/3" in a prompt always means the files in the SAME folder. Never mix files between folders.
Work through the folders in this order. For each one: open its images, follow its istem.txt completely, and make its two outputs as SEPARATE 1536x1024 PNG files with real transparency and the exact names given at the end of that istem.txt. No collage.
If you cannot make everything in one reply, make as many as you can, say which are done, and continue when the user writes "devam".
When all are done, put the eight PNG files at full size into one ZIP: Kale_Zemini_Teslim.zip
''')
os.chdir('out'); z=zipfile.ZipFile('Kale_Zemini_Paketi.zip','w',zipfile.ZIP_DEFLATED); z.write('OKU.txt')
for d in R:
    for f in sorted(os.listdir(d)): z.write(d+'/'+f)
z.close(); print(zipfile.ZipFile('Kale_Zemini_Paketi.zip').testzip(),os.path.getsize('Kale_Zemini_Paketi.zip'))
s=[cv2.imread(d+'/3_zemin_ornegi.png') for d in R]; cv2.imwrite('/tmp/p7/P.jpg',np.vstack([np.hstack([prev[0],prev[1]]),np.hstack([cv2.resize(x,(768,442)) for x in s])]),[1,88])
