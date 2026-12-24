# N316(5) (e)(f) resim listesi eslestirmesi

Resim bekleyen 9 harita: h05d, h08d, h08t, h09d, h11d, h12t, h14d, h16d, h99 (h08* = h08t + h08d; tablodaki ad: harita_stage5_donus, 8_donus, 8_tam, 9_donus, 11_donus, 12_tam, 14_donus, 16_donus, 99_tam).
(e) yan serit hala gorunen = (f) plakalar boyali degil: ayni 9 harita. Eslesme TAM.

## Her harita icin eksik istem kalemleri (tek ChatGPT istemi icinde, N288)
1. E genisletme (yan serit kapatma): EXTEND. Yalniz E-only istem var (notlar/inceleme/e_paketi/<h>/istem.txt); birlesik istem yok.
2. Plaka boyama: PLACE, 11-12 yuva. Boyali asset (*_boyali) yok; yuva kaynagi eski resimdeki soluk yer isaretleri + N280 oyuncu gozu kurallari.
3. Avlu / kale hayaleti: N270 avlu.json yok (h99 haric: var), hayalet JSON yok.
4. G_sabit yok (h99 haric: 340). kaleG = min(G_sabit, G_max).
5. Kopru ayagi F: VAR, bu turda olculdu (kopru_ayagi/<h>.json). Guven: h05d h99 yuksek; h09d orta-yuksek; h08t h12t h14d orta; h16d h08d h11d dusuk.
6. N280 yuva_son: yok. teslim/tek klasoru: yok.

## Sira
h16d, h08d, h08t (hazirlik paketi), sonra h12t h09d h14d h11d h05d h99.
Not: N323 geregi kol C yerlesimi kullanilir; N324 geregi kesik sur ucu kurali kol D'de.
