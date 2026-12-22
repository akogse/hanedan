# Kale-yol duzenleme istemi (N179 acik kalanlar) — veri duzeltmesiyle KAPANMADI, nedenleri
Ankraj zaten yolun kendi uzerinde ve kale gorseli kenara sigan en uygun noktaya secildi (n179_ankraj.py). Kaleyi bitten uzaga (yolun ortasina) almak kapiyi yola oturtmaz: yolun son parcasi kalenin ALTINDA kalir (3: 380 birim). Yurume yolunu boyali yola cizmek TABLO.paths (dolayisiyla kule yuvalari, denge, bot sonuclari) degistirir: yasak. Yol kisaltmasi yapilmadi, bot32 olcumu gerekmedi (denge degismedi).

Tek cumle istemler (ChatGPT/kullanici):
- harita_stage1_donus (bolum 3): kale alanini ve yolun son parcasini sola ~250 birim al; yol kalenin kapisinda bitsin, sag kenara ~250 birim pay kalsin.
- harita_stage11_tam (21), harita_stage13_tam (25), harita_stage5_donus (11), harita_stage99_tam (Sonsuz): kale duzlugunu ve yol sonunu kenardan ~60 birim iceri al (oncelik dusuk).
- harita_stage5_tam (bolum 9): tek yol olsun: ustteki boyali yolu kaldir, alt soldaki soluk yolu belirginlestir (kule yuvalari bu yola gore kalir); yurume cizgisi korunur.
Gorsel gelince: python -E araclar/n179_ankraj.py --yaz ; gerileme.py --sec t_kapi_yol.
