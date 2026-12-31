// Hikâye 2 (notlar/tasarim/hikaye_2.md): açılış, üç kader, kahraman hatıraları, kamp ateşi.
// Burada yalnız metin ve açılma kuralı var; ekranlar oyun.js'de. Savaş hiçbir zaman bunu beklemez, ödülü yoktur: isteyen kitaptan okur.
// Düşmanın adı, gücü ya da dönüşü buradan türetilmez (destan_tasarimi.md §3 hukuki not).
var Hikaye = (() => {
  const KADER_BOLUM = [0, 8, 16, 24, 32], // 0: kimlik seçilince
    HATIRA_SEV = [5, 10, 20];
  const M = {
    tr: {
      acilis: [
        "Yüz yıl önce atan bir kralı yendi. Ama öldüremedi.",
        "Onu bir mezara kapattı; mezarın anahtarını da başına taktı.",
        "Yüz yıl boyunca kimse sormadı: Taç düşerse ne olur?",
        "Bu gece biri sordu.",
      ],
      kader: {
        commander: [
          ["Mühürlü Sandık", "Kraldan bir mektup geldi, yanında demir kuşaklı bir sandık. “Açma. Yalnız koru.” Altında kralın mührü vardı.\n\nMektubu getiren atlı bir yudum su bile istemedi. O gittikten sonra avluya çıktın. Kar tertemizdi; ne gelen bir iz vardı ne giden."],
          ["Hiç Gecikmeyen Mektuplar", "Dağ geçidi üç gün karla kapandı. Kralın mektubu yine de şafakta masandaydı.\n\nSarya kâğıdı ışığa tuttu. “Kuzgunlarım bu yolda haftalardır tek atlı görmedi” dedi.\n\nBu kez mektupta bir soru vardı: “Sandık hâlâ kapalı mı?” Kral daha önce hiç soru sormazdı."],
          ["Ölü Bir Elin Yazısı", "Velmora bütün mektupları yan yana dizdi, üzerlerine tek bir rün çizdi. Mürekkep mora döndü ve kâğıttan aktı.\n\n“Bunlar Iskar’ın eli” dedi. “Hepsi.”\n\nBaşkentten gelen yaşlı bir hizmetkâr gerisini anlattı: Kral, ilk akının olduğu gece ölmüştü. Aylardır bir ölünün emirlerini dinliyordun."],
          ["Son Gerçek Mektup", "Sandığın dibinde bir çift taban vardı. Altında, titrek bir elle yazılmış tek sayfa:\n\n“Oğlum yok. Lordlarım korkuyor. Kuzeyde bir kapıyı tek başına tutan biri varmış; adını sordum, askerleri gülümseyerek söyledi. Tacı ona yolluyorum. Kana değil, uykusuz gecelere miras kalsın.”\n\nSandığı kapattın. Bu kez kilitlemedin."],
          ["Kan Değil, Yemin", "Kemik Taht’ın dibinde ilk hükümdarın adı kazılıydı. Altındaki satırı Thorgar okudu: “Kapıyı tutan komutan.”\n\nHanedanın ilk kralı da kral doğmamıştı. Bir gece nöbeti devralmış, bir daha da bırakmamıştı.\n\nAldric diz çöktü. Bu kez kalkmanı beklemedi, seni bekledi. Tacı başına kendin koydun, Komutan. Nöbet sende."],
        ],
        youngRuler: [
          ["Babamın Son Gecesi", "Baban bir gece öldü, sen bir sabah hükümdar oldun. Hekimler “zehir” dedi, lordlar birbirine baktı.\n\nSana kalan şey, onu bulduğun an oldu: Yatak boştu, pencere açıktı. Taç yerde duruyordu. Başından düşmüş gibi değil; fırlatılmış gibi."],
          ["Temiz Kadeh", "Garrik’in kalesinde babana atılan suçların kanıtını aradın. Yerine hekimin kendi defterini buldun.\n\n“Kadehte zehir yok. Bedende yara yok. Majesteleri korkudan öldü” yazıyordu. Altında ezilmiş bir satır: “Bunu söylememem istendi.”\n\nMürekkepte, konsey odasında yakılan tütsünün kokusu vardı."],
          ["Odadaki Üçüncü Kişi", "Defteri Velmora’nın önüne koydun. Uzun süre konuşmadı.\n\n“O gece kapıdaydım” dedi. “Beni o çağırdı. ‘Taç benimle konuşuyor’ dedi. Ona yorgun olduğunu söyledim. Uyumasını söyledim.”\n\nMor gözlerini ilk kez kaçırdı. “Kapıyı ben kapattım. Fısıltıyı duyduğum hâlde.”"],
          ["Fısıltı", "Iskar’ın asası kırılınca içinden sesler döküldü. Birini tanıdın: babanın sesi.\n\n“Onu takarsam mezar kapalı kalır. Takarsam o da beni duyar. Oğluma, kızıma söyleyin; taç ağır değil. Taç uyanık.”\n\nBaban tacı korkudan atmamıştı. Kemik Kral’ın onun aklından senin adını öğrenmesini istememişti."],
          ["Yine de Takıyorum", "Kemik Taht devrildiğinde salon sustu. Sonra sen de duydun: demirin içinden, çok eski, çok sabırlı bir nefes.\n\n“Seni tanıyorum” dedi. “Babandan.”\n\nTacı çıkardın, herkes nefesini tuttu. Alnını sildin ve yeniden taktın.\n\n“O hâlde” dedin, “şunu da bil. Ben kapıyı açık uyuyan biri değilim.”"],
        ],
        exiledHeir: [
          ["Kapıyı Açan Adam", "Amcan tahta oturduğu gece sen kundaktaydın. Biri seni sarayın gizli kapısından çıkardı, bir çobana verdi, bir yüzük bıraktı ve yağmurda kayboldu.\n\nYirmi yıl sonra yüzük hâlâ parmağında. İçinde silinmiş bir arma var. Aldric’e gösterdiğinde yüzü bir an değişti. Sonra “Tanımıyorum” dedi."],
          ["Yüzük", "Kızıl Pençe Kalesi’nin kapısında Garrik seninle göz göze geldi. Bakışı eline indi, yüzükte kaldı.\n\nAdamları “Vur!” diye bağırıyordu. O kılıcını indirdi, geri çekildi ve karanlığa karıştı.\n\nO gece Aldric çadırına geldi. “O armayı tanıyorum” dedi. “Üç kişi taşırdık. Biri benim. Biri öldü.”"],
          ["Yağmurlu Gece", "Aldric sonunda anlattı. Amcan bütün muhafızlara tek bir emir vermişti: Kundaktaki çocuk sabaha kalmayacak.\n\nBir muhafız emri dinlemedi. Seni pelerinine sardı, gizli kapıyı açtı. Bedelini rütbesiyle, adıyla, yurduyla ödedi.\n\n“Garrik yıllardır tek bir cümle söyler” dedi Aldric. “‘Ben sadece kapıyı açtım.’ Hepimiz bir itiraf sandık. Hangi kapıdan söz ettiğini kimse sormadı.”"],
          ["Amcanın Korkusu", "Amcanın odasında taç, bir kutunun içinde duruyordu. Üstünde yirmi yıllık toz vardı.\n\nHizmetkârı fısıldadı: “Hiç takmadı. Bir kez denedi, çığlık atarak çıkardı.”\n\nVelmora’nın yüzü soldu. “Yirmi yıl boyunca kimse taşımadı” dedi. “Mühür o yüzden inceldi.” Tahtını çalan adam, mezarın kapısını da aralık bırakmıştı."],
          ["Kapıyı Kapatan", "Kemik Taht’ın arkasında bir kapı vardı. Yarı açıktı; içeriden yüz yıllık bir soğuk geliyordu.\n\nHerkes sana baktı. Yüzüğü çıkardın, kapının halkasına taktın ve bütün gücünle ittin.\n\nBir adam seni kurtarmak için bir kapı açmıştı. Bir başkası korkup bir kapıyı açık unutmuştu. Bu kapıyı sen kapattın. Sürgün bitti, Lordum. Eve hoş geldin."],
        ],
      },
      hatira: {
        aldric: ["Köprü", ["“Garrik’i sorarsan sana haydut derim. Doğrudur. Ama ben onu haydut olmadan önce tanıdım.”", "“Kuzey geçidinde köprü altımda çöktü. Zırhım beni aşağı çekiyordu. Herkes geri kaçtı. Bir kişi yere yattı ve bileğimi tuttu.”", "“‘Bırak’ dedim, ‘ikimiz de düşeceğiz.’ Güldü. ‘O zaman aşağıda da nöbet tutarız’ dedi. Şimdi kılıcımı ona kaldırırken bileğim sızlıyor.”"]],
        sarya: ["Kül ve Kuzgun", ["“Köyümün adı haritada yok. Artık yok. Ben hâlâ yolunu bilirim.”", "“Yangından sonra üç gün yolu gözledim. Birinin geleceğini söylemişlerdi. Üçüncü gün, külün içinde bir ses duydum. Bir yavru kuzgun.”", "“Omzumdakinin annesi o. Bana her sabah aynı şeyi hatırlatır: Yolda kimse yoksa, yola sen çıkarsın.”"]],
        velmora: ["Yırtılan Kitap", ["“Iskar en iyi öğrencimdi. İnsanlar bunu övgü sanır. Oysa bir suç itirafıdır.”", "“Yasak rünü bana getirdiğinde elleri titriyordu. Korkudan değil; sevinçten. ‘Bakın hocam, ölüler cevap veriyor’ dedi.”", "“Onu dinleyebilirdim. Kitabı yırttım ve kapıyı gösterdim. Sırtımı döndüm ki ağladığımı görmesin. O yalnızca sırtımı gördü.”"]],
        thorgar: ["Atalar Salonu", ["“Bizim ocakta her ustanın bir heykeli olur. Birinin yüzü yoktur. Çocukken sorardım, susarlardı.”", "“O salona bir gece fenerle indim. Yüzsüz ustanın elinde bir taç vardı. Altında da bir mezar. Çekicim elimden düştü.”", "“Atam bir kral için taç dövmedi. Bir kapı için kilit dövdü. Kilidi de bir insanın başına taktı. Yüzünü neden kazıdıklarını o gece anladım.”"]],
      },
      // [en az bölüm, gereken kahramanlar, [[konuşan, söz], ...]]
      kamp: [
        [1, ["aldric"], [["aldric", "Ateşin başında kask çıkarılır, {hitap}. Eski bir kuraldır. Burada kimse kimsenin askeri değildir."]]],
        [2, ["aldric", "sarya"], [["sarya", "Değirmenci bugün bana ekmek getirdi. Yanık kokuyordu. Hepsini yedim."], ["aldric", "Yarın bir çuval un yollarız."], ["sarya", "Un değil. Bir nöbetçi yolla."]]],
        [4, ["aldric", "thorgar"], [["thorgar", "O köprüyü kim yaptıysa ustaymış. Üç savaştır duruyor."], ["aldric", "Köprüleri severim. Geçene kadar."]]],
        [5, ["velmora", "sarya"], [["velmora", "Kuzgunların bu gece sessiz."], ["sarya", "Dinliyorlar."], ["velmora", "Neyi?"], ["sarya", "Seni."]]],
        [7, ["thorgar", "sarya"], [["thorgar", "Oklarının ucunu ben dövüyorum, bir teşekkür duymadım."], ["sarya", "Dün gece on iki kez teşekkür ettim. Hepsi hedefteydi."]]],
        [9, ["aldric", "velmora"], [["aldric", "Ölülerin arasında tanıdık bir zırh gördüm."], ["velmora", "Yüzüne baktın mı?"], ["aldric", "Hayır."], ["velmora", "İyi etmişsin."]]],
        [12, ["aldric", "thorgar"], [["aldric", "Dedemin kalesiydi. Kapısında boyumu işaretlediği çentikler vardı."], ["thorgar", "Kapıyı geri alırız. Çentikleri ben yeniden açarım. Dur bakayım, boyun kaçtı?"]]],
        [15, ["sarya", "aldric"], [["sarya", "Gülümsüyorsun, şövalye."], ["aldric", "Ateşten. Göz kamaştırıyor."], ["sarya", "Tabii."]]],
        [17, ["velmora", "thorgar"], [["thorgar", "Taç mı ağır, çekiç mi?"], ["velmora", "Çekici yere bırakabilirsin."]]],
        [20, ["aldric", "sarya"], [["aldric", "Garrik düştüğünde gülmedi. Rahatladı."], ["sarya", "Bazıları yakalanmayı bekler."]]],
        [24, ["velmora", "sarya"], [["velmora", "Ona son bir ders veremedim."], ["sarya", "Verdin. Bu kez yüzünü dönmedin."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "Bu iş bitince bir han açacağım. Adı da Kör Çekiç."], ["aldric", "Yemekler nasıl olacak?"], ["thorgar", "Sert."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "Bitti mi şimdi?"], ["velmora", "Bir kapı kapandı."], ["sarya", "Kuzeyde bir tane daha var."], ["aldric", "O zaman bu gece uyuyalım. Nöbet bende."]]],
      ],
    },
    en: {
      acilis: [
        "A hundred years ago your forebear defeated a king. But he could not kill him.",
        "He locked him in a tomb, and wore the key to it upon his head.",
        "For a hundred years nobody asked: what happens if the crown falls?",
        "Tonight, somebody asked.",
      ],
      kader: {
        commander: [
          ["The Sealed Chest", "A letter came from the king, and with it a chest bound in iron. “Do not open it. Only guard it.” Below stood the royal seal.\n\nThe rider would not take even a sip of water. When he was gone you stepped into the yard. The snow was clean: no tracks coming, no tracks leaving."],
          ["Letters That Never Came Late", "Snow closed the mountain pass for three days. At dawn the king’s letter lay on your table all the same.\n\nSarya held the paper to the light. “My ravens have not seen a single rider on that road for weeks,” she said.\n\nThis time the letter held a question: “Is the chest still closed?” The king had never asked questions before."],
          ["Written by a Dead Hand", "Velmora laid all the letters side by side and drew a single rune over them. The ink turned violet and ran off the page.\n\n“This is Iskar’s hand,” she said. “All of it.”\n\nAn old servant from the capital told the rest: the king had died on the night of the first raid. For months you had been taking orders from a dead man."],
          ["The Last True Letter", "The chest had a false bottom. Beneath it lay one page in a trembling hand:\n\n“I have no child. My lords are afraid. They say someone in the north holds a gate alone; I asked the name, and the soldiers smiled as they said it. To that one I send the crown. Let it pass not by blood, but by sleepless nights.”\n\nYou closed the chest. This time you did not lock it."],
          ["Not Blood, but Oath", "At the foot of the Bone Throne the name of the first ruler was carved. Thorgar read the line beneath: “The commander who held the gate.”\n\nThe first king of the dynasty was not born a king either. One night he took over the watch, and never gave it back.\n\nAldric knelt. He was not waiting for you to rise; he was waiting for you. You set the crown on your own head, Commander. The watch is yours."],
        ],
        youngRuler: [
          ["My Father’s Last Night", "Your father died one night, and one morning you were ruler. “Poison,” said the physicians, and the lords looked at one another.\n\nWhat stayed with you was the moment you found the room. The bed was empty, the window open. The crown lay on the floor. Not as if it had fallen. As if it had been thrown."],
          ["The Clean Cup", "In Garrik’s keep you searched for proof of the crimes laid at your father’s door. You found the physician’s own notebook instead.\n\n“No poison in the cup. No wound on the body. His Majesty died of fear.” Beneath it, a line pressed hard into the page: “I was asked not to say so.”\n\nThe ink smelled of the incense that burns in the council chamber."],
          ["The Third One in the Room", "You put the notebook before Velmora. For a long time she said nothing.\n\n“I was at the door that night,” she said. “He sent for me. He said: ‘The crown speaks to me.’ I told him he was tired. I told him to sleep.”\n\nFor the first time her violet eyes turned away. “I closed that door myself. Though I had heard the whisper too.”"],
          ["The Whisper", "When Iskar’s staff broke, voices spilled out of it. One of them you knew: your father’s.\n\n“If I wear it, the tomb stays shut. If I wear it, he hears me too. Tell my child: the crown is not heavy. The crown is awake.”\n\nYour father had not thrown the crown away in fear. He had not wanted the Bone King to learn your name from his mind."],
          ["And Still I Wear It", "When the Bone Throne fell, the hall went silent. Then you heard it too: from inside the metal, a breath, very old and very patient.\n\n“I know you,” it said. “From your father.”\n\nYou took the crown off, and everyone held their breath. You wiped your brow and put it back on.\n\n“Then know this as well,” you said. “I am not one who sleeps with the door open.”"],
        ],
        exiledHeir: [
          ["The Man Who Opened the Gate", "On the night your uncle took the throne you were still in swaddling clothes. Someone carried you out through the palace’s secret gate, gave you to a shepherd, left a ring, and vanished in the rain.\n\nTwenty years later the ring is still on your finger. Inside it is a crest scratched away. When you showed it to Aldric, his face changed for a moment. Then he said: “I do not know it.”"],
          ["The Ring", "At the gate of Redclaw Keep, Garrik met your eyes. His gaze dropped to your hand and stayed on the ring.\n\n“Strike!” his men were shouting. He lowered his sword, stepped back, and was gone into the dark.\n\nThat night Aldric came to your tent. “I know that crest,” he said. “Three of us wore it. One is me. One is dead.”"],
          ["A Night of Rain", "At last Aldric told you. Your uncle had given all the guards a single order: the child in the cradle will not see morning.\n\nOne guard did not obey. He wrapped you in his cloak and opened the secret gate. He paid for it with his rank, his name and his home.\n\n“For years Garrik has said one sentence,” said Aldric. “‘I only opened the gate.’ We all took it for a confession. Nobody asked which gate he meant.”"],
          ["What Your Uncle Feared", "In your uncle’s chamber the crown sat in a box. Twenty years of dust lay on the lid.\n\n“He never wore it,” whispered his servant. “He tried once, and tore it off screaming.”\n\nVelmora went pale. “For twenty years nobody carried it,” she said. “That is why the seal grew thin.” The man who stole your throne had left the tomb ajar as well."],
          ["The One Who Closed It", "Behind the Bone Throne there was a gate. It stood half open, and a hundred years of cold came out of it.\n\nEveryone looked at you. You drew off the ring, hung it on the iron, and pushed with all your strength.\n\nOne man had opened a gate to save you. Another had been afraid and left a gate open. This one you closed yourself. Your exile is over, my lord. Welcome home."],
        ],
      },
      hatira: {
        aldric: ["The Bridge", ["“Ask me about Garrik and I will call him an outlaw. It is true. But I knew him before he was one.”", "“In the northern pass the bridge gave way beneath me. My armour was dragging me down. Everyone ran back. One man lay flat and caught my wrist.”", "“‘Let go,’ I said, ‘we will both fall.’ He laughed. ‘Then we shall stand watch down there,’ he said. Now, when I raise my sword against him, my wrist aches.”"]],
        sarya: ["Ash and Raven", ["“My village is not on the map. Not any more. I still know the way.”", "“After the fire I watched the road for three days. They had told us someone would come. On the third day I heard a sound in the ash. A raven chick.”", "“The one on my shoulder is her child. Every morning she reminds me of the same thing: if there is no one on the road, you go and stand on it yourself.”"]],
        velmora: ["The Torn Book", ["“Iskar was my finest pupil. People take that for praise. It is a confession.”", "“When he brought me the forbidden rune his hands were shaking. Not from fear; from joy. ‘Look, master,’ he said, ‘the dead answer.’”", "“I could have listened. I tore the book and pointed at the door. I turned my back so he would not see me weep. All he saw was my back.”"]],
        thorgar: ["Hall of the Ancestors", ["“In our forge every master gets a statue. One of them has no face. As a boy I asked, and they went quiet.”", "“One night I took a lantern down to that hall. The faceless master held a crown. And under it, a tomb. My hammer slipped from my hand.”", "“My forefather did not forge a crown for a king. He forged a lock for a door, and set the lock on a man’s head. That night I understood why they had chiselled off his face.”"]],
      },
      kamp: [
        [1, ["aldric"], [["aldric", "By the fire the helmet comes off, {hitap}. It is an old rule. Here nobody is anybody’s soldier."]]],
        [2, ["aldric", "sarya"], [["sarya", "The miller brought me bread today. It smelled of smoke. I ate all of it."], ["aldric", "Tomorrow we send him a sack of flour."], ["sarya", "Not flour. Send him a sentry."]]],
        [4, ["aldric", "thorgar"], [["thorgar", "Whoever built that bridge was a master. Three battles and still standing."], ["aldric", "I like bridges. Until I am on them."]]],
        [5, ["velmora", "sarya"], [["velmora", "Your ravens are quiet tonight."], ["sarya", "They are listening."], ["velmora", "To what?"], ["sarya", "To you."]]],
        [7, ["thorgar", "sarya"], [["thorgar", "I forge the heads of your arrows and never hear a thank you."], ["sarya", "Last night I said it twelve times. Every one hit the mark."]]],
        [9, ["aldric", "velmora"], [["aldric", "Among the dead I saw armour I knew."], ["velmora", "Did you look at the face?"], ["aldric", "No."], ["velmora", "That was wise."]]],
        [12, ["aldric", "thorgar"], [["aldric", "It was my grandfather’s keep. He cut notches in the door to mark my height."], ["thorgar", "We will take the door back. I will cut the notches again. Hold on, how tall were you?"]]],
        [15, ["sarya", "aldric"], [["sarya", "You are smiling, knight."], ["aldric", "It is the fire. It dazzles."], ["sarya", "Of course."]]],
        [17, ["velmora", "thorgar"], [["thorgar", "Which is heavier, the crown or the hammer?"], ["velmora", "You can put the hammer down."]]],
        [20, ["aldric", "sarya"], [["aldric", "When Garrik fell he did not laugh. He was relieved."], ["sarya", "Some men wait to be caught."]]],
        [24, ["velmora", "sarya"], [["velmora", "I could not give him one last lesson."], ["sarya", "You did. This time you did not turn your back."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "When this is over I will open an inn. The Blunt Hammer."], ["aldric", "And the food?"], ["thorgar", "Tough."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "So is it over?"], ["velmora", "One gate is closed."], ["sarya", "There is another one in the north."], ["aldric", "Then let us sleep tonight. I will take the watch."]]],
      ],
    },
  };
  let dl = (d) => M[d] ?? M.en,
    kimlik = (p) => (M.tr.kader[p.identity] ? p.identity : "commander"),
    gecti = (p, b) => !b || (p.bestStars?.[b] ?? 0) > 0;
  return {
    KADER_BOLUM,
    HATIRA_SEV,
    M,
    acilis: (d) => dl(d).acilis,
    // oyuncunun kendi hikâyesi: [{ n, bolum, acik, bas, metin }]
    kader: (p, d) => dl(d).kader[kimlik(p)].map(([bas, metin], n) => ({ n, bolum: KADER_BOLUM[n], acik: gecti(p, KADER_BOLUM[n]), bas, metin })),
    // kahraman hatırası: seviye ilerledikçe parça parça açılır, resim son parçayla
    hatira(h, sev, d) {
      let [bas, l] = dl(d).hatira[h],
        n = HATIRA_SEV.filter((q) => sev >= q).length;
      return { bas, parca: l.slice(0, n), kalan: HATIRA_SEV[n] ?? null, tam: n === l.length };
    },
    // kamp ateşi: saflarda olan kahramanların, geçilen bölümlere göre açılmış sohbetleri; sonuncusu en yenisi
    kamp(p, saf, d) {
      return dl(d)
        .kamp.map(([bolum, kim, soz], n) => ({ n, bolum, kim, soz }))
        .filter((q) => gecti(p, q.bolum) && q.kim.every((h) => saf.includes(h)));
    },
  };
})();
if (typeof module !== "undefined") module.exports = Hikaye;
