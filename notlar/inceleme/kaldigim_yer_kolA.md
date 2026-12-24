# kol A kaldigim yer (N319)
Bitti (push edildi, ko10 -> origin/n270-avlu-olcum): N311 h04d baglama; N312 h09t/h07d baglama + h11t/h15t F + cerceve README; N315 avlu zemin poligonlari (h10t h10d h04d h11t h15t) + yeni F karsilastirmasi (kol C'ye iletildi); magaza_kritik_yol.md; n318/uretim_plani.md.
Yarim: N313(2) HUD varyant OLCUMU: statik olcum yapildi (araclar/n313_hud.py, notlar/inceleme/n313/hud_varyant.json: V0 kol C kutusu 6|9|8 temiz, V1 mevcut L 17|20|21, V2 buyu Dalgayi Baslat soluna 15|18|20 / 667|844|1050 x 34 harita); OYUN-ICI kareler (h02t, h01t, V1/V2; araclar/n313_kare.py hazir) bot kilidi bekliyor (kilit kol-b/kolC'de; kilit istegi iptal edildi). n313/hud_varyant.md YAZILMADI.
Siradaki: (1) hud_varyant.md statik sonuc + karelere kilit alinirsa; (2) 9 harita F olcumleri; (3) N316(5) resim listesi eslesmesi.
Not: PNG ara dosyalari scratchpad'de (n312/n315 *_e_tam.png), commit'e yalniz webp/jpg/json.

## 24 Ara - N318/9 harita F olcumu
9 harita (h16d h08d h08t h12t h09d h14d h11d h05d h99) icin kopru_ayagi/<h>.json yazildi (orijinal 1536 px, guven etiketli). Kanit: notlar/inceleme/n318/F_*.jpg ve yol_sonu_9.json. Net yol ucu: h05d, h99 (yuksek); h09d orta-yuksek; h08t h12t h14d orta; h16d h08d h11d dusuk. Siradaki: GOZ ajani (poligon) sonucu, oteleme dogrulamasi kol C ile, N316(5) (e)(f) eslestirme.

## Guncelleme (N329/N327 turu)
- v2 (takim G>=900 + yol duzeni + yama) PUSH'LU ve nabizli: h16d (G926, 10 yuva), h08d (G946, 12), h05d (G946, 10), h08t (G946, 10), h11d (G946, 10), h12t (ust kol baslangici (400,140), G946, 11, 8/8), h14d (alt kol baslangici (918,1155), G946, 10, 8/8). n303 (yama-kopyali, ko10): h08d h08t h12t h14d 8/8; h16d h05d h11d 7/8 (madde 4 resim sonrasi). Her biri notlar/inceleme/n318/yol_duzeni_<h>.json + .patch (git apply --check OK), n328/<key>_takim.json, teslim/tek/<h>_onhazirlik/ONHAZIRLIK.md.
- Araclar: n318_takim.py (+N318_YOL/N318_PRUNE), n318_takim2.py (F arama, N318_DMAX), n318_yol.py, n318_yama.py, n318_v2.py (+yd/ek_<h>.json ek spec), n327_ekle.py (mevcut istem'e N327 bolumu).
- h99: 'ikisi birden olmuyor' notu notlar/inceleme/n318/h99_notu.md (paket yazilmadi).
- N327: 6 mevcut istem (h07t h03d h14t h13t h13d h15d) bolumlendi; n303 madde 8 (ko10'daki eski kopya): h07t h03d h14t h15d YESIL; h13t h13d KIRMIZI = turuncu sayimi (sahne pikseli; kol C duzeltmesi ko10 kopyasinda yok, yeniden calistirilacak). Avlu paragrafi bu 6'da KALDI (resimde avlu boyali; takim halkasi icin F/halka olcumu + yeni paket gerekir). h03t h05t h06t h06d h12d h16t: paket YOK, sifirdan N329 akisi gerekir (yapilmadi).
- Bekleyen: kol C n325/harita_gruplari.md (henuz yok) -> uretim_plani.md C grubu siralamasi; ko10 n303 kopyasini kol C'nin 982f3e1b surumune guncelle.

## Guncelleme (N330/N333 gece)
- Yeni araclar: n330_onizleme.py (takim+dolu kule siluet onizleme n330/<h>_onizleme.jpg + kural olcumu), n330_kural.py, n330_ara.py/n330_ekle.py (yuva kaydirma/ekleme), n330_dogus.py (dogus noktasi kadraj), n327_ekle.py, kol C araclari guncel (n303 madde 9/10, --takim).
- Onizleme+push: h14d (kale 90+ px asagi, F (1423,707), REMOVE OLD ROAD kalkti, ust dogus (1070,-20), alt (918,1195)), h12t (G11 (1310,870), dogus orijinal (390,-22); madde 1 KIRMIZI 224 br), h16d (degismedi, bone sorunu acik), h11d (9 yuva, harabe yakini plakalar), h05d (kale sag duzluk F (1443,606) G916, 11 yuva, 8/8), h08d (G8 cikti, 12 yuva, 8/8).
- Acik: h16d G3/G8/G9/G10 kemik (g8h+kapsama ile catisiyor), h08t, h09d, h99; h12t/h14d giris koridoru-madde 1 vs madde 10 vs bant catismasi (istisna gerekir).

## Gece guncelleme (kol A)
- Tamam/push: istisna_talepleri.md (h12t m1, h14d m10, h08t m1); h16d (BONES UNDER PLATES), h11d (RUINS UNDER PLATES), h08t (G8/G9/G10 yeniden), h09d (yeni paket F 1303,572 G946, 9 yuva, 8/8).
- Siradaki: h99 (spec/paket yok; 24 yuva ust sira bant sorunu, plaka azaltma onayi gerekir), h13t/h13d madde 8 yeniden, paketsiz 6 harita (kol C uretim_listesi bekleniyor).

## N334 (goz kusurlu bulgusu) durumu
- Yapildi + push: h12t (10 plaka, 2x kirpim temiz, m1 istisna), h16d (9 plaka, zemin skoru, m1/m4/m6 kirmizi+istisna). Araclar: n334_kirp.py (her plakaya 2x kirpim montaji), n334_zemin.py (kemik/kaya/lav doku skoru), n330_ara.py N334_ZEMIN=<stage_key> env (zemin dokulu plakayi ihlal sayar; esik N334_DOKU, varsayilan 0.12: cali/funda haritalarinda (h05d) fazla siki, 0.30 dene).
- Siradaki: h05d (G11 yolda, G10 dikili tas, G8 kayalik; yol kalenin sol kulesini siyiriyor: yol F'ye onden gelmeli), h08d (G11 rihtim/deniz, G5/G12 yola degiyor, alt kol yol verisi boyali yoldan ~30 px yukari, halka ici direk/gemi), h14d (yol-kopru ayagi yakinligi olc), h09d (lav/ucurum plakalari: ara 3 plaka coz(e)medi; halka lav nehri ustunde: F/kale baska zemine), h08t, h11d (yuvalar harabe disina, F~(930,730) dene, sol kenar yol %51), h99t (ust kol yolu halka disindan), istemlerde sol kenar yol yuzdeleri (h05d 78, h08t 78, h11d 51) + KEEP BARE listesine lav/kopru/kemer/cit/ates/agac ekle + FORBIDDEN 'except the stretch in job 3'.
- h11t: orijinal tabanli taslak pushlandi (7f6bfd0b), goz bekler; h13t/h13d/h12d/h16t/h05t/h06t/h06d/h03t baslanmadi.
