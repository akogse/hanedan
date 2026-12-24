# N288: donus haritalari icin tek istem kartlari uretir (NIHAI.md + g_hedef.json + TABLO). python araclar/n288_kart_donus.py
import json, re, subprocess
gh = json.load(open('notlar/inceleme/n277/g_hedef.json'))
nih = subprocess.run(['git', 'show', '9ed265b8:notlar/inceleme/n280/NIHAI.md'], capture_output=True, text=True, encoding='utf-8').stdout
rows = {}
for l in nih.splitlines():
    m = re.match(r'\| h\d+d \((stage\d+_donus)\) \| (.*)', l)
    if m: rows[m.group(1)] = [c.strip() for c in m.group(2).split('|')]
src = open('kaynak/oyun.js', encoding='utf-8').read()
def tablo(k):
    i = src.find(f'  harita_{k}: {{')
    return src[i:src.index('\n  },\n', i)] if i >= 0 else ''
override = {'stage4_donus': 'inceleyen N287 geri aldi: h04d SORUNLU kalir (resim kolu: 5 kirmizi)', 'stage15_donus': 'inceleyen N287 geri aldi: h15d SORUNLU kalir (3 kirmizi)'}
bekle = ['stage5_donus', 'stage8_donus', 'stage9_donus', 'stage11_donus', 'stage14_donus', 'stage16_donus']
for k in ['stage%d_donus' % i for i in range(1, 17)]:
    f = f'notlar/inceleme/tek_istem/{k}.md'
    if k in bekle:
        open(f, 'w', encoding='utf-8').write(f'# TEK ISTEM KARTI: {k}\n\nYENI RESIM BEKLIYOR: olculemez (eski TABLO verisi gecersiz; resim gelince N280 + G_hedef tekrar).\n'); continue
    r = rows.get(k, []); g = lambda i: r[i] if len(r) > i else '-'
    hk, tur, tas, vid, av, nt = g(2), g(3), g(4), g(6 - 1), g(6), g(7)
    if k in override: hk = '**SORUNLU** (' + override[k] + ')'
    d = gh.get(k, {}); ghd = d.get('G_hedef'); gm = d.get('G_max'); oran = d.get('oran')
    genis = (oran is not None and oran < 0.9) or (k in gh and ghd is None)
    yuva = 'SORUNLU' in hk
    E = 'E bagli (genis_resim)' if 'genis_resim' in tablo(k) else 'E kenar genisletme YAPILMADI: ayni istemde'
    sonuc = ('BIRLESIK TEK ISTEM: yuva duzeltme' + (' + avlu genisletme' if genis else '')) if yuva else ('YALNIZ AVLU GENISLETME' if genis else 'TEMIZ: hicbir sey gerekmez')
    if 'YAPILMADI' in E: sonuc += ' + KENAR GENISLETME (E)'
    gtxt = str(ghd) + ' (' + d['bagli'] + ')' if ghd else ('YOK (G=300 bile sigmiyor)' if k in gh else 'olculmedi (avlu yok)')
    open(f, 'w', encoding='utf-8').write(f'''# TEK ISTEM KARTI: {k} (kol C)

SAHNE OKUMASI: kart N280 sayfasi (notlar/inceleme/n280/{k}.jpg), NIHAI.md ve G_hedef olcumuyle yazildi; oyuncu gozuyle: {nt or 'bkz. NIHAI.md'}.

## SONUC: {sonuc}

## (1) Yuva
N280 nihai hukum: {hk}; duzeltme turu: {tur}; istem taslagi: {tas}.

## (2) Avlu / kale boyu
G_hedef: {gtxt}; G_max: {gm if gm else '?'}; oran: {f'{oran:.2f}' if oran else '?'}. Karar: {'AVLU GENISLETME gerekir (G_max < 0,9 x G_hedef)' if genis else 'genisletme gerekmez'}. Resim kolu notu: {av}.

## (3) Kenar genisletme
{E}.

## (4) Video
{g(5) if g(5) not in ('-', '') else 'Orta degismezse video yeniden GEREKMEZ.'}

Kaynak: n280/NIHAI.md (9ed265b8), n277/g_hedef.md (kol C: 844/1050 olcum).
''')
print('kartlar yazildi')
