# 14. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The Temple of Elements on its frozen sea cliffs, in a cold bright morning: four ancient shrines, one for each power, stand in a ring of rune stones and only one of them can be awakened for this war. The chosen shrine glows; the other three lie dim under frost. Blue-and-gold banners stand on the temple wall, and far to the north the ridge is dark with snow-drift trails where the ice raiders will come.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Temple of Elements). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the TOP edge near the upper left (along the cliff line), runs south along the left coast, makes a wide round turn at the bottom, runs north through the meadow, makes a second wide round turn at the top, runs south again, turns east along the bottom clifftop and rises at the end to the courtyard on the headland in the lower right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the RING OF FOUR ELEMENT SHRINES on a rune-stone platform (upper right): a fire brazier, a stone water basin, a rough earth monolith and a carved wind spire, one of them glowing brightly with the others dim under frost, a shaft of pale gold light on the platform. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE FROZEN CLIFF EDGE along the bottom: broken ice plates and sea-ice against dark rock, a cold mist, a stranded wreck of a longship half in the ice (no people). (ii) DRIFTED SNOW TRAILS and huge frozen footprints coming down from the dark northern ridge at the upper left, as marks only (no creatures visible). (iii) THE TEMPLE'S OUTER WORKS around the castle on the right: low stone wall, rune-carved pillars with faint glow, blue-and-gold pennants. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a frozen sea-cliff coast with a temple of four elements: the sea and its sheer cliffs run down the whole left edge and along the bottom edge (pale blue sea-ice, cold water, dark rock), a cliff line and dark pine forest at the top edge; in the upper right a ring-shaped rune-stone platform with four small element shrines (fire, water, earth, wind), plates avoid it; the open frost meadow between the road's bends is calm ground with a few rocks where the tower plates go; the road is a gravel coast track that enters at the top cliff edge, follows the cliff line of the left coast down to the bottom, climbs and falls in two long soft U-turns through the meadow and then runs east along the bottom clifftop; right third: the temple stronghold's rise and courtyard on a headland in the lower right, at the foot of which the road arrives from the lower left. cold bright morning on a frozen coast, pale gold light
>
> LIGHT AND PERSPECTIVE: Cold bright pale-gold light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Element Mabedi: soğuk parlak sabah, buzlu kıyı uçurumu. Odak: dört element sunağı çemberi (sağ üst; biri parlıyor). İkincil: kıyıdaki buz ve gemi enkazı, kuzeyden inen kar izleri, mabedin rünlü dış duvarı. Yol üst kenardan girer, sol kıyının uçurum kenarından aşağı iner, iki kez dönerek (alt, üst) kıvrılır ve alt kıyı boyunca doğuya yürüyüp sağ alttaki mabet kalesine yükselerek varır. Kale = mabedin kalesi (G10).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
