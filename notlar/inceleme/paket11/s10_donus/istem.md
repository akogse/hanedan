# 10. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same ruin valley in deep winter, now the Valley of the Giants: the colossal fallen head lies under snow, its stone eyes dark, and the toppled gargoyle sentinels are half-buried beside broken pillars. Garrik, the former lord of the living, has come with the dead behind him, shown only by his banner and the trodden tracks: red-claw banners on poles beside the black rusty shields of the Varhol dead, and the dead are sent from two sides at once, as Iskar splits his old teacher's defence in two: the old road down the slope, and a second column crossing the frozen valley floor from the lower left to join the road in its low curve. Aldric's blue-and-gold banner stands on a barricade of broken spears.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Giants' Valley). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms: the main S road enters at the LEFT edge (middle height) as before; a second arm enters at the UPPER-LEFT corner, runs down along the left edge, then east along the high ground and joins the main road just before the ridge in the upper middle in a soft Y; both continue as one road down to the castle; no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the COLOSSAL FALLEN GIANT HEAD under snow in the upper right (above the castle road), its stone eyes dark, a pale blue-white shaft of light on its face, and a red-claw banner of Garrik planted on its brow beside the toppled gargoyle. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) GARRIK'S WAR SIGNS: red-claw banners on poles beside the black rusty shields and piles of rusty weapons of the dead, trampled snow (no gore). (ii) TWO ENCAMPMENT TRACES facing each other across the road: cold fire circles and tent poles under snow (the split attack). (iii) THE SECOND TRAIL crossing the frozen valley floor from the lower left: a trodden track with dropped torches and faint torch glows far away (the new road arm); Aldric's blue-and-gold banner on a barricade of broken spears (no figures). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: an old stone-ruin valley of the forgotten giants and the temple of the Stone Sentinels: dark forest fills the top edge and the bottom edge; weathered winged gargoyle statues stand on tall plinths among broken pillars on the open valley floor; in the upper right, above the castle road, lies the colossal fallen head of a giant statue half-buried in the earth (calm ground around it, plates avoid it); in the low centre a huge footprint hollow. The road enters at the left edge at middle height and runs through the valley floor in one wide soft S: down to the low ground at the lower left, up the long slope to a ridge in the upper middle, down again to the low ground at the lower right and up the last rise to the castle courtyard: ONE continuous road, no junctions, no crossings; the open ground in the road's bends is calm ground where the tower plates go. Right third: the castle's rise and courtyard. deep winter, cold blue-white light, steady snowfall
>
> LIGHT AND PERSPECTIVE: One cold blue-white light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite); snow drifting. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (kis); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Devlerin Vadisi: aynı kalıntı vadisi, kış, kar. Odak: karlı dev heykel başı, alnında Garrik'in kızıl pençe sancağı. İkincil: Garrik'in savaş işaretleri, karşılıklı iki kamp izi (bölünme), donmuş vadi tabanından gelen ikinci hat. YENİ KOL (G8e): ikinci kol sol alttan girer, alt dönemecin dibinde ana yola katılır. Arazi ilk ziyaretle AYNI. Kale = kış sprite'ı.

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
