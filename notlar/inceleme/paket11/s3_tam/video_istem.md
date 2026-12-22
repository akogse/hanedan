# s3_tam - CANLI VIDEO istemi (N196 örüntüsü; resim ONAYLANDIKTAN sonra, ChatGPT video)
Girdi: başlangıç karesi = ONAYLI resim (4K/en büyük); maske = `video_maske_1536.png` (SİYAH = DURAĞAN: yol + plakalar + kale avlusu; BEYAZ = hareket edebilir). Resim bağlandıktan sonra maske yol/plaka verisinden (resimden) yeniden üretilir: `harita_paket.py --video s3_tam`.

## PROMPT (English, tek, vurgulu)
> Animate this exact painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan. Do NOT add any new object, person, creature or text; do not change the layout. The road, the stone tower plates and the courtyard in front of the castle stay perfectly still (no sliding, no flicker, nothing moving on them). Only these gentle motions: a few ravens circle slowly around the crag and one lands on a nest; the waterfall shimmers and mist rises at its foot; pennants and the gate banner flutter; dry grass and dwarf pines sway slightly; thin cloud shadows drift across the rock. Everything else stays still. The first and last frame must match so the loop is seamless. Mood: a clear hard-lit day in a mountain pass, bare rock, quiet and watchful before the next raid.

## TR özet
Sabit kamera; yeni nesne yok; yol/plaka/avlu durağan; yalnız: kuzgunlar kayalığın etrafında döner / şelale parıldar, dibinde buğu / sancaklar dalgalanır / kuru ot ve bodur çam sallanır / bulut gölgeleri akar. 8 sn döngü, ilk=son kare. Bağlama: N167 (iOS mp4 H.264), döngü dikişi 0, bellek bütçesi.
