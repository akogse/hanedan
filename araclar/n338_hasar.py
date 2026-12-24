# N338: hasar kaleleri (kar/gece/firtina x hafif/agir) + lav kaidesi onhazirlik paketleri (N327 kalibi). Kullanim: python n338_hasar.py
import os, subprocess, io
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def png(src, dst, size=None, bg=None):
    im = Image.open(src).convert('RGBA')
    if size: im = im.resize(size, Image.LANCZOS)
    im.save(dst)
def kaide(n, dst):
    b = subprocess.run(['git', '-C', R, 'show', 'origin/n323-kold:assets/%s.webp' % n], capture_output=True).stdout
    Image.open(io.BytesIO(b)).convert('RGBA').save(dst)
A = lambda n: os.path.join(R, 'assets', n + '.webp')
HAVA = {
 'kar': dict(ad='SNOW', ref='kale_buyuk_kis', ek='kis', tr='kar', 
   hafif="Light damage in snow: the same few small chips, two or three hairline cracks, one small hole in the round tower wall and the scorched banner edge as in Image 3, but the cracks and chips are packed with snow and frost, a little bare dark stone shows only in the fresh breaks, the snow cap on the battlements is slightly thinner where the stone broke. No fire, no smoke. The castle still looks mostly intact and cold.",
   agir="Heavy damage in snow: the same broken battlements, collapsed wall sections, large holes, cracked towers, scorched roofs, rubble at the foot and burning roofs with black smoke as in Image 4, but in a winter version: snow and frost still lie on the intact stone and on the rubble heap, icicles hang from the broken edges, the flames are the only warm light and glow orange against the cold blue-white stone, the smoke is dark grey and rises into the cold air, melted wet dark stone around the fires, soot on the snow near the flames."),
 'gece': dict(ad='NIGHT', ref='kale_buyuk_gece', ek='gece', tr='gece',
   hafif="Light damage at night: the same few small chips, two or three hairline cracks, one small hole in the round tower wall and the scorched banner edge as in Image 3, painted in the deep-blue moonlit stone, cracks a little darker, the broken stone edges slightly paler in the moonlight. The torches and the lit windows of Image 1 stay as they are. No new fire, no smoke. The castle still looks mostly intact.",
   agir="Heavy damage at night: the same broken battlements, collapsed wall sections, large holes, cracked towers, scorched roofs, rubble at the foot, burning roofs and black smoke as in Image 4, painted in the cold deep-blue moonlit stone. The flames are the strongest light of the image: warm orange light falls on the nearby stone and rubble and the rest stays deep blue; the smoke is dark and lit orange from below near the flames, nearly invisible against the dark higher up. The torches and the lit windows of Image 1 stay."),
 'firtina': dict(ad='STORM', ref='kale_buyuk_firtina', ek='firtina', tr='firtina',
   hafif="Light damage in storm: the same few small chips, two or three hairline cracks, one small hole in the round tower wall and the scorched banner edge as in Image 3, painted in the dark wet greenish-grey stone of Image 1, wet glints on the fresh breaks, the banners torn a little more but hanging in the same place. No fire, no smoke. The castle still looks mostly intact.",
   agir="Heavy damage in storm: the same broken battlements, collapsed wall sections, large holes, cracked towers, scorched roofs, rubble at the foot, burning roofs and black smoke as in Image 4, painted in the dark wet greenish-grey stone of Image 1, wet rubble, soot streaks running down the wet stone, the flames small and hot against the dark wet stone, smoke blown sideways a little. NO CURTAIN: no rain streaks, no veil, no fog layer, no mist over the castle, no lightning, no sky; the castle must stay fully readable and the background transparent (Image 1 still carries a rain veil from the game file: do NOT repeat it, paint the castle itself clean and readable)."),
}
GEN = """Repaint ONE existing game asset, the castle in its {ad} weather version, in TWO damage states. Make them as TWO SEPARATE images, one after the other, not as a collage.

INPUTS
- Image 1 ({f1}, 1200x1200, transparent background): the approved {tr_en} castle in perfect condition. Its silhouette, position and scale are FINAL.
- Image 2 (2_gunduz_hasarsiz.png): the same castle in daylight, undamaged, for the shape.
- Image 3 (3_gunduz_hafif_hasar.png): the same castle in daylight with LIGHT damage. Use it ONLY to see WHERE and WHAT KIND of damage appears.
- Image 4 (4_gunduz_agir_hasar.png): the same castle in daylight with HEAVY damage (fires, smoke, broken walls, rubble). Use it ONLY to see WHERE and WHAT KIND of damage appears.

RULE FOR BOTH: Image 1 is the base. Keep the outline of the castle (towers, walls, roofs, flags, bridge, rock base), its position and scale exactly as in Image 1, because the game swaps the images in the same place. Damage may be painted ONLY on the surface inside the existing outline, plus the rubble and the smoke that Image 4 already shows. Put the damage in the same places as in Images 3 and 4, in the colour, light and material of Image 1.

VERSION 1, LIGHT DAMAGE (file {o1}): {hafif}

VERSION 2, HEAVY DAMAGE (file {o2}): {agir}

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this asset, not only its painter. Before painting, look at the inputs and ask yourself what would make the damage more convincing in this weather: richer break edges, better light on the fires, more believable snow, soot, wet or moonlight on the broken stone, better harmony with Image 1. If you have a better idea than the text above for colour, light, material, damage detail or finish, USE IT.
LOCKED, never change, because the game code depends on it: outline of the undamaged parts, position, scale, bridge and gate place, tower positions, flag poles, image size 1200x1200, transparency, file names.
If your better idea would need a LOCKED item to change, do not apply it: paint the version as asked and describe the idea instead.
After the images, write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT: two PNG files, each exactly 1200x1200 px with real alpha transparency, same framing as Image 1, the castle in the same place.
FORBIDDEN: a different castle, a changed outline of the intact parts, a new tower, a moved gate or bridge, people, animals, text, logos, a coloured, white, grey or checkerboard background, ground or shadow painted outside the castle, green/orange/blue/red marks, collage{kuralsiz}.

OUTPUT FILE NAMES: {o1}, {o2}
"""
def hasar():
    for k, d in HAVA.items():
        pk = os.path.join(R, 'teslim', 'tek', 'hasar_%s_onhazirlik' % k); os.makedirs(pk, exist_ok=True)
        f1 = '1_kale_%s.png' % d['tr']
        png(A(d['ref']), os.path.join(pk, f1)); png(A('kale_buyuk'), os.path.join(pk, '2_gunduz_hasarsiz.png'))
        png(A('kale_buyuk_hasar_hafif'), os.path.join(pk, '3_gunduz_hafif_hasar.png')); png(A('kale_buyuk_hasar'), os.path.join(pk, '4_gunduz_agir_hasar.png'))
        o1, o2 = 'kale_buyuk_hasar_hafif_%s.png' % d['ek'], 'kale_buyuk_hasar_%s.png' % d['ek']
        t = GEN.format(ad=d['ad'], tr_en=d['ad'].lower(), f1=f1, o1=o1, o2=o2, hafif=d['hafif'], agir=d['agir'], kuralsiz=(', rain streaks, fog, a veil over the castle' if k == 'firtina' else ''))
        open(os.path.join(pk, 'istem.txt'), 'w', encoding='utf-8').write(t)
        open(os.path.join(pk, 'OKU_%s.txt' % os.path.basename(pk)), 'w', encoding='utf-8').write(
            "HASAR KALESI %s (N338): ChatGPT'ye 4 resmi (1-4) ekleyip istem.txt'yi yapistir. Tek istem, tek sefer: iki resim ayni cevapta gelir.\nCikti: %s ve %s (1200x1200, saydam). Bu dosyalar kale_buyuk_hasar_hafif_<hava>.png / kale_buyuk_hasar_<hava>.png adiyla oyunda kale_buyuk_<hava> ile ayni yere konur.\nKilitli: dis hat, konum, olcek, kapi/kopru yeri, saydamlik.\n" % (d['ad'], o1, o2) + ('Firtinada perde (yagmur/sis) YOK.\n' if k == 'firtina' else ''))
LAV = """Paint ONE small game asset: a tower base plate (a flat round stone pad on which a defence tower will stand later) in a LAVA version. Make exactly ONE image.

INPUTS
- Image 1 (1_kaide_gece.png, 288x176, transparent background): the approved night version of the tower base plate. Its outline, position and scale are FINAL.
- Image 2 (2_kaide_normal.png, 288x176, transparent background): the normal day version of the same plate, for the shape and the stone pattern only.
- Image 3 (3_lav_zemin_referans.png): a piece of the ground of the lava map (cracked dark volcanic rock with thin glowing orange lava cracks and ash). Use it ONLY as reference for the colour of the rock, the ash and the glow; IGNORE the lava river, the smoke and the cliffs in Image 3, paint none of them.

TASK: repaint Image 1 as a plate that belongs to that lava ground: dark charred basalt stone with the same stone pattern and the same rim as Image 1, a thin glowing orange crack or two in the joints between the stones, ash dust on the rim, a faint warm orange glow on the rim edge facing the lava. No flames, no smoke, no lava pool, no lava river. The plate must stay readable and calm, because a tower stands on it; keep the middle of the top face a plain flat dark surface for the tower to sit on.

YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this asset, not only its painter. Before painting, look at the inputs and ask yourself what would make this plate fit the lava map better: richer basalt texture, better heat glow, ash, scorch marks. If you have a better idea than the text above for colour, light, material or finish, USE IT.
LOCKED, never change, because the game code depends on it: outline, position inside the image, scale, size 288x176, the rim shape, the flat top face, transparency, file name.
If your better idea would need a LOCKED item to change, do not apply it: paint the plate as asked and describe the idea instead.
After the image, write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

OUTPUT: one PNG file, exactly 288x176 px with real alpha transparency, same framing as Image 1.
FORBIDDEN: a tower, flames, smoke, lava pool, lava river, text, logos, people, animals, a coloured, white, grey or checkerboard background, shadow painted outside the plate, painted green/blue/red marks or any orange marking, label, outline or arrow (the thin glowing orange CRACKS inside the stone joints that the task asks for are allowed and are not marks), collage.

OUTPUT FILE NAME: kaide_lav.png
"""
def lav():
    pk = os.path.join(R, 'teslim', 'tek', 'kaide_lav_onhazirlik'); os.makedirs(pk, exist_ok=True)
    kaide('kaide_gece', os.path.join(pk, '1_kaide_gece.png')); kaide('kaide', os.path.join(pk, '2_kaide_normal.png'))
    im = Image.open(A('tablo_stage9_donus_boyali') if os.path.exists(A('tablo_stage9_donus_boyali')) else A('tablo_stage9_donus')).convert('RGB')
    w, h = im.size; im.crop((int(w * .55), int(h * .55), int(w * .55) + 900, int(h * .55) + 600)).save(os.path.join(pk, '3_lav_zemin_referans.png'))
    open(os.path.join(pk, 'istem.txt'), 'w', encoding='utf-8').write(LAV)
    open(os.path.join(pk, 'OKU_kaide_lav.txt'), 'w', encoding='utf-8').write("LAV KAIDESI (N338, h09d): ChatGPT'ye 3 resmi ekleyip istem.txt'yi yapistir. Cikti kaide_lav.png (288x176 saydam).\nKilitli: dis hat, konum, olcek, ust yuzun duz orta bolumu. Lav akintisi/ates yok.\n")
if __name__ == '__main__': hasar(); lav()
