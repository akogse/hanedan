# 11. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: A cemetery at night where the dead are being called: low cold mist drifts between long rows of leaning gravestones, open graves with fresh heaps of earth line the paths, pale ghost-lamps float over the stones, and at the heart of the field an old stone crypt has its iron door ajar with a pale blue-green light seeping out; carved black-and-bone banners of the necromancer hang from the cemetery gate and fence posts. No figures anywhere.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Graveyard of Whispers). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms: one enters from outside the picture at the LEFT edge in its upper part (about a quarter of the way down), the other at the LEFT edge in its lower part (about two thirds of the way down); they run east, join in a Y near the left-centre of the cemetery and continue as ONE wide road in a single wide S to the castle at the middle right, arriving at the foot of the castle's bridge from the lower left; no other junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THE WHISPERING CRYPT: an old moss-covered stone crypt in the middle of the cemetery with its heavy iron door standing ajar, a pale blue-green light and a thin column of cold mist seeping out of the doorway, a ring of leaning gravestones and freshly opened graves around it, carved bone-white runes glowing faintly on the lintel (abstract marks only), no figure of any kind. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) OPEN GRAVES AND FRESH EARTH: rows of freshly opened graves with heaps of dark earth and dropped spades along the paths between the legs of the road, tilted gravestones and stone urns around them (objects only, never on the road). (ii) GHOST-LAMPS AND MIST: pale blue lanterns floating low over the stones and cold mist curling between the graves, glowing marks drawn in the earth. (iii) THE CEMETERY GATE AND FENCE: a rusted iron gate with bone-white finials and black-and-bone banners on fence posts at the edges of the field, half lost in the mist. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: an old cemetery at night under cold blue-green moonlight: dead trees, black rock and low mist fill the top edge and the bottom edge; the open ground is dark damp earth laid out with long rows of leaning gravestones and freshly opened graves between the legs of the road; at the heart of the field stands the old stone crypt with its door ajar (the focal point, calm ground around it, plates avoid it); a rusted iron gate and fence posts with black-and-bone banners stand at the edges; two dirt paths enter from the LEFT edge of the picture, one in its upper part and one in its lower part and join in the cemetery before a single wide S carries the road to the castle at the middle right: the cemetery's watch keep on a low rise, at the foot of which the road arrives from the lower left. a cold blue-green night, low mist, a faint pale glow from the old crypts
>
> LIGHT AND PERSPECTIVE: One cold blue-green moonlight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite); pale glow only at the crypt doorway and the floating lanterns. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 11 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 11 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (gece); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Fısıltılar Mezarlığı: soğuk mavi gece, alçak sis. Odak: mezarlığın ortasında kapısı aralık, soluk ışık sızdıran eski taş mezar odası. İkincil: açık mezarlar ve taze toprak, süzülen mavi fenerler, paslı kapı ve kara-kemik sancaklar. İki yol kolu vardır: biri sol kenarın üst bölümünden, öbürü sol kenarın alt bölümünden girer; iki kol soldaki mezarlık yolunda birleşir (Y) ve tek geniş S ile sağ ortadaki kaleye alttan varır. Kale = mezarlığın bekçi kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
