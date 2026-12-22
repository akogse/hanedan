# 9. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: Ash falls like grey snow from a pale sky over an old border burial ground where no fire burns: the earth over the old graves is cracking and heaving, a burst grave mound in the middle of the field spills a pale glow and bone-dust, long rows of tilted grave markers are crowned with ash drifts, and black marker poles with ash-grey banners stand along the edges, all leaning the same way, toward the border the ash comes from. No figures anywhere.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Ash Rain). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge near the top, runs east along the top of the burial field, turns south and doubles back west along the lower field in two long wide turns between the rows of graves, then hooks up to arrive at the foot of the castle's bridge at the middle left from the lower left; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THE BURST GRAVE MOUND in the middle of the burial field: the earth heaved up and split open, a cracked stone slab thrown aside, pale bone-dust glow and a thin column of grey ash swirling up out of the pit, tilted grave markers around the rim, a black marker pole with a torn ash-grey banner leaning over it, no figure of any kind. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) LONG ROWS OF GRAVES: straight rows of low earth mounds and tilted stone markers, ash drifted against each one, several mounds freshly cracked open, running along the open ground between the legs of the road (never on the road). (ii) THE BLACK MARKER POLES: tall black poles with ash-grey banners and white tally marks cut into them, leaning in the same direction along the edges of the field, as marks of the border power the ash comes from (poles, banners and marks only). (iii) THE FAR RUINED CHAPEL AND DEAD TREES in the background at the edge of the field, half hidden in falling ash, with a faint pale glow in its empty window. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: an old border burial ground under falling ash: dead trees, ash drifts and low black rock fill the top edge and the bottom edge; the open ground is grey ash-soil laid out in long straight rows of low grave mounds and tilted grave markers (rows run between the legs of the road, never across it); in the middle of the field one burst grave mound with its slab thrown aside is the focal point (calm ground around it, plates avoid it); a ruined chapel and dead trees stand far off at the right edge; the road is a grey ash-dusted track that enters at the upper left, runs east along the top of the field, comes back west in two long wide turns between the grave rows and hooks up to the castle at the middle left: the burial ground's stronghold on a low rise, at the foot of which the road arrives from the lower left. pale grey afternoon under falling ash, dim flat light, a faint cold glow in the cracks of the earth
>
> LIGHT AND PERSPECTIVE: Dim flat pale-grey light from the UPPER LEFT through falling ash, short very soft shadows falling to the lower right (the same as the castle and tower sprites); only a faint cold glow in the cracked pit and the chapel window. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 11 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 11 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kül Yağmuru: soluk gri öğleden sonra, yağan kül. Odak: mezarlığın ortasında patlamış mezar höyüğü (çatlak levha, kemik tozu ışığı). İkincil: uzun mezar sıraları, hep aynı yöne eğik kara sınır direkleri, uzak yıkık şapel. Yol sol kenardan (üst yükseklikte) girer, üst kenar boyunca doğuya yürür, aşağı inip geri döner, mezar sıraları arasında iki kez dönerek batıya yürür ve sol ortadaki kaleye alttan varır. Kale = sınır mezarlığının kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
