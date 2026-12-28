# 28 Ara: ChatGPT teslimi (teslim/) -> assets/harfler_altin.webp + harf_olcu.json (oyun.js HARF tablosu) + assets/cam_<levha>.webp
# Cam her levhanin KENDI olcusundedir: oyunda ayni dilim/olcekle levhanin ve yazinin ustune konur, pencereye kaymadan oturur.
import cv2, numpy as np, json, os, sys
from PIL import Image
K = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(os.path.dirname(K)) + '/assets/'; T = K + '/teslim/'
S = {'harfler_buyuk': "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ!?&()-'…", 'harfler_kucuk': 'abcçdefgğhıijklmnoöpqrsştuüvwxyz.,:·’“”•'}
CAP, cw, ch = 96, 384, 2048 // 5
G = {}; im = {}
for ad, s in S.items():
    a = cv2.imread(T + ad + '.png', -1)
    for i, c in enumerate(s):
        y, x = (i // 8) * ch, (i % 8) * cw; h = a[y:y + ch, x:x + cw].copy(); im[c] = (h, int(ch * .70))
# Ç govdesi teslimde yamulmustu: saglam C + Ş'nin cengeli
C, tb = im['C'][0].copy(), im['C'][1]; s_, u = im['Ş'][0], tb + 1; ust = im['S'][0]
def orta(h, y): q = np.where(h[y - 12:y, :, 3].max(0) > 128)[0]; return (q.min() + q.max()) // 2
ek = s_[u:].copy(); dx = int(orta(C, tb) - orta(s_, tb)) + 6; ek = np.roll(ek, dx, 1); m = ek[..., 3:] / 255.; C[u:, :, :3] = (ek[..., :3] * m + C[u:, :, :3] * (1 - m)).round(); C[u:, :, 3] = np.maximum(C[u:, :, 3], ek[..., 3]); im['Ç'] = (C, tb)
# isik: harfler rakamlarin parlaklik dagilimina getirilir, kucuk boyda okunsun diye ortalar biraz acilir
R_ = cv2.imread(A + 'rakamlar_altin.webp', -1); R_ = R_[R_[..., 3] > 250][:, :3].astype(np.float32); hp = np.concatenate([h[h[..., 3] > 250][:, :3] for h, _ in im.values()]).astype(np.float32)
q = np.linspace(0, 100, 65); PAR = (1.0, 1.36, 1.74); LUTS = [np.interp(np.arange(256), np.percentile(hp[:, i], q), np.clip(255 * (np.percentile(R_[:, i], q) / 255) ** (1 / PAR[i]), 0, 255)).astype(np.uint8) for i in range(3)]
for h, _ in im.values():
    for i in range(3): h[..., i] = LUTS[i][h[..., i]]
RK = json.loads(open(K + '/rakam_olcu.json').read()); ra = cv2.imread(A + 'rakamlar_altin.webp', -1); FR = {}
for c, (x, y, w, h_, a_, b_, al_) in RK.items():
    g = ra[y - 1:y + h_ + 1, x - 1:x + w + 1].copy() if y and x else ra[y:y + h_, x:x + w].copy(); rl = [np.clip(255 * (np.arange(256) / 255) ** (1 / PAR[i]), 0, 255).astype(np.uint8) for i in range(3)]
    for i in range(3): g[..., i] = rl[i][g[..., i]]
    FR[c] = (g, a_, b_, al_)
def kutu(h): y, x = np.where(h[..., 3] > 24); return x.min(), x.max() + 1, y.min(), y.max() + 1
x0, x1, y0, y1 = kutu(im['H'][0]); BOY = y1 - y0; f = CAP / BOY; print('H boyu', BOY, 'taban', y1, tb); tb = y1
W, x, y, sat = 1024, 2, 2, 0; o = Image.new('RGBA', (W, 2048))
for c, (h, _) in im.items():
    a, b, u, v = kutu(h); p = np.zeros((v - u + 8, b - a + 8, 4), np.uint8); p[4:-4, 4:-4] = h[u:v, a:b]; g = Image.fromarray(cv2.cvtColor(p, cv2.COLOR_BGRA2RGBA)).convert('RGBa')
    w, hh = round(g.width * f), round(g.height * f); g = g.resize((w, hh), Image.LANCZOS).convert('RGBA')
    if x + w + 2 > W: x, y, sat = 2, y + sat + 2, 0
    o.paste(g, (x, y)); G[c] = [x, y, w, hh, round(w / CAP, 3), round(hh / CAP, 3), round((v + 4 - tb) / BOY, 3)]; x += w + 2; sat = max(sat, hh)
for c, (g, a_, b_, al_) in FR.items():     # karisik yazidaki rakamlar ayni tonda (Sv. 3, Guc 3.360)
    if c in G: continue
    f2 = CAP / 180; w, hh = round(g.shape[1] * f2), round(g.shape[0] * f2); g = Image.fromarray(cv2.cvtColor(g, cv2.COLOR_BGRA2RGBA)).convert('RGBa').resize((w, hh), Image.LANCZOS).convert('RGBA')
    if x + w + 2 > W: x, y, sat = 2, y + sat + 2, 0
    o.paste(g, (x, y)); G[c] = [x, y, w, hh, round(w / CAP, 3), round(hh / CAP, 3), al_]; x += w + 2; sat = max(sat, hh)
o = o.crop((0, 0, W, y + sat + 2)); o.save(A + 'harfler_altin.webp', lossless=True, method=6); print(o.size, os.path.getsize(A + 'harfler_altin.webp')); json.dump(G, open(K + '/harf_olcu.json', 'w'), ensure_ascii=False)
# ---- cam ---- pencere: x0, x1, y0, y1, kose yaricapi (levha pikseli), 0 kutu cami / 1 dugme cami
LEV = {'dg_ana': (177, 421, 53, 188, 48, 1), 'dg_ikincil': (142, 463, 78, 186, 34, 1), 'dg_tehlike': (148, 456, 46, 192, 52, 1), 'dg_pasif': (142, 463, 78, 186, 34, 1),
       'dg_k_ana': (35, 225, 14, 62, 19, 1), 'dg_k_ikincil': (32, 227, 13, 64, 12, 1), 'dg_k_tehlike': (32, 228, 12, 64, 17, 1), 'dg_k_pasif': (41, 222, 15, 56, 14, 1),
       'dugme_ana': (190, 838, 57, 187, 44, 1), 'dugme_ikincil': (144, 882, 126, 228, 34, 1), 'dugme_tehlike': (160, 868, 72, 212, 52, 1), 'brf_dugme_savas': (119, 881, 111, 211, 42, 1),
       'hud_kaynak_plakasi_kisa': (393, 675, 100, 180, 34, 0), 'isim_cerceve_hami_kisa': (393, 675, 100, 180, 34, 0), 'isim_cerceve_naip_kisa': (393, 675, 100, 180, 34, 0), 'z_fiyat_plakasi': (32, 228, 17, 70, 9, 0)}
GUC = float(os.environ.get('GUC', 1.2)); cam = cv2.imread(T + 'cam.png').astype(np.float32); P = [cam[222:918, 286:2786], cam[1182:1798, 286:2786]]
for k, (x0, x1, y0, y1, r, t) in LEV.items():
    p = P[t]; h, w = y1 - y0, x1 - x0; q = h / p.shape[0]; kisa = cv2.resize(p, None, fx=q, fy=q, interpolation=cv2.INTER_AREA)[:h]; u = min(int(.62 * h), w // 2 - 2); n = np.concatenate([kisa[:, :u], cv2.resize(kisa[:, u:-u], (w - 2 * u, kisa.shape[0])), kisa[:, -u:]], 1); n = cv2.resize(n, (w, h))
    m = np.zeros((h * 4, w * 4), np.uint8); R = r * 4; cv2.rectangle(m, (R, 0), (w * 4 - R, h * 4), 255, -1); cv2.rectangle(m, (0, R), (w * 4, h * 4 - R), 255, -1); [cv2.circle(m, (a, b), R, 255, -1) for a in (R, w * 4 - R) for b in (R, h * 4 - R)]; m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA) / 255.
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), max(.6, h * .012)); n = np.clip(235 * (n / 235) ** .72 * GUC, 0, 225); al = n.max(2); c = np.clip(n / np.maximum(al, 1)[..., None] * 255, 0, 255); al = al * m
    b = np.array(Image.open(A + k + '.webp').convert('RGBA')); z = np.zeros((b.shape[0], b.shape[1], 4), np.float32); z[..., :3] = c.reshape(-1, 3).mean(0); z[y0:y1, x0:x1, :3] = c; z[y0:y1, x0:x1, 3] = al
    z[al.shape[0] * 0:, :, :][..., 3] *= 1; cv2.imwrite(A + 'cam_' + k + '.webp', z.round().astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 90])
