# 15. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The day the North Keep is retaken: the keep that fell in the winter lies battered but its walls stand, and its overgrown royal gardens run down the slope below it at sunset. The Bone King's dead banners still hang on the ruined outer gatehouse, black pennants hanging in rags, while Aldric's blue-and-gold banner is raised on the broken wall beside them. Wrecked siege engines and cold campfires of the dead army lie scattered over the lawns; battering rams stand in a line on the garden walk far at the left and new round shields lean stacked beside the road.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: North Keep). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (upper-middle height), runs east along a long garden walk at the top, makes a wide round turn at the right, comes back west along a middle walk, makes a second wide round turn at the left-centre and runs east along the long bottom walk, rising at the end to the courtyard on the right; like a garden labyrinth's winding path; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the RUINED OUTER GATEHOUSE of the North Keep on its low rise (lower left of the centre): a tumbled stone gate tower with the Bone King's black dead banners hanging in rags and a blue-and-gold banner just being raised on the broken wall beside them, the last sun lighting it. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) WRECKED SIEGE ENGINES of the dead army on the lawns near the road bend: a broken ram frame and a toppled siege tower, smoking embers, no gore. (ii) BATTERING RAMS on the garden road far at the left, small, standing in a line (the wave to come), with a few new round shields stacked beside the road. (iii) THE OVERGROWN ROYAL GARDEN: low clipped hedge walls and a hedge-maze block at the left, a cracked stone fountain and rose arbors gone wild between the lanes of the garden walk. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: the walled overgrown royal garden below the North Keep, a clipped HEDGE-MAZE GARDEN: dark pine and cypress forest fills the top edge and the bottom edge; low clipped hedge walls and a hedge-maze block (calm dark green, plates avoid it) frame the garden corridors at the left, and in the lower left stand the ruined outer gatehouse of the keep (a tumbled stone gate tower on a low rise) and the old garden wall; the road is a gravel garden walk that winds through the garden in three long lanes joined by wide round turns, like the paths of a garden labyrinth; the open lawns, rose terraces and gravel courts between the lanes are calm ground where the tower plates go; a broken stone fountain stands on a lawn between the lanes. Right third: the keep's rise and courtyard at the foot of which the road arrives. ONE continuous road, no junctions, no crossings. golden sunset, long warm light, smoke on the horizon
>
> LIGHT AND PERSPECTIVE: One warm low sun from the UPPER LEFT, long soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (hasar); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kuzey Kalesi: gün batımı, kale geri alınıyor. Odak: yıkık dış kapı kulesi (ölü sancaklar inerken mavi-altın sancak kalkıyor). İkincil: kırık kuşatma makineleri ve közler, koçbaşı hattı, yabanıllaşmış kraliyet bahçesi (labirent, çeşme). Yol soldan girer, labirent bahçenin üç uzun yürüyüş yolunda kıvrılarak (üst, orta, alt) ilerler ve sağ ortadaki kaleye alttan yükselerek varır. Kale = Kuzey Kalesi (G10; hasarlı sprite, sur ayakta).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
