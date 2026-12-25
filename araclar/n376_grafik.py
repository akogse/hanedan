"""n376_uzun.py çıktısından (ornek.jsonl) bellek + kare süresi grafiği (PNG, headless Chrome ile SVG) ve özet tablolar.
Kullanım: python -X utf8 araclar/n376_grafik.py <ornek.jsonl> <cikti_klasoru>"""
import json, os, sys
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
S = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
O = [s for s in S if s['tip'] in ('ornek', 'taban')]
T = [s for s in S if s['tip'] == 'taban']
W, H, SOL, SAG = 1400, 230, 70, 20
tmax = max(s['t'] for s in S) / 60 or 1
RENK = ['#2a78d6', '#eb6834', '#1baa7a', '#8a5cd6']

def x(t): return SOL + (t / 60) / tmax * (W - SOL - SAG)

def panel(baslik, seriler, birim):
    hep = [v for _, pts in seriler for _, v in pts if v is not None]
    if not hep: return ''
    ust = max(hep) * 1.08 or 1
    y = lambda v: H - 28 - v / ust * (H - 62)
    g = [f'<svg width="{W}" height="{H}" style="display:block;background:#fff;font:12px sans-serif">', f'<text x="{SOL}" y="16" font-size="14" font-weight="bold" fill="#222">{baslik}</text>']
    for i in range(5):
        v = ust * i / 4
        g.append(f'<line x1="{SOL}" x2="{W-SAG}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e4e4e4"/><text x="{SOL-6}" y="{y(v)+4:.1f}" text-anchor="end" fill="#555">{v:.0f}</text>')
    for m in range(0, int(tmax) + 1, max(1, int(tmax // 12) or 1)):
        g.append(f'<text x="{x(m*60):.1f}" y="{H-10}" text-anchor="middle" fill="#555">{m} dk</text>')
    faz = None
    for s in O:
        if s['faz'] != faz:
            faz = s['faz']; g.append(f'<line x1="{x(s["t"]):.1f}" x2="{x(s["t"]):.1f}" y1="30" y2="{H-28}" stroke="#999" stroke-dasharray="4 3"/><text x="{x(s["t"])+3:.1f}" y="32" fill="#777">{faz}</text>')
    lx = SOL + 420
    for i, (ad, pts) in enumerate(seriler):
        pts = [(t, v) for t, v in pts if v is not None]
        if not pts: continue
        g.append(f'<polyline fill="none" stroke="{RENK[i]}" stroke-width="1.6" points="' + ' '.join(f'{x(t):.1f},{y(v):.1f}' for t, v in pts) + '"/>')
        g.append(f'<rect x="{lx}" y="7" width="12" height="10" fill="{RENK[i]}"/><text x="{lx+16}" y="16" fill="#222">{ad} ({birim})</text>'); lx += 40 + 8 * len(ad) + 30
    return ''.join(g) + '</svg>'

sr = lambda k, l=O: [(s['t'], (s.get('surec') or {}).get(k, [None])[0]) for s in l]
al = lambda k, l=O: [(s['t'], s.get(k)) for s in l]
kr = lambda a, k: [(s['t'], (s.get(a) or {}).get(k)) for s in O]
paneller = {
    'bellek': [panel('Süreç özel belleği (tüm örnekler)', [('renderer', sr('renderer')), ('gpu', sr('gpu')), ('tarayıcı', sr('tarayici'))], 'MB'),
               panel('Haritaya dönüş tabanı (zorla GC sonrası): sızıntı eğrisi', [('renderer', sr('renderer', T)), ('gpu', sr('gpu', T)), ('JS heap', al('heap', T)), ('doku', al('tex_mb', T))], 'MB'),
               panel('JS heap ve doku belleği (tüm örnekler)', [('JS heap', al('heap')), ('doku', al('tex_mb'))], 'MB'),
               panel('Tabanda oyun nesne sayıları', [('nesne', al('nesne', T)), ('tween', al('tween', T)), ('sahne+oyun dinleyici', [(s['t'], s['dinleyici'] + s['oyunOlay'] + s['olcekOlay']) for s in T]), ('ses', al('ses', T))], 'adet'),
               panel('Tabanda doku / DOM sayıları', [('doku adedi', al('tex_n', T)), ('DOM düğümü', al('nodes', T)), ('JS olay dinleyici', al('jsdin', T))], 'adet')],
    'kare': [panel('Kare aralığı (her örnek penceresi)', [('ortalama', kr('kare', 'ort')), ('p99', kr('kare', 'p99'))], 'ms'),
             panel('En uzun kare', [('en uzun', kr('kare', 'max'))], 'ms'),
             panel('Oyun adımı CPU süresi (update + çizim komutları)', [('ortalama', kr('adim', 'ort')), ('p99', kr('adim', 'p99'))], 'ms'),
             panel('GPU süreci kullanımı', [('GPU motoru', al('gpu_kul'))], '%'),
             panel('Sistem RAM kullanımı', [('sistem', al('sis'))], '%')],
}
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True)
    pg = b.new_page(viewport={'width': W, 'height': 600})
    for ad, pl in paneller.items():
        pg.set_content('<body style="margin:0">' + ''.join(pl) + '</body>')
        pg.screenshot(path=os.path.join(OUT, ad + '.png'), full_page=True)
    b.close()

# ---- özet
def topla(l):
    n = sum(s['kare']['n'] for s in l if s.get('kare'))
    if not n: return None
    return dict(n=n, ort=sum(s['kare']['ort'] * s['kare']['n'] for s in l if s.get('kare')) / n, p99=max(s['kare']['p99'] for s in l if s.get('kare')),
                mx=max(s['kare']['max'] for s in l if s.get('kare')), u33=sum(s['kare']['u33'] for s in l if s.get('kare')), u100=sum(s['kare']['u100'] for s in l if s.get('kare')),
                adim=sum(s['adim']['ort'] * s['adim']['n'] for s in l if s.get('adim')) / max(1, sum(s['adim']['n'] for s in l if s.get('adim'))),
                adim99=max((s['adim']['p99'] for s in l if s.get('adim')), default=0), dusman=max(((s.get('savas') or {}).get('dusman') or 0) for s in l))
sat = []
for s in O:  # ardışık aynı (faz, bölüm, tur) dilimleri
    k = (s['faz'], s['bolum'], s['tur'])
    if not sat or sat[-1][0] != k: sat.append((k, []))
    sat[-1][1].append(s)
print('| faz | bölüm | tur | kare ort | en kötü pencere p99 | en uzun | >33 ms | >100 ms | adım CPU ort/p99 | en çok düşman | taban heap | taban renderer | taban doku |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for (faz, bl, tur), l in sat:
    a = topla(l); tb = [s for s in l if s['tip'] == 'taban']
    if not a or faz in ('gecis', 'menu'): continue
    tb = tb[-1] if tb else {}
    print(f"| {faz} | {bl} | {tur} | {a['ort']:.2f} | {a['p99']:.1f} | {a['mx']:.0f} | {a['u33']} | {a['u100']} | {a['adim']:.2f}/{a['adim99']:.1f} | {a['dusman']} | {tb.get('heap','-')} | {(tb.get('surec') or {}).get('renderer',['-'])[0]} | {tb.get('tex_mb','-')} |")
print('\nGEÇİŞ TABANLARI (her 5 turda bir)')
print('| geçiş | heap | renderer | gpu | doku MB | doku adet | nesne | tween | dinleyici sahne/oyun/ölçek | DOM | ses |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for s in [s for s in T if s['faz'] == 'gecis']:
    if s['tur'] % 5 == 0 or s['tur'] == 1:
        r = s['surec']; print(f"| {s['tur']} | {s['heap']} | {r.get('renderer',[0])[0]} | {r.get('gpu',[0])[0]} | {s['tex_mb']} | {s['tex_n']} | {s['nesne']} | {s['tween']} | {s['dinleyici']}/{s['oyunOlay']}/{s['olcekOlay']} | {s['nodes']} | {s['ses']} |")
a = topla(O)
print('\nTOPLAM', {k: (round(v, 2) if isinstance(v, float) else v) for k, v in (a or {}).items()}, 'sure_dk', round(tmax, 1))
uz = sorted((u for s in O for u in s.get('uzun', [])), key=lambda u: -u[1])
print('UZUN KARELER (>50 ms):', len(uz))
kume = {}
for u in uz: k = u[2].split()[0]; kume[k] = kume.get(k, 0) + 1
print(' dağılım', kume, ' en uzun 15:', [(u[1], u[2]) for u in uz[:15]])
h = [s['m'] for s in S if s['tip'] == 'hata']; print('HATA', len(h), sorted(set(h))[:20])
ko = {}
for s in S:
    if s['tip'] == 'konsol': ko[s['m'][:160]] = ko.get(s['m'][:160], 0) + 1
print('KONSOL', sorted(ko.items(), key=lambda q: -q[1])[:15])
g = next((s for s in S if s['tip'] == 'gpu'), {}); print('GPU', g.get('webgl'), g.get('ozellik'), g.get('surum'))
