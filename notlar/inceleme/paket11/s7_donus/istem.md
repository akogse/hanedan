# 7. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same burnt clearing, days later, at night: the Caravan Graveyard. The camp has been abandoned and the ragged tent has collapsed into a heap of cloth and poles. Around the loop of the road lie the wrecks of the plundered caravans: overturned wagons, broken wheels, split barrels and crates, torn awnings, spilled coins and rolls of cloth in the ash. The fire pit is cold, the acid pits have crusted over and glow only faintly, the runestones at the upper right pulse blue. A thin trail of dropped lanterns and wheel ruts comes down from the top edge of the picture and joins the old road where it arcs over the top of the camp.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Caravan Graveyard). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms: the MAIN arm enters at the LEFT edge near the bottom, loops clockwise around the camp and curls up to the castle's stone bridge at the upper left; the SECOND arm (a new rutted track) enters at the TOP edge of the picture, runs south and merges softly into the main road where it arcs over the top of the camp; no other junctions, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): THE COLLAPSED CAMP in the middle of the loop: the fallen tent cloth over splintered poles, wrecked wagons stacked against it, spilled crates and coins, a faint ember glow and one pale shaft of moonlight on the pile. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) A ROW OF WRECKED CARAVAN WAGONS along the bottom of the clearing: overturned beds, broken wheels, torn striped awnings, split barrels and rolls of cloth in the ash (only objects, nothing alive). (ii) THE RUNESTONES at the upper right pulsing blue, a faint blue glow on the wet stones and moss around them, thin mist. (iii) THE SECOND TRAIL: a muddy track of deep wheel ruts and dropped lanterns coming down from the TOP edge of the picture past the runestones' side and joining the old road at the top of the loop, the ruts clearly visible (the new road arm). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a scorched, burnt-out forest clearing in warm brown earth under a smoky orange dusk: the bare dark ground is scattered with ash, embers and charred stumps; a ring-walled stone courtyard on a rocky knoll at the upper left (the castle's), a big ragged camp of crates, barrels and a patched tent in the middle, three bubbling green acid pits with thin acid streams on its right, a standing-stone trio with glowing blue runes at the upper right, a row of broken carts and a lean-to along the bottom. One broad dirt road makes a big loop around the camp. cold night, a thin silver moonlight through smoke, embers nearly dead
>
> LIGHT AND PERSPECTIVE: One cold silver moonlight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite); warm light only at dying embers and the faint acid glow. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 10 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 10 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (gece); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kervan Mezarligi: ayni yanik aciklik, gunler sonra gece. Odak: dongunun ortasinda coken kamp cadiri, devrik vagonlar, dokulmus sandik ve sikkeler. Ikincil: alt kenarda devrik kervan vagonlari, sag ustte mavi nabiz atan ruhtaslari, ust kenardan inen tekerlek izli yeni iz. YENI KOL (G8e): ikinci kol UST kenardan girer, asagi inip dongunun ust yayinda ana yola katilir. Yol ilk ziyaretle AYNI. Kale = gece sprite'i.

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
