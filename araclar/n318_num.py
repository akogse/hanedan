# N318: numarali yuva + yol onizleme (kol A). python -X utf8 -E araclar/n318_num.py <stage_key> <cikti.jpg>
import sys, os, json, cv2, numpy as np
sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); sys.path.insert(0, SP + '/t270/araclar'); os.chdir(SP + '/t270')
import e_paketi_uret as E, duzeltme2_genel as D, harita_denetim as HD
from PIL import Image
k = sys.argv[1]; T = E.tablo(); d = HD.veri()['harita_' + k]; kt, Gx, Gy, Gw, s = D.geom(T['harita_' + k], 1536)
print('spots', ';'.join('%d,%d' % tuple(q) for q in d['spots'])); print('castle', d.get('castle'), 'ankraj', d.get('ankraj'), 'alan', d.get('alan'))
im = np.array(Image.open(KO + '/assets/tablo_%s.webp' % k).convert('RGB'))[:, :, ::-1]; im = cv2.resize(im, (1920, 1280), interpolation=cv2.INTER_AREA)
P = lambda p: (int((p[0] - Gx) * s * 1.25), int((p[1] - Gy) * s * 1.25))
for p in d['paths']: cv2.polylines(im, [np.array([P(q) for q in p], np.int32).reshape(-1, 1, 2)], False, (0, 0, 255), 2)
for i, q in enumerate(d['spots']):
    c = P((q[0], q[1] + 22)); cv2.ellipse(im, c, (30, 15), 0, 0, 360, (0, 255, 255), 2); cv2.putText(im, str(i + 1), (c[0] - 10, c[1] + 5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
cv2.imwrite(sys.argv[2], im, [cv2.IMWRITE_JPEG_QUALITY, 85])
