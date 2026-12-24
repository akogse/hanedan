# Paket 11c-2 / s10d: 10. harita dönüş yeniden boyama (N186; şablon 11c-1 prototipi, `../../11c1/istem.md`)

Üretildi: `python -E araclar/harita_paket.py` (görsel çizilmedi). Anahtar: `harita_stage10_donus`, 18 plaka, hava: kış. Kale kutusu = kale görselinin kapladığı alan (oyun orada kale çizer).

## ChatGPT'ye verilecek dosyalar (yükleme sırası)
1. `s10d_simdiki.jpg` (şimdiki sahne: korunacak atmosfer)
2. `s10d_duzen_temiz_1536.jpg` (sadece düzen: yol şeridi, plaka elipsleri, kale önü düzlüğü kutusu)
3. `s10d_ref_duzen_1536.jpg` (numaralı düzen + 4 ekran oranının görüş bandı; TURUNCU numara = eski yerinden uzağa (>400 birim) taşınan yeni plaka yeri)
4. `../../ortak/s8t_stil_plaka_yol.jpg` (ORTAK stil kesiti: s8 tam, boyalı yol + taş halkalı plaka; kesitteki kahraman, can barı ve kale kenarı yok sayılır)
İsteğe bağlı: `s10d_oyun_alani_1536.jpg` (görüş dışı karartılmış).


## Hikâye dolgusu (N189: istemin BAŞINA konur; inceleyen onayı: bkz. hikaye_dolgu.json durum)
> BU HARİTANIN HİKÂYESİ: Garrik, yaşayanların eski lordu, Kızıl Pençe pelerinli bir komutan olarak arkasında yorulmayan ölülerle Devlerin Vadisi'nde Aldric'in karşısına çıktı. Kapıyı Varhol'a o açtı; Iskar iki yere birden ölü yollayıp hocasını ikiye bölmeye çalışıyor. Harita, dev taş kalıntıların arasından geçen yoldur: Aldric burada bölünmeyeceğini, tuttuğu yeri sonuna kadar tutacağını söylüyor.
>
> - (a) DEVLERİN İZİ (adın kaynağı): vadide dev boyutunda eski taş kalıntılar, devrik dev heykel parçaları, dev ayak izi çukurları (ölçek duygusu için); boşluklara ve kenarlara.
> - (b) GARRİK'İN ORDUSU İŞARETLERİ: Kızıl Pençe sancakları (bu bölümde KIZIL DOĞRU: Garrik'in Kızıl Pençesi) ve yanında Varhol'un kara kalkanları, ölü askerlerin bıraktığı paslı silah yığınları.
> - (c) İKİYE BÖLÜNME: yolun iki yanında karşılıklı duran iki kuşatma kampı izi (söndürülmüş ateş çemberleri, çadır direkleri).
> - (d) ALDRIC'İN TUTTUĞU YER: krallık sancağı (mavi, altın aslan), barikat, kırık mızraklar.
> - YOK: kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur). Ölüler yalnız uzaktaki silüet/iskelet kalıntıları, ayrıntılı ceset YOK.
> - şimdiki sahnenin ışığı ve atmosferi KORUNUR.

## İstem (Türkçe)
> Dört görsel ekledim. (1) Şimdiki kış savaş sahnesi: atmosferi, gökyüzünü, uzak plan ve ufku, dekoru (çit, ateş, duman, kaya, ağaç, kristal; sahnede ne varsa), ışığı ve rengi AYNEN koru. (2) Sadece düzen kılavuzu: kahverengi şerit yolun TAM konumu ve genişliğidir (2 yol kolu sol kenar, sol kenar kenarından girip birleşir ve sağdaki büyük düz kale önü düzlüğüne uzanır), gri elipsler 18 plakanın TAM yeridir, sağdaki büyük kutu yolun bittiği kale önü düzlüğüdür. (3) Aynı düzenin sahne üzerindeki numaralı hâli. (4) Yol ve plaka stil referansı (başka bir haritadan kesit): yolun zeminle kaynaşması ve taş halkalı plaka dili.
>
> Şimdiki sahneyi bu düzene göre YENİDEN BOYA, tek bir bütün resim olarak: yol sahnenin içine boyanmış olsun, üzerine yapıştırılmış bir doku ya da şerit gibi görünmesin. Yolun kenarları çevre zeminle (toprak, çamur, taş, kar ya da sahnede ne varsa), çit/ağaç köküyle kaynaşsın (yumuşak, düzensiz kenar; keskin kesik çizgi yok); yol yüzeyinde tekerlek izi, ayak izi, çamur, çakıl olsun; yolun rengi ve doku inceliği çevre zeminle aynı ışıkta ve aynı ayrıntı düzeyinde olsun (düz, bulanık, dokusuz şerit olmasın). Dokuda TEKRAR, AYNA ya da simetri kopyası OLMASIN; yol kolları birbirinin aynası gibi görünmesin, birleşme/kesişme noktası artı ya da yıldız işareti gibi durmasın, doğal bir kavşak olsun.
>
> 18 plakanın her birini kılavuzdaki gri elipsin yerine, 4. görseldeki taş halkalı plakalarla AYNI dilde boya: perspektifle yatık elips, çevresi taş çerçeveli, içi kaldırım taşı, kenarında zeminin taşa karışması, plakanın altında zemine oturan yumuşak gölge. Plakalar çevre zeminden net ayrılsın (koyu taş çerçeve ve gölge; koyu zeminde bile görünür), gri disk kopyası gibi birbirinin aynısı olmasın: her plakada taşların dizilişi farklı olsun, ama boy ve konum kılavuzdakiyle aynı kalsın (elips 307x141 piksel / 3072x2048 ölçeğinde).
>
> Yol sağda, kale önü düzlüğünde (sağdaki büyük kutu) boyalı olarak BİTSİN: yol eriyip soluk bir daireye dönüşmesin; düzlük yolla aynı toprak/zemin malzemesinden, kenarları çevreyle kaynaşan düz bir avlu olsun, içinde ağaç, kaya, çit, plaka, yazı ya da yapı OLMASIN (oyun oraya kale çizer). Kutunun içini boş ve sakin bırak.
>
> Yeni yapı, insan, hayvan, yazı, logo, ek yol, ek plaka ekleme. Plaka sayısı tam 18. Kılavuz çizgileri, numaralar, kutu ya da renkli işaretler sahnede GÖRÜNMESİN. Ekranın kenarlarındaki %8'lik şeritte önemli detay (yol, plaka) olmasın; manzara kenarlara doğru kesintisiz sürsün. Çıktı: tek PNG, 3:2 (3072x2048 ya da verebildiğin en büyük 3:2), sıkıştırmasız.

## Prompt (English; BAŞINA yukarıdaki 'THE STORY OF THIS MAP' eklenir)
> THE STORY OF THIS MAP: Garrik, once lord of the living, now a commander in a Red Claw cloak, stands against Aldric in the Valley of the Giants with tireless dead behind him. He opened the gate to Varhol; Iskar sends the dead to two places at once to split his old teacher in two. This map is the road through the giant stone ruins, where Aldric swears not to be split and to hold what he holds to the end.
>
> (Object list, TR: (a) DEVLERİN İZİ (adın kaynağı): vadide dev boyutunda eski taş kalıntılar, devrik dev heykel parçaları, dev ayak izi çukurları (ölçek duygusu için); boşluklara ve kenarlara. (b) GARRİK'İN ORDUSU İŞARETLERİ: Kızıl Pençe sancakları (bu bölümde KIZIL DOĞRU: Garrik'in Kızıl Pençesi) ve yanında Varhol'un kara kalkanları, ölü askerlerin bıraktığı paslı silah yığınları. (c) İKİYE BÖLÜNME: yolun iki yanında karşılıklı duran iki kuşatma kampı izi (söndürülmüş ateş çemberleri, çadır direkleri). (d) ALDRIC'İN TUTTUĞU YER: krallık sancağı (mavi, altın aslan), barikat, kırık mızraklar. kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur). Ölüler yalnız uzaktaki silüet/iskelet kalıntıları, ayrıntılı ceset YOK.)
>
> I attached four images. (1) The current kis battle scene: keep its atmosphere, sky, background and horizon, decor (fences, fires, smoke, rocks, trees, crystals, whatever is there), lighting and colour EXACTLY. (2) A layout-only guide: the brown band is the EXACT position and width of the road (2 path(s) enter from the left edge, left edge and merge before running to the large flat forecourt on the right), the grey ellipses are the EXACT places of 18 plates, the large box on the right is the flat forecourt where the road ends in front of the castle. (3) The same layout numbered over the scene. (4) A style reference crop from another map: how the road blends with the ground, and the stone-ring plate language.
>
> REPAINT the current scene to follow this layout, as ONE single, whole painting: the road must be painted INTO the scene, not look like a texture or strip pasted on top. Road edges must blend with the surrounding ground (soil, mud, stone, snow or whatever is there) and with fences/roots (soft irregular edges, no sharp cut lines); the road surface should show wheel ruts, footprints, mud, gravel; its colour and texture detail must match the ground in the same light and the same level of detail (not a flat, blurry, textureless strip). NO tiling, NO mirrored or symmetric texture copies; road arms must not mirror each other and the junction must not look like a plus or star: make it a natural fork/crossing.
>
> Paint each of the 18 plates at the guide ellipse's place in the SAME visual language as the plates in image 4: a perspective-tilted ellipse, stone-framed, cobblestone inside, ground blending into the stone at the rim, and a soft contact shadow so it sits on the ground. Plates must clearly separate from the ground (dark stone frame and shadow; visible even on dark ground) and must not be identical grey-disc copies: stone layout differs per plate, but size and position match the guide (ellipse 307x141 px at 3072x2048).
>
> The road must END, painted, on the right in the castle forecourt (the large box): it must not fade into a pale circle; make the forecourt a flat yard of the same ground material as the road, blending at its edges, with NO trees, rocks, fences, plates, text or buildings inside (the game draws the castle there). Keep the box interior empty and calm.
>
> Do not add buildings, people, animals, text, logos, extra roads or extra plates. Exactly 18 plates. Guide lines, numbers, boxes or coloured marks must NOT appear in the scene. Keep important details (road, plates) out of the outer 8% strip at the left and right edges; let the landscape continue to the edges. Output: a single PNG, 3:2 (3072x2048 or the largest 3:2 you can give), uncompressed.

## Çıktı kuralı
- Dosya adı: `tablo_stage10_donus_yeni.png`; klasör: `notlar/inceleme/paket11/11c2/gelen/`. 3:2; 3:2 değilse `harita_baglama.py` merkezden kırpar ve raporlar.
- Bağlama: `python -E araclar/harita_baglama.py notlar/inceleme/paket11/11c2/gelen/tablo_stage10_donus_yeni.png harita_stage10_donus --yaz`; sonra `harita_ekran.py <bölüm> --etiket sonra`, `harita_denetim.py --mandal`.
- Tolerans: plaka merkezi <=12, yol ekseni <=16 birim; dışındaysa dönüşe ayrı yol/yuva verisi + bot32 koşusu. Boyalı plaka onaylanınca TABLO `plakaBoyali: true`.
