# 1. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The first goblin raid on the Border Outpost. At dawn the morning mist has not yet lifted and the forest fills with fiery eyes and torches; the first towers are being raised and the outpost is still whole, its stone watchtower flying the fresh blue-and-gold banner. A single thin plume of smoke rises from the forest edge where the first torches passed.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Border Outpost). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (lower left), runs east along the bottom forest edge, turns up the middle of the picture around the foot of a low ridge, arches over its top, comes down the other side in a long soft curve and runs east along the bottom meadow to the courtyard on the right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the stone watchtower of the Border Outpost, a lone, tall and slender ancient signal tower with a wooden beacon-fire platform at its top (it must not look like the tower plates' towers that the player builds), standing whole on its low rocky knoll (upper left of the centre), a fresh blue-and-gold banner on its roof, with one warm shaft of sunrise light breaking through the mist onto it. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE FIRST TORCHES: a ragged line of goblin torches and glowing eyes at the dark forest edge at the top and left, where the road enters; trampled undergrowth and a few felled saplings there. (ii) THE OUTPOST'S OUTER WORKS around the castle on the right: a stake palisade, a short stretch of stone outer wall and barrels and crates by the courtyard, blue-and-gold pennants. (iii) A thin smoke plume from the forest edge and a few arrows stuck in the ground near the road bend (first volley). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a low forest-clearing meadow valley. A dense pine forest fills the top edge (the goblins come out of it) and the bottom edge; the road enters at the left edge low in the picture, follows the forest edge east, then climbs the middle of the valley and arches over a low ridge. The open meadow left of the climbing road holds a low rocky knoll (the Watch Hill, upper left, where the stone watchtower stands); the meadow under the arch and the meadow right of the descent are calm grass with a few rocks: that is where the tower plates go. Right third: a low rocky rise with the outpost's outer wall and stake palisade; the castle's courtyard is at its foot and the road arrives at it along the bottom meadow. early morning mist, day
>
> LIGHT AND PERSPECTIVE: One soft cool-warm light from the UPPER LEFT (sunrise through mist), short soft shadows falling to the lower right (the same as the castle and tower sprites). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Sınır Karakolu'na ilk goblin baskını: sabah sisi, ormandan meşale ve ateş gözleri; sağlam taş gözcü kulesi odak (taze sancak, sis aralığından ışık). Yol soldan girer, gözcü tepesinin üstünden geniş bir yay çizer, sağ alttan kale avlusuna iner. Kale = karakolun kendi taş kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
