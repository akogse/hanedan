# N326 h10t zemin resmi: N282 onayli tablo_stage10_tam_e (commit 2a6a57c1, buyuk boyali avlusu yok) + R1 plaka silme yamasi. Yama pikselleri onayli yeni resimden (bugunku tablo_stage10_tam_e.webp, N311) aynen alinir;
# elips n311_yama.py ile ayni (1536 px resimde 755,468 yaricap 75,50), kenar yumusak. Cikti assets/tablo_stage10_tam_t.webp. python -X utf8 -E araclar/n326_zemin.py
import os, io, subprocess
from PIL import Image, ImageDraw, ImageFilter
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
eski = Image.open(io.BytesIO(subprocess.check_output(['git', 'show', '2a6a57c1:assets/tablo_stage10_tam_e.webp'], cwd=KOK))).convert('RGB'); yeni = Image.open(os.path.join(KOK, 'assets/tablo_stage10_tam_e.webp')).convert('RGB')
assert eski.size == yeni.size; s = eski.width / 1536; m = Image.new('L', eski.size, 0); ImageDraw.Draw(m).ellipse([(755 - 75) * s, (468 - 50) * s, (755 + 75) * s, (468 + 50) * s], fill=255)
Image.composite(yeni, eski, m.filter(ImageFilter.GaussianBlur(26))).save(os.path.join(KOK, 'assets/tablo_stage10_tam_t.webp'), quality=92, method=6)
