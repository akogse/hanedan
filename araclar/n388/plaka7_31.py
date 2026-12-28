# 28 Ara: 31. bolumun 7. yuvasi yan yolun agzina geri dondu (tasinmasi bolumu zorlastirmisti: 9/20 -> 2-6/20). Asil plaka ilk resimden kesilip
# temizlenmis zemine konur; ilk yerinden (-7,+8) kayik: yola da komsu plakaya da degmez. Kaynak: git a65f30e2e~1
import cv2, numpy as np, subprocess, os
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); F = 'assets/tablo_stage15_donus_boyali.webp'
oku = lambda r: cv2.imdecode(np.frombuffer(subprocess.run(['git', '-C', K, 'show', f'{r}:{F}'], capture_output=True, check=True).stdout, np.uint8), 1)
e, n = oku('a65f30e2e~1'), oku('02124adae')
# onceki yerinde kalan plaka asil cayirla kapatilir
g = np.zeros(n.shape[:2], np.uint8); cv2.ellipse(g, (1675, 912), (128, 92), 0, 0, 360, 255, -1); g = cv2.GaussianBlur(g, (0, 0), 5)[..., None] / 255.; n = (e * g + n * (1 - g)).round().astype(np.uint8)
# 3. yuva 9 px sola: 7. yuvaya yer acar
u, v = 1556, 1204; a, b = 150, 92; m = np.zeros((2 * b, 2 * a), np.uint8); cv2.ellipse(m, (a, b), (134, 78), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 4)[..., None] / 255.
p = e[v - b:v + b, u - a:u + a]; q = n[v - b:v + b, u - 9 - a:u - 9 + a]; n[v - b:v + b, u - 9 - a:u - 9 + a] = (p * m + q * (1 - m)).round().astype(np.uint8)
cx, cy, dx, dy = 1789, 1168, -16, 9; a, b = 134, 80
m = np.zeros((2 * b, 2 * a), np.uint8); cv2.ellipse(m, (a, b), (117, 64), 0, 0, 360, 255, -1); m = cv2.GaussianBlur(m, (0, 0), 3)[..., None] / 255.
p = e[cy - b:cy + b, cx - a:cx + a]; y, x = cy + dy - b, cx + dx - a; q = n[y:y + 2 * b, x:x + 2 * a]
n[y:y + 2 * b, x:x + 2 * a] = (p * m + q * (1 - m)).round().astype(np.uint8); cv2.imwrite(K + '/' + F, n, [cv2.IMWRITE_WEBP_QUALITY, 90])
