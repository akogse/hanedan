# N338: h10d plakasiz resim paketi (12 boyali plaka silinir; kaide ayri varlik, yuva yeri kodda)
import os
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); pk = os.path.join(R, 'teslim', 'tek', 'h10d_plakasiz_onhazirlik'); os.makedirs(pk, exist_ok=True)
SP = [(967, 516), (907, 449), (664, 513), (843, 365), (571, 426), (884, 603), (615, 583), (668, 339), (759, 475), (516, 503), (737, 421), (824, 547)]
im = Image.open(os.path.join(R, 'teslim', 'tek', 'h10d', '1_resim.png')).convert('RGB'); im.save(os.path.join(pk, '1_resim.png'))
m = im.copy(); d = ImageDraw.Draw(m); f = ImageFont.truetype('arialbd.ttf', 20)
for i, (x, y) in enumerate(SP):
    d.ellipse([x - 46, y - 24, x + 46, y + 24], outline=(0, 220, 0), width=3); d.text((x, y), 'G%d' % (i + 1), fill=(0, 230, 0), font=f, anchor='mm')
m.save(os.path.join(pk, '2_duzeltme_isaretli.png'))
gs = ' '.join('Tower spot G%d: the GREEN ELLIPSE at Image 2 (%d,%d).' % (i + 1, x, y) for i, (x, y) in enumerate(SP))
T = """You are cleaning ONE part of the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: Harita 10 return (snowy ruins with a carved stone face, gargoyle statues, a winding road and the castle courtyard at the right).

INPUTS
- Image 1 (1_resim.png, 1536x1024): the approved full illustration. Everything stays exactly as it is except the job below.
- Image 2 (2_duzeltme_isaretli.png, 1536x1024): the same illustration with MARKINGS: 12 GREEN ellipses (G1..G12) = tower spots. The markings only show positions; they must NOT appear in the result.

TASK (two jobs in ONE pass, output ONE image)
1. TOWER SPOTS: NO PLATES. The illustration has 12 painted round stone build plates (stone ring with a dark paved top). The game will draw its own tower base, so remove ALL of them: {gs} Each GREEN ELLIPSE sits on one painted plate (the plate may be a few pixels off the ellipse: remove the whole plate, ring, paving and its shadow). Repaint each spot as plain, flat, open snowy ground, the same snow colour, texture, light and frost as the ground around it, with the road edges and the footprints left alone. Do NOT paint any plate, platform, stone ring, pad, base, circle or new object at these places, and do NOT leave a ring-shaped dent, rim or shadow of the old plate. Every spot stays a plain flat area at least as wide as the ellipse.
2. SEAM. A vertical band about 12 px wide at Image 1 x 166-177, from y 480 to y 830, is smeared into horizontal stripes (it exists in the original picture too): repaint it as natural snowy pines, rock and snow that continue both sides, so no stripe remains.
3. Everything else stays exactly as painted: the road, its width and both ends, the castle courtyard with its wall, pillars, banners and paving, the stone face, the gargoyles, the camps, fires, banners, pillars, rocks, trees, the compass floor, the frozen pool and the falling snow.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this image, not only its painter. Before painting, look at the inputs and ask yourself what would make the cleaned snow look better: matching snow drifts, footprints, frost, small stones or snow ridges that tie the 12 bare spots into the ground, without adding any tall object. If you have a better idea than the text above for the snow ground, light or finish, USE IT.
LOCKED, never change, because the game code depends on it: the course, width and ends of the road, the places of the 12 tower spots G1 to G12 (plain flat open ground, no build plate), the castle courtyard (position, outline, size), the frame and scale, the image size 1536x1024 and the file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
After the image, write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT: ONE PNG file, exactly 1536x1024 px, same framing as Image 1.
FORBIDDEN: any painted build plate or ring or pad, new buildings, new towers, text, logos, people, animals, leftover green/orange/blue/red marks, ellipses, a changed road, a moved or redrawn castle courtyard, collage.

OUTPUT FILE NAME: h10d_plakasiz.png
""".format(gs=gs)
open(os.path.join(pk, 'istem.txt'), 'w', encoding='utf-8').write(T)
open(os.path.join(pk, 'OKU_h10d_plakasiz.txt'), 'w', encoding='utf-8').write("h10d PLAKASIZ (N338, +1 uretim): ChatGPT'ye 2 resmi ekle, istem.txt'yi yapistir; TEK sefer. Cikti h10d_plakasiz.png (1536x1024). 12 yuva yeri oyunun mevcut yuvalari (yola >=34 px); kaide ayri varlik, yerlestirme resimden sonra kodda.\nGelince olc: yol/kale/cerceve ayni mi, 12 yerde plaka izi/halka kaldi mi, isaret kaldi mi.\n")
