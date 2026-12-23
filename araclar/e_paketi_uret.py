# N263/N264 E PAKETI: yan seridi hic gostermeyen genisletme ZIP'i (tarayicisiz). python -X utf8 -E araclar/e_paketi_uret.py <anahtar> [<anahtar> ...]  (ornek: stage2_tam)
# Olcu: B+ acilis zoom = zc*0,8 (zc = max(W/G.w, H/G.h)); gorunen dunya genisligi V = W/zoom; ekranlar 844x390, 667x375, 1050x450, 1000x430 (21:9) ve en genis 2,33:1.
# Her yan genisleme = max(ihtiyac*1,10, (Vmax+40-G.w)/2) (dunya birimi); resim px = birim * resim_genisligi/G.w. Tuval ortasi onayli resimle BIREBIR (orta alan fark 0 olcumu: genislesme.json).
import re, os, sys, json, math, zipfile
import numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RE_ = 2304
SC = [('844x390', 844, 390), ('667x375', 667, 375), ('1050x450', 1050, 450), ('21x9_1000x430', 1000, 430), ('en_genis_2.33', 2520, 1080)]
TABAN = 0.8; PAY = 1.10; KAPI = 40
def tablo():
    s = open(os.path.join(KOK, 'kaynak/oyun.js'), encoding='utf-8').read(); a = s.index('var TABLO = {'); e = s.index('\n};', a); b = s[a:e]
    ms = list(re.finditer(r'\n  (harita_\w+|kizilay_tam\w*): \{', b)); out = {}
    for i, m in enumerate(ms):
        t = b[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(b)]
        g = lambda k: (re.search(r'\b' + k + r': ?(-?\d+(?:\.\d+)?)', t) or [None, None])[1]
        im = re.search(r'\bimg: "([\w.-]+)"', t)
        pts = [[(float(x), float(y)) for x, y in re.findall(r'b\((-?\d+(?:\.\d+)?), ?(-?\d+(?:\.\d+)?)\)', p)] for p in re.findall(r'\[\[((?:b\([^)]*\),? ?)+)\]', t[:t.find('alan:')] if 'alan:' in t else t)] if False else None
        out[m.group(1)] = dict(img=im.group(1), sw=float(g('sw') or 1536), sh=float(g('sh') or 1024), ex=float(g('ex') or 0), ey=float(g('ey') or 0), eyb=g('eyb'), vOy=g('vOy'), t=t)
    return out
def video_anahtarlari():
    s = open(os.path.join(KOK, 'kaynak/oyun.js'), encoding='utf-8').read(); a = s.index('var TABLO_VIDEO = {'); e = s.index('\n};', a); return set(re.findall(r'\n  (\w+): \[', s[a:e]))
def yol_uclari(t):
    m = re.search(r'paths: \[(.*?)\],\n    (?:alan|spots|castle|ankraj)', t, re.S)
    if not m: return []
    out = []
    for p in re.findall(r'\[((?:b\(-?[\d.]+, ?-?[\d.]+\),? ?)+)\]', m.group(1)):
        q = [(float(x), float(y)) for x, y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)', p)]
        if q: out.append((q[0], q[-1]))
    return out
def hesap(T, key, tbo=None):
    tb = tbo or T[key]; k = RE_ / tb['sw']; exw = tb['ex'] * k; ey = tb['ey']; eyb = float(tb['eyb']) if tb['eyb'] is not None else ey
    Gw = RE_ + 2 * exw; Gh = (tb['sh'] + ey + eyb) * k; r = {}
    for ad, w, h in SC:
        W = 1080.0 * w / h; H = 1080.0; zc = max(W / Gw, H / Gh); V = W / (zc * TABAN); r[ad] = dict(gorunen_dunya_genisligi=round(V, 1), gerekli_yan=round(max(0, (V - Gw) / 2), 1))
    Vmax = max(v['gorunen_dunya_genisligi'] for v in r.values()); yan = max(max(v['gerekli_yan'] for v in r.values()) * PAY, (Vmax + KAPI - Gw) / 2)
    return dict(G_w=Gw, G_h=Gh, k=k, ekranlar=r, Vmax=Vmax, yan_dunya=math.ceil(yan))
def uret(T, VID, key, src=None, tbo=None, adx=None, ek=None, ek_istem='', zipad=None):
    # src: dis PNG (bekleyen/yeni resim, mantiksal olcekte), tbo: TABLO benzeri sozluk (ex/ey/sw/sh), adx: cikti adi, ek: {zip_ici_ad: dosya_yolu}, ek_istem: istem basina eklenecek metin
    tb = tbo or T[key]; h = hesap(T, key, tbo); img = tb['img']; src_f = src or os.path.join(KOK, 'assets', img + '.webp')
    I = Image.open(src_f).convert('RGB'); tw, th = I.size
    L = I.resize((tw // 2, th // 2), Image.LANCZOS) if (tw >= 2400 and not src) else I   # mantiksal olcek (onayli resim 1536 / genis 1918 genisliginde)
    Wi, Hi = L.size; px = math.ceil(h['yan_dunya'] * Wi / h['G_w']); canvas_w = Wi + 2 * px
    if canvas_w % 2: px += 1; canvas_w += 2   # cift genislik
    sab = Image.new('RGBA', (canvas_w, Hi), (0, 0, 0, 0)); sab.paste(L.convert('RGBA'), (px, 0))
    isar = Image.new('RGB', (canvas_w, Hi), (255, 0, 255)); isar.paste(L, (px, 0))
    a = np.asarray(sab)[:, px:px + Wi, :3]; fark = int(np.abs(a.astype(int) - np.asarray(L).astype(int)).max())
    seritW = int(Wi * 0.15); ref = Image.new('RGB', (seritW * 2 + 8, Hi), (255, 255, 255)); ref.paste(L.crop((0, 0, seritW, Hi)), (0, 0)); ref.paste(L.crop((Wi - seritW, 0, Wi, Hi)), (seritW + 8, 0))
    ad = adx or key.replace('harita_', ''); d = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi', ad); os.makedirs(d, exist_ok=True)
    GX = -tb['ex'] * h['k']; sol = sag = None; kenar = []
    for (a0, a1) in yol_uclari(tb['t']):
        for nm, p in (('giris', a0), ('cikis', a1)):
            if p[0] <= GX + 70: kenar.append(('sol', nm, p))
            if p[0] >= GX + h['G_w'] - 70: kenar.append(('sag', nm, p))
    kenar_txt = ''
    for taraf, nm, p in kenar:
        yp = round((p[1] + (tb['ey'] * h['k'] if tb['ey'] else 0) + 0) / h['G_h'] * Hi) if False else round(((p[1] + 160 * h['k'] * 0) ) / 1.0)
        kenar_txt += f"- Yol {taraf} kenara dayaniyor ({nm}, dunya y~{round(p[1])}): yeni seritte yol DIS KENARA KADAR ayni genislik ve renkte surmeli, kesilmemeli.\n"
    vid = (img.replace('tablo_', '', 1) in VID or key.replace('harita_', '') in VID) and not src; gv = bool(tb['ex'] or tb['ey'] or tb['vOy'] is not None)
    notf = os.path.join(KOK, 'araclar', 'e_kenar_notlari.json'); nt = json.load(open(notf, encoding='utf-8')).get(ad, '') if os.path.exists(notf) else ''
    if nt: kenar_txt += '- ' + nt + '\n'
    istem = ek_istem + f"""{ad} - GENISLETME ISTEMI
Eklenen resim 1 (1_onayli_resim.png, {Wi}x{Hi}) bir mobil kule savunma oyununun ONAYLI savas haritasidir. Resim 2 (2_sablon_yeni_tuval.png, {canvas_w}x{Hi}) ayni resmin yeni tuvalde ORTALANMIS halidir; sol ve sag {px} px SEFFAF/BOS (2b_sablon_isaretli.png: bos yanlar magenta). Resim 3 (3_yan_kirpma_referansi.png) onayli resmin sol (solda) ve sag (sagda) kenar seritleridir: doku ve renk referansi.
GOREV: Resim 2'yi {canvas_w}x{Hi} px tek PNG olarak tamamla. YALNIZ SOL VE SAG KENAR boyanir. ORTA ALAN (onayli resim) PIKSEL PIKSEL AYNI kalir: orada hicbir sey degistirilmez, yeniden cizilmez, kaydirilmaz, olceklenmez. Ust ve alt kenara dokunma.
Yeni yan seritler mevcut arazinin dogal devami olsun: ayni isik yonu, ayni renk paleti, ayni firca dokusu, ayni ufuk cizgisi, ayni sis/duman/kar/yagmur yogunlugu ve atmosfer. Kenardaki kaya, agac, cit, su, bina duvari gibi seyler dista dogal sekilde surer.
YASAK: yeni yol, kule plakasi, yuva, kale, bina, figur, karakter, yazi, logo, cerceve, vinyet, simetri aynalama; bos yan bant, beyaz/seffaf serit.
{kenar_txt}- Onayli resimde bir yol/su/ucurum sol veya sag kenara degiyorsa, o yapi yeni seritte dis kenara kadar ayni genislikte surmeli (kesilmemeli).
Cikti: {canvas_w}x{Hi} px, tek PNG, kenarda seffaflik ya da duz renk bant yok.

ENGLISH: Complete image 2 ({canvas_w}x{Hi}). Paint ONLY the left and right edges ({px} px each). Keep the centre (the approved image) pixel-identical. No new roads, plates, figures or structures; continue the existing terrain naturally; same lighting and atmosphere. Do not touch top/bottom.
"""
    open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(istem)
    w_old = h['G_w']; pad_w = px * h['G_w'] / Wi; yeniG = w_old + 2 * pad_w
    js = dict(harita=ad, img=img, onayli_resim_px=[Wi, Hi], yeni_tuval_px=[canvas_w, Hi], yan_px=px, yan_dunya_birimi=h['yan_dunya'], yeni_G_w_dunya=round(yeniG, 1), eski_G_w_dunya=w_old,
              ekranlar=h['ekranlar'], gorunen_dunya_Vmax=h['Vmax'], kapi_kontrol=dict(tuval_g_w_ge_Vmax_plus_40=bool(yeniG >= h['Vmax'] + KAPI), yeniG=round(yeniG, 1), gereken=h['Vmax'] + KAPI),
              orta_alan_max_piksel_farki=fark, video_var=bool(vid), video_gv_kipi=gv,
              video_maske=dict(yeniden_yapilmaz=True, not_='canli katman ortada kalir: video+maske TB.eGen kadar kaydirilir; oyun.js tabloVideo: vx = G.x + pad_dunya, vw = eski G.w (kod degisikligi E paketi uygulamasinda); G.x, G.w yeni tuvale gore' if vid else 'video yok', video_x_kayma_dunya=round(pad_w, 1), video_genislik_dunya=w_old, video_x_kayma_px_mantiksal=px) if vid else None,
              kenar_gozle=nt, yol_dis_kenar=[dict(taraf=a, tur=b, dunya_xy=c) for a, b, c in kenar], dikey_pay_dunya_1050x450=round(max(0, (1080 / (max(2520 / h['G_w'], 1080 / h['G_h']) * TABAN) - h['G_h']) / 2), 1))
    json.dump(js, open(os.path.join(d, 'genislesme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    zd = os.path.join(KOK, 'teslim', 'e_paketi'); os.makedirs(zd, exist_ok=True); zp = os.path.join(zd, (zipad or ad + '_e') + '.zip')
    tmp = {'1_onayli_resim.png': L, '2_sablon_yeni_tuval.png': sab, '2b_sablon_isaretli.png': isar, '3_yan_kirpma_referansi.png': ref}
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_STORED) as z:
        for n, im in tmp.items():
            p = os.path.join(d, '_' + n); im.save(p, optimize=False); z.write(p, n); os.remove(p)
        for n_, f_ in (ek or {}).items(): z.write(f_, n_)
        z.write(os.path.join(d, 'istem.txt'), '4_istem.txt'); z.write(os.path.join(d, 'genislesme.json'), 'genislesme.json')
    isar.resize((canvas_w // 3, Hi // 3)).save(os.path.join(d, 'sablon_onizleme.jpg'), quality=60)
    print(ad, 'yan', h['yan_dunya'], 'dunya', px, 'px; tuval', canvas_w, 'x', Hi, '; Vmax', h['Vmax'], 'yeniG', round(yeniG), 'kapi', js['kapi_kontrol']['tuval_g_w_ge_Vmax_plus_40'], 'orta_fark', fark, 'video', bool(vid), 'zip', round(os.path.getsize(zp) / 1e6, 1), 'MB')
if __name__ == '__main__':
    T = tablo(); VID = video_anahtarlari()
    for k in sys.argv[1:]: uret(T, VID, k if k.startswith('harita_') else 'harita_' + k)
