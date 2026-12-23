# Bot kuyrugu durumu (N268 duraklatma, k5/duraklat.txt)

Duraklatma: k5/botgenel.sh her kosu oncesi `k5/duraklat.txt` varsa bekler (30 sn araliklarla) ve RAM >%80 ise bekler; mevcut koşu biter, yeni koşu baslamaz. Devam icin `rm k5/duraklat.txt` (oyun-testi kolu bitince koordinator haber verecek).
Bitenler (3 tohum, normal + zorK1.5, dengeli+zirh): s9d b19-20 (B+ 8 yuva; 23/24, kalan hucre zaman asimi), s11d b23-24 (B+ 10 yuva), s11d ESKI (oyundaki) duzen zorK1.5 bolum 1-32, h14d_v2 (b27-28), h12t_v1 (b22), h08t_v1 (b14).
Kosan/kalan: h09 (b17) basladi (z1.0 t0), sonra s7 (b15), h11 (b21), s6d (b11-12), s16t (b30); sonra s9d b20 tohum 1 tekrari (k5/s9d_t1_tekrar.sh), s16d (bolum 32 B+ layout), --e paketleri.
Bulgular:
- h12t_v1 b22: normal ve zorK1.5, dengeli+zirh, 3 tohum: 12/12 GECTI (kale 30/30). h08t_v1 b14: 12/12 GECTI (normal 30/30; zorK1.5 kale 21-30/30).
- h14d_v2: normal GECTI (b27 32/32, b28 31/32, dengeli+zirh, 3 tohum); zorK1.5 KALDI hepsi (b27 ve b28, dengeli+zirh, 3 tohum: kale 0, dalga 10-13/13-14).
- s11d: B+ 10 yuva b24 zorK1.5 dengeli+zirh 0/30 (3/3 tohum KALDI); ESKI (oyundaki) duzen b24 zorK1.5: dengeli GECTI (30/30, 3/3 tohum), zirh KALDI (0/30, 3/3). Yani zorK1.5 b24 dengeli'de B+ layout eski duzenden KOTU (regresyon); zirh iki duzende de kaldi. b23 zorK1.5 zirh eski duzende de kaldi (0/30), B+ layoutta gecti (8-26/30).
