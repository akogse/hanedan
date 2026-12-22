# 16. harita (tam) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The gate of the Bone Throne before the final battle: the Bone King is not yet seated. The great Bone Throne stands empty on its stair of fused bone, pale violet fire in its braziers, and the gate to it is flanked by two colossal gate pillars built of giant bones and ribcages, dark cracks between the ribs. Aldric's blue-and-gold banners and abandoned campfires line the ash road to the very gate; the sky is a violet dusk.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Bone Throne). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (middle height), runs east and climbs in a long soft arc up the left slope to the upper middle, runs east along the top of the plateau, comes down the right-centre in a long soft curve and runs east along the bottom to the courtyard on the right; no junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the EMPTY BONE THRONE on its stair of fused bone (upper right, above the castle road): a tall throne of ribs and skulls with pale violet flames in two braziers beside it, one cold shaft of light on the seat. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) TWO COLOSSAL GATE PILLARS built of giant bones and ribcages standing like columns at the lower left, dark cracks between the ribs (the gate to come), no creatures, no gore. (ii) A TRAIL OF OLD BANNERS: tattered grey banners of the ancestor's forgotten kingdom stuck in the ash along the road, the kingdom's old blue barely visible. (iii) BONE-PILE BRAZIERS and thorny bone arches with violet fire along the edges, ash and violet sparks drifting in the air. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a bleak violet wasteland plateau before the Bone Throne: a dense forest of giant bone ribs and twisted black thorns fills the top edge and the bottom edge; the open ground is dark ash-soil with scattered bones. In the upper right, above the castle road, at the foot of a stair of fused bone, stands the great Bone Throne (calm ground around it, plates avoid it); a few huge ribcages arch over the ground in the lower left and between the lines of the road. The road enters at the left edge at middle height, runs east then climbs in a long soft arc up the left slope to the upper middle, runs east along the top of the plateau, comes down the right-centre in a long soft curve and runs east along the bottom to the castle courtyard on the right: ONE continuous road, no junctions, no crossings; the open ground under the arch is calm ground where the tower plates go. Right third: the castle's rise and courtyard. violet dusk, cold purple glow on bone
>
> LIGHT AND PERSPECTIVE: One cold violet light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle sprite); pale violet flames only at braziers and the throne. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field. do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.
>
> CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (gece); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.
>
> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Kemik Taht: mor alacakaranlık, kapı önü. Odak: boş Kemik Taht (kemik merdiven, mor mangallar, ışık huzmesi). İkincil: kapıyı çevreleyen iki dev kemik sütun, solmuş eski sancaklar, kemik mangallar. Yol soldan girer, sol yamaçtan üst ortaya kıvrılır, üstte doğuya gider, sağ ortadan alta iner, kaleye varır. Kale = Kemik Taht'a bakan karakol kalesi (G10; gece sprite'ı).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
