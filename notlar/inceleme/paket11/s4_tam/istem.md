# 4. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The Stone Bridge, the river's only crossing, by day. Stacked round shields and spears stand against the far side of the bridge while the old mine shafts on the banks are being worked again: ore carts, timber frames and thin smoke. Upstream a half-ruined old aqueduct stands over the water. The bridgehead keep's blue-and-gold banner flies at the right. On the road beside the bridge lie shields, one scraped bare of its crest.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Stone Bridge). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the TOP edge near the upper left, runs down the west bank of the diagonal river close to the water, crosses the river on the one stone bridge in the middle of the picture, climbs the east bank in a curve and rises to the courtyard on the upper right; no junctions, no forks; the road crosses the river only on the bridge. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road; the only exception is the flat, wide stone bridge in the middle where the road crosses the river (the bridge is about two road widths long, clearly readable, not an arch you walk through).
>
> FOCAL SCENE (largest, brightest, readable at first glance): the WORKING MINE SHAFT on the east bank at the top centre of the valley beside the first broken arches of an old aqueduct: a timber-framed shaft mouth with ore carts, a plume of dust-smoke and warm sunlight on the stone, the river sparkling beside it. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) STACKED SHIELDS AND SPEARS leaning against a barricade on the far side of the bridge, with torn banners (no people). (ii) THE SECOND MINE SHAFT on the upper right bank with ore carts and a stack of timber (the mines of the Royal Mine). (iii) THE BRIDGEHEAD KEEP'S OUTER WORKS around the castle on the right: low stone outer wall and fence, blue-and-gold pennants; a bandit shield with a scraped-off crest lying by the road (the mark of a claw faintly scratched). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a river valley with a stone bridge: a clear river cuts the whole picture DIAGONALLY, entering at the top edge left of centre and flowing down and to the right to leave at the lower right corner, with dark pine forest along the top and bottom edges. The road enters from the TOP edge near the upper left, runs down the WEST (lower-left) bank of the river close to the water, then at the middle of the picture crosses the river on the ONE flat stone bridge, climbs the EAST bank in a curve to the upper right and arrives at the bridgehead keep on the upper right: ONE continuous road, no junctions, no crossings except the bridge. On the east bank at the top centre, an old mine shaft with ore carts stands beside the first arches of a half-ruined stone aqueduct; a second mine shaft sits in the lower left corner and a third on the upper right bank. The open meadows on both banks are calm grass with a few rocks: that is where the tower plates go. Upper right: the bridgehead keep's low stone outer wall at the foot of a rise; the castle's courtyard is at its foot and the road arrives at it from the lower left. clear day, bright sun on the river
>
> LIGHT AND PERSPECTIVE: One bright clear daylight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites). 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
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
Taş Köprü: gündüz, nehrin tek geçidi. Odak: yeniden işleyen maden ağzı + eski su kemerinin ilk kemerleri (ışıklı). İkincil: köprü ucundaki kalkan-mızrak barikatı, ikinci maden ağzı, kazınmış armalı kalkan. Yol üst kenardan girer, çapraz akan nehrin batı kıyısını izleyerek iner, ortadaki tek taş köprüden geçer, doğu kıyısında kıvrılıp sağ üstteki köprübaşı kalesine sol alttan varır. Kale = köprübaşı kalesi (G10; sağlam, maden dumanı).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
