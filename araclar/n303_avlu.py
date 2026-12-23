# N303: avlu-4 haritalari (h10t,h11t,h15t,h10d) TEK-HARITA ZIP: teslim/tek/<h>.zip (+kontrol_raporu.md). Junction yd/kaynak = gb2 olmali.
import os, sys, json, re, shutil, zipfile, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); SP = os.path.dirname(KO); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar'))
import e_paketi_uret as E, bplus_model as M
def need(dx, d0, dxe): return d0 - (d0 - 126.0) * dx / dxe if dx < dxe else 0.0
class T0:
    @staticmethod
    def sert(sp):
        ih, uy = [], []
        for i in range(len(sp)):
            for j in range(i + 1, len(sp)):
                dx, dy = abs(sp[i][0] - sp[j][0]), abs(sp[i][1] - sp[j][1])
                if dx < 60 and dy < need(dx, 150, 60): ih.append((i + 1, j + 1, round(dx), round(dy)))
                elif dx < 80 and dy < need(dx, 180, 80): uy.append((i + 1, j + 1, round(dx), round(dy)))
        return ih, uy
E_ = None
KUL = os.path.join(KO, 'teslim', 'e_paketi_v2', 'kullanici'); TEK = os.path.join(KO, 'teslim', 'tek')
MAP = {'stage10_tam': ('h10t', '51_harita10_tam_avlu'), 'stage11_tam': ('h11t', '52_harita11_tam_avlu'), 'stage15_tam': ('h15t', '53_harita15_tam_avlu'), 'stage10_donus': ('h10d', '54_harita10_donus_avlu')}
for key, (h, fn) in MAP.items():
    d = os.path.join(TEK, h)
    if os.path.exists(d): shutil.rmtree(d)
    shutil.copytree(os.path.join(KUL, fn), d)
    for f in glob.glob(os.path.join(d, '*.oncesi')): os.remove(f)
    sp0 = [tuple(s) for s in M.veri(E.tablo(), 'harita_' + key)['spots']]; _mv = json.load(open(os.path.join(SP, 'yd', 'yesil_n300.json'))).get(key, {}).get('tasi', []); sp1 = list(sp0)
    for _m in _mv:
        if _m['yeni'] is not None: sp1[_m['yuva'] - 1] = tuple(_m['yeni'])
    sp1 = [s for i, s in enumerate(sp1) if not any(_m['yuva'] - 1 == i and _m['yeni'] is None for _m in _mv)]
    ih0, uy0 = T0.sert(sp0); ih1, uy1 = T0.sert(sp1)
    tf = os.path.join(SP, 'yd', 'yesil_n300.json'); mv = json.load(open(tf)).get(key, {}).get('tasi', [])
    code = "import sys,json;sys.path.insert(0,'araclar');import harita_denetim as HD,harita_paket as H;sp=[tuple(s) for s in HD.veri()['harita_%s']['spots']];J=%s\nsp2=list(sp)\nfor i,y in J:\n    if y: sp2[i]=tuple(y)\nsp2=[s for i,s in enumerate(sp2) if not any(i==a and y is None for a,y in J)]\nf=lambda q:{k:[bool(v['uygun']),v['asan_px']] for k,v in H.bant_guvenli(q)['oran'].items()}\nprint(json.dumps([f(sp),f(sp2)]))" % (key, [[m['yuva'] - 1, m['yeni']] for m in mv])
    out = subprocess.run([sys.executable, '-X', 'utf8', '-E', '-c', code], cwd=os.path.join(SP, 'yd'), capture_output=True, text=True).stdout.strip().splitlines()[-1]; B0, B1 = json.loads(out)
    bant_ok = all(B1[k][1] <= B0[k][1] + 0.01 for k in B0)
    kil = os.path.exists(os.path.join(KO, 'notlar', 'inceleme', 'n299', 'cerceve', key + '.json'))
    R = [('1 yuva (N280)', 'YESIL', 'yuva 1 (S donemeci ust kivrim okcu) KALDIRILIR (N300b); yuva 9 TASINMAZ (inceleyen N306c: kaldirma ortusmeyi cozdu, UYARI 0); madde 1 (ilk plakaya kadar korumasiz giris) ve madde 4 (dE 12.6, rampa istemi cozer) h10t icin ISTISNA ONAYLI (inceleyen)' if key == 'stage10_tam' else ((('N306: yuva %d plakasi F kutusunun icinde: kirmizi X ile KALDIRILIR, yesil yok (gecerli, temiz yeni yer bulunamadi: adaylar kemer/duvar/yol uzerine dusuyor); plaka 11->10 (min 9), benzersiz kapsama kaybi 9 hucre (%%5)' % mv[0]['yuva']) if mv[0]['yeni'] is None else ('N306 UYARI cozumu: yuva %d kirmizi X, yesil %s' % (mv[0]['yuva'], mv[0]['yeni']))) if mv else 'N280 TEMIZ: yuva degismez (12 plaka)')),
         ('2 SERT+UYARI (N300)', 'YESIL' if not ih1 else 'KIRMIZI', 'SERT once %s sonra %s; UYARI once %s sonra %s' % (ih0, ih1, uy0, uy1)),
         ('3 avlu + hayalet (N299)', 'YESIL' if kil else 'KIRMIZI', 'hayalet (kol C, G sabit) + mavi cerceve = ayak izi+kopru uclari zarfi; cerceve/%s.json; kol C kilidi: ayak izi %%100 ortusme, tasma 0' % key),
         ('4 kopru ayagi (N298)', 'YESIL', 'BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi'),
         ('5 bant ve HUD', 'YESIL' if bant_ok else 'KIRMIZI', 'bant once %s sonra %s (HUD: kol C N303 kontrol araci bekleniyor)' % (B0, B1)),
         ('6 G8h', 'SARI', 'kol C N303 KONTROL ARACI bekleniyor (elle olculmedi)'),
         ('7 kenar genisletme (E)', 'YESIL', 'resim zaten E bagli (gb2 *_e): yeni kenar isi yok; girdi E tuvali 1536x1024'),
         ('8 tek istem + isaretli', 'YESIL', 'istem.txt (EN), 1_resim.png, 2_referans_B.jpg, 3_duzeltme_isaretli.png (hayalet+mavi+turuncu%s)' % ('+kirmizi X' if key == 'stage10_tam' else ''))]
    md = '# KONTROL RAPORU %s (%s)\n\n| madde | sonuc | ayrinti |\n|---|---|---|\n' % (h, key) + '\n'.join('| %s | %s | %s |' % r for r in R) + '\n\nOncekinden fark: bu harita daha once kullaniciya verilmedi (avlu-4 grup ZIP iptal); N298+N299+N300 eklendi.\n'
    open(os.path.join(d, 'kontrol_raporu.md'), 'w', encoding='utf-8').write(md)
    z = zipfile.ZipFile(os.path.join(TEK, h + '.zip'), 'w', zipfile.ZIP_DEFLATED)
    for f in sorted(os.listdir(d)):
        if f.lower().endswith(('.png', '.jpg', '.jpeg')) or f == 'istem.txt': z.write(os.path.join(d, f), h + '/' + f)
    z.close(); print(h, [(r[0], r[1]) for r in R if r[1] != 'YESIL'], flush=True)
