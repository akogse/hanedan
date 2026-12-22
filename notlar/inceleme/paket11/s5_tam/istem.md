# 5. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: Storm Hill at dusk, the day the ravens come: the lone stone watchtower of the hill stands on its knoll, its beacon basket lit, while a dark flock of ravens gathers in the clouds above it and circles in a spiral; a last gold shaft of light falls on the tower and the heather. The mountain eagles' aerie, a few big nests on the rocks, is being set up below the tower, ready to strike what comes from the sky.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Storm Hill). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LOWER-LEFT corner, runs east along the foot of the ridge, turns north and climbs a long slope up the left of the picture, runs east across the top, turns south and descends a long slope in the middle, then runs east along the foot of the ridge and rises gently to the castle at the right side; two rounded hairpin-like turns, no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the LONE STONE WATCHTOWER on its grassy knoll in the middle left between the two legs of the road with its beacon basket burning, a huge dark flock of ravens spiralling above it in the storm clouds and one gold shaft of light on its stones. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE EAGLE AERIE: three big eagle nests on rock ledges near the tower with a few great eagles perched, watchful (no gore). (ii) THE RING OF STANDING STONES on the rise in the upper right, dark against the sky, a few ravens perched on them. (iii) BENT DEAD TREES AND HEATHER blown flat by the wind, a torn blue-and-gold pennant on a pole beside the road. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a wind-swept heather moor ridge: purple heather, grey rock outcrops and a few bent dead trees fill the top edge and the bottom edge. The road enters at the LOWER-LEFT corner, runs east along the foot of the ridge, turns north up the first long slope, runs east across the high top of the moor and turns south down a second long slope, then runs east along the foot of the ridge, rising gently to the castle on its rise at the right side: a vertical zigzag of two long legs, ONE continuous road, no junctions, no crossings. In the middle, on a low grassy knoll between the two legs of the road, stands a lone stone watchtower (Storm Hill's old watch post, calm ground around it, plates avoid it); in the upper right, above the castle, a ring of tall standing stones on a rise; the open heather between and beside the legs is calm ground where the tower plates go. Centre-right: the castle's rise and courtyard, the road arrives at it from the lower left. heavy dusk, storm clouds gathering, a last gold shaft low on the ridge
>
> LIGHT AND PERSPECTIVE: One last low gold light from the UPPER LEFT under heavy storm clouds, long soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO road, NO plates, NO castle, NO focal scene and no text in them; do not paint the hatching. The road enters exactly at the left edge of the central area; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Fırtına Tepesi: ağır alacakaranlık, kuzgun sürüsü. Odak: yalnız taş gözcü kulesi (yanan işaret ateşi, üstünde dönen kuzgunlar; sol orta). İkincil: kartal yuvası, dikili taşlar, rüzgârda yatan fundalar. Yol sol alt köşeden girer, ilk uzun yamaçtan çıkıp tepenin üstünden geçer, ikinci yamaçtan inip sırtın eteğinden sağ ortadaki kaleye sol alttan varır. Kale = tepenin gözcü kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
