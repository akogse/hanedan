# n299/cerceve/<harita>.json koordinat sistemi (N312, kol A)
Dosya adi = TABLO anahtari (stage4_donus = h04d, stage10_tam = h10t, stage10_donus = h10d, stage11_tam = h11t, stage15_tam = h15t).
Alanlar:
- `cerceve_resim_px`: KILIDIN OKUDUGU poligon. Sistem = **hayalet px** = `t270/notlar/inceleme/n299/hayalet/<harita>.json` ayak_izi_poligon_resim_px ile AYNI sistem. `resim_px` bu hayaletin `resim_px` alanidir (stage10_tam 3924x2616, stage10_donus 3924x2618, stage11_tam/stage15_tam/stage4_donus 3072x2048). Kilit k = hayalet.resim_px[0] / cerceve.resim_px[0] = 1 olmalidir.
- `cerceve_3_duzeltme_px`: ayni poligon, E TUVAL px (1536x1024; ChatGPT cikti/isaretli avlu resmi, n312_gelen / 3_duzeltme_isaretli).
- `sistem` (JSON icinde): donusum formulu.
Donusum: E tuval px = hayalet_px * a + o. Avlu-4 + h04d (hayalet 3072): a = 0.39144 (=0.7829/2), o = (166.75, 111.17). Hayalet 3924 (stage10_*): a = 0.30645, o = (166.75, 111.17) (stage10_donus y: a_y 0.30598, o_y 191.66). Hayalet px = (E - o) / a.
E tuval = ChatGPT genis resmi (1536x1024); onayli orijinal icinde 1202x802 @ (167,111) (olcek 0.7829).
`kopru_ayagi/<h>.json` F: avlu-4 haritalarda E tuval px, h04d/h07d/h09t gibi non-avlu'da ORIJINAL 1536 px (orijinal = E tuval degil).
Bayat eski dosyalar (N299/N300b, resim_px 3072 ama koordinat eski hayalet) bu turda yeniden yazildi; kol C eski kopyayi kullaniyorsa commit f30f953b ve sonrasini cekmeli.
`*_siki.json` = yalniz zemin varyanti (kilide girmez).
