# N327: mevcut istem.txt'e 'YOUR ARTISTIC JUDGEMENT' + LOCKED + AFTER THE IMAGE bolumu ekler (OUTPUT FILE NAME'den once). python -X utf8 -E araclar/n327_ekle.py teslim/tek/<h>/istem.txt
import sys, re
f = sys.argv[1]; t = open(f, encoding='utf-8').read()
if 'YOUR ARTISTIC JUDGEMENT' in t: print('zaten var', f); sys.exit()
ng = len(re.findall(r'NEW plate G\d+', t)); nr = len(re.findall(r'Plate R\d+', t)); m = re.search(r'Output exactly (\d+)x(\d+)', t); W, H = (m.group(1), m.group(2)) if m else ('1536', '1024')
ic = re.search(r'\((\d+)x(\d+) px, centred, left edge x=(\d+), top edge y=(\d+)\)', t)
ic_w, ic_h, ox, oy = ic.groups() if ic else ('1203', '802', '166', '111')
cy = ' the castle courtyard (kept exactly as it is, only its wall and floor continue into the margin),' if 'COURTYARD:' in t else ''
loc = ('the course, width and ends of the roads (the road end F at the marked place),%s the build plates that stay as they are, the number, places and size of the new build plates G1%s, the flat empty ground at the road end F, the frame and scale (the approved illustration stays at %sx%s px at x=%s, y=%s of Image 1), the image size %sx%s px' % (cy, (' to G%d' % ng if ng > 1 else ''), ic_w, ic_h, ox, oy, W, H)) if ng else ('the course, width and ends of the roads, the build plates, the frame and scale, the image size %sx%s px' % (W, H))
sec = '''YOUR ARTISTIC JUDGEMENT (important)
You are the art director of this map, not only its painter. Before painting, look at all inputs and ask yourself what would make this look better in the game: richer colour, light, material, texture, atmosphere, a more convincing continuation of the edges, more natural ground around the plates. If you have a better idea than the text above, USE IT.
LOCKED, never change, because the game code depends on it: %s.
If your better idea would need a LOCKED item to change, do not apply it: paint the image as asked and describe the idea instead.
AFTER THE IMAGE: write in Turkish, in at most 5 short lines: what you improved on your own, and any idea you did not apply and why.

''' % loc
i = t.index('OUTPUT FILE NAME'); open(f, 'w', encoding='utf-8', newline='').write(t[:i] + sec + t[i:]); print('eklendi', f, 'G', ng, 'R', nr)
