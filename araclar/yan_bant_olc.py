# N212: oyun ici karelerde sol/sag DUZ koyu yan serit olcusu (piksel). Kullanim: python -X utf8 -E araclar/yan_bant_olc.py kare1.jpg [kare2.jpg ...]
# Yontem: HUD satirlari disinda (ust %26, alt %30 atlanir) her sutunun satirlar arasi luminans std'si; kenardan itibaren std < ESIK (5) olan ARDISIK sutun sayisi = duz serit genisligi
# (resim icerigi dokulu: std >> 5). Ek: kenar 8 sutun ortalama std. Rapor: cihaz pikseli ve ekran yuzdesi (sol/sag).
import sys, numpy as np
from PIL import Image
ESIK = 5.0
def olc(p):
    a = np.asarray(Image.open(p).convert('L'), dtype=np.float32); h, w = a.shape
    b = a[int(h * .26):int(h * .70)]
    sd = b.std(axis=0)
    def serit(sd):
        n = 0
        for v in sd:
            if v < ESIK: n += 1
            else: break
        return n
    sol, sag = serit(sd), serit(sd[::-1])
    return w, sol, sag, float(sd[:8].mean()), float(sd[-8:].mean())
for p in sys.argv[1:]:
    w, sol, sag, ms, mg = olc(p)
    print('%-52s w=%d sol=%dpx (%.1f%%) sag=%dpx (%.1f%%) kenar_std sol %.1f sag %.1f -> %s' % (p.split('/')[-1], w, sol, 100*sol/w, sag, 100*sag/w, ms, mg, 'SERIT VAR' if max(sol, sag) >= 8 else 'serit yok'))
