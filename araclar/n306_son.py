# N306: kol C n303_kontrol.py ciktisini tek-harita klasorune kontrol_raporu.md olarak koyar ve ZIP'i yeniden yazar.
# Kullanim: python -X utf8 -E araclar/n306_son.py h09t [h07t ...]   (yuvalar: t270 TABLO + N280/N300 tasimalari)
import os, sys, re, json, subprocess, zipfile, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); SP = os.path.dirname(KO); T270 = os.path.join(SP, 't270'); TEK = os.path.join(KO, 'teslim', 'tek')
sys.path.insert(0, os.path.join(T270, 'araclar')); import harita_denetim as HD
N280 = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n280', 'yesil_tasima.json'), encoding='utf-8')); N300 = json.load(open(os.path.join(SP, 'yd', 'yesil_n300.json')))
for h in sys.argv[1:]:
    m = re.match(r'h(\d+)([td])', h); key = 'stage%d_%s' % (int(m.group(1)), 'tam' if m.group(2) == 't' else 'donus'); sp = [tuple(s) for s in HD.veri()['harita_' + key]['spots']]
    for t in N280.get(key, {}).get('tasi', []): sp[t['yuva'] - 1] = tuple(t['yeni'])
    rm = set(); mv = N300.get(key, {}).get('tasi', [])
    for t in mv:
        if t['yeni'] is None: rm.add(t['yuva'] - 1)
        else: sp[t['yuva'] - 1] = tuple(t['yeni'])
    sp = [s for i, s in enumerate(sp) if i not in rm]; yf = os.path.join(tempfile.gettempdir(), 'n306_yuva_%s.json' % h); json.dump([list(s) for s in sp], open(yf, 'w'))
    d = os.path.join(TEK, h); rap = os.path.join(d, 'kontrol_raporu.md')
    r = subprocess.run([sys.executable, '-X', 'utf8', '-E', os.path.join(T270, 'araclar', 'n303_kontrol.py'), h, '--paket', d, '--yuva', yf, '--rapor', rap] + (['--bot'] + os.environ['BOT'].split() if os.environ.get('BOT') and h in os.environ.get('BOTH', '').split() else []), cwd=T270, capture_output=True, text=True, timeout=900)
    print(h, 'cikis', r.returncode); print((r.stdout + r.stderr)[-1800:])
    if os.path.exists(rap):
        try:
            _n = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n306', 'istisna_notlari.json'), encoding='utf-8')).get(h)
            if _n: open(rap, 'a', encoding='utf-8').write('\n## Istisna / gerekce notlari (N309)\n- Madde 1 (kol C n303 --bot, kol B son yerlesim botu): %s. Kural: 3 tohum normal + yer sizintisi 0 + kale >=%%70.\n- ZIP yalniz ChatGPT girdileri (png/jpg + istem.txt); bu rapor ZIP disinda.\n' % _n)
        except Exception as _e: print('not eklenemedi', _e)
        z = zipfile.ZipFile(os.path.join(TEK, h + '.zip'), 'w', zipfile.ZIP_DEFLATED)
        for f in sorted(os.listdir(d)):
            if f.lower().endswith(('.png', '.jpg', '.jpeg')) or f == 'istem.txt': z.write(os.path.join(d, f), h + '/' + f)
        z.close()
