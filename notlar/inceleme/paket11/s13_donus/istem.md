# 13. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same valley, years of forging later: Thorgar's forge has grown into the Smiths' Town, timber and stone houses around the forge square, every chimney lit, at a frosty night. The Ice Trolls have come down from the north behind a giant ice chieftain and besiege the town; hoarfrost whitens the roofs and the road. The old road runs as before, but this time a second column of ice trolls comes down a new snowy trail out of the northern pass at the upper left and joins the road at the top of the crest. The Bone King himself watches from a ridge far to the north, a pale crowned figure at the edge of the light.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Smiths’ Town). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms, both entering from outside the picture at the LEFT: the MAIN arm enters at the upper-left corner, runs east along a high terrace, turns south down a field boundary, runs east along the middle terrace, turns south again, runs east along the bottom meadow, turns north and climbs to the courtyard on the upper right; the SECOND arm (the new snowy track) enters at the lower-left corner, runs east along the very bottom of the valley and merges softly into the main road on the lower meadow; every turn is a rounded right angle; no other junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THE SMITHS' TOWN FORGE SQUARE in the upper middle (above the road): the great forge with its furnace roaring orange, the town's anvil and the ring of frost-white timber houses around it, every window lit, defenders' blue-and-gold banners and Thorgar's anvil sign, hoarfrost on the roofs. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE SECOND TROLL COLUMN coming down a new snowy trail out of the northern pass along the lower valley from the west: a line of huge pale ice trolls with a giant ice chieftain at its head, the trodden track clearly visible (the new road arm), no gore. (ii) FROSTED SMITH HOUSES in the left with smoking chimneys, frost on the roofs, a quench trough iced over. (iii) A PALE CROWNED FIGURE far to the north on a ridge at the edge of the picture, a small silhouette with a faint violet glint (the Bone King watching). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a mountain valley where the dwarf-smith Thorgar has set up his forge: dark pine forest and rock fill the top edge and the bottom edge, a thin waterfall and stream in the far upper-left corner; in the upper middle, above the road, stands the forge square (a stone-walled yard with a roaring furnace, an anvil, stacked round shields and a ram-headed battering ram on a cart), and in the left a few timber smith huts; the road enters at the UPPER-LEFT corner high in the valley, runs east along a terrace, turns south down a field boundary, runs east along the middle terrace, turns south again and runs east along the lower meadow, then turns north and climbs to the castle courtyard on the upper right: right-angled terrace and field-edge turns, all rounded, ONE continuous road, no junctions, no crossings; the open meadow inside the turns and beside the road is calm ground where the tower plates go. Upper right: the castle's rise and courtyard; the road arrives at it from the lower left. frosty night, orange forge glow against cold blue moonlight
>
> LIGHT AND PERSPECTIVE: Warm orange forge and window light against one cold blue moonlight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (gece); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO road, NO plates, NO castle, NO focal scene and no text in them; do not paint the hatching. The road enters exactly at the left edge of the central area; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Demirciler Kasabası: aynı vadi, yıllar sonra ocak kasabaya dönmüş, kırağılı gece. Odak: ocak meydanı ve çevresindeki ışıklı evler (üst orta). İkincil: vadi tabanından gelen ikinci buz trolü hattı (yeni yol kolu), kırağılı evler, uzakta izleyen Kemik Kral siluetü. YENİ KOL (G8e): ikinci kol sol alt köşeden girer, alt çayırda ana yola katılır. Arazi ilk ziyaretle AYNI. Kale = gece sprite'ı.

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
