# s1_donus - CANLI VIDEO istemi (N196 örüntüsü; resim ONAYLANDIKTAN sonra, ChatGPT video)
Girdi: başlangıç karesi = ONAYLI resim (4K/en büyük); maske = `video_maske_1536.png` (SİYAH = DURAĞAN: yol + plakalar + kale avlusu; BEYAZ = hareket edebilir). Resim bağlandıktan sonra maske yol/plaka verisinden (resimden) yeniden üretilir: `harita_paket.py --video s1_donus`.

## PROMPT (English, tek, vurgulu)
> Animate this exact painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan. Do NOT add any new object, person, creature or text; do not change the layout. The road, the stone tower plates and the courtyard in front of the castle stay perfectly still (no sliding, no flicker, nothing moving on them). Only these gentle motions: a cold moonbeam shimmers on the ruin and clouds drift slowly over the moon; embers glow and pulse in the broken tower top and thin smoke rises from the burnt fence; the torch line at the forest edge flickers; raven feathers and rags on the marker poles flutter; ground mist creeps across the meadow. Everything else stays still. The first and last frame must match so the loop is seamless. Mood: a dark moonlit night, scorched and tense, the second more organised raid.

## TR özet
Sabit kamera; yeni nesne yok; yol/plaka/avlu durağan; yalnız: ay ışığı ve bulut akışı / yıkık kulede köz parıltısı, yanık çitten duman / orman kenarında meşale titremesi / işaret sırıklarında tüy/bez dalgalanır / yerde alçak sis. 8 sn döngü, ilk=son kare. Bağlama: N167 (iOS mp4 H.264), döngü dikişi 0, bellek bütçesi.
