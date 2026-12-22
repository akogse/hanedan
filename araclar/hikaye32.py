# 32 bölümlük Yaşayan Sefer hikâyesi: her bölümün brifing öncesi (pre) ve zafer sonrası (post) konuşmaları.
# {hitap}, {k} (krallık), {yer} (bölümün yeri) yer tutucuları oyunda doldurulur. {yer}'e ek gelmez.
H = {
1: dict(pre=[
 ("aldric","{hitap}, sınır karakolundan duman yükseliyor. Goblinler ormandan taştı. Konsey toplandı; emrinizi bekliyoruz.","{hitap}, smoke is rising from the border outpost. Goblins have poured out of the forest. The council is gathered; we await your command."),
 ("sarya","Kuzgunlarım saydı: otuz meşale, belki fazlası. Goblin bu kadar düzenli yürümez. Biri onları sürüyor.","My ravens counted thirty torches, maybe more. Goblins never march in such order. Someone is driving them."),
 ("thorgar","Taşı ben dizerim, ateşi sen yakarsın. Kuleleri yolun kıvrımlarına kur; düşman orada oyalanır.","I’ll lay the stone, you light the fire. Build towers at the bends of the road; that’s where the enemy lingers."),
 ("velmora","Rünler huzursuz. Bu sıradan bir baskın değil... ama önce karakolu kurtaralım.","The runes are restless. This is no ordinary raid... but first, let us save the outpost.")],
 post=[
 ("sarya","Ölen goblinlerin boynunda kuzgun tüyleri vardı. O kuzgunlar benim kuzgunlarım değil.","The dead goblins wore raven feathers around their necks. Those ravens are not mine."),
 ("aldric","Bu bir öncü birlikti, {hitap}. Asıl ordu daha gelmedi.","That was only a vanguard, {hitap}. The real army has not come yet.")]),
2: dict(pre=[
 ("villager","Değirmeni yaktılar! Kurtlar köyün içinde, çocuklar hâlâ ambarda!","They burned the mill! Wolves are in the village, and the children are still in the barn!"),
 ("sarya","Benim köyüm de böyle yandı. O gece kimse gelmedi. Bu sefer biz geldik.","My village burned like this once. That night no one came. This time, we came."),
 ("thorgar","Kurt hızlıdır ama ateşten korkar. Ejder Ocağı’mı yolun ağzına kur; yanan sürü dağılır.","Wolves are fast, but they fear fire. Put my Dragon Forge at the mouth of the road; a burning pack scatters.")],
 post=[
 ("villager","Hepimiz kaleye vardık. Sağ olun, {hitap}.","We all made it to the castle. Thank you, {hitap}."),
 ("aldric","Kurtlar köye kendiliğinden inmez. Biri onları buraya sürdü, tıpkı goblinleri sürdüğü gibi.","Wolves don’t come down to a village on their own. Someone drove them here, just as they drove the goblins.")]),
3: dict(pre=[
 ("sarya","İki duman birden yükseliyor: karakoldan ve değirmenden. Aynı saatte, aynı anda.","Two columns of smoke at once: the outpost and the mill. Same hour, same moment."),
 ("aldric","İkisine birden yetişemeyiz. {yer} bizim. Öbürü şafağa kadar dayanmak zorunda.","We cannot reach both. {yer} is ours. The other must hold until dawn."),
 ("velmora","Ayaz Kulesi’ni Ejder Ocağı’nın yanına kur. Yanan düşmana buz değerse buhar yükselir, yakındakileri de yavaşlatır.","Build the Frost Tower beside the Dragon Forge. When ice strikes a burning foe, steam rises and slows those around it.")],
 post=[
 ("thorgar","{yer} ayakta. Ama öbür yerden artık duman yükselmiyor.","{yer} still stands. But no smoke rises from the other place anymore."),
 ("sarya","Kuzgunum döndü. Öbür yer düştü; bir goblin şefi kendini oranın efendisi ilan etmiş.","My raven is back. The other place has fallen; a goblin chief has named himself its master.")]),
4: dict(pre=[
 ("aldric","Savunamadığımız yer düştü, {hitap}. {yer} artık goblin şefinin elinde.","The place we could not defend has fallen, {hitap}. {yer} is in the goblin chief’s hands now."),
 ("sarya","Şef kaçmayı iyi bilir. Canı yarıya inince sürüsünü bırakıp tabanları yağlar.","The chief knows how to run. When his life runs low he leaves his pack and takes to his heels."),
 ("thorgar","O zaman kaçmadan önce olabildiğince ağır vuralım.","Then let’s hit him as hard as we can before he does.")],
 post=[
 ("sarya","Kaçtı. Ama kaçanlar unutmaz; onu en çok neyle yaktığımızı hatırlayacak.","He got away. But those who flee don’t forget; he will remember what burned him most."),
 ("velmora","Kaçan düşman intikamla döner, {hitap}. Döndüğünde o silaha karşı kendini korumuş olur.","An enemy who flees returns for revenge, {hitap}. When he does, he will be armored against that weapon."),
 ("aldric","{yer} yeniden bizim. Sınırı tuttuk; şimdi kuzeye, geçide.","{yer} is ours again. The border holds; now north, to the pass.")]),
5: dict(pre=[
 ("sarya","Akınlar hep aynı saatte, aynı yoldan geliyor. Başıboş çeteler böyle saat tutmaz.","The raids always come at the same hour, down the same road. Stray gangs don’t keep time like that."),
 ("aldric","Geçidi tutarsak kuzeyin yarısını korumuş oluruz. Kimin oynadığını sonra buluruz.","Hold the pass and we protect half the north. We’ll find out who is playing this game later."),
 ("thorgar","Kalkanlı haydutlar okları göğüsler. Kuşatma Balistası’nı kur; mızrağı kalkanı da sahibini de deler.","Shield bandits shrug off arrows. Build the Siege Ballista; its bolt pierces the shield and the man behind it.")],
 post=[
 ("sarya","Ölen bir haydut son nefesinde fısıldadı: 'Tacı düşürün.' Hangi tacı?","A dying bandit whispered with his last breath: 'Bring down the crown.' Which crown?"),
 ("thorgar","Silahları da iyi dövülmüş. Bu çeliği haydut değil, bir lordun demircisi döver.","Their weapons are well forged, too. Bandits don’t make steel like this; a lord’s smith does.")]),
6: dict(pre=[
 ("aldric","Taş Köprü nehrin tek geçidi. Burası düşerse kuzey yolu düşmana açılır.","The Stone Bridge is the only crossing on the river. If it falls, the north road lies open."),
 ("sarya","İki yakada eski maden ağızları var. Krallık Madeni kurdurursan savaş sürerken hazineye altın akar.","There are old mine shafts on both banks. Build a Royal Mine and gold flows into the treasury while we fight."),
 ("thorgar","Zırhlı haydutlar geliyor. Ok onlara zor işler; balistayla, ateşle karşıla.","Armored bandits are coming. Arrows barely scratch them; meet them with ballistas and fire.")],
 post=[
 ("thorgar","Şu kalkanın arkasına bak. Bir arma vardı, biri kazıyıp silmiş. Ama kazınan yerde bir pençe izi kalmış.","Look at the back of this shield. There was a crest, scraped away. But where it was scraped, the mark of a claw remains."),
 ("aldric","Pençe... Hayır. O arma yıllar önce kırıldı. Sahibi de onunla birlikte sürgüne gitti.","A claw... No. That crest was broken years ago. Its owner went into exile with it.")]),
7: dict(pre=[
 ("velmora","Geçit de köprü de aynı gece kuşatıldı. Biri bize bir ders veriyor: her şeyi tutamazsın.","The pass and the bridge, besieged on the same night. Someone is teaching us a lesson: you cannot hold everything."),
 ("aldric","O zaman tuttuğumuzu sonuna kadar tutarız. {yer} bizim.","Then what we hold, we hold to the end. {yer} is ours."),
 ("velmora","Eski Fırtına Kulesi’nin rünlerini çözdüm. Şimşeği bir düşmandan ötekine sıçrar; onu kalabalığa kur.","I have deciphered the old Storm Tower’s runes. Its lightning leaps from foe to foe; build it where they crowd.")],
 post=[
 ("sarya","Öbür yer düştü. Goblin şefi geri dönmüş, {hitap}. Yanında kuzgunlardan da büyük bir kurt var.","The other place has fallen. The goblin chief is back, {hitap}. With him is a wolf bigger than any raven’s tale."),
 ("thorgar","Şef demek. Geçen sefer yarım kalmıştı.","The chief, then. We left that unfinished.")]),
8: dict(pre=[
 ("aldric","Şef intikam için döndü ve {yer} üzerinde bayrak dikti. Bu sefer kaçmayacak.","The chief has come back for revenge and raised his banner over {yer}. This time he won’t run."),
 ("velmora","Geçen sefer onu en çok hangi güçle yaktıysan, şimdi ona karşı kalkanı var. Kulelerini çeşitle.","Whatever power burned him most last time, he is now shielded against it. Vary your towers."),
 ("sarya","Ve o kurt... Ulu Kurt. Sürünün lideri. Gözleri kuzgunlarınki gibi parlıyor.","And that wolf... the Great Wolf. Leader of the pack. Its eyes glow like the ravens' eyes.")],
 post=[
 ("sarya","Şef bu kez kalkmadı. Ama Ulu Kurt ormana kaçtı; uluması hâlâ duyuluyor.","The chief did not rise this time. But the Great Wolf fled into the forest; you can still hear its howl."),
 ("velmora","Kurdun boynunda bir rün vardı. Kuzgunlar, goblinler, kurtlar... hepsi aynı ipe bağlı.","There was a rune on the wolf’s neck. Ravens, goblins, wolves... all tied to the same string."),
 ("aldric","İpin ucunu bulacağız. Tepedeki fırtınadan başlayarak.","We’ll find the end of that string. Starting with the storm on the hill.")]),
9: dict(pre=[
 ("sarya","Gökyüzü kararıyor. Kuzgunlar geliyor, sürüyle. Askerler uçanlara yetişemez.","The sky is darkening. Ravens are coming, in flocks. Soldiers can’t reach what flies."),
 ("velmora","Dağın kartallarını çağırdım. Kartal Yuvası’nı kur; gökten gelen her şeyi pençeleriyle indirirler.","I have called the mountain eagles. Build the Eagle Aerie; their talons bring down anything that comes from the sky."),
 ("aldric","Tepe düşerse bütün vadi kör kalır. Gözlerimizi kaybetmeyelim.","If the hill falls, the whole valley goes blind. Let’s not lose our eyes.")],
 post=[
 ("velmora","Bu kuzgunların gözlerinde rün var. Birileri onların gözünden bakıyor. Bu büyüyü... tanıyorum.","These ravens have runes in their eyes. Someone is looking through them. This spell... I know it."),
 ("sarya","Tanıyor musun? Kimden?","You know it? From whom?"),
 ("velmora","Sonra. İzleri bataklığa gidiyor. Önce oraya.","Later. Their trail leads to the swamp. There first.")]),
10: dict(pre=[
 ("sarya","Sis o kadar koyu ki kendi okumu göremiyorum. Şamanlar yaralılarını büyüyle ayağa kaldırıyor; önce onları indir.","The fog is so thick I can’t see my own arrow. Shamans heal their wounded with sorcery; bring them down first."),
 ("thorgar","Simyacı Kulesi’ni kurdum. İksiri zırhı yumuşatır; zehirli düşmana ateş değerse patlar.","I’ve built the Alchemist Tower. Its brew softens armor, and when fire touches a poisoned foe, it explodes.")],
 post=[
 ("sarya","Şamanın çantasında mühürlü bir mektup vardı. Bu sefer mühür kazınmamış: kırmızı bir pençe.","There was a sealed letter in the shaman’s satchel. This time the seal wasn’t scraped off: a red claw."),
 ("aldric","Kızıl Pençe. Garrik Kızıl Pençe. Kuzeyin eski lordu... ve bir zamanlar canımı kurtaran adam.","Redclaw. Garrik Redclaw. The old lord of the north... and the man who once saved my life."),
 ("velmora","Mektupta tek satır var: 'Kapıyı aç. Gerisini taç halleder.'","The letter has a single line: 'Open the gate. The crown will do the rest.'")]),
11: dict(pre=[
 ("sarya","Tepe de bataklık da yanıyor. Haydutlar artık kurtlarla birlikte yürüyor.","The hill and the swamp are both burning. The bandits march with the wolves now."),
 ("aldric","Garrik bizi ikiye bölmek istiyor. Ona yarısını vereceğiz, yarısını asla. {yer} bizim.","Garrik wants to split us in two. He’ll get half, and never the other half. {yer} is ours."),
 ("thorgar","Kulelerini karıştır, {hitap}. Tek bir kuleye güvenen her kale bir gün düşer.","Mix your towers, {hitap}. Every castle that trusts a single tower falls one day.")],
 post=[
 ("thorgar","Öbür yeri bir haydut yüzbaşısı aldı. Bayrağında kırmızı bir pençe var.","A bandit captain took the other place. His banner bears a red claw."),
 ("sarya","Ulu Kurt da onunla. Zincirini yüzbaşı tutuyor.","The Great Wolf is with him. The captain holds its chain.")]),
12: dict(pre=[
 ("aldric","Garrik’in yüzbaşısı {yer} üzerinde bayrak dikti ve Ulu Kurt’u zincirinden saldı.","Garrik’s captain has raised his banner over {yer} and let the Great Wolf off its chain."),
 ("sarya","Kurt geçen savaşı unutmadı. Ona en çok ne işlediyse, derisi şimdi ona karşı sert.","The wolf hasn’t forgotten the last fight. Whatever hurt it most, its hide is hard against it now."),
 ("velmora","Kurt düşünce yüzbaşı geri çekilecek. Bırak gitsin; bizi Garrik’e o götürecek.","When the wolf falls, the captain will pull back. Let him go; he will lead us to Garrik.")],
 post=[
 ("sarya","Ulu Kurt düştü. Dişini aldım; Şan Salonu’nda bizimle kalacak.","The Great Wolf has fallen. I took its fang; it will stay with us in the Hall of Glory."),
 ("aldric","Yüzbaşı Yağmacı Kampı’na kaçtı. Garrik oradaysa hesap orada başlar.","The captain fled to the Raider Camp. If Garrik is there, the reckoning starts there.")]),
13: dict(pre=[
 ("garrik","Aldric! Hâlâ o tacın gölgesinde mi yaşıyorsun? Bir gün seni de sürgüne yollayacaklar.","Aldric! Still living in that crown’s shadow? One day they’ll send you into exile too."),
 ("aldric","Seni sürgüne yollayan taç değildi, Garrik. Kendi ihanetindi.","It wasn’t the crown that exiled you, Garrik. It was your own betrayal."),
 ("velmora","Eski Rün Taşları’nı uyandırdım. Yanına kurduğun kuleler daha sert vurur.","I have woken the old Rune Stones. Towers you build beside them strike harder."),
 ("thorgar","Kampın çukurlarından balçık taşıyor. Kestiğinde ikiye bölünür; ateşle bitir.","Slime is spilling from the camp’s pits. Cut it and it splits in two; finish it with fire.")],
 post=[
 ("sarya","Kamp düştü ama Garrik yok. Adamları kalesine çekildi.","The camp has fallen, but Garrik is gone. His men withdrew to his castle."),
 ("aldric","O zaman kalesine gideceğiz.","Then we go to his castle.")]),
14: dict(pre=[
 ("garrik","Kaleme hoş geldin, eski dostum. Ama beni burada bulamayacaksın.","Welcome to my castle, old friend. But you won’t find me here."),
 ("sarya","Surlarda yalnız adamları var. Garrik ya kaçıyor ya da bizi bir yere çekiyor.","Only his men are on the walls. Garrik is either running, or luring us somewhere."),
 ("aldric","Kalesini alırsak kaçacak yeri kalmaz. Duvarları tek tek alın.","Take his castle and he has nowhere left to run. Take the walls one by one.")],
 post=[
 ("aldric","Kale bizim ama Garrik yok.","The castle is ours, but Garrik is not here."),
 ("sarya","Kuzgunlarım kampı izliyor. Yüzbaşıyla birlikte geri dönecekler; bu gece, iki yoldan.","My ravens are watching the camp. They’ll come back with the captain; tonight, by two roads.")]),
15: dict(pre=[
 ("thorgar","Kampı tuttuk sanıyorduk. Gece iki yoldan birden sardılar.","We thought the camp was ours. At night they surrounded it from two roads at once."),
 ("aldric","Garrik’in son hamlesi. Burayı tutarsak kalesine giden yol temizlenir.","Garrik’s last move. Hold here and the road to his castle is clear."),
 ("sarya","Karanlıkta menzil kısalır. Ejder Ocakları etrafı aydınlatır; okçuları onların yanına diz.","Range shortens in the dark. Dragon Forges light the ground around them; line your archers beside them.")],
 post=[
 ("sarya","Kaçtılar; kaleye. Bu gece Kızıl Pençe Kalesi’nin üstünde fırtına var.","They fled, to the castle. Tonight a storm hangs over Redclaw Keep.")]),
16: dict(pre=[
 ("garrik","Aldric! Kalemi bana geri vermeye mi geldin?","Aldric! Have you come to give me back my castle?"),
 ("aldric","Teslim ol, Garrik. Bir zamanlar canımı kurtardın; seninkini kurtarmama izin ver.","Surrender, Garrik. You once saved my life; let me save yours."),
 ("garrik","Can mı? Kuzeyden gelenin yanında can diye bir şey kalmayacak.","Life? Beside what is coming from the north, there will be no such thing as life."),
 ("velmora","Fırtınada ateş zayıflar, şimşek güçlenir. Bu gece Fırtına Kuleleri senin en iyi askerin.","In a storm, fire weakens and lightning grows stronger. Tonight the Storm Towers are your finest soldiers.")],
 post=[
 ("garrik","Bu iş bitmedi, Aldric. Kapıyı ben açtım... ama içeri giren ben olmayacağım.","This isn’t over, Aldric. I opened the gate... but I won’t be the one who walks through it."),
 ("sarya","Kaçtı. Kuzeye, sınırın ötesine. Varhol’a.","He fled. North, beyond the border. To Varhol."),
 ("velmora","Ve gökten kül yağmaya başladı. Bu kül hiçbir yangından değil.","And ash has begun to fall from the sky. This ash comes from no fire.")]),
17: dict(pre=[
 ("sarya","Kül yağıyor ama ortada yangın yok. Bu kül sınırın ötesinden, Varhol’dan geliyor.","Ash is falling, but there is no fire. It comes from beyond the border, from Varhol."),
 ("thorgar","Kemiğe ateş iyi gelir. Yanarak düşen iskelet bir daha kalkmaz; ocakları yolun başına diz.","Fire is good against bone. A skeleton that falls burning never rises again; line the forges at the head of the road."),
 ("velmora","Bazıları tanıdık: ölen kurtlar, ölen haydutlar. Ölüleri zehir tutmaz, {hitap}.","Some of them are familiar: dead wolves, dead bandits. Poison does not take the dead, {hitap}."),
 ("aldric","Bu toprağa bir kez gömüldüler. Bir kez daha gömülecekler.","They were buried in this soil once. They will be buried again.")],
 post=[
 ("velmora","Bu iskeletleri kaldıran el çok usta. Bu kadar ustasını... ancak ben yetiştirdim.","The hand that raised these skeletons is very skilled. Only one so skilled... and I trained him."),
 ("sarya","Kuzgunlarım eski mabette bir şey gördü. Heykeller kıpırdıyor.","My ravens saw something at the old temple. The statues are moving.")]),
18: dict(pre=[
 ("sarya","Mabedin heykelleri kaidelerinde değil. Gökyüzündeler.","The temple statues are not on their plinths. They are in the sky."),
 ("velmora","Taş Bekçiler savaşın ortasında uyanır. Gökyüzünü boş bırakma.","The Stone Sentinels wake in the middle of battle. Don’t leave the sky unguarded."),
 ("thorgar","Bir de ateş iblisleri var. Ateşten doğmuşlar; Ejder Ocağı onlara işlemez. Buzla, demirle karşıla.","And fire imps. They were born of flame; the Dragon Forge can’t touch them. Meet them with ice and iron.")],
 post=[
 ("aldric","Kaidelerin hepsinde aynı mühür var: mor bir kafatası.","Every plinth bears the same seal: a violet skull."),
 ("velmora","Iskar’ın mührü. Benim öğrencimdi. Ölüleri dinlemeyi ona ben öğrettim... sürgüne de ben gönderttim.","Iskar’s seal. He was my student. I taught him to listen to the dead... and I had him exiled."),
 ("aldric","Bunu bize daha önce söylemeliydin, Velmora.","You should have told us this before, Velmora.")]),
19: dict(pre=[
 ("velmora","Iskar iki yere birden ölü yolladı. Bu onun eski oyunu: hocasını ikiye bölmek.","Iskar has sent the dead to two places at once. His old game: splitting his teacher in two."),
 ("aldric","Bu sefer bölünen biz olmayacağız. {yer} bizim.","This time we won’t be the ones divided. {yer} is ours.")],
 post=[
 ("sarya","Öbür yer düştü. Surlarda bir adam gördüm; ölülere emir veriyordu. Pelerininde kırmızı bir pençe.","The other place has fallen. I saw a man on the walls giving orders to the dead. A red claw on his cloak."),
 ("aldric","Garrik.","Garrik.")]),
20: dict(pre=[
 ("garrik","Yine karşılaştık, Aldric. Bu sefer arkamda ölüler var ve hiçbiri yorulmuyor.","We meet again, Aldric. This time the dead stand behind me, and none of them ever tire."),
 ("aldric","Ölülerin arasında ne arıyorsun, Garrik? Sen yaşayanların lordu değil miydin?","What are you doing among the dead, Garrik? Weren’t you a lord of the living?"),
 ("velmora","Geçen sefer onu en çok neyle yaraladıysan ona karşı hazırlıklı geldi. Kulelerini karıştır.","Whatever wounded him most last time, he has come prepared for it. Mix your towers.")],
 post=[
 ("garrik","Ben... sadece kapıyı açtım, Aldric. Asıl gelen Varhol’dan. Tacına iyi bak...","I... only opened the gate, Aldric. The real enemy comes from Varhol. Guard your crown..."),
 ("iskar","Ne dokunaklı. Hocama selamımı söyleyin; ders yakında başlıyor.","How touching. Give my regards to my teacher; the lesson begins soon."),
 ("velmora","Iskar. Kaçması bir davet, {hitap}. Bizi mezarlığa çağırıyor.","Iskar. His retreat is an invitation, {hitap}. He is calling us to the graveyard.")]),
21: dict(pre=[
 ("iskar","Hocam. Yıllar sonra yine aynı derslikteyiz. Bu sefer dersi ben veriyorum.","Teacher. Years later, here we are in the same classroom. This time, I give the lesson."),
 ("velmora","Bu mezarlıkta her ölü bir asker. Kalabalık yürürler; şimşeği aralarına sal.","Every corpse in this graveyard is a soldier. They march in crowds; send lightning among them."),
 ("sarya","Gargoyle’lar mezar taşlarının üstünde bekliyor. Gökyüzünü yine boş bırakma.","Gargoyles are waiting on the gravestones. Don’t leave the sky unguarded again.")],
 post=[
 ("iskar","Hâlâ anlamadınız mı? Kemik Kral’ın mezarının mührü bir taş değil. Sizin tacınız, {hitap}.","Still don’t understand? The seal on the Bone King’s tomb is not a stone. It is your crown, {hitap}."),
 ("iskar","Taç düşerse mühür kırılır. Kuzey Kalesi’nden başlayacağım.","If the crown falls, the seal breaks. I will begin with the North Keep."),
 ("aldric","Kuzey Kalesi... Benim evim.","The North Keep... My home.")]),
22: dict(pre=[
 ("varhol","Kaleniz düştü bile. Kapıdan kim çıkarsa onu da Kemik Kral’a götüreceğim.","Your keep has already fallen. Whoever walks out of that gate, I will take to the Bone King."),
 ("villager","Kale düşüyor! Kadınlar, çocuklar hâlâ içeride!","The keep is falling! Women and children are still inside!"),
 ("aldric","Bu duvarları dedem dikti. Kaleyi kurtaramayız ama halkı kurtarabiliriz. Son kişi çıkana kadar yolu tutun!","My grandfather raised these walls. We can’t save the keep, but we can save its people. Hold the road until the last one is out!"),
 ("sarya","Varhol şövalyeleri ağır yürür ama kolay düşmez. Önce yavaşlat, sonra hepsini birden vur.","Varhol knights march slowly but fall hard. Slow them first, then strike them all at once.")],
 post=[
 ("villager","Hepimiz çıktık. Size can borçluyuz.","We all made it out. We owe you our lives."),
 ("aldric","Sancağımızı indirdim ama yere düşürmedim. Geri döneceğiz. Thorgar, bize kalkan lazım.","I lowered our banner, but I never let it touch the ground. We will return. Thorgar, we need shields.")]),
23: dict(pre=[
 ("aldric","Mezarlık ve kalenin enkazı. Iskar ikisini birden istiyor.","The graveyard and the ruins of the keep. Iskar wants them both."),
 ("thorgar","Birini seç, {hitap}. Öbürü gece yanar; ama seçmezsen ikisi birden yanar.","Choose one, {hitap}. The other burns tonight; but if you don’t choose, both burn."),
 ("aldric","{yer}. Bu sefer geri adım yok.","{yer}. No step back this time.")],
 post=[
 ("velmora","Öbür yeri Varhol Komutanı aldı. Kalkanı etrafındaki ölüleri koruyor. Iskar da yanında.","The Varhol Commander took the other place. His shield protects the dead around him. And Iskar is with him.")]),
24: dict(pre=[
 ("varhol","Komutanlar ölmez, kral. Yalnızca emir değiştirir. Bugünkü emrim: tek ölü bile geri dönmeyecek.","Commanders don’t die, king. They only change orders. Today’s order: not a single dead man turns back."),
 ("velmora","Komutanın kalkanı yakınındaki ölüleri korur. Önce onu indir; ötekiler kendiliğinden dökülür.","The commander’s shield protects the dead near him. Bring him down first; the rest will crumble on their own."),
 ("iskar","Geçen sefer bana neyle vurduğunu hatırlıyorum, hocam. Aynı dersi iki kez almam.","I remember what you struck me with last time, teacher. I never take the same lesson twice.")],
 post=[
 ("iskar","Sen bana ölüleri dinlemeyi öğrettin... Ben yalnızca... cevap verdim.","You taught me to listen to the dead... I only... answered."),
 ("velmora","Ben de seni dinlemedim. Bunun bedelini ikimiz ödedik, Iskar.","And I never listened to you. We both paid for that, Iskar."),
 ("aldric","Asası elimizde. Ama Kemik Kral’ın uykusu artık bir asaya bağlı değil.","His staff is ours. But the Bone King’s sleep no longer depends on a staff.")]),
25: dict(pre=[
 ("thorgar","Ocağımı vadiye kurdum. Kalkanlar bitene kadar burayı tutun. Örsüme dokun: her darbem yakındaki kuleleri güçlendirir.","I’ve set up my forge in the valley. Hold here until the shields are done. Tap my anvil: every strike empowers the towers nearby."),
 ("velmora","Hayaletlere kılıç işlemez, {hitap}. Ateş, buz, şimşek; elinde büyü ne varsa kullan.","Swords pass through ghosts, {hitap}. Fire, ice, lightning; use every spell you have."),
 ("sarya","Ölü büyücüleri önce indir. Her biri yürürken yanına yeni iskeletler kaldırıyor.","Bring down the necromancers first. Each one raises fresh skeletons as it walks.")],
 post=[
 ("thorgar","Kalkanlar hazır. Ama söylemem gereken bir şey var: tacınızın demirini tanıyorum. Onu benim atalarım dövdü.","The shields are ready. But there is something I must tell you: I know the iron of your crown. My ancestors forged it."),
 ("thorgar","Kemik Kral’ı yenen ilk hükümdar, mezarın mühür taşını eritip taca döktürdü. Taç taşındıkça mühür tutar.","The first ruler who defeated the Bone King had the tomb’s seal stone melted into the crown. As long as the crown is worn, the seal holds."),
 ("velmora","O hâlde mühre güç vermenin bir yolu var. Kuzeyde dört elementin uyuduğu bir mabet.","Then there is a way to strengthen the seal. In the north, a temple where four elements sleep.")]),
26: dict(pre=[
 ("velmora","Dört tapınak, dört güç ama yalnızca birini uyandırabilirim. Bir tapınağa dokun: o elementin kuleleri bu savaş boyunca daha sert vurur.","Four shrines, four powers, but I can wake only one. Tap a shrine: towers of that element strike harder for this whole battle."),
 ("thorgar","Buz trolüne buz işlemez, yarası da kendiliğinden kapanır. Ateşle, durmadan yak.","Ice does nothing to an ice troll, and its wounds close on their own. Burn it with fire, without pause."),
 ("sarya","Rünlü muhafızlar da var. Büyü üstlerinden kayar; onları askerle, demirle karşıla.","Rune guards too. Magic slides off them; meet them with soldiers and iron.")],
 post=[
 ("velmora","Mabet gücünü verdi. Tacın üstündeki mühür artık daha sıkı.","The temple has given its power. The seal on the crown holds tighter now."),
 ("aldric","Ama kuzeyden troller iniyor. Ocak da mabet de yalnız kalamaz.","But trolls are coming down from the north. Neither the forge nor the temple can stand alone.")]),
27: dict(pre=[
 ("sarya","Ocak da mabet de kuşatıldı. Buz trolleri kuzeyden indi; başlarında dev bir reis var.","The forge and the temple are both besieged. Ice trolls came down from the north, led by a giant chieftain."),
 ("velmora","Mabedi kaybedersek mühür gevşer. Ocağı kaybedersek kalkansız kalırız.","Lose the temple and the seal loosens. Lose the forge and we have no shields."),
 ("aldric","Seçmek bu tacın bedeli. {yer}.","Choosing is the price of this crown. {yer}.")],
 post=[
 ("thorgar","Öbür yer düştü. Ve tepesinde bir taç gördüm, {hitap}. Kemikten.","The other place has fallen. And on its height I saw a crown, {hitap}. Made of bone.")]),
28: dict(pre=[
 ("kemikKral","Taç taşıyan. Yüz yıldır kapımı çalmanı bekliyordum.","Crown-bearer. For a hundred years I have waited for you to knock at my door."),
 ("velmora","Buz Reisi yaklaştığında ateşten başka her kule donar. Ejder Ocaklarını onun yoluna diz.","When the Ice Chieftain comes near, every tower but fire freezes. Line Dragon Forges along his road."),
 ("aldric","Kemik Kral’ın kendisi... Dayanın! Gücünün ancak yarısıyla gelmiş olmalı.","The Bone King himself... Hold fast! He can only have come with half his strength.")],
 post=[
 ("kemikKral","Yeter. Gerisini tahtımda konuşuruz, taç taşıyan.","Enough. We will finish this at my throne, crown-bearer."),
 ("velmora","Çekildi, yenilmedi. Kemik Taht’a dönüyor; orada gücü tam olacak.","He withdrew; he was not defeated. He is returning to the Bone Throne, where his strength will be whole."),
 ("aldric","O hâlde önce Kuzey Kalesi. Dedemin duvarlarını geri almadan tahta yürümeyeceğim.","Then the North Keep first. I won’t march on that throne before I take back my grandfather’s walls.")]),
29: dict(pre=[
 ("aldric","Burçlarda ölü sancakları dalgalanıyor. Bugün inecekler.","Dead banners fly on the battlements. Today they come down."),
 ("sarya","Koçbaşları geliyor! Askerler onları durduramaz, kapıya kadar yürürler. Kulelerle yere serin.","Battering rams are coming! Soldiers can’t stop them; they march straight to the gate. Bring them down with towers."),
 ("thorgar","Yeni kalkanlar askerlerin sırtında. Bu sefer geri adım yok.","The new shields are on our soldiers’ backs. No step back this time.")],
 post=[
 ("aldric","Sancağımız yeniden burçlarda. Dedemin duvarları ayakta.","Our banner flies on the battlements again. My grandfather’s walls stand."),
 ("velmora","Kemik Kral’ın ordusu tahtına çekiliyor. Bu kez peşlerinden gideceğiz.","The Bone King’s army is retreating to his throne. This time we follow.")]),
30: dict(pre=[
 ("velmora","Kemik Taht’ın kapısındayız. Kral henüz tahtında değil; kapıyı kemik devler tutuyor.","We stand at the gate of the Bone Throne. The king is not yet seated; bone giants hold the gate."),
 ("sarya","Kemik devler yıkılınca içlerinden iskeletler dökülüyor. Kuleleri arka arkaya kur.","When a bone giant crumbles, skeletons pour out of it. Build your towers one behind another."),
 ("aldric","{k} için, halkımız için! Kapıyı açın!","For {k}, for our people! Break the gate!")],
 post=[
 ("sarya","Kapı düştü. Ama arkamızdan haber var: Kuzey Kalesi yeniden kuşatılmış.","The gate has fallen. But word comes from behind us: the North Keep is besieged again."),
 ("aldric","Bizi tahttan uzaklaştırmak istiyor. Önce evimiz.","He wants to draw us away from the throne. Our home comes first.")]),
31: dict(pre=[
 ("thorgar","Kemik Kral arkamızı kolladı. Kuzey Kalesi gece yarısı iki yoldan kuşatıldı.","The Bone King went for our backs. The North Keep was surrounded by two roads at midnight."),
 ("aldric","Bu duvarları bir kez kaybettim. İkinci kez kaybetmeyeceğim.","I lost these walls once. I will not lose them twice."),
 ("sarya","Karanlıkta menzil kısalır. Ejder Ocaklarını okçuların yanına kur; ışıkları yolu gösterir.","Range shortens in the dark. Build Dragon Forges beside the archers; their light shows the way.")],
 post=[
 ("velmora","Son ölüler de düştü. Taht bizi bekliyor ve gökte fırtına toplanıyor.","The last of the dead have fallen. The throne awaits us, and a storm is gathering in the sky.")]),
32: dict(pre=[
 ("kemikKral","Yüzyıllardır uyuyordum. Atanız beni yendi ve krallığını mezarımın üstüne kurdu. Şimdi borç ödenecek.","For centuries I slept. Your ancestor defeated me and built his kingdom on my grave. Now the debt will be paid."),
 ("velmora","Kemik Dev Ata yaralandıkça içinden iskeletler dökülür. Kral ise geçen sefer onu en çok neyle yaktıysan ona karşı hazır.","As the Bone Giant Elder is wounded, skeletons spill out of it. And the king is ready for whatever burned him most last time."),
 ("aldric","{k} için, halkımız için! Herkes yerine!","For {k}, for our people! Everyone to your posts!")],
 post=[
 ("aldric","Kemik Kral düştü. Ölüler yeniden toprağa döndü. Mühür tutuyor.","The Bone King has fallen. The dead have returned to the earth. The seal holds."),
 ("sarya","Ama tahtın arkasında bir kapı var. Aşağı, kuzeye, buzun altına iniyor.","But there is a door behind the throne. It leads down, north, beneath the ice."),
 ("velmora","O hâlde hikâye bitmedi. Yalnızca bir çağ kapandı.","Then the story is not over. Only an age has ended.")]),
}
# brifing satırı (olay): yalnızca değişen ilk ziyaretler; dönüşler sefer.<tur>.event kullanır
OLAY = {
 9: ("Kara kuzgunlar tepeyi sarıyor; Velmora dağın kartallarını çağırıyor.","Black ravens circle the hill; Velmora calls the mountain eagles."),
 14: ("Kızıl Pençe Kalesi. Garrik ortada yok.","Redclaw Keep. Garrik is nowhere to be seen."),
 30: ("Kemik Taht’ın kapısı. Kemik devler yolu tutuyor.","The gate of the Bone Throne. Bone giants hold the road."),
}
VAKA = {
 1: ("Sınır karakolunda sabah sisi dağılmadan orman ateş gözleriyle doldu. Goblinler ilk kez bu kadar düzenli yürüyordu. O gün ilk kuleler kuruldu, ilk oklar atıldı. Ölen goblinlerin boynundaki kuzgun tüylerini kimse önemsemedi. Önemsemeliydiler.",
     "Before the morning mist had lifted, the forest by the border outpost filled with burning eyes. Never before had goblins marched in such order. That day the first towers rose and the first arrows flew. No one paid attention to the raven feathers around the dead goblins' necks. They should have."),
 3: ("Akınlar aynı saatte, aynı yoldan geliyordu. Geçit tutuldu; balistanın mızrakları kalkanları deldi. Ölen bir haydut son nefesinde iki kelime fısıldadı: 'Tacı düşürün.' O gün kimse anlamadı. Thorgar ise haydutların çeliğine uzun uzun baktı.",
     "The raids came at the same hour, down the same road. The pass held; ballista bolts pierced the shields. With his last breath a dying bandit whispered: 'Bring down the crown.' No one understood that day. Thorgar, though, stared long at the bandits' steel."),
 4: ("Taş Köprü’nün iki yakasında terk edilmiş madenler yeniden işledi. Zırhlı haydutlar köprüye yığıldı ama geçemediler. Bir kalkanın arkasında kazınmış bir armanın gölgesi kaldı: bir pençe. Aldric onu tanıdı ve tanımamış gibi yaptı.",
     "On both banks of the Stone Bridge, the abandoned mines worked again. Armored bandits crowded the bridge but could not cross. On the back of a shield, the ghost of a scraped crest remained: a claw. Aldric recognized it, and pretended he did not."),
 5: ("Fırtına Tepesi’nde gökyüzü kuzgunlarla karardı; dağın kartalları onları tek tek indirdi. Kuzgunların gözlerinde rünler parlıyordu. Velmora o büyüyü tanıdı ve ilk kez bir soruya cevap vermedi.",
     "On Storm Hill the sky went black with ravens; the mountain eagles brought them down one by one. Runes glowed in the ravens' eyes. Velmora recognized the spell, and for the first time, left a question unanswered."),
 6: ("Sisli bataklıkta şamanlar ölüleri büyüyle ayakta tutuyordu. Simyacının iksirleri sisin içinde zırhları eritti. Şamanın çantasından çıkan mektubun mühründe kırmızı bir pençe vardı ve tek bir satır: 'Kapıyı aç. Gerisini taç halleder.' Aldric mührü tanıdı: Garrik Kızıl Pençe, bir zamanlar canını kurtaran adam.",
     "In the misty marsh, shamans kept the fallen standing with sorcery. The alchemist’s brews melted armor in the fog. The letter in the shaman’s satchel bore a red claw seal and a single line: 'Open the gate. The crown will do the rest.' Aldric knew the seal: Garrik Redclaw, the man who once saved his life."),
 7: ("Garrik’in yağmacı kampı kazık duvarların ardında kaynıyordu. Garrik eski dostuna burçlardan seslendi: 'Bir gün seni de sürgüne yollayacaklar.' Uyanan rün taşları kulelere güç verdi, balçıklar ateşte eridi. Kamp düştü ama Garrik kalesine çekildi.",
     "Garrik’s raider camp seethed behind its palisade. From the ramparts, Garrik called to his old friend: 'One day they will exile you too.' The waking rune stones empowered the towers, and the slimes melted in fire. The camp fell, but Garrik withdrew to his castle."),
 8: ("Kızıl Pençe Kalesi’nin kapıları kırıldığında içeride Garrik yoktu. Yalnızca masasında yarım kalmış bir mektup ve duvara kazınmış bir pençe. O gece Sarya’nın kuzgunları iki yoldan yaklaşan meşaleleri saydı. Garrik kaçmamıştı; geri dönmek için çekilmişti.",
     "When the gates of Redclaw Keep broke, Garrik was not inside. Only an unfinished letter on his table and a claw carved into the wall. That night Sarya’s ravens counted torches approaching by two roads. Garrik had not fled; he had withdrawn to return."),
 15: ("Şafakta saldırdılar. Koçbaşları kapıya yürüdü ama kuleler onları yolda devirdi; yeni kalkanlar geri adım attırmadı. Öğleye doğru ölü sancakları indi ve Aldric dedesinin burçlarına kendi sancağını çekti. Kemik Kral’ın ordusu ise tahtına doğru çekiliyordu.",
      "They attacked at dawn. The rams marched on the gate, but the towers toppled them on the road; the new shields did not give a step. By noon the dead banners came down, and Aldric raised his own on his grandfather’s battlements. The Bone King’s army was already withdrawing toward his throne."),
 16: ("Kemik Taht’ın kapısını kemik devler tutuyordu. Her biri yıkıldığında içinden yeni ölüler döküldü, ama kapı sonunda düştü. Tahta giden yol açıktı ve tahtın sahibi bekliyordu.",
      "Bone giants held the gate of the Bone Throne. Each one that fell spilled fresh dead from within, but at last the gate gave way. The road to the throne lay open, and its master was waiting."),
}
