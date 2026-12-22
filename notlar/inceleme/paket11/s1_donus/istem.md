# 1. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same border valley, days after the first raid: the Watch Hill Ruins by night. The stone watchtower on the knoll is half-collapsed and blackened, its fallen wall lying across the hill; the outpost's stake fence is burnt black and still smoking. The second, better organised goblin raid is coming through the forest by night; goblin marker poles hung with raven feathers stand at the roadside. The blue-and-gold banner on the courtyard wall, lowered, is still held. This time the second raid does not only follow the old road: a second column of torches comes out of the upper forest itself and marches down a new trail under the tree line, joining the old road at the top of the ridge.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Watch Hill Ruins). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: TWO road arms, both entering from outside the picture at the LEFT edge: the MAIN arm enters low at the lower left, runs east along the bottom forest edge, turns up the middle of the picture around the foot of the low ridge and arches over its top; the SECOND arm enters high at the upper left, runs east just under the upper forest edge, above the Watch Hill knoll, and merges with the main arm exactly at the top of the arch; from the merge the single road comes down the other side in a long soft curve and runs east along the bottom meadow to the courtyard on the right; no other junctions, no forks, no crossings. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road.
>
> FOCAL SCENE (largest, brightest, readable at first glance): the half-collapsed, blackened stone watchtower of the Watch Hill Ruins on its knoll (upper left of the centre), embers glowing in its broken top and a pale cold moonbeam falling on the ruin, with the fallen wall piece lying below it. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE BURNT OUTER FENCE: a blackened stake fence with smoke wisps beside the courtyard and the road's last stretch (trace of the first raid; the castle's outer wall). (ii) GOBLIN MARKER POLES: tall crooked poles hung with raven feathers and rags, feathers on the ground, at the roadside bend; pale dim glints, no gore. (iii) A SECOND COLUMN OF TORCHES coming out of the dark upper forest and along the new trail that runs under the tree line to the ridge top: the second raid marching in an orderly column (the new road arm). Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a low forest-clearing meadow valley. A dense pine forest fills the top edge (the goblins come out of it) and the bottom edge; the road enters at the left edge low in the picture, follows the forest edge east, then climbs the middle of the valley and arches over a low ridge. The open meadow left of the climbing road holds a low rocky knoll (the Watch Hill, upper left, where the stone watchtower stands); the meadow under the arch and the meadow right of the descent are calm grass with a few rocks: that is where the tower plates go. Right third: a low rocky rise with the outpost's outer wall and stake palisade; the castle's courtyard is at its foot and the road arrives at it along the bottom meadow. night, moonlight
>
> LIGHT AND PERSPECTIVE: One soft cold moonlight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites); warm firelight only at embers and torches. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Gözcü Tepesi Harabesi: aynı vadi, günler sonra, gece. Odak: yarı yıkık kararmış gözcü kulesi + çökmüş sur. İkincil: yanık çit, kuzgun tüylü işaret sırıkları, üst ormandan inen ikinci meşale hattı. YENİ YOL KOLU (G8e): ikinci kol üst ormandan (sol üst) girer, gözcü tepesinin üstünden geçip kemerin tepesinde ana yola katılır; ilk ziyaretin yolu aynı kalır. Arazi ilk ziyaretle AYNI. Kale = yerin kalesi (G10; onarım izli).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
