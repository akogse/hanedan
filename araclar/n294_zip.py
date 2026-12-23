# N294: BIRLESIK TEK ISTEM ZIP'leri (ILK uretim): 1_sablon.png, 2_kenar_referansi.png, 3_duzeltme_isaretli.png, istem.txt (EN: once duzeltmeler, sonra kenar, en sonda FORBIDDEN).
# Girdi: notlar/inceleme/n280/istem_taslak/<harita>/ (n286_istem.py / n288_istem.py) + yesil_tasima.json + kontrol_n294_*.json. ASSERT'ler gecmezse ZIP uretilmez.
import os, sys, json, re, zipfile
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N280 = os.path.join(KOK, 'notlar', 'inceleme', 'n280'); TD = os.path.join(N280, 'istem_taslak')
PARTI = {'birlesik-1': ['stage3_donus', 'stage7_tam', 'stage7_donus', 'stage9_tam'], 'birlesik-2': ['stage14_tam', 'stage15_donus', 'stage4_donus', 'stage13_tam', 'stage13_donus']}
def hnn(k):
    m = re.match(r'stage(\d+)_(tam|donus)', k); return 'harita%02d_%s' % (int(m.group(1)), m.group(2))
EDGE_REF = "- Image 2 (2_kenar_referansi.png): crops of the left edge (left half) and the right edge (right half) of the approved illustration at full resolution: use them as the reference for texture, colour, brush style and detail when you extend the margins in the extension job.\n"
def duz(k):
    s = open(os.path.join(TD, k, 'istem.txt'), encoding='utf-8').read()
    s = s.replace('outside the three jobs', 'outside the jobs').replace('Image 1/2', 'Image 1/3').replace('2_isaretli.png', '3_duzeltme_isaretli.png').replace('Image 2', 'Image 3').replace('x2*', 'x3*').replace('y2*', 'y3*')
    # Image 3 madde: Image 2 (kenar referansi) maddesini Image 1 ile Image 3 arasina koy
    i = s.index('- Image 3 (3_duzeltme_isaretli.png'); s = s[:i] + EDGE_REF + s[i:]
    # kenar notlari
    pe = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', k, 'prompt_en.txt'); ek = ''
    if os.path.exists(pe):
        m = re.search(r'- Edge specifics for this map: (.*)', open(pe, encoding='utf-8').read())
        if m: ek = ' Edge specifics for this map: ' + m.group(1).strip()
    s = re.sub(r'(EXTEND THE FRAME:.*?no mirrored or repeated copies\.)', lambda m: m.group(1) + ek, s, count=1, flags=re.S)
    # siralama: duzeltmeler -> kenar -> FORBIDDEN: sablonda zaten; koordinatlar Image 3'te
    assert 'FORBIDDEN' in s and s.index('FORBIDDEN') > s.index('EXTEND THE FRAME') and 'Image 2 (2_isaretli' not in s and s.rstrip().endswith('.png')
    return s
def main():
    kont = {}
    for f in os.listdir(N280):
        if f.startswith('kontrol_n294_') and f.endswith('.json'): kont.update(json.load(open(os.path.join(N280, f))))
    kok = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'e_sablon_kok.json'), encoding='utf-8')) if os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'e_sablon_kok.json')) else None
    kul = os.path.join(KOK, 'teslim', 'e_paketi_v2', 'kullanici'); os.makedirs(kul, exist_ok=True); sira = 40
    for parti, keys in PARTI.items():
        zp = os.path.join(KOK, 'teslim', 'e_paketi_v2', 'E_%s.zip' % parti); files = []; yaz = True
        for k in keys:
            sira += 1; d = os.path.join(TD, k); ud = os.path.join(kul, '%02d_%s_birlesik' % (sira, hnn(k))); os.makedirs(ud, exist_ok=True)
            sab = Image.open(os.path.join(d, '1_sablon.png')); ker = Image.open(os.path.join(d, '2_kenar_referansi.png')); isr = Image.open(os.path.join(d, '2_isaretli.png'))
            assert sab.size == (1536, 1024) and isr.size == (1536, 1024), (k, sab.size, isr.size)
            c = kont.get(k); assert c is None or (not c['sonra']['menzil_disi'] and c['sonra']['n'] >= 9), (k, 'kontrol', c and c['sonra'])
            if kok is not None:
                kk = [x for x in (kok if isinstance(kok, list) else kok.get('satirlar', kok.get('rows', []))) if isinstance(x, dict) and x.get('harita') == k]
                if kk: assert kk[0].get('durum', kk[0].get('sonuc', 'OK')) in ('OK', 'ATLA', 'ok'), (k, kk[0])
            sab.save(os.path.join(ud, '1_sablon.png')); ker.save(os.path.join(ud, '2_kenar_referansi.png')); isr.save(os.path.join(ud, '3_duzeltme_isaretli.png')); open(os.path.join(ud, 'istem.txt'), 'w', encoding='utf-8').write(duz(k))
            for n in ('1_sablon.png', '2_kenar_referansi.png', '3_duzeltme_isaretli.png', 'istem.txt'): files.append((os.path.join(ud, n), '%02d_%s/%s' % (sira, hnn(k), n)))
            print(k, 'tamam', 'once->sonra', c and (c['once']['yol_ge1'], c['sonra']['yol_ge1']), flush=True)
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for src, arc in files: z.write(src, arc)
        print('ZIP', zp, os.path.getsize(zp)); 
if __name__ == '__main__': main()
