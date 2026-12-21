# N154 derinlik envanteri — resim yuvaları ve düz paneller

Yöntem: `TAM=1 TEMIZ=1 python araclar/kalite_gecidi.py tr 932x430` (2796x1290, işaretsiz kare; 53 ekran/durum) → ekranlar `notlar/inceleme/gecit/tr_932x430/*.jpg` (git dışı). 1:1 kırpıklar `notlar/inceleme/derinlik/` (14 dosya, 0,7 MB). Kod (kaynak/oyun.js) okunarak doğrulandı. Birim: oyun birimi (tuval 932x430 mantıksal; 1 birim = 3 piksel).
Ölçüm: panel altı = panelin alt kenarından 10 piksel sonra, panel genişliğince ortalama parlaklık. Duraklat: panel alt kenarı sonrası 30-44; aynı bölge perdesiz savaş karesinde 80-88. Panelin hemen altındaki ışık düşüşü yalnız genel karartma oranı (0,37); panele özgü yumuşak gölge geçişi YOK (30,4–31,5 düz, y=1130'dan sonra eğim yok).
Arka plan netliği: Laplace varyansı/ortalama² savaş 0,160 → duraklat 0,022 (7× düşüş). Kodda sahne bulanıklaştırması YOK (`Tt` yalnız düz renkli 0,55 alfa dikdörtgen); düşüş perde+sis katmanından olabilir, doğrulanmadı. Gözle: ağaç/yol hâlâ seçilir, yani bulanık değil, yalnız karartılmış.

## 1. Ortak noktalar (tek bileşenle çözülebilecek yerler — önce bunlar)

| # | Fonksiyon (kaynak/oyun.js) | Ne çiziyor | Kaç ekran | Mevcut durum | Tek bileşen çözümü |
|---|---|---|---|---|---|
| K1 | `Tt()` ~12043 | pencere arkası perde: 6000x3000 düz dikdörtgen, renk 0x0d0a07, alfa 0,55 | tüm pencereler (`openModal`) + duraklat, zafer vb. | bulanıklık yok, vinyet yok, düz karartma | pencere açılış bileşeni: bulanık/kararan arka plan + vinyet görseli |
| K2 | `us()` ~11979 | pencere gövdesi: `panel_kucuk` NineSlice (kenar ≈ doku eni×0,15) + `brf_zemin` düz koyu lacivert doku (1600x900) altta | ~35 ekran (hepsi `openModal` içeriği) | çerçeve var; panel ALTINDA GÖLGE YOK; iç yüzey tek ton lacivert (ışık/köşe koyulaşması yok) | `us()` içine alt-sağ gölge görseli + iç ışık/vinyet maskesi |
| K3 | `Ae()` ~12051 | yuvarlak portre/rozet: iç içe daire (koyu halka +3/+7 px) + geometri maskesi (sert kenar) | kahraman sırası (brifing, zafer, takviye, katılım, taç ağacı, çanta, etkinlik...) ≥12 yerde | çerçeveli+yuvarlatılmış; iç gölge/rödaj YOK; resim çerçeveye sert oturuyor | `Ae()` içine tek iç-gölge dairesi maskesi |
| K4 | geometri maskeli dikdörtgen resim: 17598-17619 (brifing harita), 18332 (kahraman kartı), 18943-18951 (hazinedar portre) vb. 11 `setMask` | `make.graphics` + `createGeometryMask()` + `postupdate` ile elle eşleme | 6+ yer | maskeli (sert, bit-maskesiz); kenar yumuşatma yok | ortak `resimYuvasi(sahne,x,y,w,h,tex,{cerceve,rodaj})` bileşeni |
| K5 | gradyan karartma `fillGradientStyle` (30 çağrı), brifing 17621-17625 | resmin üst/alt kenarında kodla çizilmiş gölge | brifing, mağaza paketi vb. | P1 ihlali (kodla çizim) + dikdörtgen kenarlı | rödaj maskesi görseliyle değiştir |
| K6 | `pencereAc()` ~17415 | 180 ms, ölçek 0,94→1 + alfa (zaten var, N100) | tüm pencereler | var; parıltı yok | yalnız parıltı görseli eklenir |
| K7 | figür/boy resmi sahnede (zafer Aldric, `anim_kh_zafer_*`) | boşlukta duran figür | zafer, konuşma | zemin/gölge yok | tek zemin gölgesi görseli |

## 2. Yuva envanteri (ekran × yuva)

Kenar durumu: ÇIPLAK = sert dikdörtgen, çerçevesiz; ÇERÇ = çerçeve görseli var; YUV = yuvarlatılmış (daire maskesi); MASK = geometri maskesi; GÖL = panel altı gölge var mı; BLR = arkaplan bulanık mı. Panel altı gölge ve arka plan bulanıklığı her pencere için aynı: GÖL yok, BLR yok (K1,K2) — satırlarda tekrarlanmadı.

| Ekran | Yuva / düz panel | Boyut (birim → piksel) | Kenar durumu | Kod | Kırpık |
|---|---|---|---|---|---|
| brifing_1/5/16/32 | harita önizleme (16:9 resim) | 390x219 → 1170x657 (çerçeve 444x272) | MASK + `brf_brifing_harita_cercevesi` çerçevesi (altın) + KODLA çizilmiş üst/alt karartma; iç kenarda gölge yok, resim çerçeveye düz oturuyor | 17598-17632 (K4,K5) | brifing_5__harita_onizleme |
| brifing | yıldız tepsisi, "5 DALGA" hap, "NORMAL" hap | 390x(~104) | görsel plaka; resmin üstüne yapışık | 17635+ | (brifing_5) |
| brifing | "Bu bölümde yeni" iki madalyon | ~70x70 → 210x210 | YUV + madalyon çerçevesi, iç gölge yok | `brf_madalyon_*` | brifing_5 |
| brifing | kahraman portre sırası (4) | 2×38 + 44 yarıçap → 76/88 → 228/264 | YUV (`Ae`) + yuva halkası; seçili olan taçlı | 17886 (K3) | brifing_5__kahraman_portre_sirasi |
| brifing | takviye kartı (4 ürün resmi) | ~62x72 → 186x216 | çerçeve görseli içinde mavi zemin + ikon; iç gölge yok | `brf_takviye_karti` | brifing_5__urun_karti |
| brifing | ana panel gövdesi | ~780x300 | K2 | `us()` | brifing_5 |
| zafer | Aldric tam boy figür | ~180x265 → 540x795 | ÇIPLAK: figür serbest, çerçevesiz; AYAK ALTI GÖLGE YOK, sahne ışığı yok, panele yarı biniyor | zafer sahnesi | zafer__figur_aldric |
| zafer | ZAFER armasi + sancak (ışık huzmeli) | ~330x300 | serbest görsel; arkada ADD huzme (`z_isik`, var) | 15114 | zafer |
| zafer | ödül kartları (2) | ~62x80 → 186x240 | çerçeve görseli, ikon iç gölgesiz | | zafer__odul_karti |
| zafer | kahraman rozeti (portre) + XP çubuğu | 55 yarıçap → 330 px | YUV (`Ae`+taçlı çerçeve) | K3 | zafer__rozet_portre |
| zafer | RAPOR panelı (dikey) | ~145x230 | `panel_kucuk` (K2) | | zafer |
| zafer/yenilgi | yenilgi sahnesi `yenilgi_afisi`, `z_yenilgi_sancagi` | | serbest görsel | | yenilgi |
| duraklat | panel gövdesi | ~280x270 | K2; gölge yok, arka plan karartılmış (yalnız `Tt`) | | duraklat__panel_alt_kenar, duraklat__arka_plan |
| duraklat | düğmeler (3) + anahtarlar (2) | ~165x32 | düğme görseli; anahtar içi düz yeşil | | duraklat |
| magaza_hazine/ayricalik | Hazinedar Corvin portresi | 136x122 → 408x366 | MASK, ince altın çizgi çerçeve (kodla); resmin üst/sol kenarı çıplak kesik | 18943-18951 (K4) | magaza__hazinedar_portre |
| magaza_hazine | Başlangıç paketi afişi (sandık resmi) | 150x70 → 450x210 | ÇIPLAK dikdörtgen + ince altın dış çizgi; iç gölge yok; sağ kenarda resim düz kesiliyor | `baslangic_paketi_afisi` | magaza__paket_resmi |
| magaza_hazine | 4 elmas paketi kartı | ~70x120 → 210x360 | çerçeve görseli (defne), ikon yuvarlak yuvada | | magaza__paket_karti |
| kahraman | 4 kahraman kartı (sivri kemerli) | ~110x240 → 330x720 | çerçeve görseli içine MASKE'li tam boy figür; figürün alt kenarı kartın taban çizgisinde sert bitiyor, altında zemin yok; iç kenarda koyulaşma yok | 18332 | kahraman__kart_figur |
| kule_bilgi/dal_bilgi/kisla_bilgi | kule resmi (taban + kule) | ~60x75 → 180x225 | ÇIPLAK (şeffaf PNG) panel zeminine yapışık; altında gölge/zemin yok | `towerInfo` | kule_bilgi__kule_ikon |
| kule_bilgi | sağ panel gövdesi | ~280x230 | K2; sağ kenar ekran kenarına yakın, gölge yok | | kule_bilgi__panel_alt_kenar |
| detay_aldric/sarya/thorgar/velmora | tam boy kahraman portresi + yetenek ikonları | ~110x200 | MASK (18454: 104-112 yarıçaplı `Ae`), ikon yuvaları çerçeveli | 18458 | (detay_aldric) |
| canta / canta_dolu | eşya kartları (8), kahraman portresi | 40 px yuva → 120 px | çerçeve `ganimet_cerceve_*` içine ikon; iç gölge yok | | canta |
| emanet / run / ustalik / basarim / run_sec | şan salonu kartları (ikon + çerçeve) | ~50x60 | `emanet_cerceve_*`, `basarim_*` madalyon; iç gölge yok | `sanSalonu` | emanet, basarim |
| takvim | gün kartları (sandık ikonu) | ~48x60 | çerçeve + ikon | | takvim |
| etkinlik / etkinlik_talim | etkinlik afişi resimleri | ~120x60 | ÇIPLAK dikdörtgen + ince çizgi (kontrol: etkinlik.jpg) | | etkinlik |
| ayarlar, guc, secim, murekkep, reklam | düz paneller (yalnız metin + düğme) | | K2 | | ayarlar |
| tac_agaci, vakayiname | tam ekran sahne (kitap/ağaç), kendi çerçevesi | tam ekran | `vakayiname_cerceve`; perdesiz | | vakayiname |
| mini_ors / mini_okcu / mini_mahzen | mini oyun sahnesi + panel | tam | sahne görseli çıplak, üstünde HUD panel | | mini_ors |
| zafer_teklifi / magaza_teklif(+_doldu) | teklif afişi (sandık resmi) | | MASK/çıplak (afiş) | | magaza_teklif |
| konusma | konuşma kartı + konuşan portresi | ~70 px | YUV + kurdele; sahneye gölge yok | `dialogue` | konusma |
| yeni_dusman | düşman kartı resmi | | çerçeveli, iç gölge yok | | yeni_dusman |
| kule_menu / kur_menu / kur_secili | yuvarlak/kart menü, kule ikonları | | çerçeveli ikon, zemin gölgesi yok | | kur_menu |
| perde_karti, emanet_toreni, sonsuz_son, ikinci_sans | kart/afiş panelleri | | K2; afiş serbest görsel | | |
| harita (ana) | bölüm madalyonları (N155 ilke 4) | ~22 px | ÇIPLAK çıkartma: hepsi aynı boy, gölgesiz | harita | harita |
| savas (HUD) | üst çubuk, kahraman yuvası, düğmeler | | çerçeve görsel; zemin gölgesi yok | | savas |

## 3. Özet bulgu
- 7 ortak noktadan 4'ü (K1, K2, K3, K4) TÜM ekranları kapsıyor; bunlara dört küçük görsel (perde vinyeti, panel gölgesi, iç gölge maskesi, kenar ışık) + 1 bileşen (`resimYuvasi`) eklenerek ≥35 ekranda "düz baskı/yapıştırılmış" hissi tek seferde düşer.
- En ağır tek tek kusurlar: zafer figürü (ayak altı gölge yok, sahne ışığı yok), brifing harita önizlemesi (kodla çizilmiş karartma + sert iç kenar), Başlangıç paketi afişi (çıplak dikdörtgen), kule resmi (taban/gölge yok), harita düğümleri (aynı boy çıkartma).
- Bulanıklık: yok (K1). Panel altı gölge: hiçbir pencerede yok (ölçüm yukarıda).
