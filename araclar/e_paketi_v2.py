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
- Image 1 (1_sablon.png, 1536x1024, 3:2): the approved map illustration sits in the middle of the frame at reduced size ({ic_w}x{ic_h} px, centred). The margins around it ({yan}px left and right, {ust}px top and bottom in this frame) are EMPTY (transparent).
- Image 2 (2_kenar_referansi.png): crops of the left edge (left half) and the right edge (right half) of the approved illustration at full resolution: use them as the reference for texture, colour and brush style.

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
OUTPUT FILE NAME: {cikti_ad}

FORBIDDEN (nothing of this may appear in the margins)
- new roads or paths that do not already touch the edge; new tower plates / build spots / round stone platforms; castles, gates, towers or any new buildings; characters, soldiers, enemies, animals, figures; text, numbers, logos, watermarks, frames, borders, vignettes, black bars; a seam line, a visible rectangle, or any change of style at the border of the middle illustration.
"""
def haritaNN(ad):
    import re
    m = re.match(r'stage(\d+)_(tam|donus)$', ad)
    return 'harita%02d_%s' % (int(m.group(1)), m.group(2)) if m else 'harita_' + ad
def kok_kontrol(key, img, src):
    # N282 KOK KONTROL: sablon ortasi = gelen/ SON ONAYLI resim (SIFT inlier/eslesme >= %90, olcek 1, kayma kaydi); basarisizsa ZIP/sablon URETME
    import e_sablon_kok as KK
    if os.environ.get('E_KOK_ATLA'): return
    if src:
        ad = KK.adaylar(key)
        if ad and os.path.abspath(src) != os.path.abspath(ad[-1][1]): raise SystemExit('KOK KONTROL: src son onayli degil: %s != %s' % (src, ad[-1][1]))
        return
    return KK.ASSERT(key, img)
def uret(T, key, ek=None, ek_prompt='', zipad=None, sira=None, zip_yaz=True, src=None):
    tb = T['harita_' + key]; h = E.hesap(T, 'harita_' + key); ad = key
    kok_kontrol(key, tb['img'], src)
    I = Image.open(src or os.path.join(KOK, 'assets', tb['img'] + '.webp')).convert('RGB'); tw, th = I.size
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
    # N282: 21:9 kirpik harita (asset 1536x819): ortaya TAM 1536x1024 ONAYLI orijinal (gelen/ son surum) konur, kirpilan ust/alt serit ChatGPT'ye birakilmaz
    kirpik = Hi < 900; Hi_js, pv_js = Hi, pv
    if kirpik:
        import e_sablon_kok as KK
        ad_ = KK.adaylar(key); assert ad_, 'gelen/ onayli resim yok: ' + key
        L = Image.open(ad_[-1][1]).convert('RGB'); assert L.size == (1536, 1024), L.size
        Hi_c = Hi; Hi = 1024; pv = int(math.floor(pv - (1024 - Hi_c) / 2.0))   # tuval yuksekligi Hc ayni kalir (ust 142, alt 143)
        ic_h = round(Hi * sc); oy = round(pv * sc)
    can = Image.new('RGBA', (Wc, Hc), (0, 0, 0, 0)); can.paste(L.convert('RGBA'), (px, pv))
    sab = can.resize((1536, 1024), Image.LANCZOS)
    mag = Image.new('RGB', (Wc, Hc), (255, 0, 255)); mag.paste(L, (px, pv)); mag = mag.resize((1536, 1024), Image.LANCZOS)
    sw_ = int(Wi * 0.15); ref = Image.new('RGB', (sw_ * 2 + 8, Hi), (255, 255, 255)); ref.paste(L.crop((0, 0, sw_, Hi)), (0, 0)); ref.paste(L.crop((Wi - sw_, 0, Wi, Hi)), (sw_ + 8, 0))
    d = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', ad); os.makedirs(d, exist_ok=True)
    kenar = NOT_EN.get(ad, 'Check the edges of the illustration: any road, pier, river or structure touching the left or right edge must continue to the new outer edge at the same width.')
    prompt = PROMPT.format(ic_w=ic_w, ic_h=ic_h, yan=ox, ust=oy, kenar='- Edge specifics for this map: ' + kenar + '\n', cikti_ad=haritaNN(ad) + '_genis.png') + ek_prompt
    tr = f"{ad} - E paketi v2 (Türkçe özet)\n\nBu ZIP'te ChatGPT'ye verilecek 3:2 şablon var (1536x1024). Onaylı resim ortada {ic_w}x{ic_h} px duruyor, kenarlar boş.\nChatGPT'den yalnızca kenarlar alınır: dönüşte araclar/e_birlestir.py gelen resmi hizalar, ONAYLI ORİJİNAL tam çözünürlükte ortaya geri konur (dikiş 32 px yumuşak geçiş).\nYeni tuval (orijinal çözünürlük): {Wc}x{Hc}; yanlara {px} px, üst ve alta {pv} px eklenir.\nİstem İngilizce (4_prompt_en.txt). Kenarda yola/yapıya dair özel not: {NOT_TR.get(ad, '-')}\n"
    if ek: tr += '\nBU ZIP BIRLESIK: 5_correction_marked.png ve 5_correction_oneri.json plaka DUZELTME isaretidir (ayri is, ChatGPT istemine girmez; yalniz 4_prompt_en.txt + 2_template ChatGPT icin). Duzeltme resim cizerken uygulanir, E ise kenar genisletmedir.\n'
    js = dict(harita=ad, img=tb['img'], onayli_resim_px=[Wi, Hi_js], yeni_tuval_px=[Wc, Hc], yan_px=px, ust_alt_px=pv_js, kirpik_orta_tam_1536x1024=bool(kirpik), chatgpt_sablon_px=[1536, 1024], onayli_sablonda_px=[ic_w, ic_h], onayli_sablonda_ofset=[ox, oy],
              dunya_birimi_per_px=round(wpp, 4), yan_dunya=round(pad_w, 1), dikey_dunya=round(padv_w, 1), eski_G=[round(h['G_w'], 1), round(h['G_h'], 1)], yeni_G=[round(yeniGw, 1), round(yeniGh, 1)], gorunen_dunya_Vmax=h['Vmax'],
              kapi_yeniG_ge_Vmax_plus_40=bool(kapi), TABLO_oneri=dict(ex=round(ex_yeni, 2), ey=round(ey_yeni, 2), sw=tb['sw'], sh=tb['sh'], not_='ex/ey mantiksal px (k=2304/sw); G.x=-ex*k, G.y=-y0*k-ey*k'),
              video_var=bool(E.video_anahtarlari() and (tb['img'].replace('tablo_', '', 1) in E.video_anahtarlari())),
              video_maske_yerinde=dict(vx_dunya='G.x + yan_dunya', vy_dunya='G.y + dikey_dunya', vw=h['G_w'], vh=h['G_h'], not_='canli katman ve maske eski G alanina oturur; plaka/yol verisi (dunya koordinati) DEGISMEZ. Yalniz G.x/G.y yeni ex/ey ile kayar.'),
              yol_dis_kenar=[dict(taraf=a, tur=b, dunya_xy=c) for a, b, c in []])
    json.dump(js, open(os.path.join(d, 'genislesme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if sira is not None:
        ud = os.path.join(KOK, 'teslim', 'e_paketi_v2', 'kullanici', '%02d_%s' % (sira, haritaNN(ad))); os.makedirs(ud, exist_ok=True)
        sab.save(os.path.join(ud, '1_sablon.png')); ref.save(os.path.join(ud, '2_kenar_referansi.png')); open(os.path.join(ud, 'istem.txt'), 'w', encoding='utf-8').write(prompt)
        open(os.path.join(d, 'ozet_tr.txt'), 'w', encoding='utf-8').write(tr)
    if not zip_yaz:
        open(os.path.join(d, 'prompt_en.txt'), 'w', encoding='utf-8').write(prompt); mag.resize((512, 341)).save(os.path.join(d, 'sablon_onizleme.jpg'), quality=60); print(ad, 'kullanici', sira); return js
    zd = os.path.join(KOK, 'teslim', 'e_paketi_v2'); os.makedirs(zd, exist_ok=True); zp = os.path.join(zd, (zipad or ad + '_e') + '.zip')
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_STORED) as z:
        for n, im in {'1_sablon.png': sab, '2_kenar_referansi.png': ref}.items():
            p = os.path.join(d, '_' + n); im.save(p); z.write(p, n); os.remove(p)
        if ek:
            for n_, f_ in ek.items(): z.write(f_, n_)
        z.writestr('4_prompt_en.txt', prompt); z.writestr('README_tr.txt', tr); z.write(os.path.join(d, 'genislesme.json'), 'genislesme.json')
    open(os.path.join(d, 'prompt_en.txt'), 'w', encoding='utf-8').write(prompt); open(os.path.join(d, 'ozet_tr.txt'), 'w', encoding='utf-8').write(tr)
    mag.resize((512, 341)).save(os.path.join(d, 'sablon_onizleme.jpg'), quality=60)
    print(ad, 'yan', px, 'ust/alt', pv, 'tuval', Wc, 'x', Hc, 'yeniG', round(yeniGw), 'x', round(yeniGh), 'kapi', kapi, 'ex/ey', round(ex_yeni, 1), round(ey_yeni, 1), 'zip', round(os.path.getsize(zp) / 1e6, 1), 'MB')
    return js
GRUPLAR = ['stage1_tam', 'stage2_tam', 'stage3_tam', 'stage4_tam',
           'stage1_donus', 'stage5_tam', 'stage6_tam', 'stage2_donus',
           'stage3_donus', 'stage6_donus', 'stage10_tam', 'stage11_tam',
           'stage15_tam', 'stage16_tam', 'stage10_donus', 'stage12_donus',
           'stage15_donus', 'stage99_tam', 'kizilay_tam', 'stage4_donus',
           'stage13_tam', 'stage13_donus']
DUZELTME = {
 'stage9_tam': ('h09', 'Harita 9 (graveyard plain under a grey ash sky, before the siege)', 'Two build plates move.', 'Old plate 1 (about x480,y239 in the 1536x1024 image) moves down to about (480,257); old plate 2 (about x1226,y233) moves down to about (1226,259). Remove each RED X plate completely and paint plain natural ground in its place. Paint one new plate inside each GREEN RING.', 'The two new places are close to gravestones and dirt mounds: remove the individual gravestones and loose earth piles that overlap each green ring so every new plate sits on flat ground; do not remove any other gravestone.'),
 'stage7_tam': ('s7', 'Harita 7 (burnt forest, looted camp, sunset)', 'Two build plates are removed.', 'The plates under the two RED X marks (about x842,y194 and x993,y193 in the 1536x1024 image) are deleted. Paint natural ground (the same scorched earth, stones and grass as around them) where they stood. NO new plate is added anywhere: the map ends with nine plates.', 'Nothing else is removed; the places of the old plates simply become natural ground.'),
 'stage7_donus': ('stage7_donus', 'Harita 7 return (burnt forest, looted camp, moonlight)', 'Two build plates move.', 'Remove each RED X plate completely and paint natural ground in its place. Paint one new plate inside each GREEN RING. The map keeps ten plates.', 'The two green rings fall on two green poison pools: remove those pools from the picture, paint flat ground there, and paint the plates on it. Do not touch the third green pool.'),
 'stage14_tam': ('stage14_tam', 'Harita 14 (frozen northern coast, castle on the right)', 'Two build plates move and one is removed.', 'Remove each RED X plate completely and paint natural terrain in its place. Paint one new plate inside each GREEN RING. The red X without a ring is a plate that is simply deleted: paint natural terrain there and add no plate. The map keeps eleven plates.', 'The two new places sit next to rocks and dry grass: remove the stones and plant pieces under each green ring so the plate sits on flat ground.')}
DUZ_PROMPT = """You are correcting the artwork of a mobile tower-defense battle map (painted fantasy illustration, top-down 3/4 view). Scene: {sahne}.

INPUTS
- Image 1 (1_resim.png, 1536x1024, 3:2): the approved map illustration.
- Image 2 (2_isaretli.png): the same illustration with markings: RED X = a build plate to remove, GREEN RING = where a new build plate must be painted. The marks only show positions; they must not appear in the result.

TASK
{ozet}
{plaka}
{nesne}
Each new plate must match the existing plates exactly: the same round stone platform, the same size, the same perspective and top-down 3/4 angle, lit by the same light, with the same shadow direction and weathering as its neighbours.

KEEP EVERYTHING ELSE IDENTICAL
- Composition and framing, camera angle, horizon and sky, roads and paths (not one pixel of their course changes), the castle and its courtyard, every other plate, props, vegetation, water, fog and smoke.
- Light direction, colour temperature, palette, shadows, contrast and atmosphere stay exactly as in Image 1. Repaint only the small areas around the marks and blend them seamlessly (same brush style, grain and detail level).
- Output exactly 1536x1024 pixels (3:2), one PNG, no transparency, no borders.

FORBIDDEN
- Any change to the roads or the castle; new plates anywhere other than the green rings; leaving or painting over any plate that has a red X; leftover red X or green ring marks, or any outline, glow or text from the markings.
- New characters, soldiers, enemies, animals; new buildings, towers or structures; text, numbers, logos, watermarks, frames, vignettes; re-lighting, re-colouring, sharpening or restyling of the rest of the picture; zooming, cropping, shifting or re-composing.

OUTPUT FILE NAME: {cikti_ad}
"""
def duzeltme_uret(T, key, sira):
    d_ad, sahne, ozet, plaka, nesne = DUZELTME[key]; dd = os.path.join(KOK, 'notlar', 'inceleme', 'duzeltme_paketi_2', d_ad); png = [f for f in os.listdir(dd) if f.endswith('isaretli.png')][0]
    tb = T['harita_' + key]; I = Image.open(os.path.join(KOK, 'assets', tb['img'] + '.webp')).convert('RGB'); L = I.resize((I.width // 2, I.height // 2), Image.LANCZOS) if I.width >= 2400 else I
    ad = haritaNN(key); ud = os.path.join(KOK, 'teslim', 'e_paketi_v2', 'kullanici', '%02d_%s_duzeltme' % (sira, ad)); os.makedirs(ud, exist_ok=True)
    L.save(os.path.join(ud, '1_resim.png')); M = Image.open(os.path.join(dd, png)).convert('RGB')
    if M.size != L.size: M = M.resize(L.size, Image.LANCZOS)
    M.save(os.path.join(ud, '2_isaretli.png'))
    open(os.path.join(ud, 'istem.txt'), 'w', encoding='utf-8').write(DUZ_PROMPT.format(sahne=sahne, ozet=ozet, plaka=plaka, nesne=nesne, cikti_ad=ad + '_duzeltilmis.png')); print(key, 'duzeltme', sira, L.size, M.size)
if __name__ == '__main__':
    T = E.tablo(); ks = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--duzeltilmis' in sys.argv:   # E, duzeltme ONAYLANDIKTAN sonra: --duzeltilmis ANAHTAR ONAYLI_DUZELTILMIS_1536x1024.png SIRA
        uret(T, ks[0], sira=int(ks[2]), zip_yaz=False, src=ks[1]); sys.exit(0)
    if '--kullanici' in sys.argv:   # --kullanici [grup...]: GRUPLAR sirasiyla 4'er; yalniz verilen gruplar
        gr = [int(x) for x in ks] or list(range(1, 7))
        for g in gr:
            for i, k in enumerate(GRUPLAR[(g - 1) * 4:g * 4]): uret(T, k, sira=(g - 1) * 4 + i + 1, zip_yaz=False)
        if 6 in gr or not ks:
            for i, k in enumerate(DUZELTME): duzeltme_uret(T, k, 23 + i)
        sys.exit(0)
    if ks == ['--hepsi']: ks = [k.replace('harita_', '') for k in T if k.replace('harita_', '') not in HARIC]
    for k in ks: uret(T, k)
