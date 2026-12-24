"""E paketi v2 birlestirme: ChatGPT'den donen 3:2 resmi onayli ORIJINALE hizalar (olcek+kayma), ONAYLI ORIJINAL tam cozunurlukte ortaya geri konur, yalniz kenarlar ChatGPT'den alinir.
Kullanim: python -X utf8 -E araclar/e_birlestir.py haritaNN_tam_genis.png [CIKTI]   (ad -> genislesme.json otomatik)
          python -X utf8 -E araclar/e_birlestir.py ORJ DONEN CIKTI [--yan PX --ust PX] [--feather 32]   (yan/ust: genislesme.json yan_px, ust_alt_px)
          python -X utf8 -E araclar/e_birlestir.py --sentetik ORJ   (kendi kendine sinama: sahte donus uretir, olcer)
Kontroller: (a) hizalama hatasi <=1 px, (b) dikis renk/parlaklik farki esik alti, (c) dikis kenar surekliligi (yol/su/duvar kopmasi) + goz kontrol karesi."""
import os, sys, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resim_genislet_hizala import esle
ESIK_HIZA = 1.0; ESIK_RENK = 6.0; ESIK_SUREKLI = 1.8
def birlestir(O, N, yan, ust, feather=32, alt=None):
    alt = ust if alt is None else alt   # N282: kirpik haritalarda ust/alt farkli (142/143)
    h, w = O.shape[:2]; W, H = w + 2 * yan, h + ust + alt
    M, nes, inl = esle(O, N, 'sift')               # N -> O koordinati (benzerlik)
    T = M.copy(); T[0, 2] += yan; T[1, 2] += ust     # N -> tuval
    Nw = cv2.warpAffine(N, T, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    s = float(np.hypot(M[0, 0], M[1, 0])); ang = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    Of = O.astype(np.float32); nc = Nw[ust:ust + h, yan:yan + w]
    # (a) hizalama hatasi: orta bolgede faz korelasyonu (alt piksel)
    g0 = cv2.cvtColor(O, cv2.COLOR_RGB2GRAY).astype(np.float32); g1 = cv2.cvtColor(np.clip(nc, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    cy0, cy1, cx0, cx1 = h // 4, 3 * h // 4, w // 4, 3 * w // 4
    win = cv2.createHanningWindow((cx1 - cx0, cy1 - cy0), cv2.CV_32F)
    (dx, dy), resp = cv2.phaseCorrelate(g0[cy0:cy1, cx0:cx1], g1[cy0:cy1, cx0:cx1], win)
    hiza = float(np.hypot(dx, dy))
    # renk esleme: orijinalin kenar bandinda (feather disi 8..80 px) kanal bazinda kazanc/oteleme
    band = np.zeros((h, w), bool); band[:] = True; band[80:h - 80, 80:w - 80] = False; band[:8, :] = False; band[-8:, :] = False; band[:, :8] = False; band[:, -8:] = False
    for c in range(3):
        a, b = np.polyfit(nc[..., c][band], Of[..., c][band], 1); a = float(np.clip(a, 0.85, 1.18)); b = float(Of[..., c][band].mean() - a * nc[..., c][band].mean())
        Nw[..., c] = np.clip(Nw[..., c] * a + b, 0, 255)
    nc = Nw[ust:ust + h, yan:yan + w]
    # alfa: orijinal ic bolgede 1; kenara dogru 'feather' px'te 0'a iner (smoothstep); orijinalin son 'e' px'i yeni resim
    ay = np.minimum(np.arange(h), np.arange(h)[::-1]).astype(np.float32); ax = np.minimum(np.arange(w), np.arange(w)[::-1]).astype(np.float32)
    d = np.minimum(ay[:, None], ax[None, :]) - 4.0
    al = np.clip(d / feather, 0, 1); al = al * al * (3 - 2 * al)
    out = Nw.copy(); out[ust:ust + h, yan:yan + w] = Of * al[..., None] + nc * (1 - al[..., None])
    out = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    # (b) dikis renk/parlaklik farki: orijinal kenarinin 40-70 px ici (orijinal) ile ayni konumun ChatGPT'si arasi kanal ortalamasi ve parlaklik
    seam = (d > feather) & (d < feather + 30); seam[:ust + 0, :] = seam[:ust + 0, :]
    fr = float(np.abs(Of[seam].mean(0) - nc[seam].mean(0)).max()); fp = float(np.abs(Of[seam].mean() - nc[seam].mean()))
    ayr = float(np.abs(Of[seam] - nc[seam]).mean())
    # (c) dikis surekliligi: dikis cizgisi (orijinal sinirinin ~16 px iki yani) ile ic bolgenin tipik komsu-piksel farki orani
    og = cv2.cvtColor(out, cv2.COLOR_RGB2GRAY).astype(np.float32)
    def sur(kenar):
        if kenar == 'sol': a, b, ic = og[ust:ust + h, yan - 2], og[ust:ust + h, yan + 2], np.abs(np.diff(og[ust:ust + h, yan + 60:yan + 200], axis=1)).mean()
        elif kenar == 'sag': a, b, ic = og[ust:ust + h, yan + w + 1], og[ust:ust + h, yan + w - 3], np.abs(np.diff(og[ust:ust + h, yan + w - 200:yan + w - 60], axis=1)).mean()
        elif kenar == 'ust': a, b, ic = og[ust - 2, yan:yan + w], og[ust + 2, yan:yan + w], np.abs(np.diff(og[ust + 60:ust + 200, yan:yan + w], axis=0)).mean()
        else: a, b, ic = og[ust + h + 1, yan:yan + w], og[ust + h - 3, yan:yan + w], np.abs(np.diff(og[ust + h - 200:ust + h - 60, yan:yan + w], axis=0)).mean()
        return float(np.abs(a - b).mean() / max(ic * 4, 1e-3))   # 4 px'lik adim ~ 4x gradyan
    su = {k: round(sur(k), 2) for k in ('sol', 'sag', 'ust', 'alt')}
    ic = out[ust + feather + 4:ust + h - feather - 4, yan + feather + 4:yan + w - feather - 4]; ic0 = O[feather + 4:h - feather - 4, feather + 4:w - feather - 4]
    rap = dict(tuval=[W, H], yan=yan, ust=ust, olcek=round(s, 4), donme_derece=round(ang, 3), eslesme=nes, inlier=inl, hiza_hatasi_px=round(hiza, 2), hiza_ok=hiza <= ESIK_HIZA,
               dikis_kanal_fark_max=round(fr, 2), dikis_parlaklik_fark=round(fp, 2), dikis_ortalama_mutlak=round(ayr, 2), renk_ok=fr <= ESIK_RENK,
               dikis_sureklilik=su, sureklilik_ok=max(su.values()) <= ESIK_SUREKLI, orta_birebir=bool(np.array_equal(ic, ic0)), feather=feather)
    rap['hepsi_ok'] = bool(rap['hiza_ok'] and rap['renk_ok'] and rap['sureklilik_ok'] and rap['orta_birebir'])
    return out, rap
def goz_karesi(out, yan, ust, h, w, yol):
    cs = []
    for (x, y) in [(yan, ust + h // 2), (yan + w, ust + h // 2), (yan + w // 2, ust), (yan + w // 2, ust + h)]:
        x0, y0 = max(0, x - 160), max(0, y - 160); cs.append(Image.fromarray(out[y0:y0 + 320, x0:x0 + 320]).resize((240, 240)))
    m = Image.new('RGB', (960, 240)); [m.paste(c, (i * 240, 0)) for i, c in enumerate(cs)]; m.save(yol, quality=70)
def sentetik(orj):
    O = np.array(Image.open(orj).convert('RGB')); h, w = O.shape[:2]; yan = int(w * .16); ust = int((w + 2 * yan) / 1.5 / 2 - h / 2)
    # sahte "ChatGPT donusu": yansitmali genis tuval, 1536x1024'e kuculur, hafif kayma/olcek/renk bozulmasi
    B = cv2.copyMakeBorder(O, ust, ust, yan, yan, cv2.BORDER_REFLECT); B = cv2.GaussianBlur(B, (0, 0), 1.5)
    R = cv2.resize(B, (1536, 1024), interpolation=cv2.INTER_AREA); Mx = np.float32([[1.012, 0, 3.4], [0, 1.012, -2.7]]); R = cv2.warpAffine(R, Mx, (1536, 1024), borderMode=cv2.BORDER_REFLECT)
    R = np.clip(R.astype(np.float32) * [1.03, 1.0, .97] + 4, 0, 255).astype(np.uint8)
    out, rap = birlestir(O, R, yan, ust); print(json.dumps(rap, ensure_ascii=False, indent=1)); return rap
def anahtar(dosya):
    # haritaNN_tam_genis.png -> stage{N}_tam ; haritaNN_donus_genis.png -> stage{N}_donus ; harita_kizilay_tam_genis.png -> kizilay_tam
    import re
    b = os.path.basename(dosya); m = re.match(r'harita(\d+)_(tam|donus)_genis', b)
    if m: return 'stage%d_%s' % (int(m.group(1)), m.group(2))
    m = re.match(r'harita_(.+?)_genis', b)
    if m: return m.group(1)
    raise SystemExit('dosya adi haritaNN_tam_genis.png / haritaNN_donus_genis.png / harita_kizilay_tam_genis.png olmali')
def kirpik_tam(js, k, kok=None):
    """N282: 21:9 kirpik harita (oyundaki asset 1536x819: onayli resmin ust/alt ~102.5 px kirpilmis). Ortada TAM 1536x1024 ONAYLI orijinal (gelen/ son surum);
    kirpilan ust/alt serit ChatGPT degil ONAYLI orijinalden gelir. Doner: (O1 1536x1024, O2 3072x2048 [serit gelen 2x + oyun asseti 2x gercek pikseller, dikis 16 px karistirma], ust, alt) veya None (kirpik degil)."""
    kok = kok or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if js['onayli_resim_px'][1] >= 900: return None
    import e_sablon_kok as KK
    ad = KK.adaylar(k); assert ad, 'gelen/ onayli resim yok: ' + k
    G = np.array(Image.open(ad[-1][1]).convert('RGB')); assert G.shape[:2] == (1024, 1536), G.shape
    A = np.array(Image.open(os.path.join(kok, 'assets', js['img'] + '.webp')).convert('RGB')); ha = A.shape[0]
    G2 = cv2.resize(G, (A.shape[1], 2 * 1024), interpolation=cv2.INTER_LANCZOS4); top2 = (G2.shape[0] - ha) // 2   # 205 (2x)
    O2 = G2.astype(np.float32); f = 16
    al = np.ones(ha, np.float32); r = np.clip(np.arange(ha) / f, 0, 1); al = np.minimum(r, r[::-1]); al = al * al * (3 - 2 * al)
    O2[top2:top2 + ha] = A.astype(np.float32) * al[:, None, None] + O2[top2:top2 + ha] * (1 - al[:, None, None])
    ust_alt = js['ust_alt_px']; top1 = top2 / 2.0; ust = int(np.floor(ust_alt - top1)); alt = 2 * ust_alt + js['onayli_resim_px'][1] - 1024 - ust   # tuval yuksekligi eskisiyle ayni (819+2*245)
    return G, np.clip(O2 + 0.5, 0, 255).astype(np.uint8), ust, alt
def otomatik(dosya, cikti=None):
    kok = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); k = anahtar(dosya)
    js = json.load(open(os.path.join(kok, 'notlar', 'inceleme', 'e_paketi_v2', k, 'genislesme.json'), encoding='utf-8'))
    kt = kirpik_tam(js, k, kok)
    if kt:
        G, O2, ust, alt = kt; Hi = 1024; Wi = 1536
        out, rap = birlestir(G, np.array(Image.open(dosya).convert('RGB')), js['yan_px'], ust, alt=alt)
        rap['kirpik_serit_onayli_orijinalden'] = True; rap['ust_px'] = ust; rap['alt_px'] = alt
        cikti = cikti or os.path.join(os.path.dirname(os.path.abspath(dosya)), k + '_birlesik.png'); Image.fromarray(out).save(cikti)
        json.dump(rap, open(cikti + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); goz_karesi(out, js['yan_px'], ust, Hi, Wi, cikti + '_dikis.jpg')
        print(k, json.dumps(rap, ensure_ascii=False)); return rap
    I = Image.open(os.path.join(kok, 'assets', js['img'] + '.webp')).convert('RGB'); Wi, Hi = js['onayli_resim_px']
    if I.size != (Wi, Hi): I = I.resize((Wi, Hi), Image.LANCZOS)
    out, rap = birlestir(np.array(I), np.array(Image.open(dosya).convert('RGB')), js['yan_px'], js['ust_alt_px'])
    cikti = cikti or os.path.join(os.path.dirname(os.path.abspath(dosya)), k + '_birlesik.png'); Image.fromarray(out).save(cikti)
    json.dump(rap, open(cikti + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); goz_karesi(out, js['yan_px'], js['ust_alt_px'], Hi, Wi, cikti + '_dikis.jpg')
    print(k, json.dumps(rap, ensure_ascii=False)); return rap
def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--sentetik' in sys.argv: return sentetik(a[0])
    if len(a) in (1, 2) and a[0].endswith('_genis.png'): return otomatik(a[0], a[1] if len(a) > 1 else None)   # dosya adi eslemesi
    def arg(n, d=None): return sys.argv[sys.argv.index('--' + n) + 1] if '--' + n in sys.argv else d
    O = np.array(Image.open(a[0]).convert('RGB')); N = np.array(Image.open(a[1]).convert('RGB'))
    out, rap = birlestir(O, N, int(arg('yan')), int(arg('ust')), int(arg('feather', 32)))
    Image.fromarray(out).save(a[2]); json.dump(rap, open(a[2] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    goz_karesi(out, rap['yan'], rap['ust'], O.shape[0], O.shape[1], a[2] + '_dikis.jpg'); print(json.dumps(rap, ensure_ascii=False, indent=1))
if __name__ == '__main__': main()

def tam_cozunurluk(O2, out1, yan, ust, feather=32, azami=4096):
    """out1 (mantiksal cozunurluk birlesik tuval) 2x buyutulur; ONAYLI ORIJINALIN gercek (2x) pikselleri ortaya geri konur (dikis 2*feather).
    azami: doku genisligi siniri (GPU 4096); asarsa butun tuval orantili kucultulur (orta alan o kadar cozunurluk kaybeder). Doner: (resim, olcek)"""
    h2, w2 = O2.shape[:2]; f = w2 / (out1.shape[1] - 2 * yan)   # orijinal 2x ise 2.0
    W, H = int(round(out1.shape[1] * f)), int(round(out1.shape[0] * f)); yan2, ust2 = int(round(yan * f)), int(round(ust * f))
    big = cv2.resize(out1, (W, H), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    ay = np.minimum(np.arange(h2), np.arange(h2)[::-1]).astype(np.float32); ax = np.minimum(np.arange(w2), np.arange(w2)[::-1]).astype(np.float32)
    d = np.minimum(ay[:, None], ax[None, :]) - 4.0 * f; al = np.clip(d / (feather * f), 0, 1); al = al * al * (3 - 2 * al)
    reg = big[ust2:ust2 + h2, yan2:yan2 + w2]; big[ust2:ust2 + h2, yan2:yan2 + w2] = O2.astype(np.float32) * al[..., None] + reg * (1 - al[..., None])
    out = np.clip(big + 0.5, 0, 255).astype(np.uint8); s = 1.0
    if W > azami: s = azami / W; out = cv2.resize(out, (azami, int(round(H * s))), interpolation=cv2.INTER_AREA)
    return out, s
