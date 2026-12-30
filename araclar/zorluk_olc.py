"""Zorluk olcumu (N378 bandi, N380/N386): orta bot ile bolum gecme orani; bandi tutan EN KUCUK baslangic altini artisi.
Oyun verisi DEGISMEZ: denenen degerler yalniz sayfada TABLO'ya gecici yazilir. Tarif: araclar/zorluk_olc.md

  python araclar/zorluk_olc.py 9,16,32                 # bugunku degerler + gerekirse arama
  python araclar/zorluk_olc.py 32 --ek "{\\"aralik\\":1.5}"    # aramaya sabit ek ayar
  --cikti KLASOR   sonuclar ve kayitlar (varsayilan: gecici klasor/zorluk_olc). Ayni klasorle yeniden calistirinca biten kosular atlanir.
  --kilit DOSYA --sahip AD   ortak bot kilidi ("<sahip> <epoch>", 600 sn bayat); --mola DK: bolum sinirinda kilidi birakip bekler.

ALTIN CARPANDIR: baslangic altini = (bolumun taban altini SEFER_DALGA + tac/emanet) x TABLO.altin. Mutlak altin YAZILMAZ (1400 = 1400 KAT)."""
import json, os, re, subprocess, sys, tempfile, threading, time

ARAC = os.path.dirname(os.path.abspath(__file__))
KOK = os.path.dirname(ARAC)


def harita(n):
    """bolum no -> TABLO anahtari (dortlu duzen: tam, tam, donus, donus)"""
    if n == 199: return 'harita_kizilay_tam'   # Kizil Ay: 32. bolumun dalgalari x1,1
    blok, r = divmod(n - 1, 4)
    return 'harita_stage%d_%s' % (blok * 2 + 1 + r % 2, 'tam' if r < 2 else 'donus')


def bant(n):
    """20 tohumda gecen sayisi (N379: ilk 6 bolum 9-10/10; N378: 7-10 7-9, 11-20 5-8, 21-32 3-6)"""
    return (18, 20) if n <= 6 else (14, 18) if n <= 10 else (10, 16) if n <= 20 else (6, 12)


def veri():
    s = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()
    l = next(x for x in s.split('\n') if x.startswith('var SEFER_DALGA = '))
    taban = {int(k): v['gold'] for k, v in json.loads(l[l.index('{'):l.rindex('}') + 1]).items()}
    taban[199] = taban[32]
    T = s[s.index('var TABLO = {'):]

    def carpan(k):
        i = T.index('\n  %s: {' % k)
        m = re.search(r'\n    altin: ([\d.]+),', T[i:T.index('\n  },', i)])
        return float(m.group(1)) if m else 1.0
    return taban, carpan


def cocuk(ov, args):
    """bot32'yi TABLO gecici degerleriyle calistir"""
    sys.path.insert(0, ARAC)
    sys.dont_write_bytecode = True
    import bot32
    a = "  g.scene.start('Battle', { stageId: sid, takviye: tk });\n"
    b = "  const sc = g.scene.getScene('Battle'); sc.ikinciSans = true;\n"
    c = 'kahraman: h, sv:'
    assert all(bot32.JS.count(x) == 1 for x in (a, b, c)), 'bot32.py degismis: ekleme noktasi bulunamadi'
    bot32.JS = bot32.JS.replace(a, '  for (const [k, v] of Object.entries(%s)) Object.assign(TABLO[k], v);\n' % ov + a)
    bot32.JS = bot32.JS.replace(b, b + '  window.__bas = sc.gold;\n').replace(c, 'bas: window.__bas, ' + c)
    sys.argv = ['bot32.py'] + args
    bot32.main()


class Kilit:
    def __init__(self, yol, sahip):
        self.yol, self.ad, self.tut = yol, sahip, False
        if yol:
            threading.Thread(target=self._tazele, daemon=True).start()

    def _oku(self):
        try:
            s, e = open(self.yol).read().split()
            return s if time.time() - int(e) < 600 else None
        except (OSError, ValueError):
            return None

    def _yaz(self):
        open(self.yol, 'w', newline='\n').write('%s %d\n' % (self.ad, time.time()))

    def _tazele(self):
        while True:
            time.sleep(60)
            if self.tut and self._oku() in (self.ad, None):
                self._yaz()

    def al(self):
        if not self.yol:
            return
        while True:
            if self._oku() in (self.ad, None):
                self._yaz()
                time.sleep(2)
                if self._oku() == self.ad:
                    self.tut = True
                    return
            time.sleep(15)

    def birak(self):
        self.tut = False
        if self.yol and self._oku() == self.ad:
            os.remove(self.yol)


def main():
    a = sys.argv[1:]
    sec = lambda ad, v=None: a[a.index(ad) + 1] if ad in a else v
    if a[:1] == ['--cocuk']:
        return cocuk(a[1], a[2:])
    bolumler = [int(x) for x in a[0].split(',')]
    ek = json.loads(sec('--ek', '{}'))
    # N388: gp = orta oyuncunun guclendirme payi (1 = tam guclenmis); yalniz = arama yok, 20 deneme
    gp = ek.pop('gp', None); yalniz = ek.pop('yalniz', 0)
    if gp is not None: os.environ['BOT_GP'] = str(gp)
    farm = ek.pop('farm', 0); canara = ek.pop('canara', 0)
    if farm: os.environ['BOT_FARM'] = str(farm)
    cikti = sec('--cikti', os.path.join(tempfile.gettempdir(), 'zorluk_olc'))
    mola = float(sec('--mola', 0))
    os.makedirs(cikti, exist_ok=True)
    kilit = Kilit(sec('--kilit'), sec('--sahip', 'zorluk'))
    taban, carpan = veri()
    surum = subprocess.run(['git', 'log', '-1', '--format=%h', '--', 'index.html'], cwd=KOK, capture_output=True, text=True).stdout.strip() or 'surumsuz'

    def yaz(*x):
        s = ' '.join(str(q) for q in x)
        print(s, flush=True)
        open(os.path.join(cikti, 'ozet.txt'), 'a', encoding='utf-8').write(s + '\n')

    def kos(sid, mod, n, ov):
        ovs = json.dumps(ov, separators=(',', ':'))
        kisa = '-'.join('%s%s' % (k, v) for d in ov.values() for k, v in d.items()) or 'bugun'
        ad = os.path.join(cikti, '%s_%s_%s_%d_%s%s' % (surum, sid, mod, n, kisa, '_t' + os.environ['BOT_FARM'] if os.environ.get('BOT_FARM') else ''))   # tekrar sayisi adda: yoksa temel olcumun kaydi geri okunuyordu
        if not os.path.exists(ad + '.json'):
            kilit.al()
            sec_ = ['--orta', '--deneme=%d' % n] if mod == 'orta' else ['--sadece=' + ','.join(str(i + 1) for i in range(n))]
            with open(ad + '.log', 'w', encoding='utf-8') as L:
                subprocess.run([sys.executable, '-u', os.path.abspath(__file__), '--cocuk', ovs, str(sid), '--hepsi', '--json', ad + '.tmp'] + sec_,
                               env=dict(os.environ, PYTHONIOENCODING='utf-8'), stdout=L, stderr=subprocess.STDOUT)
            son = open(ad + '.log', encoding='utf-8').read().strip().split('\n')[-1]
            d = json.load(open(ad + '.tmp', encoding='utf-8'))[str(sid)]
            assert len(d) == n and not any('hata' in x for x in d) and 'hata 0 ' in son, 'gecersiz kosu: ' + son[-300:]
            os.replace(ad + '.tmp', ad + '.json')
        d = json.load(open(ad + '.json', encoding='utf-8'))[str(sid)]
        w = sum(bool(x.get('gecti')) for x in d)
        yaz('bolum', sid, mod, ovs, 'gecen %d/%d' % (w, len(d)), 'bas_altin', d[0]['bas'], 'dalga', ','.join(x['dalga'].split('/')[0] for x in d))
        return w

    def olc(n):
        key, (lo, hi), simdi, T = harita(n), bant(n), carpan(harita(n)), taban[n]
        yaz('== bolum', n, key, 'surum', surum, 'taban', T, 'carpan', simdi, 'bant %d-%d/20' % (lo, hi), 'ek', json.dumps(ek))
        ov = lambda k: {key: dict(ek, altin=round(simdi + 10 * k / T, 4))} if k or ek else {}
        sonuc = {}

        def yeter(k):
            x = kos(n, 'orta', 10, ov(k))
            if 2 * x + 4 < lo:   # 10 tohumla acikca bant alti: 20'ye cikma
                sonuc[k] = 2 * x
                return False
            sonuc[k] = kos(n, 'orta', 20, ov(k))
            return sonuc[k] >= lo
        if canara:
            # N388: kolay bolumde dusman CANI yukseltilir (hedef bant), zor bolum kolaylastirilmaz: takilan oyuncunun kac tekrarla gectigi olculur
            m_ = re.search(r'\n    can: ([\d.]+),', (lambda T_: T_[T_.index('\n  %s: {' % key):][:T_[T_.index('\n  %s: {' % key):].index('\n  },')])(open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read().split('var TABLO = {', 1)[1]))
            c0 = float(m_.group(1)) if m_ else 1.0; c = c0; w = kos(n, 'orta', 20, {}); a_, b_ = None, None
            for _ in range(7):
                if lo <= w <= hi: break
                if w > hi: a_ = c; c = round(c * 1.3, 3) if b_ is None else round((c + b_) / 2, 3)
                elif a_ is None: break
                else: b_ = c; c = round((a_ + c) / 2, 3)
                w = kos(n, 'orta', 20, {key: dict(can=c)})
            ovc = {key: dict(can=c)} if c != c0 else {}; u_ = kos(n, 'usta', 3, ovc); f_ = {}
            if w < lo:
                for f in (5, 15, 40):
                    os.environ['BOT_FARM'] = str(f); f_[f] = kos(n, 'orta', 20, ovc)
                    if f_[f] >= 12: break
                # duvar bolum: 15 tekrarla 12/20 olmuyorsa dusman cani, 15 tekrar yetecek kadar iner (ilk gelis yine zor kalir)
                if max(f_.values()) < 12 or 40 in f_:
                    os.environ['BOT_FARM'] = '15'
                    for _ in range(7):
                        c = round(c * .92, 3); f_[15] = kos(n, 'orta', 20, {key: dict(can=c)})
                        if f_[15] >= 12: break
                    os.environ.pop('BOT_FARM', None); w = kos(n, 'orta', 20, {key: dict(can=c)})
                os.environ.pop('BOT_FARM', None)
            yaz('bolum', n, 'SONUC can', c, 'eski', c0, 'orta %d/20' % w, 'usta %d/3' % u_, 'tekrar->gecen', json.dumps(f_), 'BANTTA' if lo <= w <= hi else 'ZOR' if w < lo else 'KOLAY')
            return
        if yalniz:
            w = kos(n, 'orta', 20, ov(0))
            yaz('bolum', n, 'SONUC pay', gp, 'orta %d/20' % w, 'usta %d/3' % kos(n, 'usta', 3, ov(0)))
            return
        kos(n, 'usta', 3, ov(0))
        alt, k = 0, 0
        while not yeter(k):
            if simdi + 10 * k / T >= 3:
                yaz('bolum', n, 'BANT BULUNAMADI (carpan 3 ustu yazilmaz)')
                return
            alt, k = k, max(4, 2 * k)
            k = min(k, int((3 - simdi) * T / 10))
            if k <= alt:
                yaz('bolum', n, 'BANT BULUNAMADI (carpan 3 siniri)')
                return
        ust = k
        while ust - alt > 1:
            m = (alt + ust) // 2
            if yeter(m):
                ust = m
            else:
                alt = m
        yaz('bolum', n, 'ONERI' if ust or ek else 'DEGISIKLIK GEREKMEZ', json.dumps(ov(ust)), 'orta %d/20' % sonuc[ust], 'BANDIN USTUNDE' if sonuc[ust] > hi else '')
        if ust:
            kos(n, 'usta', 3, ov(ust))

    for i, n in enumerate(bolumler):
        if i and mola:
            kilit.birak()
            yaz('mola', mola, 'dk (kilit birakildi)')
            time.sleep(mola * 60)
        olc(n)
    kilit.birak()
    yaz('BITTI')


if __name__ == '__main__':
    main()
