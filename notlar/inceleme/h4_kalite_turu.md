# H4 kalite turu (n323-kold @ 499d5fbb, headless Chrome, 2x, TR+EN, 932x430 ve 844x390)

## SAHNE OKUMASI
Bes ekran (acilis menusu, gunluk odul penceresi ustte harita, bolum 12 savas oncesi, bolum 32 savasi, bolum 6 yeni kule penceresi), 4 kombinasyonda (TR/EN x 2 boyut) toplam 20 kare cekildi (scratchpad/k5/h4/*.png; secili kirpiklar h4/*.jpg). Sanat tutarli (lacivert-altin cerceve, kale/kahraman net); hicbir ekranda metin tasmasi, kesik yazi ya da eksik doku yok. Gozle gorulen kusur: (1) 932x430'da bolum 32 haritasi genisligi doldurmuyor, iki yanda duz mor serit var; (2) gunluk odul kartlarinda "Gun N" baslik seridi karta bindirmis, yazi cerceve suslerine degiyor; (3) EN "Walls" etiketi TR "Sur Tasi" ile uyusmuyor; (4) yeni kule penceresinde maden icin "Hedef: Saldirmaz / Oncelik: Hedeflemez" gereksiz satirlar.

## Hatalar / kusurlar (dosya ve yer)
1. **Bolum 32 yan seritler (932x430, 844x390 de benzer):** h4/4savas_s32_tr_932.jpg: sol ~93 css px ve sag ~95 css px duz mor, arka plan resmi yok; sol seritte dusman girisini gosteren iki kucuk mavi nokta duruyor. Bu N316 "yan seritler" bulgusunun (h05d h08t h08d h09d h11d h12t h14d h16d) canli teyidi: bolum 32 (h16d) listede. Bolum 12 (h06d) ayni boyutta tam doluyor, yani sorun bolum bazli (harita gorselinin en-boy orani). Cozum: arka plani cover olcekle ya da o haritalarda yan serit uzatma; sahip kol D.
2. **Gunluk odul baslik seridi:** h4/2harita_tr_932.jpg, h4/1menu...: "1. Gun" / "Day 1" yazisi seridin ust kenarina oturuyor, ilk kartta cerceve suslerinin altinda kaliyor (kismi kesik). Gun 2-7'de okunur ama sik. Yer: gunluk odul sahnesi (kaynak/oyun.js, ara "giris odulu"/`daily` kart cizimi; arama: `daily.day`).
3. **EN ceviri tutarsizligi:** kaynak/oyun.js 6642 ve 6928: `"takvim.ad.sur": "Walls"`, `"tk.sur.ad": "Walls"` karsiligi TR 5263/5549 "Sur Tasi". Oneri: "Rampart Stone" (veya "Wall Stone"), gunluk odulde "x1" ile birlikte "Walls" nesne degil madde gibi okunuyor.
4. **Yeni kule penceresi, maden (b6, EN):** h4/5savas_s6_en_844.jpg: "Target: Does not attack / Priority: Does not target" iki satir bos bilgi (kaynak/oyun.js 6183, 6187 anahtarlari). Oneri: saldirmayan kulelerde bu iki satiri gizle, yerine "Produces N gold / wave" gibi tek satir.

## Iyilestirme onerileri (notlar/oneriler.md'ye de eklendi)
- Dalga oncesi mavi kure + "28" rozetleri (bolum 12) ne oldugunu anlatmiyor (gelis suresi?). Ilk gorunumde kisa ipucu ya da kum saati simgesi.
- Acilista TR menude logo alt yazisi "Betrayed. Besieged. Avenged." Ingilizce kaliyor (resmin icinde); TR surum icin ayri logo ya da bilincli karar.

## Sinirlar
Rastgele secim: bolumler 12, 32, 6 (tohum 7). Headless, dokunmatik+mobile; gercek cihaz GPU rengi ve yazi tipi kenar yumusatmasi farkli olabilir. Menu/harita/ayarlar ve mağaza alt ekranlari bu turda gezilmedi (mağaza adimi para islemi icerebilecegi icin yapilmadi).
