# Paket 11c-1: PROTOTİP — s12 dönüş haritası yeniden boyama (N184)

Tek görsel, tek amaç: "yol sahneye boyanmış tek resim" mümkün mü? TUTARSA 11c-2..n (bkz. `../11c_plan.md`). Bu klasördeki her şey `python -E araclar/harita_tuval.py` ile üretildi (görsel çizilmedi).

## ChatGPT'ye verilecek 4 dosya (yükleme sırası)
1. **`s12d_simdiki.jpg`** (şimdiki sahne; atmosfer, kış, gökyüzü, uzaktaki sur, çit hatları KORUNACAK referanstır)
2. **`s12d_duzen_temiz_1536.jpg`** (SADECE DÜZEN: kahverengi şerit = yol, gri elipsler = 20 taş plaka yeri, büyük kutu = yolun bittiği kale önü düzlüğü. Bu bir kılavuzdur, sahnede ÇİZİLMEZ: yalnız konumlar)
3. **`s12d_ref_duzen_1536.jpg`** (aynı düzenin şimdiki sahne üzerinde numaralı hâli + 4 ekran oranının görüş bandı)
4. **`s8t_stil_plaka_yol.jpg`** (stil referansı, N186: s8 tam haritanın (bölüm 14) oyun içi 1:1 kesiti: boyalı yol + taş halkalı plakalar; merkez = yola en yakın yuva (1434,439, 14. yuva) ile yolun orta noktası, dünya birimi; `s8t_stil_plaka_yol.json`. Kesitteki kahraman, can barı ve kale kenarı referansa dahil DEĞİL, yok say. Önceki düz-disk referans `s12d_stil_plaka.jpg` aynı kusuru öğrettiği için KULLANILMADI ve silindi)
İsteğe bağlı: `s12d_oyun_alani_1536.jpg` (16:9 ve 19,5:9 görüş dışı karartılmış: karartılan bant oyuncuya hiç görünmez).

## İstem (Türkçe)
> Dört görsel ekledim. (1) Şimdiki kış savaş sahnesi: atmosferi, gökyüzünü, uzaktaki sur ve dağları, çit hatlarını, ateş ve dumanları, çam ormanını, ışığı ve rengi AYNEN koru. (2) Sadece düzen kılavuzu: kahverengi şerit yolun TAM konumu ve genişliğidir (sol kenardan giren iki kol ve üst koldan gelen üçüncü kol ortada birleşip sağdaki büyük düz alana uzanır), gri elipsler 20 plakanın TAM yeridir, sağdaki büyük kutu yolun bittiği kale önü düzlüğüdür. (3) Aynı düzenin sahne üzerindeki numaralı hâli. (4) Yol ve plaka stil referansı (başka bir haritadan kesit): yolun zeminle kaynaşması ve taş halkalı plaka dili.
>
> Şimdiki sahneyi bu düzene göre YENİDEN BOYA, tek bir bütün resim olarak: yol sahnenin içine boyanmış olsun, üzerine yapıştırılmış bir doku ya da şerit gibi görünmesin. Yolun kenarları karla, çamurla, taşla, çit ve ağaç köküyle kaynaşsın (yumuşak, düzensiz kenar; keskin kesik çizgi yok), yol yüzeyinde tekerlek izi, ayak izi, çamur, ezilmiş kar, çakıl olsun; yolun rengi sahnenin ışığına uysun (gri-kahve, kar eriği, nemli). Dokuda TEKRAR, AYNA ya da simetri kopyası OLMASIN; yolun iki kolu birbirinin aynası gibi görünmesin, birleşme noktası artı ya da yıldız işareti gibi durmasın, doğal bir kavşak olsun.
>
> 20 plakanın her birini kılavuzdaki gri elipsin yerine, 4. görseldeki taş halkalı plakalarla AYNI dilde boya: perspektifle yatık elips, çevresi taş çerçeveli, içi kaldırım taşı, kenarında kar ve otun taşa karışması, plakanın altında zemine oturan yumuşak gölge. Plakalar çevre zeminden net ayrılsın (koyu taş çerçeve ve gölge), gri disk kopyası gibi birbirinin aynısı olmasın: her plakada taşların dizilişi ve kar payı farklı olsun, ama boy ve konum kılavuzdakiyle aynı kalsın (elips 307x141 piksel / 3072x2048 ölçeğinde).
>
> Yol sağda, kale önü düzlüğünde (sağdaki büyük kutu) boyalı olarak BİTSİN: yol eriyip soluk bir daireye dönüşmesin; düzlük yolla aynı toprak-çamurdan, kenarları karla kaynaşan düz bir avlu olsun, içinde ağaç, kaya, çit, plaka, yazı ya da yapı OLMASIN (oyun oraya kale çizer). Kutunun içini boş ve sakin bırak.
>
> Yeni yapı, insan, hayvan, yazı, logo, ek yol, ek plaka ekleme. Plaka sayısı tam 20. Kılavuz çizgileri, numaralar, kutu ya da renkli işaretler sahnede GÖRÜNMESİN. Ekranın kenarlarındaki 8%'lik şeritte önemli detay (yol, plaka) olmasın; manzara kenarlara doğru kesintisiz sürsün. Çıktı: tek PNG, 3:2 (3072x2048 ya da verebildiğin en büyük 3:2), sıkıştırmasız.

## Prompt (English)
> I attached four images. (1) The current winter battle scene: keep its atmosphere, sky, distant wall and mountains, fence lines, fires and smoke, pine forest, lighting and colour EXACTLY. (2) A layout-only guide: the brown band is the EXACT position and width of the road (two arms enter from the left edge and a third arm comes from the top; they merge in the middle and run to the large flat area on the right), the grey ellipses are the EXACT places of 20 plates, the large box on the right is the flat forecourt where the road ends in front of the castle. (3) The same layout numbered over the scene. (4) A style reference crop from another map: how the road blends with the ground, and the stone-ring plate language.
>
> REPAINT the current scene to follow this layout, as ONE single, whole painting: the road must be painted INTO the scene, not look like a texture or strip pasted on top. Road edges must blend with snow, mud, stones, fences and tree roots (soft, irregular edges, no sharp cut lines); the road surface should show wheel ruts, footprints, mud, trampled snow and gravel; its colour must follow the scene's light (grey-brown, damp, snow melt). NO tiling, NO mirrored or symmetric texture copies; the road arms must not mirror each other and the junction must not look like a plus or star shape: make it a natural fork.
>
> Paint each of the 20 plates at the guide ellipse's place in the SAME visual language as image 4: a perspective-tilted ellipse, stone-framed, cobblestone inside, snow and grass blending into the stone at the rim, and a soft contact shadow under the plate so it sits on the ground. Plates must clearly separate from the ground (dark stone frame and shadow) and must not be identical grey-disc copies: stone layout and snow cover differ per plate, but size and position match the guide (ellipse 307x141 px at 3072x2048).
>
> The road must END, painted, on the right in the castle forecourt (the large box): it must not fade into a pale circle; make the forecourt a flat yard of the same earth-mud as the road with snow blending at its edges, with NO trees, rocks, fences, plates, text or buildings inside (the game draws the castle there). Keep the inside of the box empty and calm.
>
> Do not add buildings, people, animals, text, logos, extra roads or extra plates. Exactly 20 plates. Guide lines, numbers, boxes or coloured marks must NOT appear in the scene. Keep important details (road, plates) out of the outer 8% strip at the left and right edges; let the landscape continue to the edges. Output: a single PNG, 3:2 (3072x2048 or the largest 3:2 you can give), uncompressed.

## Çıktı kuralı
- Dosya adı: `tablo_stage12_donus_yeni.png`; klasör: `notlar/inceleme/paket11/11c1/gelen/` (kullanıcı oraya koyar ya da bana yolunu verir).
- Boyut: 3:2 (ChatGPT çoğunlukla 1536x1024 verir; 3072x2048 ideal). Oran 3:2 değilse `harita_baglama.py` merkezden 3:2'ye kırpar (kırpma yüzdesini raporlar), 3072x2048'e ölçekler.
- Bağlama: `python -E araclar/harita_baglama.py notlar/inceleme/paket11/11c1/gelen/tablo_stage12_donus_yeni.png harita_stage12_donus --yaz`; çıktı `baglama_harita_stage12_donus.md` (yol/plaka sapması, TABLO girdisi, KIRP/KTX). Sonra `python -E araclar/harita_ekran.py 24 --etiket sonra` (19,5:9 ve 4:3 oyun içi) ve `python -E araclar/harita_denetim.py --mandal`.
- Not: plaka oyunda KOD sprite'ıdır (`kule_zemin`, dönüşte `kule_zemin_kis` + kış tint'i). Boyalı plaka gelirse TABLO girdisine `plakaBoyali: true` yazılır: sprite çizimi atlanır, yuva işareti (dokunma/seçim/hitSpot) soluk halka (alfa .55) olarak kalır. KOD YOLU N186'da YAZILDI ve test edildi (`araclar/plaka_boyali_testi.py`, gerileme `t_plaka_boyali`, `plaka_boyali_kodu`); bayrak kapalıyken davranış aynı.

## KARARLAR (çalışan)
- **Düzen kaynağı = dönüş TABLO'su (`harita_stage12_donus`)**, tam s12'nin verisi değil: oyun mantığı (yürüme yolu, yuvalar, ankraj) dönüş girdisini okur; yeni resim ona oturmalı. Tam s12 düzeni de benzer (3 kollu, 20 yuva) ama kale (1773,957) ve yol bitişi farklı; istenirse `harita_tuval.py harita_stage12_tam` aynı tuvalleri tam düzenle üretir.
- **Yol genişliği 76 px** (3072 ölçeğinde; şimdiki dönüş yolundan ölçüldü ~70-80).
- **MEVCUT TABAN (önemli bulgu):** şimdiki dönüş resmi YOLA UYMUYOR: yol ekseni sapması p90 24,8 / azami 28,9 birim (tolerans 16; `harita_baglama.py --taban`), üst kolda ~38 birim (kılavuz çizgisi boyalı yolun solunda). Yani düşman bugün boyalı yolun kenarında yürüyor; yeni resim bunu da kapatmalı.
- **4:3 oyunda 16:9 tuvaldir** (Es(): genişlik <1920 ise 1920'ye sabit; 4:3 ekranda siyah üst/alt bant): 4:3 ayrı kompozisyon istemez.
- **Yan şeritler bu pakette YOK**: s12 dönüşün oyun alanı bandı 1132 birim (>1030) olduğundan 16:9'da 125 px, 19,5:9'da 253 px düz ara zemin sürer; çözüm 11c-2 genişletmesi (ex=336; N183) — bilinçli sıra: önce boyama, sonra genişletme.
