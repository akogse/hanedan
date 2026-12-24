# 11c-1c (b): s12 dönüş (bölüm 24 "Kuşatma Hendekleri") — ressam istemi (ONAYDAN SONRA ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ "yaklaşık güzergâh ve plaka yeri, tasarım kılavuzu"dur; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py` 'resimden çıkar' kipi: yol ekseni ve yuva merkezleri resimden ölçülür).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` — TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yolların yaklaşık güzergâhı, gri elipsler = plaka (kule yeri) yaklaşık yerleri, sarı elips = kale avlusu, renkli bölgeler = arazi planı (açık mavi dere, mor-siyah hendek hatları, yeşil orman, turuncu kervan, mavi kare = ODAK sahne, gri-mor = sağdaki kayalık tepe, üst-sol lacivert = dağ geçidi ufku).
2. `stil_plaka_yol_s8t.jpg` — plaka + yol STİL referansı (s8 tam dili).
3. `atmosfer_gokyuzu_sur_1536.jpg` — şimdiki sahnenin gökyüzü/sur/ışık atmosferi (ışık ve renk paleti referansı; kompozisyonu KOPYALAMA).
4. (isteğe bağlı) `simdiki_sahne_1536.jpg` — şimdiki resim, yalnız renk/doku referansı.

## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: Aldric has retaken the broken breach of the North Keep and made camp in the courtyard at its foot (the small yellow oval on the right is that courtyard, where the player's castle stands). The dead army of Varhol is counter-attacking out of trenches it dug itself and down a mountain pass. Aldric's lowered blue-and-gold lion banner, tied to a spear and planted in the snow, has not touched the ground. Winter dusk.
>
> I attached a design guide (image 1), a style reference for the stone-ringed tower plates and the road (image 2) and an atmosphere reference (image 3). The guide shows only the APPROXIMATE route of the roads and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes. The road must be a continuous, clearly readable, medium-tone dirt-and-snow track with gentle curves; three arms enter from outside the picture (top-left mountain pass, left edge, bottom-left through the pines), two of them join at the first junction (around the centre), the third joins at the second junction lower right of it, and the single road then winds between the trench ends to the small courtyard on the right. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road; the frozen stream is crossed by ONE half-burnt wooden bridge that the road runs ON TOP of.
>
> FOCAL SCENE (largest, brightest, readable at first glance, upper right of the centre in front of the breach): Aldric's blue-and-gold lion banner on a spear driven into the snow, lowered but not touching the ground, with a single cold shaft of light breaking through a gap in the clouds falling on it. Everything else is darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): (i) THE DEAD ARMY'S TRENCHES: three DEEP, WIDE trench lines running diagonally down the middle slope, dark shadowed slits, ice-crusted wooden supports, rows of sharpened stakes, rusted BLACK Varhol banners, bone poles, a faint pale ice-blue glow inside; the road bends AROUND the trench ends; enemies seem to climb out of them. (ii) THE ABANDONED EVACUATION CARAVAN along the bottom-left road arm: a few large carts, overturned sleds, spilled bundles, footprints leading into the pine forest. (iii) ALDRIC'S LAST BARRICADE: an overturned kingdom barricade, broken spears and arrows stuck in the ground, near the courtyard. Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: right third = the rocky hill of the North Keep with its ruined wall and burnt breach (the courtyard is at its foot; the player's castle will be drawn over this area later, so keep the ground right at the courtyard calm and low-detail); middle = a wide snowy slope; left = a frozen stream running from the top centre to the left edge (the top arm crosses it on the bridge, the left arm follows its south bank), a dense pine forest bottom-left with a gap for the road; top-left horizon = a mountain pass with black Varhol banners and a pale cold glow (where the enemy comes from).
>
> LIGHT AND PERSPECTIVE: one soft cold light from the UPPER LEFT, short soft shadows falling to the lower right (the same as the castle and tower sprites); 3/4 top-down view like the plates in image 2; the same winter-dusk palette as image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height, the bridge about twice the road width; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark Varhol units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners (the kingdom is BLUE and GOLD; Varhol is BLACK); no text, logos, extra roads, extra buildings, people or monsters; do not paint the gray plate ellipses literally, paint stone-ringed tower plates in the style of image 2 near those places (about 12 of them, each beside the road at junctions and bends, never on the road).
>
> Output: one PNG, 3:2 (1536x1024 composition), full bleed.

## İstem (Türkçe özet)
Bu haritanın hikâyesi: Aldric Kuzey Kalesi'nin yıkık gediğini geri aldı, ayağındaki avluya kamp kurdu (sağdaki küçük sarı elips = oyuncu kalesi). Varhol'un ölü ordusu kendi kazdığı hendeklerden ve dağ geçidinden karşı saldırıya geçiyor. ODAK: gediğin önünde mızrağa bağlı, yere değmeyen mavi-altın aslan sancağı + bulut aralığından tek soğuk ışık. İkincil: derin hendek hatları, tahliye kervanı, Aldric'in son barikatı. Kroki yalnız yaklaşık güzergâh; çit yalnız anlamlı yerde; kan/ceset yok; kızıl sancak yok.

## Kabul (resim gelince)
- `harita_baglama.py` 'resimden çıkar' kipi (yol ekseni, yuva merkezleri resimden); G8a/b/c yeniden ölçülür (`duzen_krokisi.py` ölçüleri resimden çıkan yola uygulanır), bot denge b24.
- Yapılabilirlik (N192): yol altından/arkasından geçmez; yol/plaka üstüne uzun nesne taşmaz; güvenli alan (4:3, 16:9, 19,5:9, 21:9); ışık yönü üst-sol; ölçek; okunurluk >=3:1; tint kararı (duzen_tasarim.md); uçan birimler yolu izler (odak sahne yoldan >=110 birim uzak).
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
