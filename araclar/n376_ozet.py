"""n376_takilma.py çıktısının dökümü: evre başına uzun kareler ve her uzun kareyle aynı anda çalışanlar.
Kullanım: python -X utf8 araclar/n376_ozet.py d.json [--en 25]"""
import collections, json, sys
sys.stdout.reconfigure(encoding='utf-8')
D = [m for m in json.load(open(sys.argv[1], encoding='utf-8')) if m.get('tur')]
EN = int(sys.argv[sys.argv.index('--en') + 1]) if '--en' in sys.argv else 25
ISLER = ('gpu.', 'video.', 'kayit.', 'json.', '2d.', 'cozme.', 'ses.', 'sahne.', 'oyun.', 'gc.')
kareler, pay, adet = [], collections.defaultdict(float), collections.Counter()
for m in D:
    for t, d, evre in m['kareler']:
        if d <= 50: continue
        ic = [o for o in m['olay'] if o[0].startswith(ISLER) and o[0] != 'gc.heapDustu' and o[1] + o[2] >= t and o[1] <= t + d]
        loaf = [o for o in m['olay'] if o[0] == 'loaf' and o[1] + o[2] >= t and o[1] <= t + d]
        gc = [o for o in m['olay'] if o[0] == 'gc.heapDustu' and abs(o[1] - t) < 1]
        kareler.append((d, evre, m['tur'], m['sid'], round(t - m['t0']), ic, loaf, gc))
print('dönüş sayısı', len(D), ' dönüş ms (ort/en çok)', round(sum(m['donus_ms'] for m in D) / len(D)), max(m['donus_ms'] for m in D), ' kaydırma oynadı', sum(m['kaydirma'] > 20 for m in D))
print('| evre | >50 ms | >100 | >250 | >500 | en uzun | dönüş başına en uzun kare ortanca |')
print('|---|---|---|---|---|---|---|')
for ev in ('donus', 'harita', 'gezinme'):
    v = [k[0] for k in kareler if k[1] == ev]
    enb = sorted(max([k[1] for k in m['kareler'] if k[2] == ev] or [0]) for m in D)
    print(f"| {ev} | {len(v)} | {sum(x > 100 for x in v)} | {sum(x > 250 for x in v)} | {sum(x > 500 for x in v)} | {max(v or [0]):.0f} | {enb[len(enb) // 2]:.0f} |")
for k in kareler:
    d = k[0]; t = None
    top = collections.defaultdict(float)
    for o in k[5]:
        if not o[0].startswith('oyun.'): top[o[0]] += o[2]
    for a, v in top.items(): pay[(k[1], a)] += v; adet[(k[1], a)] += 1
print('\nevre | iş | kaç uzun karede | toplam ms')
for (ev, a), v in sorted(pay.items(), key=lambda q: (q[0][0], -q[1])):
    if adet[(ev, a)] > 1 or v > 30: print(f'{ev} | {a} | {adet[(ev, a)]} | {v:.0f}')
print('\nEN UZUN KARELER')
for d, ev, tur, sid, gec, ic, loaf, gc in sorted(kareler, key=lambda k: -k[0])[:EN]:
    top = collections.defaultdict(lambda: [0, 0, ''])
    for o in ic:
        q = top[o[0]]; q[0] += o[2]; q[1] += 1
        if len(q[2]) < 70 and o[3]: q[2] += o[3] + '; '
    lf = ''
    if loaf:
        e = json.loads(loaf[0][3]); lf = f"loaf {loaf[0][2]:.0f} blok {e['blok']} cizim {e['cizim']} betik {sorted(e['betik'], key=lambda s: -s[0])[:3]}"
    print(f"{d:.0f} ms {ev} tur {tur} b{sid} (+{gec} ms) " + ' | '.join(f'{a} {v[0]:.0f}ms x{v[1]} {v[2][:80]}' for a, v in sorted(top.items(), key=lambda q: -q[1][0])[:6]) + (' | GC ' + gc[0][3] if gc else '') + ' || ' + lf[:300])
