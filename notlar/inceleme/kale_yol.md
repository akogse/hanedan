# N179: kale kapısı ve yol (34 harita x 2 kale görünümü)
Tetik: TestFlight 10.4, kullanıcı "kalenin kapısıyla yolun tutmadığı yerler vardı; tamamen kalktı mı?". Ölçü araçları: `araclar/n179_kale_yol.py` (ölçüm, 1:1 kırpık), `araclar/n179_ankraj.py` (konum seçimi), geçit: `gerileme.py t_kapi_yol` + statik `kale_yolu_yamasi`, `kale_ankraj_tablosu`, `kale_ankraj_her_haritada`, `kale_kapi_yuvalar`. Kırpıklar: `kullanici_gorsel/n179_*.jpg`.

## Tanımlar (KARAR (çalışan): ne, neden)
- **Yolun son noktası (bit)**: haritanın boyalı yolunun bittiği nokta = TABLO `paths[0]` sondan bir önceki kontrol noktası (son nokta kale çapası, resimde yol değil). Göz kontrolü: 34 haritada yürüme çizgisi üst üste çizilip bakıldı (aşağıda istisna: 9).
- **Kapı-yol mesafesi** = KÖPRÜ AYAĞININ (kapıya giriş noktası) boyalı yol çizgisine uzaklığı, tavan 12 birim. NEDEN: kale görselinde kapı merkezi ayaktan (0,185 G; 0,145 G) = 540 G'de yaklaşık 100 x 78 (uzaklık ~127) birim yukarıda ve sabit; kapı merkezini yolun sonuna 12 birimde oturtmak köprüyü havaya koyar ya da kaleyi yolun üstüne bindirir. Kapı merkezinin mesafesi ayrıca raporlanır (aşağıdaki tabloda "bit→kapı merkezi", sonra ~142).
- Kapı noktası (kesir) `araclar/yuvalar.json` `kale_buyuk` / `kale_kizilay` = [kapı x, kapı y, ayak x, ayak y] = [0,30; 0,77; 0,115; 0,915]. Görselden elle ölçüldü: iki görünümde de kapı eşiği (0,30±0,006; 0,77), ayak aynı; oyun bu dosyadan okur (tek kaynak).
- Kızıl Ay görünümü: kozmetik `ACIK = false` olduğu için testte yalnız test sayfasında `zt.kale_kizilay` + `kozPlan` yamalanarak zorlanır; oyun kodu dokunulmadı.

## Önce (yama dönemi) ve sonra
Önce: 68 ölçümün 66'sında bit→köprü ayağı >12 birim (11 ile 223); kapı merkezi 101 ile 212. 32 haritada şerit yaması vardı (Sonsuz ve bazı haritalarda yoktu). Yani yama boşluğu kapatıyordu, hiçbir harita "tutmuyordu". Neden: kale yolun SONUNDAN 70 birim önceye konuyordu; yol sonu ise resmin yolundan 90 ile 220 birim ötede (kale çapası).
Kök çözüm: her TABLO girişine `ankraj` (köprü ayağı, yolun kendi üzerinde, kale görseli kenara sığan, kule yuvası örtmeyen, bite en yakın nokta) ve gerekince `kale` (boy 440 ile 540) yazıldı; `kaleYolu` şeridi silindi. Sonra: ayak→boyalı yol en çok 0,6 birim, açık yol 0, şerit yok. Aşağıda tam tablo (birim; G kale genişliği).

| bölüm | görünüm | önce: bit→ayak | önce: bit→kapı merkezi | önce: şerit yaması | önce G | sonra: ayak→boyalı yol | sonra: bit→ayak | sonra: bit→kapı merkezi | sonra: açık yol | sonra G |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | normal | 212 | 168 | var | 540 | 0.4 | 1 | 142 | 0 | 540 |
| 1 | kizilay | 212 | 168 | var | 540 | 0.4 | 1 | 142 | 0 | 540 |
| 2 | normal | 161 | 123 | var | 540 | 0.6 | 1 | 142 | 0 | 540 |
| 2 | kizilay | 161 | 123 | var | 540 | 0.6 | 1 | 142 | 0 | 540 |
| 3 | normal | 223 | 105 | yok | 440 | 0.3 | 380 | 270 | 0 | 440 |
| 3 | kizilay | 223 | 105 | yok | 440 | 0.3 | 380 | 270 | 0 | 440 |
| 4 | normal | 113 | 170 | var | 540 | 0.6 | 2 | 144 | 0 | 540 |
| 4 | kizilay | 113 | 170 | var | 540 | 0.6 | 2 | 144 | 0 | 540 |
| 5 | normal | 90 | 114 | yok | 540 | 0.4 | 2 | 116 | 0 | 440 |
| 5 | kizilay | 90 | 114 | yok | 540 | 0.4 | 2 | 116 | 0 | 440 |
| 6 | normal | 23 | 140 | var | 512 | 0.1 | 1 | 124 | 0 | 470 |
| 6 | kizilay | 23 | 140 | var | 512 | 0.1 | 1 | 124 | 0 | 470 |
| 7 | normal | 136 | 146 | var | 540 | 0.5 | 2 | 134 | 0 | 500 |
| 7 | kizilay | 136 | 146 | var | 540 | 0.5 | 2 | 134 | 0 | 500 |
| 8 | normal | 89 | 154 | var | 540 | 0.1 | 3 | 146 | 0 | 540 |
| 8 | kizilay | 89 | 154 | var | 540 | 0.1 | 3 | 146 | 0 | 540 |
| 9 | normal | 38 | 119 | var | 540 | 0.4 | 3 | 130 | 0 | 500 |
| 9 | kizilay | 38 | 119 | var | 540 | 0.4 | 3 | 130 | 0 | 500 |
| 10 | normal | 104 | 158 | var | 540 | 0.4 | 1 | 142 | 0 | 540 |
| 10 | kizilay | 104 | 158 | var | 540 | 0.4 | 1 | 142 | 0 | 540 |
| 11 | normal | 169 | 177 | var | 540 | 0.4 | 67 | 59 | 0 | 440 |
| 11 | kizilay | 169 | 177 | var | 540 | 0.4 | 67 | 59 | 0 | 440 |
| 12 | normal | 122 | 212 | var | 540 | 0.4 | 2 | 123 | 0 | 470 |
| 12 | kizilay | 122 | 212 | var | 540 | 0.4 | 2 | 123 | 0 | 470 |
| 13 | normal | 147 | 168 | var | 540 | 0.3 | 1 | 141 | 0 | 540 |
| 13 | kizilay | 147 | 168 | var | 540 | 0.3 | 1 | 141 | 0 | 540 |
| 14 | normal | 11 | 140 | var | 540 | 0.4 | 1 | 145 | 0 | 540 |
| 14 | kizilay | 11 | 140 | var | 540 | 0.4 | 1 | 145 | 0 | 540 |
| 15 | normal | 73 | 127 | yok | 540 | 0.6 | 1 | 124 | 0 | 470 |
| 15 | kizilay | 73 | 127 | yok | 540 | 0.6 | 1 | 124 | 0 | 470 |
| 16 | normal | 205 | 162 | var | 540 | 0.2 | 0 | 142 | 0 | 540 |
| 16 | kizilay | 205 | 162 | var | 540 | 0.2 | 0 | 142 | 0 | 540 |
| 17 | normal | 36 | 157 | var | 540 | 0.5 | 3 | 142 | 0 | 540 |
| 17 | kizilay | 36 | 157 | var | 540 | 0.5 | 3 | 142 | 0 | 540 |
| 18 | normal | 169 | 176 | var | 540 | 0.5 | 0 | 145 | 0 | 540 |
| 18 | kizilay | 169 | 176 | var | 540 | 0.5 | 0 | 145 | 0 | 540 |
| 19 | normal | 119 | 145 | var | 540 | 0.1 | 0 | 143 | 0 | 540 |
| 19 | kizilay | 119 | 145 | var | 540 | 0.1 | 0 | 143 | 0 | 540 |
| 20 | normal | 185 | 195 | var | 540 | 0.3 | 1 | 143 | 0 | 540 |
| 20 | kizilay | 185 | 195 | var | 540 | 0.3 | 1 | 143 | 0 | 540 |
| 21 | normal | 20 | 122 | var | 440 | 0.2 | 39 | 124 | 0 | 440 |
| 21 | kizilay | 20 | 122 | var | 440 | 0.2 | 39 | 124 | 0 | 440 |
| 22 | normal | 98 | 118 | var | 540 | 0.3 | 3 | 142 | 0 | 540 |
| 22 | kizilay | 98 | 118 | var | 540 | 0.3 | 3 | 142 | 0 | 540 |
| 23 | normal | 47 | 104 | yok | 540 | 0.3 | 1 | 126 | 0 | 470 |
| 23 | kizilay | 47 | 104 | yok | 540 | 0.3 | 1 | 126 | 0 | 470 |
| 24 | normal | 118 | 169 | var | 540 | 0.1 | 1 | 141 | 0 | 540 |
| 24 | kizilay | 118 | 169 | var | 540 | 0.1 | 1 | 141 | 0 | 540 |
| 25 | normal | 13 | 137 | var | 540 | 0.5 | 33 | 81 | 0 | 440 |
| 25 | kizilay | 13 | 137 | var | 540 | 0.5 | 33 | 81 | 0 | 440 |
| 26 | normal | 137 | 141 | var | 540 | 0.5 | 2 | 141 | 0 | 540 |
| 26 | kizilay | 137 | 141 | var | 540 | 0.5 | 2 | 141 | 0 | 540 |
| 27 | normal | 97 | 140 | var | 540 | 0.4 | 0 | 142 | 0 | 540 |
| 27 | kizilay | 97 | 140 | var | 540 | 0.4 | 0 | 142 | 0 | 540 |
| 28 | normal | 72 | 132 | var | 540 | 0.6 | 0 | 141 | 0 | 540 |
| 28 | kizilay | 72 | 132 | var | 540 | 0.6 | 0 | 141 | 0 | 540 |
| 29 | normal | 121 | 135 | var | 540 | 0.5 | 0 | 142 | 0 | 540 |
| 29 | kizilay | 121 | 135 | var | 540 | 0.5 | 0 | 142 | 0 | 540 |
| 30 | normal | 183 | 161 | var | 540 | 0.4 | 0 | 140 | 0 | 540 |
| 30 | kizilay | 183 | 161 | var | 540 | 0.4 | 0 | 140 | 0 | 540 |
| 31 | normal | 169 | 175 | var | 540 | 0.2 | 3 | 140 | 0 | 540 |
| 31 | kizilay | 169 | 175 | var | 540 | 0.2 | 3 | 140 | 0 | 540 |
| 32 | normal | 106 | 180 | var | 540 | 0.4 | 2 | 142 | 0 | 540 |
| 32 | kizilay | 106 | 180 | var | 540 | 0.4 | 2 | 142 | 0 | 540 |
| 99 | normal | 45 | 101 | yok | 440 | 0.4 | 45 | 101 | 0 | 440 |
| 99 | kizilay | 45 | 101 | yok | 440 | 0.4 | 45 | 101 | 0 | 440 |
| 199 | normal | 59 | 160 | var | 540 | 0.4 | 2 | 142 | 0 | 540 |
| 199 | kizilay | 59 | 160 | var | 540 | 0.4 | 2 | 142 | 0 | 540 |

Not: "sonra bit→ayak" 5 haritada büyük (3: 380, 11: 67, 21: 39, 25: 33, 99: 45): kale bite oturunca sağ kenardan ya da tablonun üstünden taşıyor; ayak yolun üzerinde ama bitten önce, aradaki yol parçası kalenin altında (açık yol 0). Kızıl Ay ve normal görünümde ölçüler aynı (aynı tuval); iki görünüm ayrı ölçüldü.

## Sonraki durum ve açık kalanlar
- Gerçek kare: 1:1 kırpıklar `n179_<bölüm>_{once,sonra}_{normal,kizilay}.jpg` (1, 4, 11, 12, 16, 24: önce/sonra; 3, 21, 25, 99, 9: sonra). Yol köprü ayağına varıyor; Kızıl Ay'da da.
- **Bölüm 9 (harita_stage5_tam)**: boyalı yol (üstte, belirgin) kalenin sol kulesinde ~115 birim yukarıda bitiyor, yürüme çizgisi ise (kule yuvaları buna göre yerleştirilmiş) alt soldaki soluk yoldan geliyor: `n179_9_sonra_yolcizgisi.jpg`. Konum kaydırmakla kapanmaz: yürüme çizgisini yeniden çizmek kule yuvalarını ve dengeyi etkiler. Görsel isteği olarak yazıldı (11c_goz_bulgulari.md, onay_bekleyen).
- Kale görseli kendi sanatı: 3, 11, 21, 25, 99'da kale tablonun yan/üst kenarına yakın (yol bitişine oturamıyor); isteğe bağlı sanat düzeltmesi aynı dosyada.
- Denge notu: yol 100 ile 220 birim kısaldı (düşman kaleye aynı hızla daha erken varır, toplam yol ~%3 ile %6). Denge benzetimi koşulmadı.
- Kör noktalar: (1) bit'in boyalı yola oturması 34 haritada GÖZLE onaylandı, otomatik doğrulanmadı (resimde yol bölütlemesi yok; kapı-yol geçidi yürüme çizgisini ölçer, boyalı yolu değil). (2) Havaya göre kale sürümleri (gece/kış/fırtına/hasar) kapı noktası ölçülmedi; görsel olarak aynı tuval, ama hasarlı sürümde sapma olabilir. (3) Yalnız 932x430 ve en yakın/varsayılan yakınlaştırma çekildi; "kol-zoom" kolu kamera sınırlarını değiştirirse ayak konumu aynı kalır, kırpık değişir. (4) Ankraj tek ayna yönü: tüm haritalarda yol kaleye soldan geliyor (ayna kullanılmıyor).

## Göz turu bunu neden yakalamadı (G25 sonrası kalibrasyon #17 "KAÇIRDI", 2. turda "buldu")
1. Ekran seçimi: tur uzak (tam harita) ekran görüntülerine bakıyordu; kapı-yol 2796x1290 karede ~100 birim = ~120 px, küçültülünce yolun kenar dokusu ile köprü taşları aynı renk ailesinde görünüp "bitişik" okunuyordu.
2. Uzak bakış çözünürlüğü: 32 bölüm tek karede 4x8 ızgarada bakıldı; boşluk 4, 11, 24'te yalnız görülebilen kadar.
3. "Kapı-yol" maddesi bir ÖLÇÜYE bağlanmamıştı: göz "tutuyor mu" diye bakıyor, kaç birimin tutmak sayıldığı yoktu; şerit yaması aradaki boşluğu boyayınca yargı "tuttu" çıkıyordu.
4. Kapsam: Kızıl Ay, Sonsuz ve dönüş varyantları (33-34 dahil, toplam 34 harita) hiç bakılmadı; Kızıl Ay'da yeni kale görünümü yoktu.
5. Yama = ölçü dışı: geçit kale ile yol arasındaki yama dokusunu "yol" saydı; boyalı yol ile kalenin ilişkisi ölçülmedi.
Giderme: `t_kapi_yol` her yüklemede 34 x 2 ölçüm ve tavan 12; yeni harita/kale görünümü eklenince `kale_ankraj_her_haritada` ve ölçüm kırmızı yanar.

## N186: kale VARYANTLARI için kapı-yol (ayak/kapı kayması)

`python -E araclar/n186_kale_varyant.py --yaz`. Oyunun kullandığı kale dokuları: hava (`kale_buyuk_gece/kis/firtina`), hasar (`_hasar`, `_hasar_hafif`) ve Kızıl Ay (`kale_kizilay`). Ankraj ve kapı kesirleri (`yuvalar.json`) kale_buyuk ve kale_kizilay için ölçüldü; varyantlar için ÖLÇÜM yoktu. Burada her varyant kale_buyuk'a göre görsel olarak hizalanır (alfa maskesi ve parlaklık faz korelasyonu, 512 px) ve kayma G=540 birimde yazılır; ölçüt <= 12 birim (aynı ayak/kapı kesirleri geçerli kalır, ankraj aynı).

| doku | boyut | alfa kutusu (x0,y0,x1,y1) | alfa kayması (birim) | görsel kayma (birim) | yan+alt kutu farkı (birim) | üst kenar farkı (birim, bilgi) | yuvalar.json girdisi | sonuç |
|---|---|---|---|---|---|---|---|---|
| kale_buyuk | 1200x1200 | [0.039, 0.037, 0.99, 0.959] | 0.0 | 0.0 | 0.0 | 0.0 | kale_buyuk | temel |
| kale_buyuk_gece | 1200x1200 | [0.037, 0.033, 0.99, 0.959] | 0.5 | 0.2 | 1.1 | 2.2 | kale_buyuk | <=12 TAMAM |
| kale_buyuk_kis | 1200x1200 | [0.033, 0.025, 0.99, 0.961] | 3.8 | 0.2 | 3.2 | 6.5 | kale_buyuk | <=12 TAMAM |
| kale_buyuk_firtina | 1200x1200 | [0.035, 0.031, 0.996, 0.961] | 1.5 | 0.3 | 3.2 | 3.2 | kale_buyuk | <=12 TAMAM |
| kale_buyuk_hasar | 1200x1200 | [0.031, 0.0, 0.992, 0.963] | 0.9 | 0.6 | 4.3 | 20.0 | kale_buyuk | <=12 TAMAM |
| kale_buyuk_hasar_hafif | 1200x1200 | [0.033, 0.031, 0.992, 0.959] | 0.3 | 0.1 | 3.2 | 3.2 | kale_buyuk | <=12 TAMAM |
| kozmetik/kale_kizilay | 1200x1200 | [0.037, 0.031, 0.986, 0.961] | 0.8 | 0.5 | 2.2 | 3.2 | kale_kizilay | ayrı girdi (N179 ölçtü) |

Sapma: YOK (tüm hava/hasar varyantları temelle <=12 birimde: aynı ankraj ve kapı kesirleri geçerli).
Hasarlı kale: `castleCracks` çatlakları kod grafiğidir (dokuya bağlı değil); köprü ayağı değişmez. Sınır: ölçü görsel hizalamadır; kapı eşiğinin PİKSEL-gözle yeri 1:1 kırpıkla (n179_kale_yol.py --kirpik) ayrıca doğrulanır (bu turda varyant başına kırpık alınmadı: KALAN).
