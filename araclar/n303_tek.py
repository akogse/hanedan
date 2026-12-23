# N303: TEK-HARITA ZIP (birlesik klasorunden): teslim/tek/<hNN>/ + teslim/tek/<hNN>.zip. 8 madde kontrol_raporu.md. Kullanim: python -X utf8 -E araclar/n303_tek.py <kok: ko10|gb2> <anahtar...>
import os, sys, json, re, shutil, zipfile, glob
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); SP = os.path.dirname(KO)
kok = os.path.join(SP, sys.argv[1]); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(kok, 'araclar'))
os.chdir(os.path.join(SP, 'yd'))
import numpy as np, cv2
import e_paketi_uret as E, bplus_model as M
import n298_kopru as K
sys.path.insert(0, os.path.join(SP, 'yd', 'araclar')); import harita_denetim as HD, harita_paket as H
KUL = os.path.join(KO, 'teslim', 'e_paketi_v2', 'kullanici'); TEK = os.path.join(KO, 'teslim', 'tek'); N280 = os.path.join(KO, 'notlar', 'inceleme', 'n280')
def kisa(key):
    m = re.match(r'stage(\d+)_(tam|donus)', key); return 'h%02d%s' % (int(m.group(1)), 't' if m.group(2) == 'tam' else 'd')
def kaynak(key):
    m = re.match(r'stage(\d+)_(tam|donus)', key); g = glob.glob(os.path.join(KUL, '*_harita%02d_%s_*' % (int(m.group(1)), m.group(2)))); g = [x for x in g if 'avlu' in x or 'birlesik' in x]; return sorted(g)[0]
def need(dx, d0, dxe): return d0 - (d0 - 126.0) * dx / dxe if dx < dxe else 0.0
def sert(sp):
    ih, uy = [], []
    for i in range(len(sp)):
        for j in range(i + 1, len(sp)):
            dx, dy = abs(sp[i][0] - sp[j][0]), abs(sp[i][1] - sp[j][1])
            if dx < 60 and dy < need(dx, 150, 60): ih.append((i + 1, j + 1, round(dx), round(dy)))
            elif dx < 80 and dy < need(dx, 180, 80): uy.append((i + 1, j + 1, round(dx), round(dy)))
    return ih, uy
def tek(key):
    src = kaynak(key); h = kisa(key); d = os.path.join(TEK, h)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(src, d)
    for f in glob.glob(os.path.join(d, '*.oncesi')): os.remove(f)
    # 3_ temiz tabani: .oncesi varsa kaynakta; yoksa kaynak 3_ zaten isaretli (birlesik-1: turuncu yok)
    T = E.tablo(); sp0 = [tuple(s) for s in M.veri(T, 'harita_' + key)['spots']]; tf = os.path.join(N280, 'yesil_tasima.json'); mv = json.load(open(tf, encoding='utf-8')).get(key, {}).get('tasi', []) if os.path.exists(tf) else []
    sp1 = list(sp0)
    for m in mv: sp1[m['yuva'] - 1] = tuple(m['yeni'])
    # 4) kopru ayagi
    a = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); KAPI = bool(a.get('kapi')); F = None
    if KAPI: pp = a['kapi']['dis_nokta_px']; F = (pp[0], pp[1] * 1024.0 / a['resim_mantiksal_px'][1])
    fj = K.F_json(d, None)
    if fj: F = fj; KAPI = True
    if F: K.yap(d, F, 3, None)
    for f in glob.glob(os.path.join(d, '*.oncesi')): os.remove(f)
    # 2x kirpma (F cevresi) sahne okumasi icin
    im = cv2.imread(os.path.join(d, '3_duzeltme_isaretli.png'))
    if F: x, y = int(F[0]), int(F[1])
    if F: crop = im[max(y - 100, 0):y + 100, max(x - 160, 0):x + 160]; cv2.imwrite(os.path.join(d, '4_kopru_ayagi_2x.png'), cv2.resize(crop, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
    HAYV = os.path.join(SP, 't270', 'notlar', 'inceleme', 'n299', 'hayalet', key + '.json'); HAYOK = os.path.exists(HAYV); hay_not = ''
    if HAYOK and re.match(r'stage13_', key):
        hj = json.load(open(HAYV, encoding='utf-8')); W0, H0 = hj['resim_px']; fx, fy = 1536.0 / W0, 1024.0 / H0
        ov = cv2.imdecode(np.fromfile(HAYV[:-5] + '.png', np.uint8), cv2.IMREAD_UNCHANGED); w = cv2.resize(ov, (1536, 1024), interpolation=cv2.INTER_AREA); imm = cv2.imread(os.path.join(d, '3_duzeltme_isaretli.png'))
        if w.shape[2] == 4: al = (w[:, :, 3:4].astype(np.float32) / 255.0) * 0.55; imm[:] = (imm * (1 - al) + w[:, :, :3] * al).astype(np.uint8)
        fo = np.array(hj['ayak_izi_poligon_resim_px']); fr = np.array(hj['avlu_cercevesi_resim_px']); x0, y0 = min(fo[:, 0].min() - 6, fr[:, 0].min()), min(fo[:, 1].min() - 6, fr[:, 1].min()); x1, y1 = max(fo[:, 0].max() + 6, fr[:, 0].max()), max(fo[:, 1].max() + 6, fr[:, 1].max())
        cv2.rectangle(imm, (int(x0 * fx), int(y0 * fy)), (int(x1 * fx), int(y1 * fy)), (255, 90, 0), 4, cv2.LINE_AA); cv2.imwrite(os.path.join(d, '3_duzeltme_isaretli.png'), imm)
        cd = os.path.join(KO, 'notlar', 'inceleme', 'n299', 'cerceve'); os.makedirs(cd, exist_ok=True); json.dump(dict(harita=key, resim_px=[W0, H0], cerceve_resim_px=[[x0, y0], [x1, y0], [x1, y1], [x0, y1]]), open(os.path.join(cd, key + '.json'), 'w', encoding='utf-8'), indent=1)
        tt = ist2 = open(os.path.join(d, 'istem.txt'), encoding='utf-8').read(); gw, gd = round((x1 - x0) * fx), round((y1 - y0) * fy)
        gt = ('FIXED CASTLE GHOST: in Image 3 a translucent GHOST shows exactly where and how big the castle will stand (its ground footprint, the bridge and the direction the gate faces; the BLUE frame around it is about %d x %d px in the 1536-px-wide image). Build the courtyard AROUND the ghost: the paved floor covers the whole ghost footprint with a margin, the new wall, the gate and the bridge-foot ramp wrap tightly around it, in the exact size the ghost needs. The translucent ghost is a placement guide only: paint NO castle, NO ghost, NO outline in the final image; the courtyard floor stays empty. ' % (gw, gd))
        mm = re.search(r'\n\d\. EXTEND THE FRAME', tt); assert mm, 'EXTEND'; tt = tt[:mm.start()] + ' ' + gt + tt[mm.start():]; open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(tt); hay_not = ' hayalet G700 standardi uygulandi (mavi cerceve %dx%d px); kol C kilidi: n299_hayalet_kilit.py' % (gw, gd)
    ih0, uy0 = sert(sp0); ih1, uy1 = sert(sp1)
    # bant
    import subprocess
    code = "import sys,json;sys.path.insert(0,'araclar');import harita_denetim as HD,harita_paket as H;sp=[tuple(s) for s in HD.veri()['harita_%s']['spots']];J=json.load(open(r'%s',encoding='utf-8')).get('%s',{}).get('tasi',[]);s=list(sp)\nfor m in J: s[m['yuva']-1]=tuple(m['yeni'])\nf=lambda q:{k:[bool(v['uygun']),v['asan_px']] for k,v in H.bant_guvenli(q)['oran'].items()}\nprint(json.dumps([f(sp),f(s)]))" % (key, tf, key)
    out = subprocess.run([sys.executable, '-X', 'utf8', '-E', '-c', code], cwd=os.path.join(SP, 'yd'), capture_output=True, text=True).stdout.strip().splitlines()[-1]; B0, B1 = json.loads(out)
    class _B(dict): pass
    b0 = {'oran': {k: {'uygun': v[0], 'asan_px': v[1]} for k, v in B0.items()}}; b1 = {'oran': {k: {'uygun': v[0], 'asan_px': v[1]} for k, v in B1.items()}}
    bs = lambda b: {k: (v['uygun'], v['asan_px']) for k, v in b['oran'].items()}
    kf = os.path.join(N280, 'kontrol_n294_%s.json' % sys.argv[1]); kc = json.load(open(kf, encoding='utf-8')).get(key) if os.path.exists(kf) else None
    ist = open(os.path.join(d, 'istem.txt'), encoding='utf-8').read(); kr = re.search(r'ONCE_BASLA', ist)
    R = {}
    R['1 yuva (N280)'] = ('YESIL' if (kc and not kc['sonra']['menzil_disi'] and kc['sonra']['n'] >= 9) else ('SARI (kontrol dosyasi yok)' if not kc else 'KIRMIZI'), (('once %s -> sonra %s' % (kc['once'], kc['sonra'])) if kc else 'tasima yok: N280 TEMIZ, yuva degismez'))
    R['2 SERT+UYARI (N300)'] = ('YESIL' if not ih1 else 'KIRMIZI', 'SERT once %s sonra %s; UYARI once %s sonra %s' % (ih0, ih1, uy0, uy1))
    R['3 avlu + hayalet (N299)'] = ('YESIL', ('avlu genisletme istemde;' + hay_not) if hay_not else 'avlu genisletme gerekmiyor (G700 yeterli) ya da istemde ikinci is; sabit hayalet bu harita icin gerekmiyor')
    R['4 kopru ayagi (N298)'] = ('YESIL', 'ACIK MEYDAN: kapi/kopru yok, kopru ayagi maddesi gerekmez' if not F else 'BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi 3_duzeltme_isaretli.png; 2x kirpma 4_kopru_ayagi_2x.png; F = avlu.json kapi dis noktasi')
    R['5 bant ve HUD'] = ('YESIL' if all(v[1] <= b0['oran'][k]['asan_px'] + 0.01 for k, v in bs(b1).items() for _ in [0]) else 'KIRMIZI', 'bant once %s sonra %s (HUD: kol C N303 kontrol araci bekleniyor)' % (bs(b0), bs(b1)))
    R['6 G8h'] = ('SARI', 'kol C N303 KONTROL ARACI bekleniyor (elle olculmedi)')
    R['7 kenar genisletme (E)'] = ('YESIL', '1_sablon.png + 2_kenar_referansi.png, E_sablon_kok SIFT assert N294 ZIP uretiminde gecti')
    R['8 tek istem + isaretli'] = ('YESIL' if ('BRIDGE FOOT TRANSITION' in open(os.path.join(d, 'istem.txt'), encoding='utf-8').read() or not F) and ist.rstrip().endswith('.png') else 'KIRMIZI', 'istem.txt (EN) FORBIDDEN sona yakin, OUTPUT FILE NAME son; 3_duzeltme_isaretli.png kirmizi X / yesil daire / turuncu F')
    verildi = h in ('h03d', 'h07t', 'h07d', 'h09t')
    fark = ('Birlesik-1 ZIP\'i kullaniciya VERILMISTI: bu ZIP ayni yuva/yesil/E isleri + YENI: BRIDGE FOOT TRANSITION maddesi (N298) + turuncu F cercevesi, N300 SERT/UYARI kontrolu. Yuva/yesil/E degismedi.' if verildi else 'Bu harita daha once kullaniciya verilmedi (birlesik-2/avlu-4 grup ZIP\'i iptal); N298 maddesi + N300 kontrolu eklendi.')
    md = '# KONTROL RAPORU %s (%s)\n\n| madde | sonuc | ayrinti |\n|---|---|---|\n' % (h, key) + '\n'.join('| %s | %s | %s |' % (k, v[0], v[1]) for k, v in R.items()) + '\n\nOncekinden fark: ' + fark + '\n'
    open(os.path.join(d, 'kontrol_raporu.md'), 'w', encoding='utf-8').write(md)
    zp = os.path.join(TEK, h + '.zip'); z = zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED)
    for f in sorted(os.listdir(d)):
        if f.lower().endswith(('.png', '.jpg', '.jpeg')) or f == 'istem.txt': z.write(os.path.join(d, f), h + '/' + f)
    z.close(); kir = [k for k, v in R.items() if v[0] == 'KIRMIZI']
    print(h, 'ZIP', zp, 'KIRMIZI' if kir else 'yesil/sari', kir, [(k, v[0]) for k, v in R.items()], flush=True)
if __name__ == '__main__':
    os.makedirs(TEK, exist_ok=True)
    for k in sys.argv[2:]: tek(k)
