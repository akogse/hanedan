"""Ham üretilmiş sesleri oyuna hazırlar (N107): baş/son sessizliği kırp, yükseklik eşitle (LUFS),
tepe ≤ -1 dBFS, döngülerde çapraz geçiş. Kullanım: python araclar/ses_isle.py <ham_klasor>
Gerekir: pip install soundfile pyloudnorm"""
import os, sys
import numpy as np, soundfile as sf, pyloudnorm as pl

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ad: (sürüm, hedef LUFS, döngü çapraz geçişi sn)
SECIM = {
    'kilit_acilis': (1, -16, 0), 'odul_ucus': (2, -20, 0), 'pencere_kapanis': (1, -20, 0),
    'ses_kahraman_sarya_yetenek': (2, -16, 0), 'ses_kahraman_thorgar_yetenek': (2, -16, 0), 'ses_kahraman_velmora_yetenek': (2, -16, 0),
    'seviye_atlama': (1, -16, 0), 'vaka_yazildi': (1, -18, 0), 'yetersiz': (2, -20, 0), 'muhur_basma': (1, -18, 0),
    'sayac_tik': (2, -20, 0), 'kale_tehlikede': (1, -16, 0), 'boss_giris': (1, -16, 0), 'mabet_kutsama': (1, -16, 0), 'ikinci_sans': (1, -16, 0),
    # N173 Kol F (S4 malzeme sesleri)
    'parsomen_acilis': (1, -19, 0), 'parsomen_kapanis': (1, -19, 0), 'sandik_mentese_sikke': (1, -19, 0), 'sandik_kapak_kapanis': (1, -19, 0),
    'sancak_acilis': (1, -18, 0), 'demir_levha_tik': (1, -19, 0), 'deri_hisirti': (1, -20, 0), 'ahsap_kazik': (1, -19, 0), 'tas_adim': (1, -19, 0),
    'kadife_hisirti': (1, -20, 0), 'sikke_dokum': (1, -19, 0), 'elmas_cingirti': (1, -19, 0), 'plaka_yerlesme': (1, -19, 0), 'tas_kaydirma': (1, -19, 0),
    'muzik_final': (1, -18, 2.0), 'muzik_menu': (1, -18, 2.0),
    'ortam_orman': (1, -20, 1.5), 'ortam_bataklik': (2, -20, 1.5), 'ortam_kiyi': (1, -20, 1.5),
}
TAVAN = 10 ** (-2.4 / 20)

def kirp(d, r, esik_db):
    g = np.abs(d).max(axis=1)
    i = np.where(g > g.max() * 10 ** (esik_db / 20))[0]
    return d[max(0, i[0] - int(r * 0.002)): min(len(d), i[-1] + int(r * 0.04))]

def sinirla(d, r):
    """Tepeyi tavanda tutan yumuşak sınırlayıcı: kazanç 5 ms önceden iner."""
    g = np.minimum(1.0, TAVAN / np.maximum(np.abs(d).max(axis=1), 1e-9))
    if g.min() >= 1: return d
    n = max(1, int(r * 0.005))
    from numpy.lib.stride_tricks import sliding_window_view
    g = sliding_window_view(np.pad(g, (n, n), 'edge'), 2 * n + 1).min(axis=1) if len(g) < 600000 else g
    g = np.minimum(np.convolve(np.pad(g, (n // 2, n - 1 - n // 2), 'edge'), np.ones(n) / n, 'valid'), TAVAN / np.maximum(np.abs(d).max(axis=1), 1e-9))
    return d * g[:, None]

def lufs(d, r):
    x = np.pad(d, ((0, max(0, int(r * 0.5) - len(d))), (0, 0)))
    return pl.Meter(r).integrated_loudness(x)

def main(ham):
    for ad, (v, hedef, gecis) in SECIM.items():
        if not os.path.exists(os.path.join(ham, f'{ad}__v{v}.mp3')): continue  # bu ham klasörde yok (başka turun sesi)
        d, r = sf.read(os.path.join(ham, f'{ad}__v{v}.mp3'), always_2d=True)
        d = d[int(r * {'ses_kahraman_sarya_yetenek': 0.55}.get(ad, 0)):]  # yayın germe payı: patlama yetenek karesine denk gelsin (N109)
        d = kirp(d, r, -30 if gecis else -45)
        if gecis:
            n = int(r * gecis); t = np.linspace(0, np.pi / 2, n)[:, None]
            son = d[-n:].copy(); d = d[:-n].copy(); d[:n] = d[:n] * np.sin(t) + son * np.cos(t)
        else:
            a, b = int(r * 0.002), int(r * 0.03)
            d[:a] *= np.linspace(0, 1, a)[:, None]; d[-b:] *= np.linspace(1, 0, b)[:, None]
        d = d * 10 ** ((hedef - lufs(d, r)) / 20)
        d = sinirla(d, r)
        sf.write(os.path.join(KOK, 'ses', ad + '.mp3'), d, r, format='MP3')
        c, _ = sf.read(os.path.join(KOK, 'ses', ad + '.mp3'), always_2d=True)
        print(f'{ad:32s} {len(c) / r:6.2f} sn  {lufs(c, r):6.1f} LUFS (hedef {hedef})  tepe {20 * np.log10(np.abs(c).max()):5.1f} dB')

if __name__ == '__main__': main(sys.argv[1])
