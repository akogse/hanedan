"""Canlı harita videosundan hareket maskesi: kare kare (zamansal) standart sapma eşiği; açma/kapama, genişletme, yumuşatma.
Maske beyaz = videonun görüneceği yer (su, duman, ateş, sis), siyah = keskin durağan resim kalır.
kullanım: python3 araclar/canli_maske.py video.mp4 maske.png [--esik 3] [--gen 960]"""
import sys, subprocess, numpy as np
from PIL import Image
from scipy import ndimage
a = sys.argv[1:]; ESIK = 3.0; GEN = 960
if '--esik' in a: i = a.index('--esik'); ESIK = float(a[i + 1]); del a[i:i + 2]
if '--gen' in a: i = a.index('--gen'); GEN = int(a[i + 1]); del a[i:i + 2]
vid, out = a
w, h = map(int, subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', vid]).decode().split(','))
H = round(GEN * h / w)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', vid, '-vf', f'fps=10,scale={GEN}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
g = np.frombuffer(raw, np.uint8).reshape(-1, H, GEN).astype(np.float32)
sd = ndimage.gaussian_filter(g.std(0), 1.5)
m = sd > ESIK
m = ndimage.binary_opening(m, iterations=2)
m = ndimage.binary_closing(m, iterations=4)
m = ndimage.binary_dilation(m, iterations=6)
a = ndimage.gaussian_filter(m.astype(np.float32), 6)
img = np.dstack([np.full((H, GEN, 3), 255, np.uint8), (np.clip(a, 0, 1) * 255).astype(np.uint8)])
Image.fromarray(img, 'RGBA').save(out)
print(f'{out}: {GEN}x{H}, hareketli alan %{m.mean() * 100:.1f}')
