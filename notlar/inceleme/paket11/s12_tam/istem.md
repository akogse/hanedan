# 12. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The last hour of the North Keep: a tall siege tower of the besiegers stands burning on the open ground in front of the keep, flames pouring from its top, a battering ram with a charred head lies at its foot, the keep's own outer gate behind it is scorched and broken, black smoke columns rise into the evening sky, and along the winding road abandoned carts, dropped bundles and a dropped blue-and-gold banner lie where the villagers fled; black-and-violet banners of the besiegers are planted along the ridge above. No figures anywhere.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Fall of the North Keep). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge near the top, runs east along the top of the pass, climbs and falls in four sharp hairpin switchbacks (long vertical legs), comes down on the far right, runs west along the bottom and hooks up to arrive at the foot of the castle's bridge at the lower left from the lower left; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THE BURNING SIEGE TOWER: a tall narrow wooden siege tower on four wheels standing alone on the open ground, orange flames pouring from its upper floors and black smoke rolling up from it, a charred battering ram at its foot and a dropped blue-and-gold banner on the ground beside it, no figure of any kind. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) ABANDONED CARTS ALONG THE ROAD: overturned carts, dropped bundles, a spilled grain sack and a lost child's toy lying on the road's shoulder, trails of dust and ash showing the flight (objects only, no figures). (ii) THE BESIEGERS' RIDGE: black-and-violet banners on tall poles and a line of dark siege engines (a catapult and a ram) on the ridge above the pass, drifting smoke, no people. (iii) BLACK SMOKE COLUMNS from the burning outbuildings of the keep rising into the evening sky, ember sparks drifting over the pass. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a smoky mountain pass below the besieged North Keep: dark scree, dead pines and black rock fill the top edge and the bottom edge; the open ground is trodden grey earth with scattered boulders; a tall burning siege tower stands alone on the open ground between two legs of the road (calm ground around it, plates avoid it); a siege camp's dark ridge rises at the far right; the road is a rutted cart track that enters at the upper left, runs east along the top, then climbs and falls in four sharp hairpin switchbacks between steep rows of scree (long vertical legs), comes down on the far right and runs west along the bottom to the castle at the lower left: the North Keep on a low rise, at the foot of which the road arrives from the lower left. smoky early evening, low orange glow through drifting smoke, cold blue shadows in the pass
>
> LIGHT AND PERSPECTIVE: Low orange firelight and dim evening light from the UPPER LEFT through smoke, short soft shadows falling to the lower right (the same as the castle and tower sprites); an orange glow only at the burning siege tower. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 9 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 9 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (hasar_hafif); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kuzey Kalesi’nin Düşüşü: dumanlı akşam, kuşatmanın son saati. Odak: açık zeminde yanan uzun kuşatma kulesi (kömürleşmiş koç başı, düşmüş mavi-altın sancak). İkincil: yol boyunca terk edilmiş arabalar, sırttaki siyah-mor sancaklar, kara duman sütunları. Yol sol kenardan (üst yükseklikte) girer, üst boyunca doğuya yürür, dikey sıralar halinde dört keskin dönüşle (serpantin) aşağı yukarı kıvrılır, en sağdan inip alt boyunca batıya yürür ve sol alttaki kaleye alttan varır. Kale = Kuzey Kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
