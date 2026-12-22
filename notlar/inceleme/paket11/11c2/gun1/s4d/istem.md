# Paket 11c-2 / s4d: 4. harita dönüş yeniden boyama (N186; şablon 11c-1 prototipi, `../../11c1/istem.md`)

Üretildi: `python -E araclar/harita_paket.py` (görsel çizilmedi). Anahtar: `harita_stage4_donus`, 17 plaka, hava: gece. Kale kutusu = kale görselinin kapladığı alan (oyun orada kale çizer).

## ChatGPT'ye verilecek dosyalar (yükleme sırası)
1. `s4d_simdiki.jpg` (şimdiki sahne: korunacak atmosfer)
2. `s4d_duzen_temiz_1536.jpg` (sadece düzen: yol şeridi, plaka elipsleri, kale önü düzlüğü kutusu)
3. `s4d_ref_duzen_1536.jpg` (numaralı düzen + 4 ekran oranının görüş bandı; TURUNCU numara = eski yerinden uzağa (>400 birim) taşınan yeni plaka yeri)
4. `../../ortak/s8t_stil_plaka_yol.jpg` (ORTAK stil kesiti: s8 tam, boyalı yol + taş halkalı plaka; kesitteki kahraman, can barı ve kale kenarı yok sayılır)
İsteğe bağlı: `s4d_oyun_alani_1536.jpg` (görüş dışı karartılmış).


## Hikâye dolgusu (N189: istemin BAŞINA konur; inceleyen onayı: bkz. hikaye_dolgu.json durum)
> BU HARİTANIN HİKÂYESİ: Goblin Şefi intikam için geri döndü ve Yıkık Su Kemeri'nin üstüne bayrağını dikti; geçen sefer onu en çok yakan güce karşı artık kalkanı var. Yanında kuzgun gözlü Ulu Kurt ve sürüsü var; kurdun boynundaki rün, kuzgunları, goblinleri ve kurtları aynı ipe bağlıyor. Harita, yıkık kemerlerin gölgesinde Aldric'in bu saldırıyı karşıladığı yoldur; uzaktaki tepede bir fırtına toplanıyor.
>
> - (a) YIKIK SU KEMERİ (adın kaynağı): çökmüş taş kemer sıraları, devrilmiş kemer taşları, kırık su yolu kanalı; boşluklara ve kenarlara.
> - (b) GOBLİN ŞEFİNİN İŞARETLERİ: kazığa çakılı goblin bayrakları (kuzgun tüylü), kemik/kuzgun tüyü süslü totem direkleri, kurt izleri ve sürü yatakları.
> - (c) RÜN İPİ: kazıklara ve taşlara oyulmuş soluk rünler, ince, az; kuzgun tüyleri yerde.
> - (d) FIRTINA: uzak tepede toplanan fırtına bulutu/şimşek ışığı (atmosfer korunur).
> - YOK: kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur).
> - gelen/şimdiki sahnenin ışığı ve atmosferi KORUNUR.

## İstem (Türkçe)
> Dört görsel ekledim. (1) Şimdiki gece savaş sahnesi: atmosferi, gökyüzünü, uzak plan ve ufku, dekoru (çit, ateş, duman, kaya, ağaç, kristal; sahnede ne varsa), ışığı ve rengi AYNEN koru. (2) Sadece düzen kılavuzu: kahverengi şerit yolun TAM konumu ve genişliğidir (2 yol kolu sol kenar, sol kenar kenarından girip birleşir ve sağdaki büyük düz kale önü düzlüğüne uzanır), gri elipsler 17 plakanın TAM yeridir, sağdaki büyük kutu yolun bittiği kale önü düzlüğüdür. (3) Aynı düzenin sahne üzerindeki numaralı hâli. (4) Yol ve plaka stil referansı (başka bir haritadan kesit): yolun zeminle kaynaşması ve taş halkalı plaka dili.
>
> Şimdiki sahneyi bu düzene göre YENİDEN BOYA, tek bir bütün resim olarak: yol sahnenin içine boyanmış olsun, üzerine yapıştırılmış bir doku ya da şerit gibi görünmesin. Yolun kenarları çevre zeminle (toprak, çamur, taş, kar ya da sahnede ne varsa), çit/ağaç köküyle kaynaşsın (yumuşak, düzensiz kenar; keskin kesik çizgi yok); yol yüzeyinde tekerlek izi, ayak izi, çamur, çakıl olsun; yolun rengi ve doku inceliği çevre zeminle aynı ışıkta ve aynı ayrıntı düzeyinde olsun (düz, bulanık, dokusuz şerit olmasın). Dokuda TEKRAR, AYNA ya da simetri kopyası OLMASIN; yol kolları birbirinin aynası gibi görünmesin, birleşme/kesişme noktası artı ya da yıldız işareti gibi durmasın, doğal bir kavşak olsun.
>
> 17 plakanın her birini kılavuzdaki gri elipsin yerine, 4. görseldeki taş halkalı plakalarla AYNI dilde boya: perspektifle yatık elips, çevresi taş çerçeveli, içi kaldırım taşı, kenarında zeminin taşa karışması, plakanın altında zemine oturan yumuşak gölge. Plakalar çevre zeminden net ayrılsın (koyu taş çerçeve ve gölge; koyu zeminde bile görünür), gri disk kopyası gibi birbirinin aynısı olmasın: her plakada taşların dizilişi farklı olsun, ama boy ve konum kılavuzdakiyle aynı kalsın (elips 307x141 piksel / 3072x2048 ölçeğinde).
>
> Yol sağda, kale önü düzlüğünde (sağdaki büyük kutu) boyalı olarak BİTSİN: yol eriyip soluk bir daireye dönüşmesin; düzlük yolla aynı toprak/zemin malzemesinden, kenarları çevreyle kaynaşan düz bir avlu olsun, içinde ağaç, kaya, çit, plaka, yazı ya da yapı OLMASIN (oyun oraya kale çizer). Kutunun içini boş ve sakin bırak.
>
> Yeni yapı, insan, hayvan, yazı, logo, ek yol, ek plaka ekleme. Plaka sayısı tam 17. Kılavuz çizgileri, numaralar, kutu ya da renkli işaretler sahnede GÖRÜNMESİN. Ekranın kenarlarındaki %8'lik şeritte önemli detay (yol, plaka) olmasın; manzara kenarlara doğru kesintisiz sürsün. Çıktı: tek PNG, 3:2 (3072x2048 ya da verebildiğin en büyük 3:2), sıkıştırmasız.

## Prompt (English; BAŞINA yukarıdaki 'THE STORY OF THIS MAP' eklenir)
> THE STORY OF THIS MAP: The Goblin Chief has returned for revenge and planted his banner on the Broken Aqueduct; he now carries a shield against the very power that burned him last time. With him come the Great Wolf, whose eyes glow like a raven's, and its pack; the rune on the wolf's neck ties ravens, goblins and wolves to the same thread. This map is the road where Aldric meets that attack in the shadow of the broken arches, with a storm gathering on the distant hill.
>
> (Object list, TR: (a) YIKIK SU KEMERİ (adın kaynağı): çökmüş taş kemer sıraları, devrilmiş kemer taşları, kırık su yolu kanalı; boşluklara ve kenarlara. (b) GOBLİN ŞEFİNİN İŞARETLERİ: kazığa çakılı goblin bayrakları (kuzgun tüylü), kemik/kuzgun tüyü süslü totem direkleri, kurt izleri ve sürü yatakları. (c) RÜN İPİ: kazıklara ve taşlara oyulmuş soluk rünler, ince, az; kuzgun tüyleri yerde. (d) FIRTINA: uzak tepede toplanan fırtına bulutu/şimşek ışığı (atmosfer korunur). kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur).)
>
> I attached four images. (1) The current gece battle scene: keep its atmosphere, sky, background and horizon, decor (fences, fires, smoke, rocks, trees, crystals, whatever is there), lighting and colour EXACTLY. (2) A layout-only guide: the brown band is the EXACT position and width of the road (2 path(s) enter from the left edge, left edge and merge before running to the large flat forecourt on the right), the grey ellipses are the EXACT places of 17 plates, the large box on the right is the flat forecourt where the road ends in front of the castle. (3) The same layout numbered over the scene. (4) A style reference crop from another map: how the road blends with the ground, and the stone-ring plate language.
>
> REPAINT the current scene to follow this layout, as ONE single, whole painting: the road must be painted INTO the scene, not look like a texture or strip pasted on top. Road edges must blend with the surrounding ground (soil, mud, stone, snow or whatever is there) and with fences/roots (soft irregular edges, no sharp cut lines); the road surface should show wheel ruts, footprints, mud, gravel; its colour and texture detail must match the ground in the same light and the same level of detail (not a flat, blurry, textureless strip). NO tiling, NO mirrored or symmetric texture copies; road arms must not mirror each other and the junction must not look like a plus or star: make it a natural fork/crossing.
>
> Paint each of the 17 plates at the guide ellipse's place in the SAME visual language as the plates in image 4: a perspective-tilted ellipse, stone-framed, cobblestone inside, ground blending into the stone at the rim, and a soft contact shadow so it sits on the ground. Plates must clearly separate from the ground (dark stone frame and shadow; visible even on dark ground) and must not be identical grey-disc copies: stone layout differs per plate, but size and position match the guide (ellipse 307x141 px at 3072x2048).
>
> The road must END, painted, on the right in the castle forecourt (the large box): it must not fade into a pale circle; make the forecourt a flat yard of the same ground material as the road, blending at its edges, with NO trees, rocks, fences, plates, text or buildings inside (the game draws the castle there). Keep the box interior empty and calm.
>
> Do not add buildings, people, animals, text, logos, extra roads or extra plates. Exactly 17 plates. Guide lines, numbers, boxes or coloured marks must NOT appear in the scene. Keep important details (road, plates) out of the outer 8% strip at the left and right edges; let the landscape continue to the edges. Output: a single PNG, 3:2 (3072x2048 or the largest 3:2 you can give), uncompressed.

## Çıktı kuralı
- Dosya adı: `tablo_stage4_donus_yeni.png`; klasör: `notlar/inceleme/paket11/11c2/gelen/`. 3:2; 3:2 değilse `harita_baglama.py` merkezden kırpar ve raporlar.
- Bağlama: `python -E araclar/harita_baglama.py notlar/inceleme/paket11/11c2/gelen/tablo_stage4_donus_yeni.png harita_stage4_donus --yaz`; sonra `harita_ekran.py <bölüm> --etiket sonra`, `harita_denetim.py --mandal`.
- Tolerans: plaka merkezi <=12, yol ekseni <=16 birim; dışındaysa dönüşe ayrı yol/yuva verisi + bot32 koşusu. Boyalı plaka onaylanınca TABLO `plakaBoyali: true`.
