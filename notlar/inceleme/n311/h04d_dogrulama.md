# N311 h04d bagimsiz dogrulama (kol A yamasi t270 kopyasinda, main'e degil)
SAHNE OKUMASI (844x390 dolu kule): kale sag ustte, sur/avlu kapali; yol kale kapisina soldan girer; 12 kule dolu, ust HUD ve dalga dugmesi ile cakisma yok; kenar disi gorunum yok (3 ekranda).
- Yama: git apply tam uygulanmadi (CRLF + satir kaymasi); ayni degisiklikler (img, ex/ey/genis_resim, spots, asset, video anahtari) elle uygulandi; asset 1326634 bayt.
- N303: madde 1,2,3,5,6,7,8 YESIL (bot 3 tohum gecti 3, kacak 0). Madde 4 KIRMIZI: dE yol-F zemini 20.2 > 12 (kopru ayagi F=(1241,521): yol ile avlu zemini renk/doku uyumsuz, tas gecis boyanmali).
- avlu_kilit: 0 bulgu; hayalet kilidi temiz (tautolojik cerceve).
- Dolu kule: 667x375, 844x390, 1050x450: plaka 12, kule 12, hata 0, G 600.
- Dikis/istenmeyen degisiklik: ChatGPT resmi ile birlesik asset farki: maske disinda ort. mutlak fark 4.5/765 (yeniden ornekleme), buyuk fark (>120) orani 0.003%, buyuk fark bolgesi 0 -> kol A yamasi yalniz istenen bolgeleri almis; ChatGPT resminde maske disi istenmeyen degisiklik bulunmadi. Kol A dikis olcumu: renk farki 0.02, sureklilik sol .72 sag .57 ust .38 alt .38 (ust/alt dusuk: gozle bakilmali).

## Guncelleme (kol A F=(1232,520), 524b1b1a): n303 yamali t270'te 8/8 YESIL (madde 4 dE 8.2<12; madde 1 bot 3 tohum gecti 3, kacak 0). BAGLANDI h04d. Hayalet kilidi hala sentetik cerceve (gercek cerceve JSON'u yok: origin/n270-avlu-olcum'da cerceve/*.json bulunamadi).

## Hayalet teshisi (gercek cerceve: ortme %46, tasma 70)
SAHNE OKUMASI (h04d_dolu_1050x450.jpg, G600): kale avlunun SOL ucunda, kapi ve yol ucunda duruyor; govde alt kenari (ayak izi) alcak on duvarin uzerine biniyor, kalenin sag alt yarisi on duvar seridine oturuyor, avlu zemini (taslik) kalenin sagina dogru uzaniyor ve cogunlukla bos. Kale duvarin ARKASINDA/avlunun icinde degil, kapi hizasinda duvara yaslaniyor.
Neden: kale ayagi F = kopru ayagi (yol ucu, kapi yani); G 600 (G_sabit), eski onayli avlu bu F'den itibaren yalniz ~%46 zemin veriyor; avlu genisletme/yerlestirme yok (TABLO'da avlu girdisi yok). Resim/avlu sorunu: onayli eski durum; kod ile F'yi sagda avluya kaydirmak yolu kapidan kopartir (kopru ayagi tol 15 px). Cozum: avlu genisletme/yeniden uretim (inceleyen karari).
