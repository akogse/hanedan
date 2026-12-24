# Makine envanteri ve ekran kartı belleği ölçümü (N140, 21 Aralık)

## Makine
| | |
|---|---|
| CPU | Intel Core i5-14400 (10 çekirdek, 16 iş parçacığı) |
| RAM | 16 GB (2 x 8 GB, 2666) |
| GPU | AMD Radeon RX 580 2048SP (sürücü 31.0.21927.6001); ayrıca Intel UHD 730 (32.0.101.7088) |
| İşletim sistemi | Windows 11 Pro 10.0.26300 |
| Araçlar | Python 3.12, Pillow 13.0.0, Playwright 1.66.0, Node, Chrome |

Headless Chrome ölçümde RX 580'i kullanıyor (ANGLE D3D11; sıkıştırma: BC7/S3TC; ASTC ve ETC yok; en büyük doku 16384).

## Kodlayıcı
basisu, toktx, ktx, astcenc bulunamadı (PATH, Users, Program Files, ProgramData, msys64). Derleyici (cmake, gcc, clang, cl, emcc), WSL ve Docker da yok.
Depodaki KTX2 yolu GitHub Actions'tır (`.github/workflows/ktx_uret.yml`; basisu orada derlenir).

## KTX2 durumu: ÜRETİLMEDİ
21 animasyon sayfası + ulu kurt (22 sayfa; kl/ kopyalarıyla 42 ktx2) hâlâ webp'den yükleniyor.

Yapılacaklar (push gerektirir):
1. Yeni `assets/anim_*.webp` ve `assets/kl/anim_*.webp` dosyalarını `kaynak-gorseller` dalına koy.
2. `ktx_uret` iş akışını çalıştır (secim=sayfa; rdo ve seviye varsayılan).
3. `ktx-cikti` dalından yalnız bu 42 dosyayı `assets/ktx/` altına al.
4. `python araclar/ktx_tablo.py`, sonra derleme.

## Savaşta doku belleği (MB)
"Şimdi" = headless Chrome ölçümü (depo hali, webp). "KTX2 ile" = ÖLÇÜM DEĞİL, aynı koşudaki doku listesinden hesap
(sıkıştırılmış doku 1 bayt/piksel). Masaüstünde benzetimdir; telefonda ölçülmedi. Harita belleği her profilde 226.

| Profil | Bölüm | Şimdi | KTX2 ile (hesap) | Fark | Eşleşen sayfa |
|---|---|---|---|---|---|
| iphone_14 | 8 | 324 | 299 | 25 | 8 |
| iphone_14 | 16 | 323 | 310 | 13 | 9 |
| iphone_14 | 24 | 360 | 333 | 27 | 13 |
| iphone_14 | 32 | 398 | 361 | 37 | 14 |
| galaxy_j | 8 | 266 | 250 | 16 | 8 |
| galaxy_j | 16 | 266 | 252 | 14 | 9 |
| galaxy_j | 24 | 282 | 259 | 23 | 13 |
| galaxy_j | 32 | 314 | 281 | 33 | 14 |

22 sayfanın tamamı birden yüklü olsaydı: normal ekran katmanı 133,5 -> 47,7 MB, küçük ekran katmanı 90,1 -> 22,6 MB (hesap).

`araclar/cihaz_matris.py` (iphone_se, iphone_14, galaxy_j; savaşta 5 sn) savaş belleği, bölüm 8 / 16 / 24 / 32:
- iphone_se: 278 / 279 / 295 / 327
- iphone_14: 336 / 335 / 372 / 410
- galaxy_j: 278 / 279 / 295 / 327

12 koşunun hepsinde HATA paneli 0. Her koşuda konsolda `Texture key already in use: bildirim_muhru` var (bu işte dokunulmadı).
iphone_14 değerleri iki koşu arasında 10-12 MB oynuyor (ayrı betik ve bekleme süresi).
