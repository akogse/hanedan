# 5. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: Storm Hill at dusk, the day the ravens come: the lone stone watchtower of the hill stands on its knoll, its beacon basket lit, while a dark flock of ravens gathers in the clouds above it and circles in a spiral; a last gold shaft of light falls on the tower and the heather. The mountain eagles' aerie, a few big empty nests on the rocks, stands below the tower.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Storm Hill). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the BOTTOM edge near the lower left, climbs along the left side, runs east across the top of the moor, turns back in a wide hook at the right, runs west across the middle, turns back in a wide hook at the left and runs east along the bottom to the castle's gate at the bottom centre, rising up-right at the end; a serpentine with two wide hooks, no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the LONE STONE WATCHTOWER on its grassy knoll at the lower right inside the loop of the road with its beacon basket burning, a huge dark flock of ravens spiralling above it in the storm clouds and one gold shaft of light on its stones. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE EAGLE AERIE: three big nests on rock ledges near the tower with a few feathers (nests only, no birds near the road). (ii) THE RING OF STANDING STONES on the rise near the top right, dark against the sky, a few ravens perched on them. (iii) BENT DEAD TREES AND HEATHER blown flat by the wind, a torn blue-and-gold pennant on a pole beside the road. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a wind-swept heather moor hill: purple heather, grey rock outcrops and a few bent dead trees fill the top edge and the bottom edge. The castle stands at the bottom centre on a low rise. ONE continuous road enters from the BOTTOM edge at the lower left, climbs the far left slope of the moor, runs east along the high crest at the top, loops around a broad hook at the far right (a wide U-turn), runs back west across the middle of the moor, loops around a second broad hook at the left, and then runs east along the foot of the moor and rises up-right to the castle's gate from the lower left: a serpentine with two wide hooks, no junctions, no forks, no crossings. On a low grassy knoll at the right inside the lower loop stands a lone stone watchtower (Storm Hill's old watch post, calm ground around it, plates avoid it); a ring of tall standing stones on a rise near the top right; the open heather between the legs of the road is calm ground where the tower plates go. heavy dusk, storm clouds gathering, a last gold shaft low on the ridge
>
> LIGHT AND PERSPECTIVE: One last low gold light from the UPPER LEFT under heavy storm clouds, long soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 9 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 9 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Fırtına Tepesi: ağır alacakaranlık, kuzgun siluetleri. Odak: yalnız taş gözcü kulesi (yanan işaret ateşi, üstünde dönen kuzgunlar; sağ alt). İkincil: kartal yuvası, dikili taşlar, rüzgârda yatan fundalar. Yol alt kenardan girer, sol yamaçtan çıkar, üst sırtta doğuya gider, sağda geniş çengelle döner, ortada batıya, solda ikinci çengelle döner ve alt etekten doğuya giderek alt ortadaki kaleye sol alttan varır. Kale = tepenin gözcü kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
