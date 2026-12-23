# N258 (c): duzeltme paketi (resim kolu oneri.json + config.json) icin bot'suz kontrol: G8c (okcu payi/gereksiz/cakisan), G8g (uc=ankraj, K=220), SERT mesafe (N249), bant SERT/UYARI, G8h (resim kolu sonucu).
# Kullanim: python -X utf8 -E araclar/duzeltme_kontrol.py <oneri_klasoru> [cikti kontrol.txt]
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_paket as H, yuva_yarar as Y
K = 0.5333
W = lambda p: (p[0] / K - 288, p[1] / K - 432)
def main():
    d = sys.argv[1]; o = json.load(open(os.path.join(d, 'oneri.json'), encoding='utf-8')); cfg = json.load(open(os.path.join(d, 'config.json')))
    px = [tuple(q['xy']) for q in o['kalan']] + [tuple(q) for q in o['yeni']]; yeni = {len(o['kalan']) + i + 1 for i in range(len(o['yeni']))}
    spots = [(W(p)[0], W(p)[1] - 24) for p in px]; yol = {k: [W(p) for p in c] for k, c in cfg['yollar'].items()}
    L = [f"# {o['harita']} kontrol (bot yok): yuva {len(spots)} (kalan {len(o['kalan'])} + yeni {len(o['yeni'])}); spot = plaka merkezi - 24, dunya birimi"]
    paths = [[(round(x), round(y)) for x, y in c[::6]] + [tuple(map(round, c[-1]))] for c in yol.values()]
    mr = Y.menziller(); an = Y.analiz(dict(paths=paths, spots=[tuple(s) for s in spots], mines=[]), mr)
    pc = [s['okcu1_pct'] for s in an['yuvalar']]
    L.append(f"G8c: okcu payi min %{min(pc)} ort %{round(sum(pc) / len(pc), 1)}; gereksiz {[i + 1 for i in an['gereksiz']]}; cakisan {[i + 1 for i in an['cakisan']]} -> {'UYGUN' if not an['gereksiz'] and not an['cakisan'] else 'IHLAL'}")
    L.append('  yuva okcu %: ' + ', '.join(f"{i + 1}:{p}" for i, p in enumerate(pc)))
    kb = None
    if cfg.get('kale_kutu'):
        q = cfg['kale_kutu']; a, b = W((q[0], q[1])), W((q[2], q[3])); kb = (a[0], a[1], b[0], b[1])
    if kb:
        en = 1e9
        for k, c in yol.items():
            ax, ay = c[-1]
            for p in c:
                if math.dist(p, (ax, ay)) <= H.G8G_KOPRU: continue
                dd = math.hypot(max(kb[0] - p[0], 0, p[0] - kb[2]), max(kb[1] - p[1], 0, p[1] - kb[3])); en = min(en, dd)
        L.append(f"G8g (ankraj = yol ucu, K=220): min {round(en)} birim = {round(en * H.KT, 1)} px -> {'UYGUN' if en >= math.ceil(H.G8G_BIRIM) else 'IHLAL'}")
    else: L.append('G8g: kale_kutu yok, olculemedi')
    g = H.kule_komsu_olc(spots); L.append(f"SERT mesafe (N249): {'UYGUN' if g['uygun'] else 'IHLAL'}; ihlal {[(q['a'], q['b'], q['dx'], q['dy'], q['gereken_dy']) for q in g['ihlal']]}; yeni plaka ihlali {[(q['a'], q['b']) for q in g['ihlal'] if q['a'] in yeni or q['b'] in yeni]}; uyari {len(g['uyari_gorunurluk'])} cift")
    b = H.bant_guvenli(spots)
    for k, v in b['oran'].items(): L.append(f"bant SERT {k}: " + ('UYGUN' if v['uygun'] else f"IHLAL asan {v['asan_px']} px (en alt yuva {v['en_alt_yuva']})"))
    for k, v in b['uyari_T316']['oran'].items(): L.append(f"bant UYARI T316 {k}: " + ('temiz' if not v['asan_px'] and not v['yasak_alan'] else f"asan {v['asan_px']} px yasak {[(q['yuva'], q['alan']) for q in v['yasak_alan']]}"))
    L.append(f"G8h (resim kolu duzeltme_olc): {o.get('g8h')}; kapsama_yol_orani {o.get('kapsama_yol_orani')}")
    t = '\n'.join(L) + '\n'; print(t)
    if len(sys.argv) > 2: open(sys.argv[2], 'w', encoding='utf-8').write(t)
main()
