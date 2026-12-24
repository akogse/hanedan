# N334: oyun yolunu taban resim uzerine ciz. python -X utf8 -E araclar/n334_yol.py <h> <stage_key> -> notlar/inceleme/n334/<h>_yol.jpg
import sys, os, json, cv2, numpy as np
from PIL import Image
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); h, key = sys.argv[1:3]
I = cv2.cvtColor(np.array(Image.open(os.path.join(KO, 'assets', 'tablo_%s.webp' % key)).convert('RGB').resize((1536, 1024))), cv2.COLOR_RGB2BGR)
y = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h)))
for k, p in enumerate(y['paths']):
    pts = np.array([[a * 2 / 3, (b + 240) * 2 / 3] for a, b in p], np.int32); cv2.polylines(I, [pts.reshape(-1, 1, 2)], False, (0, 0, 255), 2, cv2.LINE_AA)
    for q in pts[::3]: cv2.circle(I, tuple(int(v) for v in q), 3, (0, 255, 255), -1)
cv2.imwrite(os.path.join(KO, 'notlar/inceleme/n334/%s_yol.jpg' % h), I)
