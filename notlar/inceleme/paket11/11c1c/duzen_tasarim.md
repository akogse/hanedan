# 11c-1c: s12 dönüş düzeni (KROKI 2) — G8 + G9 + arazi (N191/N192)
Araç: `araclar/duzen_krokisi.py [--yaz]` (yol/yuva/G8 ölçümü) ve `--arazi [--yaz]` (arazi katmanları + yapılabilirlik denetimi). Yol = inceleyenin verdiği noktalardan Catmull-Rom (veri, dokunulmadı). Yuvalar inceleyenin tarifine en yakın GEÇERLİ yere oturtulur (G8c + arazi + güvenli alan). TABLO'ya YAZMAZ; yürüyüş/yuva/zor dokunulmadı. Eski algoritmik kroki ve `duzen_tasarim.py` üretici bölümü REDDEDİLDİ (kod korunur): `kroki_s12d_REDDEDILDI.png`, `duzen_tasarim_REDDEDILDI_1.md`.
Görseller: `kroki_s12d_v2.png` (yol+yuva+avlu), `kroki_s12d_v2_arazi.png` (arazi renkli bölgeler + açıklama + güvenli bant/4:3 sınırı), `kroki_1536_arazi.png` (ChatGPT tuvali, yazısız).

## G8 tablosu
| Madde | Sonuç | Hedef |
|---|---|---|
| G8a giriş koşusu (ilk 380 birim, hiçbir yuvanın menzilinde değil; menzil = elips, okçu sev.3 345) | ihlal 0; ilk menzile giriş: üst 384, sol 534, alt 474 birim => iskelet hızıyla (56/sn) 6,9 / 9,5 / 8,5 sn, hızlı birimle (90/sn) 4,3 / 5,9 / 5,3 sn (>=3 sn tamam). Bilgi: en uzun menzil 410 (kartal) ile 24 nokta içeride: kartal bu yuvalara kurulursa üst kolun ilk ~270 birimini görür | >=3 sn |
| G8b yol uzunluğu | üst 2412, sol 2579, alt 2442 birim; W=1920: 1,26 / 1,34 / 1,27 (W=2304 haritası: 1,05-1,12) | >=1,4 W (en uzun kol): **1,34 DÜŞÜK** |
| G8b kesişme/düğüm (kendi test: kendini kesme, kollar arası, ön parça x kuyruk; birleşme noktası komşuluğu hariç) | 0 bulgu | yok |
| G8b kavis yarıçapı (3 nokta, 60 birim aralık) | min 44-50 birim, hepsi (1678-1713, 852-858) yakınında: SON YAKLAŞMA dönüşü (1700,860)->(1800,720)->ankraj. Diğer yerlerde >=170 | >=2 yol genişliği (120) |
| G8b alan | yol+yuva x aralığı W'nin %104'ü (harita dışına taşmadan) | >=%85 |
| G8b avlu | %3,2 | <=%6 |
| G8c | 12 yuva; okçu sev.1 görüşü min %6,0 (1 yuva <%8: 'A iç köşe', (840,200)), ort %14,8; çakışan 0; yola uzaklık 120-320 | >=%8 |
Oturmayan hedefler: 'B iç köşe' ve 'son yaklaşma 2' (arazi+güvenli alan+giriş koşusu yüzünden geçerli yer yok): 14 hedeften 12 yuva.

## KARAR/ÖNERİ (çalışan)
- Yol uzunluğu 1,34 W (hedef 1,4): son yaklaşma dönüşü sıkı ve uzunluk kısa; ikisi de TEK değişiklikle düzelir: son noktalar (1700,860),(1800,720) yerine (1690,900),(1830,840),(1860,720) gibi daha geniş bir yay (iç yarıçap >=120 ve ~+120 birim). Yol geometrisi inceleyenin: değiştirmedim, onay isterim.
- 'A iç köşe' yuvası %6: yerini (760,260) civarına çekmek %8'i verir mi bot denemesi gerekir; ya da yuva düşer (11 yuva). Bot sonucu aşağıda.

## Bot (bölüm 24, strateji 1/3/5/7, `bot32 24 --hepsi --sadece=1,3,5,7`, `--yol --yuva` geçici override; oyun verisi DEĞİŞMEDİ). NOT: bot yuva dosyası arazi-duyarlı son oturumdan önceki 13 yuvalı sürümdü (fark: 1 yuva)
| Koşu | d1 dengeli | d3 zırh | d5 alan | d7 kışla |
|---|---|---|---|---|
| ESKİ düzen (20 yuva, yol 2033/2072/1876) normal | kazandı 30/30 | kazandı 28/30 | 30/30 | 30/30 |
| YENİ düzen normal (yol 2416/2587/2449, 13 yuva) | 30/30 | 20/30 | 30/30 | 24/30 |
| YENİ düzen zorK=1,5 | 30/30 | KAYBETTİ (dalga 10/12) | 30/30 | KAYBETTİ (10/12) |
Yorum: yeni yollar eskisinden %19-30 uzun, yuva 20->12-13; normal zorlukta dört strateji de geçer (hedef bandı içinde, kale hasarı biraz artar: 28->20, 30->24); zorK=1,5'te 4'te 2 kayıp (eski düzen aynı zorlukta 7'de 3 kayıp, benzer). Karar: hedef bant korunuyor; TABLO.zor'a dokunulmadı. zorK=2,0 ve diğer stratejiler KALAN (akşam). Bot'un "ilk vurulma anı" ölçümü güvenilir değil (kahraman/büyü/çağrılan iskeletler ilk hasarı verir); ilk menzile giriş STATİK ölçüsü (yukarıda) kullanıldı.

## ARAZİ (Kuşatma Hendekleri) ve YAPILABİLİRLİK DENETİMİ (`arazi_denetim_s12d_v2.json`)
Katmanlar (dünya birimi): kayalık tepe + yıkık sur sağ ⅓ (x>~1930), ODAK sahne kutusu (1680,372)-(1825,500) [gedik önü; kale sprite'ı x>=1830'u örter], 3 hendek hattı (H1 (1090,40)-(1235,330), H2 (1330,20)-(1500,300), H3 (1600,120)-(1660,300); uçları yolun S'sini belirler; hat genişliği 70), donmuş dere (740,-60)->(430,265)->(-60,185) genişlik 64, köprü (475,247), orman sol alt, kervan 3 öbek alt kol boyunca (480,808)(650,788)(260,840), ufuk dağ geçidi sol üst (oynanır bandın DIŞI).
SAPMA (gerekçeli): dere "üst ortadan SOL ALTA" değil sol KENARA iner. Üç kolun hepsi soldan girer; dere sol alta ulaşsaydı alt kol (ve sol kol) dereyi de geçerdi (3 köprü). Dere sol kolun kuzey kıyısından gittiği için YALNIZ üst kol dereyi geçer (köprü 475,247: tek, doğal darboğaz; köprünün yanında 'A iç köşe' yuvası). Alt kol ormanın güneyinden/aralığından gider.

| # | Denetim | Sonuç |
|---|---|---|
| 1 | Yol hiçbir şeyin altından/arkasından geçmez | Dere yalnız üst kolla köprüde kesişir (sol, alt: kesişme yok). Yol-engel boşluğu (eksen-kenar): hendek 132, kaya 134-138, odak 117, orman: üst 333 sol 232 alt **96**, kervan alt **71**, dere sol **60** üst 70 (köprü dışı): hepsi >=60; alt kol-kervan 71 sıkı ama >70 hedefi tutuyor; sol kol-dere 60 (yol yarısı 30 + 30 pay): ressam kıyıyı yola yaklaştırmamalı. Tünel/kemer/ağaç arkası: istemde YASAK |
| 2 | Yol/plaka üstüne nesne taşmaz | Plaka-arazi çakışması 0 (orman, kaya, hendek, kervan, odak, dere); plaka-yol çakışması yok. Uzun nesne (sancak, ağaç, direk) istemde alçak/yoldan uzak |
| 3 | Güvenli alan (üst 110, alt 150 px bant, yan 100 px; H=1080; kamera `oyun.js` 24088-24125 formülü) | 16:9 görüş x 0-2304, güvenli y 8-992; **4:3**: görüş x 288-2016 (yan 288'er birim kesilir: sol kolların ilk 288 birimi ve sağ kale ekranın dışı olur, kale/odak 2016'ya kadar), güvenli x 408-1896; 19,5:9 görüş -246..2550 (**dünya genişliği yetmez: 246 birim yan şerit = oyun kodunda düz ara zemin; N183 yasağı, kod tarafı kapsamında harita resminin yanları genişletilmeli**); 21:9 görüş -288..2592, güvenli y 10-947. Plaka ve odak 4 oranın hepsinde güvenli alan içinde (yuva yerleştirici güvenli alanı kural olarak uygular); yol girişi: ust kol (371,11)'de ekrana girer (üst çubuk altından), sol ve alt kol 16:9'da kenardan; 4:3'te sol kolların görünen yolu x=290'dan başlar (görünür yol 2088-2340 birim) |
| 4 | Işık yönü / perspektif | Sprite ölçümü (parlaklık ağırlık merkezi): kale hafif SOL-üst (-%3,9 x, -%0,3 y), kule ortalaması hafif SAĞ-üst (+%3,7 x), plaka tam üstten (-%3,4 y): net yön yok, yukarıdan yumuşak ışık; öneri: ÜST-SOL soğuk ışık, kısa yumuşak gölge sağ-alta (kale ile uyumlu), plaka/kule 3/4 üst görünüm; sert gölge yok. İstem buna göre |
| 5 | Ölçek | Kod birim boyları (dünya birimi): goblin 108, iskelet 125, Aldric 153, Varhol şövalyesi 150, buz trolü 190, kemik dev 210; plaka 230x106; kale 440-540. Öneri: araba ~1,3 insan uzunluğu (~200-260 birim, yükseklik ~150), mızraklı sancak ~1,5 insan boyu (~230), köprü eni ~2 yol genişliği (120+), ODAK kutusu 145x128 (sancak 230 yüksekliğine ancak ressam serbest; küçük) |
| 6 | Okunurluk | Koyu Varhol birimleri luminance ~0,10-0,15 (goblin 0,131, iskelet benzeri): yol orta ton, (L_yol+0,05)/(0,13+0,05)>=3 => yol luminance >=0,49 DEĞİL: oran 3:1 için L_yol >= 0,49 çok açık; gerçek hedef birimin KENAR/siluet karşıtlığı: yol L 0,25-0,30 (kar kaplı toprak) ve birim 0,05-0,10 gölgeli alt kısım. Plaka (kule_zemin L 0,11) - zemin >=3:1 => zemin L >=0,28 ya da plaka taş çerçevesi koyu (<=0,04). Resimde ölçülecek (kabul ölçüsü); istem koyu plaka çerçevesi + 3:1 ister |
| 7 | Tint kararı | Kodda HARİTA resmine tint YOK: tint yalnız kale sprite'ına (`kaleTint`, kış 0xD8E8F0, satır 25111) ve plaka sprite'ına (`kule_zemin`, satır 23642; `plakaBoyali` ise plaka çizilmez ve işaret yarı saydam) uygulanır. KARAR: resim kışı KENDİ taşır, harita tint'i zaten yok, çift renk olmaz. `plakaBoyali: true` ile plaka sprite'ı + tint kapanır (yeni resim plakaları boyayacak). Kale tint'i (hafif soğuk, 0xD8E8F0) kalır: kale sprite'ı resmin ışığına uysun. Ek önlem gerekmez |
| 8 | Uçan birimler | Uçanların ayrı rotası YOK: `flying` birimler aynı yolu (path.at) izler, yalnız 70 birim yukarı çizilir. ODAK kutusu yola en az 117 birim, uçan çizimi (+70 yukarı, ~150 yükseklik) ile bile S yolundan >=110: örtme yok. İstem odak sahneyi yoldan uzak ister |

## Açık noktalar (inceleyene)
1. Son yaklaşma dönüşü yarıçap 44-50 (<120) ve uzunluk 1,34 W: yukarıdaki yay önerisi (yol geometrisi sizin).
2. ODAK kutusu küçük (145x128) çünkü kale sprite'ı x>=1830'u örter ve S yolu solda: büyütmek için S tepe noktasının (1430,470)->(1560,520) bölgesini sola çekmek gerekir.
3. 19,5:9 ve 21:9'da dünya yetmiyor (düz ara zemin yasağı): resim yanlara taşan bir 'genişletilmiş harita' (kenarlara 300+ birim süreklilik) olarak istenebilir (ChatGPT'ye 3:2 yerine daha geniş tuval).
4. zorK=2,0 ve kalan stratejiler akşam.
