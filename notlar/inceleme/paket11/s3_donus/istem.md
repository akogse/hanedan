# 3. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same pass seasons later: Frozen Pass in deep winter, under siege. The waterfall on the raven crag has frozen into a wall of blue ice; snow lies over the cliffs, the scree and the raven nests, and the road is a trodden track through the snow with a thin ice crust at its edges. Under the snow near the bend lie the remains of the siege: abandoned bandit shields and broken ballista bolts, a cold dead campfire. Faint cold runes glow far away beneath the ice. The pass keep's gate is shut and snow-banked. This time the siege does not only come up the old road: a second bandit and goblin column crosses the snow-covered ridge from the upper left on a trodden new trail and joins the road at the top of the saddle.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Frozen Pass). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms, both entering from outside the picture at the LEFT edge: the MAIN arm enters at the middle left, dips down the lower left and climbs in a long soft S towards the pass saddle in the upper middle; the SECOND arm enters at the upper left, runs east across the high snow slope below the raven crag and merges with the main arm exactly at the crest of the saddle; from the merge the single road comes down the right-centre in a long soft curve and runs east along the bottom of the pass to the courtyard on the right; no other junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the FROZEN WATERFALL and ice-sheeted rock wall of the upper-left crag: a tall curtain of blue-white ice with snow-capped raven nests on the rock beside it and a few black ravens, one pale cold shaft of light on the ice. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) SNOW-COVERED RAVEN NESTS and a few black raven silhouettes on the cliff edges, drifting feathers. (ii) THE SIEGE LEFT BEHIND under the snow near the road bend: a heap of abandoned bandit shields, broken ballista bolts, a dead campfire (the Red Claw crest is NOT readable). (iii) THE SECOND SIEGE COLUMN on the high snow trail: a thin line of dark figures and torches trudging across the snow slope from the upper left (the new road arm), their trodden track clearly visible. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a high mountain pass between steep rock walls. Rock cliffs and scree fill the top edge and the bottom edge. The road enters at the left edge in the middle of the picture, winds down and then climbs in a long soft S over the pass saddle in the upper middle, comes down the right-centre and runs east along the bottom meadow of the pass to the castle courtyard on the right: ONE continuous road, no junctions, no crossings. In the upper left, on the cliff wall above the road, stands the tall crag where the ravens nest, with a waterfall coming down its face; the open flats inside the road's bends (scree, boulders, a few dwarf pines) are calm ground where the tower plates go. Right third: the pass keep's low stone outer wall and gate works at the foot of a rise; the castle's courtyard is at its foot and the road arrives at it along the bottom of the pass. deep winter, cold blue-white light, light snowfall
>
> LIGHT AND PERSPECTIVE: Cold blue-white winter light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Donmuş Geçit: aynı geçit, mevsimler sonra, kış. Odak: donmuş şelale ve buz kaplı kaya (ışık huzmesi). İkincil: karlı kuzgun yuvaları, kar altında kuşatma izleri (kalkanlar, kırık oklar), uzakta soluk rünler. Yol ve arazi ilk ziyaretle AYNI. Kale = geçidin taş kulesi (G10; kar ve buz altında, kapı kapalı). YENİ YOL KOLU (G8e): ikinci kol sol üstten kar yamacından girer ve eyerin tepesinde ana yola katılır; ilk ziyaretin yolu aynı kalır.

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
