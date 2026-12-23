"""v2: eski 'orta piksel-ozdes' kontrolu kaldirildi. ChatGPT donusu e_birlestir.py ile birlestirilir (orta = onayli orijinal, birebir); bu betik yalniz sarmalayici.
Kullanim: python -X utf8 -E araclar/e_orta_kontrol.py <harita> <donen.png> [cikti.png]   (genislesme.json'dan yan/ust okunur)"""
import os, sys, json
from PIL import Image
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_birlestir as B
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k, don = sys.argv[1], sys.argv[2]; js = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', k, 'genislesme.json'), encoding='utf-8'))
src = os.path.join(KOK, 'assets', js['img'] + '.webp'); I = Image.open(src).convert('RGB'); Wi, Hi = js['onayli_resim_px']
if I.size != (Wi, Hi): I = I.resize((Wi, Hi), Image.LANCZOS)
out, rap = B.birlestir(np.array(I), np.array(Image.open(don).convert('RGB')), js['yan_px'], js['ust_alt_px'])
cikti = sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(don)[0] + '_birlesik.png'; Image.fromarray(out).save(cikti)
B.goz_karesi(out, js['yan_px'], js['ust_alt_px'], Hi, Wi, cikti + '_dikis.jpg'); print(json.dumps(rap, ensure_ascii=False, indent=1)); sys.exit(0 if rap['hepsi_ok'] else 1)
