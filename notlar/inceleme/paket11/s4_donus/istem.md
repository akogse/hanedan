# 4. harita (donus) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
5. (isteğe bağlı) aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: The same river crossing days later at night: the Broken Aqueduct. The old aqueduct upstream is now a row of collapsed arches with fallen stones in the shallows; the bridgehead keep's wall is scorched and patched. The Goblin Chief has returned for revenge with the Great Wolf's pack: goblin banners hung with raven feathers and totem poles stand on stakes by the road, and faint pale runes are carved into the stakes and stones. A storm gathers on a far hill, with a distant flash of lightning.
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: Broken Aqueduct). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: ONE road arm enters from outside the picture at the LEFT edge (middle height), dips along the lower left bank, climbs in a long soft curve to the stone bridge a little left of the centre, crosses the river on the bridge, climbs the right bank over a low rise, turns down the right-centre in a long soft curve and runs east along the bottom meadow to the courtyard on the right; no junctions, no forks; the road crosses the river only on the bridge. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road; the only exception is the flat, wide stone bridge in the middle where the road crosses the river (the bridge is about two road widths long, clearly readable, not an arch you walk through).
>
> FOCAL SCENE (largest, brightest, readable at first glance): the COLLAPSED STONE ARCHES OF THE BROKEN AQUEDUCT standing at the river on the upper left bank: a row of broken arches with fallen arch stones in the water and a dry cracked channel on top, one cold moonbeam breaking through the clouds onto the ruin. It must be the brightest, largest readable thing in the picture. Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) GOBLIN CHIEF'S MARKS beside the road: goblin banners on stakes with black raven feathers, bone and feather totem poles, wolf paw prints and pack beds in the grass. (ii) THE RUNE THREAD: a few faint pale runes carved on stakes and stones, raven feathers on the ground (thin, few). (iii) THE FAR STORM: a storm cloud and a faint lightning flash on a distant hill at the top right, the light of the scene otherwise kept calm. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: a river valley with a stone bridge: a clear river runs diagonally through the picture from the upper left to the lower right, with a dark pine forest along the top and bottom edges. The road enters at the left edge in the middle of the picture, dips along the lower left bank, climbs in a long soft curve to the one stone bridge a little left of the centre, crosses the river on the bridge, climbs the right bank over a low rise in the upper right, turns down the right-centre in a long soft curve and runs east along the bottom meadow to the castle courtyard on the right: ONE continuous road, no junctions, no crossings except the bridge. On the upper left bank, upstream of the bridge, an old half-ruined stone aqueduct stands at the river (its first arches, with a mine shaft beside it); a second old mine shaft with ore carts sits on the upper right bank. The open meadows between the road and the river are calm grass with a few rocks: that is where the tower plates go. Right third: the bridgehead keep's low stone outer wall at the foot of a rise; the castle's courtyard is at its foot and the road arrives at it along the bottom meadow. night, moonlight, a storm gathering far away
>
> LIGHT AND PERSPECTIVE: Cold moonlight from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites); warm firelight only at a few torches. 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD); no text, logos, extra roads, extra buildings, people or monsters beyond what the story names; do not paint the gray plate ellipses literally, paint 12 stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly 12 of them.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
Yıkık Su Kemeri: aynı nehir geçidi, günler sonra, gece. Odak: çökmüş taş kemerler (ay ışığı huzmesi). İkincil: kuzgun tüylü goblin bayrakları ve totemler, rün ipi, uzakta fırtına. Yol, köprü ve arazi ilk ziyaretle AYNI. Kale = köprübaşı kalesi (G10; onarım izli, gece).

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
