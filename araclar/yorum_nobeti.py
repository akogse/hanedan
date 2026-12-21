"""N142-7 yayın sonrası yorum nöbeti: mağaza yorumlarında şikâyet başlıklarının haftalık sıklığı.
AĞ ÇAĞRISI YOK: yorumlar elle indirilen dosyalardan okunur.
  Play Console: "Reviews" CSV dışa aktarımı (UTF-16 ya da UTF-8).
  App Store: App Store Connect API customerReviews yanıtı (JSON) ya da aynı sütunlu CSV (date,rating,title,text).
Kullanım: python araclar/yorum_nobeti.py dosya [dosya...]   (çıkış 0 = sakin, 2 = artış var, 1 = okunamadı)"""
import csv, datetime, io, json, re, sys

# metin ve kalıplar Türkçe harfsiz karşılaştırılır (kullanıcı "gecilmiyor" da yazar)
DUZ = str.maketrans({'ı': 'i', 'İ': 'i', 'ş': 's', 'ç': 'c', 'ğ': 'g', 'ö': 'o', 'ü': 'u', 'â': 'a'})
def duzle(s): return s.translate(DUZ).lower().translate(DUZ).replace('̇', '')

BASLIK = {
    'pay to win': r'\bpay[\s-]*(2|to)[\s-]*win\b|\bp2w\b|\bparali(lar)? kazan|\bpara odemeden\b',
    'para': r'\bpara(li|siz|si|ya|yi|yla|m|niz)?\b|\bpahali|\bfiyat|\bmoney\b|\bexpensive\b|\bpay(ing|wall)\b|\bprice',
    'geçilmiyor': r'\bgecilm(iyor|ez)|\bgecemi(yorum|yoruz)|\bgecemedim|\bcok zor\b|\bimkansiz|\btoo (hard|difficult)\b|\bimpossible\b|\bcan.?t (beat|pass)\b',
    'reklam': r'\breklam|\bads\b|\badvert',
}
SIKAYET_YILDIZ = 3   # oran yalnız 3 yıldız ve altından sayılır ("reklam yok, süper" şikâyet değildir)
EN_AZ_YORUM, EN_AZ_SIKAYET, KAT, ILK_ORAN, ONCEKI_HAFTA = 10, 3, 1.5, 0.10, 4

def tarih(s): return datetime.date.fromisoformat(s.strip()[:10])

def oku(yol):
    b = open(yol, 'rb').read()
    s = b.decode('utf-16' if b[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig')
    if s.lstrip().startswith(('{', '[')):
        j = json.loads(s)
        satirlar = [x.get('attributes', x) for x in (j['data'] if isinstance(j, dict) else j)]
    else:
        satirlar = list(csv.DictReader(io.StringIO(s)))
    out = []
    for r in satirlar:
        k = {re.sub(r'[^a-z]', '', str(a).lower()): v for a, v in r.items()}
        al = lambda *ad: next((k[a] for a in ad if k.get(a) not in (None, '')), '')
        t, y = al('reviewsubmitdateandtime', 'createddate', 'date'), al('starrating', 'rating')
        if not t or not y: raise ValueError(f'{yol}: tarih ya da yıldız sütunu yok')
        out.append((tarih(str(t)), int(y), f"{al('reviewtitle', 'title')} {al('reviewtext', 'body', 'text')}"))
    return out

def basliklar(metin):
    m = duzle(metin)
    return [ad for ad, k in BASLIK.items() if re.search(k, m)]

def haftalik(yorumlar):
    """{(yıl, ISO hafta): {'n': yorum, 'sikayet': {başlık: adet}, 'anma': {başlık: adet}}}"""
    h = {}
    for t, yildiz, metin in yorumlar:
        w = h.setdefault(tuple(t.isocalendar()[:2]), {'n': 0, 'sikayet': dict.fromkeys(BASLIK, 0), 'anma': dict.fromkeys(BASLIK, 0)})
        w['n'] += 1
        for b in basliklar(metin):
            w['anma'][b] += 1
            if yildiz <= SIKAYET_YILDIZ: w['sikayet'][b] += 1
    return h

def uyarilar(h):
    """Son haftada, önceki (en çok) 4 haftaya göre artan başlıklar: [(başlık, oran, önceki oran)]"""
    if not h: return []
    hafta = sorted(h)
    son = h[hafta[-1]]
    # takvimdeki önceki 4 hafta: yorumsuz hafta atlanıp eskiye gidilmez
    pzt = datetime.date.fromisocalendar(*hafta[-1], 1)
    once = [h[k] for i in range(1, ONCEKI_HAFTA + 1) if (k := tuple((pzt - datetime.timedelta(weeks=i)).isocalendar()[:2])) in h]
    n0 = sum(w['n'] for w in once)
    out = []
    for b in BASLIK:
        c = son['sikayet'][b]
        if son['n'] < EN_AZ_YORUM or c < EN_AZ_SIKAYET: continue
        oran, eski = c / son['n'], sum(w['sikayet'][b] for w in once) / n0 if n0 else 0
        if oran >= ILK_ORAN and oran > eski * KAT: out.append((b, oran, eski))
    return out

def tablo(h):
    s = ['| hafta | yorum | ' + ' | '.join(BASLIK) + ' |', '|---|---|' + '---|' * len(BASLIK)]
    for k in sorted(h):
        w = h[k]
        s.append(f"| {k[0]}-H{k[1]:02d} | {w['n']} | " + ' | '.join(f"{w['sikayet'][b]} ({w['anma'][b]})" for b in BASLIK) + ' |')
    return '\n'.join(s)

if __name__ == '__main__':
    try: sys.stdout.reconfigure(encoding='utf-8')
    except Exception: pass
    if len(sys.argv) < 2: print(__doc__); sys.exit(1)
    try: yorumlar = [r for y in sys.argv[1:] for r in oku(y)]
    except Exception as e: print('okunamadı:', e); sys.exit(1)
    h = haftalik(yorumlar)
    print(tablo(h))
    print('\nHücre: şikâyet (3 yıldız ve altı) (toplam anma)')
    u = uyarilar(h)
    for b, o, e in u: print(f'ARTIŞ: {b}: %{o * 100:.0f} (önceki 4 hafta %{e * 100:.0f})')
    if not u: print('artış yok')
    sys.exit(2 if u else 0)
