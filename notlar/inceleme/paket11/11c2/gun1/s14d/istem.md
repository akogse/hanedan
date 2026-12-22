# Paket 11c-2 / s14d: 14. harita dönüş yeniden boyama (N186; şablon 11c-1 prototipi, `../../11c1/istem.md`)

Üretildi: `python -E araclar/harita_paket.py` (görsel çizilmedi). Anahtar: `harita_stage14_donus`, 20 plaka, hava: fırtına. Kale kutusu = kale görselinin kapladığı alan (oyun orada kale çizer).

## ChatGPT'ye verilecek dosyalar (yükleme sırası)
1. `s14d_simdiki.jpg` (şimdiki sahne: korunacak atmosfer)
2. `s14d_duzen_temiz_1536.jpg` (sadece düzen: yol şeridi, plaka elipsleri, kale önü düzlüğü kutusu)
3. `s14d_ref_duzen_1536.jpg` (numaralı düzen + 4 ekran oranının görüş bandı; TURUNCU numara = eski yerinden uzağa (>400 birim) taşınan yeni plaka yeri)
4. `../../ortak/s8t_stil_plaka_yol.jpg` (ORTAK stil kesiti: s8 tam, boyalı yol + taş halkalı plaka; kesitteki kahraman, can barı ve kale kenarı yok sayılır)
İsteğe bağlı: `s14d_oyun_alani_1536.jpg` (görüş dışı karartılmış).
NOT (alan bandı): öneri A (onay_bekleyen "Tasarım kararı"): alan [60,1110]; alt kol girişi alt menünün arkasında başlar

## Hikâye dolgusu (N189: istemin BAŞINA konur; inceleyen onayı: bkz. hikaye_dolgu.json durum)
> BU HARİTANIN HİKÂYESİ: Ocak ve mabet aynı anda kuşatıldı: buz trolleri kuzeyden indi ve başlarında dev bir Buz Reisi var. Kristal Uçurumlar'da Kemik Kral'ın kendisi, taşı taşıyan Aldric'i yüz yıldır beklediğini söylüyor; kemikten bir taş tepede görünüyor. Harita, buz reisinin yoluna Ejder Ocaklarını dizdiğimiz, kristal kayalıkların arasından geçen son direniş yoludur.
>
> - (a) KRİSTAL UÇURUMLAR (adın kaynağı): yol boyunca buz mavisi kristal kayalıklar ve sivri kristal sütunlar, buz tutmuş kaya yüzleri; kenarlara ağırlık.
> - (b) BUZ TROLLERİNİN İZİ: dev ayak izleri, kırılmış buz bloklar, trol sopaları ve donmuş kar yığınları.
> - (c) EJDER OCAKLARI (savunma): yoldan uzak, kenarda sönmeye yüz tutmuş ocak ateşleri, Thorgar'ın örs/ocak izleri (az).
> - (d) KEMİK TAŞ: tepede, uzakta ve küçük, kemikten bir taş/ilgi çekici bir işaret (yalnız uzak plan); Kemik Kral'ın soluk buz-mavisi büyü ışıltısı AZ.
> - YOK: kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur). Kemik yalnız o uzak taş ve Varhol işaretlerinde.
> - şimdiki sahnenin ışığı ve atmosferi KORUNUR.

## İstem (Türkçe)
> Dört görsel ekledim. (1) Şimdiki fırtına savaş sahnesi: atmosferi, gökyüzünü, uzak plan ve ufku, dekoru (çit, ateş, duman, kaya, ağaç, kristal; sahnede ne varsa), ışığı ve rengi AYNEN koru. (2) Sadece düzen kılavuzu: kahverengi şerit yolun TAM konumu ve genişliğidir (3 yol kolu sol kenar, üst kenar, alt kenar kenarından girip birleşir ve sağdaki büyük düz kale önü düzlüğüne uzanır), gri elipsler 20 plakanın TAM yeridir, sağdaki büyük kutu yolun bittiği kale önü düzlüğüdür. (3) Aynı düzenin sahne üzerindeki numaralı hâli. (4) Yol ve plaka stil referansı (başka bir haritadan kesit): yolun zeminle kaynaşması ve taş halkalı plaka dili.
>
> Şimdiki sahneyi bu düzene göre YENİDEN BOYA, tek bir bütün resim olarak: yol sahnenin içine boyanmış olsun, üzerine yapıştırılmış bir doku ya da şerit gibi görünmesin. Yolun kenarları çevre zeminle (toprak, çamur, taş, kar ya da sahnede ne varsa), çit/ağaç köküyle kaynaşsın (yumuşak, düzensiz kenar; keskin kesik çizgi yok); yol yüzeyinde tekerlek izi, ayak izi, çamur, çakıl olsun; yolun rengi ve doku inceliği çevre zeminle aynı ışıkta ve aynı ayrıntı düzeyinde olsun (düz, bulanık, dokusuz şerit olmasın). Dokuda TEKRAR, AYNA ya da simetri kopyası OLMASIN; yol kolları birbirinin aynası gibi görünmesin, birleşme/kesişme noktası artı ya da yıldız işareti gibi durmasın, doğal bir kavşak olsun.
>
> 20 plakanın her birini kılavuzdaki gri elipsin yerine, 4. görseldeki taş halkalı plakalarla AYNI dilde boya: perspektifle yatık elips, çevresi taş çerçeveli, içi kaldırım taşı, kenarında zeminin taşa karışması, plakanın altında zemine oturan yumuşak gölge. Plakalar çevre zeminden net ayrılsın (koyu taş çerçeve ve gölge; koyu zeminde bile görünür), gri disk kopyası gibi birbirinin aynısı olmasın: her plakada taşların dizilişi farklı olsun, ama boy ve konum kılavuzdakiyle aynı kalsın (elips 307x141 piksel / 3072x2048 ölçeğinde).
>
> Yol sağda, kale önü düzlüğünde (sağdaki büyük kutu) boyalı olarak BİTSİN: yol eriyip soluk bir daireye dönüşmesin; düzlük yolla aynı toprak/zemin malzemesinden, kenarları çevreyle kaynaşan düz bir avlu olsun, içinde ağaç, kaya, çit, plaka, yazı ya da yapı OLMASIN (oyun oraya kale çizer). Kutunun içini boş ve sakin bırak.
>
> Yeni yapı, insan, hayvan, yazı, logo, ek yol, ek plaka ekleme. Plaka sayısı tam 20. Kılavuz çizgileri, numaralar, kutu ya da renkli işaretler sahnede GÖRÜNMESİN. Ekranın kenarlarındaki %8'lik şeritte önemli detay (yol, plaka) olmasın; manzara kenarlara doğru kesintisiz sürsün. Çıktı: tek PNG, 3:2 (3072x2048 ya da verebildiğin en büyük 3:2), sıkıştırmasız.

## Prompt (English; BAŞINA yukarıdaki 'THE STORY OF THIS MAP' eklenir)
> THE STORY OF THIS MAP: The forge and the temple were besieged at the same moment: ice trolls came down from the north, led by a giant Ice Chief. In the Crystal Cliffs the Bone King himself says he has waited a hundred years for the stone-bearer Aldric; a stone made of bone can be seen on the summit. This map is the last stand on the road between crystal rock walls, where the Dragon Forges are lined up against the Ice Chief's advance.
>
> (Object list, TR: (a) KRİSTAL UÇURUMLAR (adın kaynağı): yol boyunca buz mavisi kristal kayalıklar ve sivri kristal sütunlar, buz tutmuş kaya yüzleri; kenarlara ağırlık. (b) BUZ TROLLERİNİN İZİ: dev ayak izleri, kırılmış buz bloklar, trol sopaları ve donmuş kar yığınları. (c) EJDER OCAKLARI (savunma): yoldan uzak, kenarda sönmeye yüz tutmuş ocak ateşleri, Thorgar'ın örs/ocak izleri (az). (d) KEMİK TAŞ: tepede, uzakta ve küçük, kemikten bir taş/ilgi çekici bir işaret (yalnız uzak plan); Kemik Kral'ın soluk buz-mavisi büyü ışıltısı AZ. kan, ceset, yaralı, gore YOK (13+); yazı/logo yok. Yol, plaka ve kale kutusunun ÜSTÜNE nesne konmaz; yalnız boşluklar ve kenarlar (yoğunluk kenarlara doğru artar, merkez oyun alanı okunur). Kemik yalnız o uzak taş ve Varhol işaretlerinde.)
>
> I attached four images. (1) The current firtina battle scene: keep its atmosphere, sky, background and horizon, decor (fences, fires, smoke, rocks, trees, crystals, whatever is there), lighting and colour EXACTLY. (2) A layout-only guide: the brown band is the EXACT position and width of the road (3 path(s) enter from the left edge, top, bottom and merge before running to the large flat forecourt on the right), the grey ellipses are the EXACT places of 20 plates, the large box on the right is the flat forecourt where the road ends in front of the castle. (3) The same layout numbered over the scene. (4) A style reference crop from another map: how the road blends with the ground, and the stone-ring plate language.
>
> REPAINT the current scene to follow this layout, as ONE single, whole painting: the road must be painted INTO the scene, not look like a texture or strip pasted on top. Road edges must blend with the surrounding ground (soil, mud, stone, snow or whatever is there) and with fences/roots (soft irregular edges, no sharp cut lines); the road surface should show wheel ruts, footprints, mud, gravel; its colour and texture detail must match the ground in the same light and the same level of detail (not a flat, blurry, textureless strip). NO tiling, NO mirrored or symmetric texture copies; road arms must not mirror each other and the junction must not look like a plus or star: make it a natural fork/crossing.
>
> Paint each of the 20 plates at the guide ellipse's place in the SAME visual language as the plates in image 4: a perspective-tilted ellipse, stone-framed, cobblestone inside, ground blending into the stone at the rim, and a soft contact shadow so it sits on the ground. Plates must clearly separate from the ground (dark stone frame and shadow; visible even on dark ground) and must not be identical grey-disc copies: stone layout differs per plate, but size and position match the guide (ellipse 307x141 px at 3072x2048).
>
> The road must END, painted, on the right in the castle forecourt (the large box): it must not fade into a pale circle; make the forecourt a flat yard of the same ground material as the road, blending at its edges, with NO trees, rocks, fences, plates, text or buildings inside (the game draws the castle there). Keep the box interior empty and calm.
>
> Do not add buildings, people, animals, text, logos, extra roads or extra plates. Exactly 20 plates. Guide lines, numbers, boxes or coloured marks must NOT appear in the scene. Keep important details (road, plates) out of the outer 8% strip at the left and right edges; let the landscape continue to the edges. Output: a single PNG, 3:2 (3072x2048 or the largest 3:2 you can give), uncompressed.

## Çıktı kuralı
- Dosya adı: `tablo_stage14_donus_yeni.png`; klasör: `notlar/inceleme/paket11/11c2/gelen/`. 3:2; 3:2 değilse `harita_baglama.py` merkezden kırpar ve raporlar.
- Bağlama: `python -E araclar/harita_baglama.py notlar/inceleme/paket11/11c2/gelen/tablo_stage14_donus_yeni.png harita_stage14_donus --yaz`; sonra `harita_ekran.py <bölüm> --etiket sonra`, `harita_denetim.py --mandal`.
- Tolerans: plaka merkezi <=12, yol ekseni <=16 birim; dışındaysa dönüşe ayrı yol/yuva verisi + bot32 koşusu. Boyalı plaka onaylanınca TABLO `plakaBoyali: true`.
