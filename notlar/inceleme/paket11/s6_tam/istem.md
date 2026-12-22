# 6. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The Misty Marsh at dawn, the fog so thick that lanterns are needed at noon: reed islands joined by a wooden causeway over black water. On the largest island a shaman's healing camp stands on stilts, with warm fires, hanging herb bundles and a kettle of green steam, while the alchemist's half-built tower rises by the road. Beside the causeway a sealed letter is nailed to a post, its wax seal pressed with a claw mark; the blue-and-gold banner of the outpost hangs on the keep at the right.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Misty Marsh). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (upper height), runs east along a plank causeway, winds between the reed islands in long soft curves and arrives at the courtyard on the upper right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the SHAMAN'S HEALING CAMP on stilts on the biggest reed island in the right of the middle: a raised wooden platform with three warm glowing fires, bundles of herbs hanging from poles, a large kettle venting green steam, lanterns in the fog around it, one shaft of pale light through the mist. It must be the brightest, largest readable thing in the picture; no people. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE ALCHEMIST'S HALF-BUILT TOWER of timber and brick by the road with glass flasks and copper pipes (no people). (ii) THE SEALED LETTER nailed to a wooden post beside the causeway, a wax seal with a claw mark, a lantern hanging above it. (iii) SUNKEN BOARDWALKS, reed boats pulled onto mud banks and stakes with hanging lanterns across the marsh, fog drifting between the islands. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a reed marsh of black water and reed islands in thick fog: dark dead trees and reeds fill the top edge and the bottom edge; scattered black pools and reed islands; right of the middle the largest reed island carries the shaman's healing camp on stilts (calm ground around it, plates avoid it); a half-built alchemist's tower stands near the road; the road is a plank causeway and a muddy raised track that winds between the islands; the open mud-grass and reed islets between the bends are calm ground where the tower plates go; right third: the keep's rise and courtyard, the outpost keep standing on a firm hill at the edge of the marsh, at the foot of which the road arrives from the lower left. thick pale fog at dawn, the water green-grey, a few lantern lights
>
> LIGHT AND PERSPECTIVE: Soft diffuse pale light from the UPPER LEFT through thick fog, very short faint shadows falling to the lower right (the same as the castle and tower sprites), warm glow only at fires and lanterns. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 10 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 10 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Sisli Bataklık: şafakta yoğun sis. Odak: sazlık adasında kazıklar üzerinde şifa kampı (ateşler, otlar, yeşil buhar). İkincil: simyacı kulesi, kazığa çakılı mühürlü mektup, batık iskeleler. Yol soldan girer, sazlık adaları arasında ahşap geçitle kıvrılarak ilerler ve sağ ortadaki karakol kalesine alttan yükselerek varır. Kale = bataklık karakolu (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
