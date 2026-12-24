# PAKET 11c-1b: s12 dönüş (bölüm 24 "Kuşatma Hendekleri") İKİNCİ TUR: yuva yeniden düzeni + hikâye dolgusu + dar kale önü (N187/N188/N189)

Temel = GELEN prototip (`1_gelen_prototip_1536.jpg`; ışığı, yolu, plaka dili tuttu: KORU). Değişenler: (a) plakalar yeni yerlere (7 plaka silinir, 4 yeni konur: toplam 20 -> 17), (b) kale önü kutusu kalenin ayak izi + 40 birime DARALTILDI, dışı boş tarla DEĞİL, (c) boşluklar bölümün hikâyesiyle dolar. Tolerans/bağlama: `araclar/harita_baglama.py`. Hazırlayan: `araclar/harita_tuval.py` (`uret(..., spots=, kale_pay=40, sahne_yol=)`), `araclar/yuva_yarar.py`.

## ChatGPT'ye verilecek dosyalar (sırayla)
1. `1_gelen_prototip_1536.jpg` (TEMEL: ışık, yol, plaka dili, çit/ağaç/ateş korunur)
2. `2_duzen_1536.jpg` (YENİ düzen kılavuzu: kahverengi şerit = yol (AYNI), gri elipsler = 17 plakanın YENİ yeri, kutu = kale ayak izi + 40 birim (düz yol sonu avlusu). Sahnede ÇİZİLMEZ)
3. `3_duzen_numarali_1536.jpg` (numaralı: 17 plaka; kale kutusu sarı; görüş bandı çizgileri)
4. `6_degisiklikler_1536.jpg` (KIRMIZI X = bu plaka SİLİNİR (yerini zemin/dolgu doldurur); YEŞİL = YENİ plaka yeri; işaretsiz plakalar AYNEN kalır)
5. `7_dolgu_bolgesi_1536.jpg` (açık mavi = dolgunun serbest olduğu yerler; koyu = yol, plaka, kale kutusu: ORAYA nesne KONMAZ)
6. `../11c1/s8t_stil_plaka_yol.jpg` (plaka stil referansı)
İsteğe bağlı: `4_oyun_alani_1536.jpg` (görüş dışı karartılmış).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP: The North Keep, home of Aldric's grandfather, fell in stage 22: Aldric held the road while the people were evacuated, and he lowered his banner but never let it touch the ground. Now the Varhol Commander (the Bone King's dead knight) and Iskar hold the ruins of the keep, in a winter dusk. The dead army has dug zigzag siege trenches into the snowy slopes: this map is Aldric's defence line on the evacuation road, in the shadow of those trenches ("Siege Trenches").
>
> I attached six images. Image 1 is the BASE painting: keep its cold winter-dusk light, the road (exact position and width), the style of the stone-ringed plates, fences, pines, fires and smoke, sky and mountains EXACTLY. Image 2 is a layout-only guide (do NOT draw guides): brown band = the road (unchanged); grey ellipses = the 17 plates in their NEW places; the box = the castle forecourt. Image 3 is the same layout numbered. Image 4 shows the CHANGES: a red X = delete this plate (paint ground/fill in its place), green = a NEW plate here, unmarked plates stay as they are. Image 5 shows where extra scenery may go (light blue) and where nothing may be added (dark: road, plates, castle box). Image 6 is the style of the plates.
>
> CHANGE 1, plates: delete the 7 red-X plates and paint the 4 new plates at the green places, in exactly the plate language of the existing ones (tilted ellipse, stone ring, cobblestone inside, snow at the rim, contact shadow). Exactly 17 plates in total. Do not move or redraw the other 13 plates.
>
> CHANGE 2, castle forecourt: the box in image 2 is now small (the castle's footprint plus a margin). Keep the inside of the box a calm, flat yard of the same earth-mud as the road, the road reaching it painted (not fading). Everything OUTSIDE the box that used to be the large flat brown field must be filled with snowy slopes, rock outcrops, drifts, broken palisades and the story objects below: there must be no flat straight-edged field anywhere.
>
> CHANGE 3, story scenery (only on the light-blue free areas, never on the road, plates or the castle box; density rises toward the edges, the centre play area stays readable; objects must follow the scene's light and perspective, no copy-pasted repeats):
> (a) SIEGE TRENCHES (the source of the map's name): zigzag trench lines dug by the dead army, filled with snow, ice-crusted wooden supports, rows of sharpened stakes; at the trench mouths rusted BLACK Varhol shields and bone marker poles with a faint, SPARSE pale ice-blue magical glimmer.
> (b) THE TRACE OF THE EVACUATION: abandoned peasant carts and hand sleds beside the road, dropped bundles, a broken lantern, and the footprints of a crowd in the snow leading from the castle side back to the LEFT.
> (c) THE FALL OF THE KEEP (the distant wall in the background): a burnt breach, a collapsed turret, smoke still rising; the banners on the walls must be torn BLUE with a GOLD LION (the kingdom's colours). REMOVE ALL RED from the banners: the red banners in image 1 suggest the Red Claw faction; the enemy in this stage is Varhol, so no red banners anywhere.
> (d) ALDRIC'S LAST DEFENCE: an overturned kingdom barricade, broken spears and clusters of arrows stuck in the ground.
> FORBIDDEN: blood, corpses, wounded people, gore (this is a 13+ game); bones only on the Varhol marker poles and a few old bones in the trench; no text, logos, extra roads, extra buildings or people.
>
> Keep plate and road contrast against the ground at least 3:1 (dark stone rims and shadows). Keep important details out of the outer 8% strip on the left and right (let the landscape continue). Output: a single PNG, 3:2 (3072x2048 or the largest 3:2), uncompressed.

## İstem (Türkçe özet)
> Bu haritanın hikâyesi: Kuzey Kalesi (Aldric'in dedesinin evi) 22. bölümde düştü; Aldric halkı tahliye ederken yolu tuttu, sancağı indirdi ama yere düşürmedi. Şimdi kalenin enkazını Varhol Komutanı ve Iskar tutuyor (kış alacakaranlığı); ölü ordu karlı yamaçlara zikzak kuşatma hendekleri kazdı. 1. görsel TEMEL (ışık, yol, plaka dili AYNEN). Değişiklikler: 7 plaka (kırmızı X) silinir, 4 yeni plaka (yeşil) konur: toplam 17. Kale kutusu küçüldü (ayak izi + 40 birim): kutunun içi sakin düz avlu, dışındaki eski düz tarla kar, kaya, kazık ve hikâye nesneleriyle dolar. Dolgu yalnız açık mavi alanlarda (yol, plaka, kale kutusu üstüne değil): (a) zikzak kuşatma hendekleri, buzlu ahşap destekler, sivri kazık sıraları, hendek ağızlarında paslı kara Varhol kalkanları ve kemik işaret direkleri (soluk mavi büyü ışıltısı, az); (b) yol kenarlarında terk edilmiş köylü arabaları, el kızakları, bohçalar, kırık fener, karda kalabalığın kaleden SOLA giden ayak izleri; (c) arka plan surunda yanık gedik, çökmüş burç, tüten duman, sancaklar yırtık MAVİ zeminli ALTIN ASLAN (KIZIL SANCAK YOK: Kızıl Pençe'yi çağrıştırıyor); (d) devrik krallık barikatı, kırık mızrak ve ok kümeleri. Kan, ceset, yaralı yok (13+). Çıktı: tek PNG, 3:2.

## Çıktı ve kabul
- Dosya: `tablo_stage12_donus_yeni2.png` -> `../11c1/gelen/`; bağlama: `python -E araclar/harita_baglama.py <dosya> harita_stage12_donus --yaz` (plaka yeri artık YENİ düzenle ölçülür: `s12b_duzen.json`).
- Kabul: plaka (gözle + otomatik) <=12 birim, 17 plaka; yol ekseni p90 <=16 (prototip 17,9); kale çizilince görünen düz alan < %3 (prototip %6,1-6,7); kızıl sancak yok; plaka/yol karşıtlığı >=3:1 (şimdi 1,05: ölçü yöntemi renk-luminans oranı, bkz. harita_denetim); hikâye nesneleri yol/plaka/kale kutusu üstünde değil.
- Veri (uygulama onaya bağlı: `onay_bekleyen.md` "Yuva yeniden düzeni s12 dönüş"): yuvalar 17 (`yeni_yuva_s12d.json`), bot denge koşusu sonucu `yuva_yarar.md`. TABLO.zor, yıldız eşikleri, kayıt biçimi DEĞİŞMEZ.
