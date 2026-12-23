# E PAKETI v2 (N265 yontem): ChatGPT 3:2 (1536x1024) uretir; sablon yeni 3:2 tuval, onayli resim ortada kucuk, 4 yan bos. Donusu e_birlestir.py hizalar, ONAYLI ORIJINAL ortaya geri konur, ChatGPT'den yalniz kenarlar alinir.
# python -X utf8 -E araclar/e_paketi_v2.py <anahtar> ...   |   --hepsi
import os, sys, json, math, zipfile, re
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E
KOK = E.KOK
HARIC = {'stage8_tam', 'stage12_tam', 'stage14_donus', 'stage5_donus', 'stage8_donus', 'stage9_donus', 'stage11_donus', 'stage16_donus'}
NOT_EN = json.load(open(os.path.join(KOK, 'araclar', 'e_kenar_notlari_en.json'), encoding='utf-8'))
NOT_TR = json.load(open(os.path.join(KOK, 'araclar', 'e_kenar_notlari.json'), encoding='utf-8'))
PROMPT = """You are extending the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view).

INPUTS
- Image 1 (2_template_1536x1024.png, 1536x1024, 3:2): the approved map illustration sits in the middle of the frame at reduced size ({ic_w}x{ic_h} px, centred). The margins around it ({yan}px left and right, {ust}px top and bottom in this frame) are EMPTY (transparent).
- Image 2 (3_edge_reference.png): crops of the left edge (left half) and the right edge (right half) of the approved illustration at full resolution: use them as the reference for texture, colour and brush style.

TASK
Fill ONLY the empty margins so that the whole frame becomes one continuous painting. Output exactly 1536x1024 pixels (3:2), one PNG, no transparency anywhere, no white or flat-colour bands.
Do NOT scale, move, crop, redraw or re-light the illustration in the middle; keep it exactly where it is at the same size. (The original artwork is composited back afterwards, only the margins of your result are used, so a perfect seam matters more than the centre.)

HOW TO CONTINUE
- Direction: continue every element that touches the edge of the illustration straight outward in the same direction: terrain, rocks, trees, fences, water, cliffs, walls, fog, rain, snow, smoke, clouds, sky. Left margin continues the left edge, right margin continues the right edge, top margin continues the sky/horizon and upper terrain, bottom margin continues the foreground terrain.
- Light: same light direction, same colour temperature and palette, same shadows and contrast, same atmosphere (fog, smoke, rain, snow, glow density).
- Horizon: the horizon line continues at the same height; the sky gradient continues upward; far hills keep the same scale.
- Brush and texture: same painterly style, same level of detail, same grain; no blur, no smeared fill, no mirrored or repeated copies of existing objects.
- Perspective: same camera angle and scale as the illustration; objects further out do not get bigger.
{kenar}
FORBIDDEN (nothing of this may appear in the margins)
- new roads or paths that do not already touch the edge; new tower plates / build spots / round stone platforms; castles, gates, towers or any new buildings; characters, soldiers, enemies, animals, figures; text, numbers, logos, watermarks, frames, borders, vignettes, black bars; a seam line, a visible rectangle, or any change of style at the border of the middle illustration.
"""
def uret(T, key, ek=None, ek_prompt='', zipad=None, ek_ad='5_correction_marked.png'):
    tb = T['harita_' + key]; h = E.hesap(T, 'harita_' + key); ad = key
    I = Image.open(os.path.join(KOK, 'assets', tb['img'] + '.webp')).convert('RGB'); tw, th = I.size
    L = I.resize((tw // 2, th // 2), Image.LANCZOS) if tw >= 2400 else I; Wi, Hi = L.size
    px = math.ceil(h['yan_dunya'] * Wi / h['G_w'])
    Wc = Wi + 2 * px
    while Wc % 6: Wc += 2   # 3:2 ve cift: Wc cift, Wc/1.5 tam
    px = (Wc - Wi) // 2; Hc = Wc * 2 // 3
    if (Hc - Hi) % 2: Hc += 1
    pv = (Hc - Hi) // 2
    wpp = h['G_w'] / Wi   # dunya birimi / px (yatay ve dikey ayni)
    pad_w, padv_w = px * wpp, pv * wpp; k = h['k']
    yeniGw = h['G_w'] + 2 * pad_w; yeniGh = h['G_h'] + 2 * padv_w
    ex_yeni = (yeniGw - E.RE_) / (2 * k); ey_yeni = (yeniGh / k - tb['sh']) / 2
    kapi = yeniGw >= h['Vmax'] + E.KAPI
    sc = 1536.0 / Wc; ic_w, ic_h = round(Wi * sc), round(Hi * sc); ox, oy = round(px * sc), round(pv * sc)
    can = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0)); can.paste(L.convert('RGBA'), (px, pv))
    sab = can.resize((1536, 1024), Image.LANCZOS)
    mag = Image.new('RGB', (Wc, Hc), (255, 0, 255)); mag.paste(L, (px, pv)); mag = mag.resize((1536, 1024), Image.LANCZOS)
    sw_ = int(Wi * 0.15); ref = Image.new('RGB', (sw_ * 2 + 8, Hi), (255, 255, 255)); ref.paste(L.crop((0, 0, sw_, Hi)), (0, 0)); ref.paste(L.crop((Wi - sw_, 0, Wi, Hi)), (sw_ + 8, 0))
    d = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', ad); os.makedirs(d, exist_ok=True)
    kenar = NOT_EN.get(ad, 'Check the edges of the illustration: any road, pier, river or structure touching the left or right edge must continue to the new outer edge at the same width.')
    prompt = PROMPT.format(ic_w=ic_w, ic_h=ic_h, yan=ox, ust=oy, kenar='- Edge specifics for this map: ' + kenar + '\n') + ek_prompt
    tr = f"{ad} - E paketi v2 (Türkçe özet)\n\nBu ZIP'te ChatGPT'ye verilecek 3:2 şablon var (1536x1024). Onaylı resim ortada {ic_w}x{ic_h} px duruyor, kenarlar boş.\nChatGPT'den yalnızca kenarlar alınır: dönüşte araclar/e_birlestir.py gelen resmi hizalar, ONAYLI ORİJİNAL tam çözünürlükte ortaya geri konur (dikiş 32 px yumuşak geçiş).\nYeni tuval (orijinal çözünürlük): {Wc}x{Hc}; yanlara {px} px, üst ve alta {pv} px eklenir.\nİstem İngilizce (4_prompt_en.txt). Kenarda yola/yapıya dair özel not: {NOT_TR.get(ad, '-')}\n"
    if ek: tr += '\nBU ZIP BIRLESIK: 5_correction_marked.png ve 5_correction_oneri.json plaka DUZELTME isaretidir (ayri is, ChatGPT istemine girmez; yalniz 4_prompt_en.txt + 2_template ChatGPT icin). Duzeltme resim cizerken uygulanir, E ise kenar genisletmedir.\n'
    js = dict(harita=ad, img=tb['img'], onayli_resim_px=[Wi, Hi], yeni_tuval_px=[Wc, Hc], yan_px=px, ust_alt_px=pv, chatgpt_sablon_px=[1536, 1024], onayli_sablonda_px=[ic_w, ic_h], onayli_sablonda_ofset=[ox, oy],
              dunya_birimi_per_px=round(wpp, 4), yan_dunya=round(pad_w, 1), dikey_dunya=round(padv_w, 1), eski_G=[round(h['G_w'], 1), round(h['G_h'], 1)], yeni_G=[round(yeniGw, 1), round(yeniGh, 1)], gorunen_dunya_Vmax=h['Vmax'],
              kapi_yeniG_ge_Vmax_plus_40=bool(kapi), TABLO_oneri=dict(ex=round(ex_yeni, 2), ey=round(ey_yeni, 2), sw=tb['sw'], sh=tb['sh'], not_='ex/ey mantiksal px (k=2304/sw); G.x=-ex*k, G.y=-y0*k-ey*k'),
              video_var=bool(E.video_anahtarlari() and (tb['img'].replace('tablo_', '', 1) in E.video_anahtarlari())),
              video_maske_yerinde=dict(vx_dunya='G.x + yan_dunya', vy_dunya='G.y + dikey_dunya', vw=h['G_w'], vh=h['G_h'], not_='canli katman ve maske eski G alanina oturur; plaka/yol verisi (dunya koordinati) DEGISMEZ. Yalniz G.x/G.y yeni ex/ey ile kayar.'),
              yol_dis_kenar=[dict(taraf=a, tur=b, dunya_xy=c) for a, b, c in []])
    json.dump(js, open(os.path.join(d, 'genislesme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    zd = os.path.join(KOK, 'teslim', 'e_paketi_v2'); os.makedirs(zd, exist_ok=True); zp = os.path.join(zd, (zipad or ad + '_e') + '.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_STORED) as z:
        for n, im in {'1_approved_original.png': L, '2_template_1536x1024.png': sab, '2b_template_marked_1536x1024.png': mag, '3_edge_reference.png': ref}.items():
            p = os.path.join(d, '_' + n); im.save(p); z.write(p, n); os.remove(p)
        if ek:
            for n_, f_ in ek.items(): z.write(f_, n_)
        z.writestr('4_prompt_en.txt', prompt); z.writestr('README_tr.txt', tr); z.write(os.path.join(d, 'genislesme.json'), 'genislesme.json')
    open(os.path.join(d, 'prompt_en.txt'), 'w', encoding='utf-8').write(prompt); open(os.path.join(d, 'ozet_tr.txt'), 'w', encoding='utf-8').write(tr)
    mag.resize((512, 341)).save(os.path.join(d, 'sablon_onizleme.jpg'), quality=60)
    print(ad, 'yan', px, 'ust/alt', pv, 'tuval', Wc, 'x', Hc, 'yeniG', round(yeniGw), 'x', round(yeniGh), 'kapi', kapi, 'ex/ey', round(ex_yeni, 1), round(ey_yeni, 1), 'zip', round(os.path.getsize(zp) / 1e6, 1), 'MB')
    return js
if __name__ == '__main__':
    T = E.tablo(); ks = [x for x in sys.argv[1:] if not x.startswith('--') or x=='--hepsi']
    if ks == ['--hepsi']: ks = [k.replace('harita_', '') for k in T if k.replace('harita_', '') not in HARIC]
    BIRL = {'stage9_tam': 'h09', 'stage7_tam': 's7', 'stage7_donus': 'stage7_donus', 'stage14_tam': 'stage14_tam'}
    for k in ks:
        if k in BIRL and '--tek' not in sys.argv:
            dd = os.path.join(KOK, 'notlar', 'inceleme', 'duzeltme_paketi_2', BIRL[k]); png = [f for f in os.listdir(dd) if f.endswith('isaretli.png')][0]
            uret(T, k, ek={'5_correction_marked.png': os.path.join(dd, png), '5_correction_oneri.json': os.path.join(dd, 'oneri.json')}, zipad=k + '_e_duzeltme')
        else: uret(T, k)
