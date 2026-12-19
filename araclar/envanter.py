# N98-A: kaynaktan ekran envanteri. Her çizim yapan yöntem bir satır; geçit durumu ihlaller.json'dan gelir.
# Kullanım: python araclar/envanter.py  → notlar/inceleme/envanter.md
import re, os, json, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read().split('\n')
SAY = {'F()': re.compile(r'(?<![\w.$])(F|Xt)\('), 'menuDugme': re.compile(r'(?<!function )menuDugme\('), 'yazi': re.compile(r'\.add\.text\('),
       'kod_cizim': re.compile(r'\.add\.(graphics|rectangle|circle|ellipse|triangle|line|star|polygon)\(')}
# yöntem -> kalite_gecidi.py durum adları
DURUM = {'takvimAc': ['takvim'], 'heroPanel': ['kahraman'], 'cantaPanel': ['canta'], 'sanSalonu': ['emanet', 'run', 'ustalik', 'basarim'], 'magaza': ['magaza_hazine', 'magaza_ayricalik'],
         'etkinlikler': ['etkinlik', 'etkinlik_talim'], 'settings': ['ayarlar'], 'tacAgaci': ['tac_agaci'], 'stagePanel': ['brifing_1', 'brifing_5', 'brifing_16', 'brifing_32'],
         'vakayiname': ['vakayiname'], 'openPause': ['duraklat'], 'newEnemyCard': ['yeni_dusman'], 'raporPanel': ['zafer'], 'sonucKahraman': ['zafer', 'yenilgi'], 'endSequence': ['zafer', 'yenilgi']}
sonuc = {}
for f in glob.glob(os.path.join(KOK, 'notlar', 'inceleme', 'gecit', '*_*x*', 'ihlaller.json')):
    boy = os.path.basename(os.path.dirname(f))
    for ad, v in json.load(open(f, encoding='utf-8')).items():
        sonuc.setdefault(ad, {})[boy] = len(v.get('ihlal', [])) if 'ihlal' in v else 'açılmadı'
kayit, sinif, ad, bas = [], '-', None, 0
def bitir(son):
    if not ad: return
    g = '\n'.join(L[bas:son])
    n = {k: len(r.findall(g)) for k, r in SAY.items()}
    if any(n.values()): kayit.append((sinif, ad, bas + 1, n))
for i, l in enumerate(L):
    s = l.rstrip('\r')
    mc = re.match(r'class (\w+) extends (?:Phaser\.)?(\w+)', s)
    mm = re.match(r'  (?:async )?(?:static )?(\w+)\([^)]*\)\s*\{', s)
    mf = re.match(r'(?:async )?function (\w+)\(', s)
    if mc or mm or mf:
        bitir(i)
        if mc: sinif, ad = mc.group(1), None
        elif mm and mm.group(1) not in ('if', 'for', 'while', 'switch'): ad, bas = mm.group(1), i
        elif mf: sinif, ad, bas = '(işlev)', mf.group(1), i
bitir(len(L))
boylar = sorted({b for v in sonuc.values() for b in v})
o = ['# N98 envanteri (betikle üretilir: araclar/envanter.py)', '',
     f'Çizim yapan yöntem: {len(kayit)}. Geçit durumu: sayı = otomatik ihlal; "denetlenmedi" = geçitte henüz durum yok (GEÇİT TEMİZ DEĞİL).', '',
     '| sınıf | yöntem | satır | F() | menuDugme | yazı | kod çizimi | ' + ' | '.join(boylar) + ' |', '|' + '---|' * (7 + len(boylar))]
yok = 0
for c, a, n, k in kayit:
    hucre = []
    for b in boylar:
        v = [sonuc.get(d, {}).get(b) for d in DURUM.get(a, [])]
        v = [x for x in v if x is not None]
        hucre.append('denetlenmedi' if not v else ('açılmadı' if 'açılmadı' in v else ('temiz' if not sum(v) else str(sum(v)))))
    yok += all(h == 'denetlenmedi' for h in hucre)
    o.append(f"| {c} | {a} | {n} | {k['F()']} | {k['menuDugme']} | {k['yazi']} | {k['kod_cizim']} | " + ' | '.join(hucre) + ' |')
o.insert(3, f'Denetlenmeyen satır: {yok}.')
open(os.path.join(KOK, 'notlar', 'inceleme', 'envanter.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print(len(kayit), 'satır,', yok, 'denetlenmedi')
