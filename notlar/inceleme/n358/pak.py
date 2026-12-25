import json,cv2,numpy as np,os,re,zipfile
D=json.load(open('/tmp/p6/d.json'));PL=json.load(open('/tmp/p6/plan.json'))
src=open('/tmp/p4/out/Harita_02_Tam/istem.txt',encoding='utf8').read(); PAINT=src[src.index('PAINT IT, DO NOT'):src.index('FORBIDDEN\n')]
S={
"stage1_tam":("Harita_01_Tam","harita01_t_duzeltilmis_e.png","Harita 1 (a misty forest valley at golden sunrise: a watch tower on a rock at the left, a dirt road winding over a green meadow, torches of an approaching army at the forest edge, an old camp with a wooden palisade and a stone wall at the right)","dirt road","bright green meadow grass",
 "the old camp at the right: the wooden palisade with its flags, the crenellated stone wall, the crates, the bare trampled dirt plaza in front of it and the rock heap the camp leans on",[(1090,430),(1200,440),(1130,540)],""),
"stage2_donus":("Harita_02_Donus","harita02_d_duzeltilmis_e.png","Harita 2 return (a flooded farmland in a night storm: a ruined water mill, flooded fields with reeds, muddy roads with paw prints, forest with torches, and an old walled courtyard with a wooden gate at the right)","muddy road with paw prints","dark wet meadow grass with a few puddles",
 "the old castle courtyard at the right: the curved crenellated wall with its blue banners, the wooden gate with lanterns and stone posts, the paved gate bridge, the whole paved plaza behind the wall up to the right edge of the picture, the sacks and barrels, and the wooden fences behind, beside and in front of the wall",[(1060,350),(1190,420),(1350,340),(1480,425),(1400,490),(1130,480)],""),
"stage6_donus":("Harita_06_Donus","harita06_d_duzeltilmis_e.png","Harita 6 return (a frozen swamp at night: wooden boardwalks over ice and frosted reeds, a half-built tower with a still, a herb platform with a cauldron, a frozen boat, and an old paved bank with stone gate posts at the right)","wooden boardwalk","snowy frozen swamp ground: frost, flat ice, short frosted grass",
 "the old castle ground at the right: the stone gate posts, the small paved gate bridge with its banner, the grey paved plaza up to the right edge of the picture and the crenellated wall along it",[(1230,510),(1400,440),(1500,440),(1360,500)],"dark smeared blots at about Image 3 (1100,94) and (1186,925)"),
"stage12_donus":("Harita_12_Donus","harita12_d_duzeltilmis_e.png","Harita 12 return (a snowy battlefield under dark clouds: three roads meeting in the snow, trenches with blue ice and black war banners, a covered wagon, pine forest, and a ruined curved wall with a torn flag in a light beam at the right)","dirt road through the snow","plain flat snow",
 "at the right: the ruined curved stone wall with the burning gap, its fire and smoke, the large torn flag on its pole together with the light beam that falls on it, the collapsed tent with the spears at the old road end, and the bare trampled plaza inside the wall",[(1050,420),(1120,370),(1230,460),(1030,575)],"dark smeared patches in the clouds at about Image 3 (520,170) and (820,190); faint ghosts of old stone plates that shine through the snow and the roads all over the middle of the picture"),
"stage16_tam":("Harita_16_Tam","harita16_t_duzeltilmis_e.png","Harita 16 (a purple bone wasteland: a road winding around a throne of bones with violet fires, rib-cage ruins, bone pillars, fog, a dragon skeleton at the lower right, and a tall banner arch of bones at the upper right)","dusty road","flat dark violet wasteland ground",
 "at the right: the tall bone arch with its two bone pillars and the hanging blue banners, and the paved stone floor below it and to the right of it (every visible paving slab up to the right side of the picture)",[(950,320),(1090,225),(1235,320),(1190,500)],"dark smeared blots at about Image 3 (384,939) and (1160,85)"),
"stage1_donus":("Harita_01_Donus","harita01_d_duzeltilmis_e.png","Harita 1 return (the same misty forest valley at night: moonlight, a torch line of an army in the forest, a burning broken wall on a rock at the left, crow totems, a dirt road winding over the dark meadow, a burnt camp at the right)","dirt road","dark green night meadow grass",
 "the old burnt camp at the right: the burnt wooden palisade with its embers and smoke columns, the crenellated stone wall with its banner, the crates, the bare trampled dirt plaza in front of it and the rock heap the camp leans on",[(1000,470),(1080,420),(1200,450),(1140,550)],""),
"stage6_tam":("Harita_06_Tam","harita06_t_duzeltilmis_e.png","Harita 6 (a foggy green swamp in the morning: wooden boardwalks over dark water and reeds, a half-built tower with a still, a herb platform with cauldron and fires, boats, dead mossy trees, and an old paved bank with stone gate posts at the right)","wooden boardwalk","flat mossy swamp ground: short grass, moss, damp earth",
 "the old castle ground at the right: the stone gate posts, the small paved gate bridge, the grey paved plaza up to the right edge of the picture and the rock wall and stone blocks around it",[(1200,510),(1380,430),(1500,400),(1340,520)],"a dark smeared blot at about Image 3 (1374,512)"),
}
out='/tmp/p6/out'; os.system('rm -rf '+out); os.makedirs(out); prev=[]
for k,(d,fn,scene,road,ground,rem,X,flaw) in S.items():
    p=PL[k];q=D[k];f=lambda a:((a[0]-q['x0'])*q['z'],(a[1]-q['y0'])*q['z']); F=p['F']
    pts=np.array([f(a) for a in q['paths'][0]])
    # yol: F'ye ~95 px kala ayrilir
    dd=np.hypot(pts[:,0]-F[0],pts[:,1]-F[1]); j=int(np.argmin(dd)); near=dd[j]
    ii=[n for n in range(len(pts)) if dd[n]<(70 if near<12 else 110)]; a=min(ii) if near<12 else max(0,min(ii)); A=pts[a]; T=pts[a]-pts[max(0,a-8)]; T=T/np.hypot(*T)
    L=np.hypot(F[0]-A[0],F[1]-A[1]); u=np.linspace(0,1,40)[:,None]; c1=A+T*L*.45; c2=np.array(F)+np.array([-.75,.66])*L*.4
    cur=(1-u)**3*A+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*np.array(F)
    im=cv2.imread(f'/tmp/p6/{k}.png'); m=im.copy()
    o=out+'/'+d; os.makedirs(o); cv2.imwrite(o+'/1_sablon.png',im)
    s,ox,oy=p['s'],p['ox'],p['oy']; W=lambda x,y:(int(ox+x*s),int(oy+y*s))
    cv2.ellipse(m,W(790,740),(int(500*s),int(262*s)),-6,0,360,(255,90,0),3,cv2.LINE_AA)
    lab=W(520,690); cv2.putText(m,"KEEP BARE FLAT GROUND",lab,0,.6,(255,90,0),2,cv2.LINE_AA)
    x0,y0,x1,y1=p['kutu']; cv2.rectangle(m,(x0,y0),(x1,y1),(0,230,255),3); cv2.rectangle(m,(F[0]-60,F[1]-32),(F[0]+60,F[1]+32),(0,140,255),3); cv2.putText(m,"F",(F[0]-56,F[1]-38),0,.8,(0,140,255),2)
    cv2.polylines(m,[cur.astype(np.int32)],False,(255,255,0),4,cv2.LINE_AA)
    for n,(x,y) in enumerate(p['yuva'],1): cv2.ellipse(m,(x,y),(47,26),0,0,360,(0,200,0),4,cv2.LINE_AA); cv2.putText(m,f"G{n}",(x-15,y+7),0,.65,(0,230,0),2,cv2.LINE_AA)
    for x,y in X:
        for e in(1,-1): cv2.line(m,(x-19,y-19*e),(x+19,y+19*e),(20,20,230),6,cv2.LINE_AA)
    cv2.imwrite(o+'/3_duzeltme_isaretli.png',m); prev.append(cv2.resize(m,(1000,667),interpolation=3))
    n=len(p['yuva']); G=" ".join(f"G{i} ({x},{y})," for i,(x,y) in enumerate(p['yuva'],1)).rstrip(','); xs=", ".join(f"({x},{y})" for x,y in X); box=f"x {x0}-{x1}, y {y0}-{y1}"; ac=tuple(int(v) for v in A)
    t=f'''You are correcting the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {scene}

INPUTS
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved painting. It is already a complete frame: do NOT extend or crop it.
- Image 3 (3_duzeltme_isaretli.png, 1536x1024): the same painting with MARKINGS: GREEN ellipses (G1..G{n}) = tower spots; ORANGE rectangle (letter F) = the road end; CYAN line = the exact course of the last stretch of the road up to F; thin BLUE outline labelled KEEP BARE FLAT GROUND = the ground on which the game will place its castle; thin YELLOW rectangle ({box}) = the full size of the castle the game places there; RED X = old painted things to REMOVE. The markings only show positions; they must NOT appear in the result. Image 3 and Image 1 use the same pixel coordinates.

TASK (all jobs in ONE pass, output ONE image)
1. TOWER SPOTS: NO PLATES. The painting contains round stone build plates. Remove EVERY one of them in the whole picture, with its ring, paving, rim and shadow, also those without a green ellipse and any faint old ground mark of a plate: the game draws its own tower bases. The tower spots stay at the GREEN ELLIPSES at Image 3: {G}. Inside and about 30 px around each ellipse leave only plain, flat, open ground of the surrounding type; a stone, bush, reed, pole or piece of debris that touches an ellipse is removed as a whole. Do NOT paint any plate, platform, stone ring, pad or base anywhere.
2. ROAD END. The {road} stays exactly as painted up to about Image 3 {ac}. From there it follows the CYAN line and ends flat and open at F, Image 3 ({F[0]},{F[1]}), inside the ORANGE rectangle: same width, colour and material as the rest of the road, no hard seam. Any part of the old road that runs on beyond this point or beside the CYAN line is repainted as {ground}.
3. REMOVE {rem}: marked by the RED X at Image 3 {xs}. Nothing of it may remain anywhere, neither inside nor outside the yellow rectangle: no wall, paving slab, post, banner, fence or edge. Repaint the whole area as {ground}, the same colour, texture and light as the open ground next to it; behind it, towards the horizon, continue the landscape that surrounds it.
4. CASTLE GROUND. Inside the thin BLUE outline leave bare, flat, empty ground ({ground}) without any object. Inside the YELLOW rectangle no tall object may stand (no building, pillar, big rock or tree trunk in its lower half); low background landscape in its upper half is fine. Do NOT draw any castle, courtyard, wall, gate, bridge or tower: the game places its own castle there.
{("5. SMALL FLAWS TO REPAIR: "+flaw+": repaint them as natural painting like their surroundings."+chr(10)) if flaw else ""}Everything outside these jobs stays as in Image 1: same objects in the same places, same light, palette, brush style. Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no flat-colour bands.

{PAINT}FORBIDDEN
- Any change to the course or width of the roads (except the road end in job 2); any build plate, platform or stone ring anywhere; leftover green/orange/blue/red/yellow/cyan marks, outlines or text; new characters, soldiers, enemies, animals; new buildings, walls, towers or courtyard; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring or restyling; zooming, cropping or moving the picture.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. Before painting, look at all inputs and ask yourself what would make this look better in the game: richer colour, light, material, texture, atmosphere, more natural ground. If you have a better idea than the text above, USE IT.
LOCKED, never change, because the game code depends on it: the course, width and ends of the roads (the road end F at the marked place), the places of the {n} tower spots (plain flat open ground, no build plate), the flat empty castle ground inside the BLUE outline, the castle area inside the YELLOW rectangle (kept free of tall objects), the frame and scale, the image size 1536x1024 and the file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
AFTER THE IMAGE: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT FILE NAME: {fn}
'''
    open(o+'/istem.txt','w',encoding='utf8').write(t); print(d,'yuva',n,'yol ayrilma',ac,'F',F,'uzaklik',round(float(near)))
L=[v[0] for v in S.values()]
open(out+'/OKU.txt','w').write("This ZIP holds SEVEN separate jobs, one folder per map:\n"+"   ".join(f"{i}. {x}" for i,x in enumerate(L,1))+'''
Each folder has its own istem.txt (the full prompt), 1_sablon.png (Image 1) and 3_duzeltme_isaretli.png (Image 3); there is no Image 2. "Image 1/3" in a prompt always means the files in the SAME folder. Never mix files between folders: Tam and Donus of the same number are different maps.
Work through the folders in this order. For each one: open its images, follow its istem.txt completely, and make ONE separate 1536x1024 PNG with the file name given at the end of that istem.txt. No collage, no combined picture.
If you cannot make all seven in one reply, make as many as you can, say which are done, and continue with the next folder when the user writes "devam".
When all seven are done, put the seven PNG files at full size into one ZIP: Harita_Teslim_6.zip
''')
os.chdir(out); z=zipfile.ZipFile('Harita_Paketi_6.zip','w',zipfile.ZIP_DEFLATED); z.write('OKU.txt')
for x in L:
    for g in sorted(os.listdir(x)): z.write(x+'/'+g)
z.close(); print(zipfile.ZipFile('Harita_Paketi_6.zip').testzip(),os.path.getsize('Harita_Paketi_6.zip'))
prev.append(np.zeros_like(prev[0])); cv2.imwrite('/tmp/p6/ISR.jpg',np.vstack([np.hstack(prev[r*2:r*2+2]) for r in range(4)]),[1,88])
