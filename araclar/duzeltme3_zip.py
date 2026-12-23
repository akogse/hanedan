# N276: duzeltme v3 1. adim ZIP (1536x1024 orijinal + isaretli + Ingilizce istem); yalniz yuva degisen haritalar
import os, sys, json, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
import e_paketi_uret as E
import duzeltme3_uret as U
KOK = E.KOK; ZD = f'{KOK}/teslim/duzeltme_v3'
for k, h in U.HARITA.items():
    d = f'{ZD}/{h}'; o = json.load(open(f'{d}/oneri_v3.json', encoding='utf-8'))
    ch = [l for l in o['hareket']]
    if not ch: print(h, 'yuva degismiyor, ZIP yok'); continue
    T = E.tablo(); Image.open(f"{KOK}/assets/{T['harita_' + k]['img']}.webp").convert('RGB').resize((1536, 1024)).save(f'{d}/1_orijinal.png')
    lines = []
    for l in ch:
        x = lambda p: f'({round((p[0] + 288) / 1.875)}, {round((p[1] + 432) / 1.875)})'
        lines.append(f"- Build plate at pixel {x(l['eski'])}: " + (f"MOVE it to pixel {x(l['yeni'])} (green ellipse in image 2)." if l['yeni'] else "REMOVE it; paint plain natural ground there."))
    istem = ("TASK: Edit image 1 (1536x1024) minimally. Change ONLY the build-plate (stone tower pedestal) positions listed below; everything else must stay pixel-identical (same style, lighting, roads, castle, walls, UI-free).\n" + '\n'.join(lines) +
             "\nRed X marks in image 2 = existing plates to erase (restore natural ground); green ellipses = where the new plate goes (same size/style as the other plates). Do NOT draw the markings, arrows or the blue box from image 2: the blue box is only the planned castle footprint, keep that area unchanged.\n"
             "FORBIDDEN: changing roads, adding text/logos/watermarks, resizing, cropping, or moving any other object.\nOUTPUT FILE NAME: " + h + "_v3.png (1536x1024 PNG).\n")
    open(f'{d}/istem.txt', 'w', encoding='utf-8').write(istem)
    z = zipfile.ZipFile(f'{ZD}/{h}_duzeltme_v3.zip', 'w', zipfile.ZIP_DEFLATED)
    z.write(f'{d}/1_orijinal.png', f'{h}/1_orijinal.png'); z.write(f'{d}/{k}_duzeltme_isaretli.png', f'{h}/2_isaretli.png'); z.write(f'{d}/istem.txt', f'{h}/istem.txt'); z.close(); print(h, 'ZIP', os.path.getsize(f'{ZD}/{h}_duzeltme_v3.zip'))
