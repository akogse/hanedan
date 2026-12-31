// Hikâye 2 (notlar/tasarim/hikaye_2.md): açılış, üç kader, kahraman hatıraları, kamp ateşi.
// Burada yalnız metin ve açılma kuralı var; ekranlar oyun.js'de. Savaş hiçbir zaman bunu beklemez, ödülü yoktur: isteyen kitaptan okur.
// Düşmanın adı, gücü ya da dönüşü buradan türetilmez (destan_tasarimi.md §3 hukuki not).
var Hikaye = (() => {
  const KADER_BOLUM = [0, 14, 20, 24, 32], // 0: kimlik seçilince
    HATIRA_SEV = [5, 10, 20],
    KARAR_BOLUM = [14, 20, 24, 28, 32]; // sonuncusu üç sondan biri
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
          ["Ölü Bir Elin Yazısı", "Velmora bütün mektupları yan yana dizdi, üzerlerine tek bir rün çizdi. Mürekkep mora döndü ve kâğıttan aktı.\n\n“Bunlar Iskar’ın eli” dedi. “Hepsi.”\n\nKral, ilk akının olduğu gece ölmüştü. Aylardır bir ölünün emirlerini dinliyordun.\n\nSandığı o gece açtın. İçinde taç vardı."],
          ["Son Gerçek Mektup", "Sandığın dibinde bir çift taban vardı. Altında, titrek bir elle yazılmış tek sayfa:\n\n“Oğlum yok. Lordlarım korkuyor. Kuzeyde bir kapıyı tek başına tutan biri varmış; adını sordum, askerleri gülümseyerek söyledi. Tacı ona yolluyorum. Kana değil, uykusuz gecelere miras kalsın.”\n\nBoş sandığı kapattın. Taç artık orada değildi."],
          ["Kan Değil, Yemin", "Kemik Taht’ın dibinde ilk hükümdarın adı kazılıydı. Altındaki satırı Thorgar okudu: “Kapıyı tutan komutan.”\n\nHanedanın ilk kralı da kral doğmamıştı. Bir gece nöbeti devralmış, bir daha da bırakmamıştı.\n\nAldric diz çöktü. Bu kez kalkmanı beklemedi, seni bekledi. Nöbet sende, Komutan."],
        ],
        youngRuler: [
          ["Babamın Son Gecesi", "Baban bir gece öldü, sen bir sabah hükümdar oldun. Hekimler “zehir” dedi, lordlar birbirine baktı.\n\nSana kalan şey, onu bulduğun an oldu: Yatak boştu, pencere açıktı. Taç yerde duruyordu. Başından düşmüş gibi değil; fırlatılmış gibi."],
          ["Temiz Kadeh", "Lordlar babanı Garrik’in zehirlettiğini söylüyordu. Kalesinde bunun kanıtını aradın, hekimin kayıp defterini buldun.\n\n“Kadehte zehir yok. Bedende yara yok. Majesteleri korkudan öldü” yazıyordu. Altında ezilmiş bir satır: “Bunu söylememem istendi.”\n\nMürekkepte, konsey odasında yakılan tütsünün kokusu vardı."],
          ["Odadaki Üçüncü Kişi", "Defteri Velmora’nın önüne koydun. Uzun süre konuşmadı.\n\n“O gece kapıdaydım” dedi. “Beni o çağırdı. ‘Taç benimle konuşuyor’ dedi. Ona yorgun olduğunu söyledim. Uyumasını söyledim.”\n\nMor gözlerini ilk kez kaçırdı. “Kapıyı ben kapattım. Fısıltıyı duyduğum hâlde.”"],
          ["Fısıltı", "Iskar düşünce asasından sesler döküldü. Birini tanıdın: babanın sesi.\n\n“Onu takarsam mezar kapalı kalır. Takarsam o da beni duyar. Oğluma, kızıma söyleyin; taç ağır değil. Taç uyanık.”\n\nBaban tacı korkudan atmamıştı. Kemik Kral’ın onun aklından senin adını öğrenmesini istememişti."],
          ["Yine de Takıyorum", "Kemik Taht devrildiğinde salon sustu. Sonra sen de duydun: demirin içinden, çok eski, çok sabırlı bir nefes.\n\n“Seni tanıyorum” dedi. “Babandan.”\n\nTacı çıkardın, herkes nefesini tuttu. Alnını sildin ve yeniden taktın.\n\n“O hâlde” dedin, “şunu da bil. Ben kapıyı açık uyuyan biri değilim.”"],
        ],
        exiledHeir: [
          ["Kapıyı Açan Adam", "Amcan tahta oturduğu gece sen kundaktaydın. Biri seni sarayın gizli kapısından çıkardı, bir çobana verdi. Yanına beze sarılı bir taç ve bir yüzük bıraktı, yağmurda kayboldu.\n\nYirmi yıl sonra yüzük parmağında. İçinde kazınmış bir arma var. Aldric’e gösterdiğinde yüzü bir an değişti. Sonra “Tanımıyorum” dedi."],
          ["Yarım Kalan Mektup", "Garrik’in boş odasında, masanın üstünde yarım bir mektup duruyordu.\n\n“Yüzüğü taşıyan çocuğa” diye başlıyordu. “Bir gün kapıma dayanırsan bil ki…” Gerisi yoktu. Mürekkep bir damla olup kalmıştı.\n\nO gece Aldric çadırına geldi. “Yüzüğündeki armayı tanıyorum” dedi. “Üç kişi taşırdık. Biri benim. Biri öldü.”"],
          ["Yağmurlu Gece", "Aldric sonunda anlattı. Amcan bütün muhafızlara tek bir emir vermişti: Kundaktaki çocuk sabaha kalmayacak.\n\nBir muhafız emri dinlemedi. Seni pelerinine sardı, gizli kapıyı açtı. Bedelini rütbesiyle, adıyla, yurduyla ödedi.\n\n“Son sözünü duydun” dedi Aldric. “‘Ben sadece kapıyı açtım.’ Hepimiz bir itiraf sandık. Hangi kapıdan söz ettiğini kimse sormadı.”"],
          ["Amcanın Korkusu", "Amcandan bir elçi geldi. Getirdiği kutuda bir taç vardı; hafifti, camı boyalıydı.\n\n“Yirmi yıl bununla oturdum” yazmıştı. “Gerçeği o gece seninle gitti. Kimseye söyleyemedim.”\n\nVelmora’nın yüzü soldu. “Yirmi yıl boyunca tacı kimse taşımadı” dedi. “Mühür o yüzden inceldi.” Tahtını çalan adam, bir yalanı saklamak için mezarın kapısını aralık bırakmıştı."],
          ["Kapıyı Kapatan", "Kemik Taht’ın arkasında bir kapı vardı. Yarı açıktı; içeriden yüz yıllık bir soğuk geliyordu.\n\nHerkes sana baktı. Yüzüğü çıkardın, kapının halkasına taktın ve bütün gücünle ittin.\n\nBir adam seni kurtarmak için bir kapı açmıştı. Bir başkası korkup bir kapıyı açık unutmuştu. Bu kapıyı sen kapattın. Bir gün açılacaksa onu da sen açacaksın. Sürgün bitti, Lordum. Eve hoş geldin."],
        ],
      },
      hatira: {
        aldric: ["Köprü", ["“Garrik’i sorarsan sana haydut derim. Doğrudur. Ama ben onu haydut olmadan önce tanıdım.”", "“Kuzey geçidinde köprü altımda çöktü. Zırhım beni aşağı çekiyordu. Herkes geri kaçtı. Bir kişi yere yattı ve bileğimi tuttu.”", "“‘Bırak’ dedim, ‘ikimiz de düşeceğiz.’ Güldü. ‘O zaman aşağıda da nöbet tutarız’ dedi. Şimdi kılıcımı ona kaldırırken bileğim sızlıyor.”"]],
        sarya: ["Kül ve Kuzgun", ["“Köyümün adı haritada yok. Artık yok. Ben hâlâ yolunu bilirim.”", "“Yangından sonra üç gün yolu gözledim. Birinin geleceğini söylemişlerdi. Üçüncü gün, külün içinde bir ses duydum. Bir yavru kuzgun.”", "“Omzumdakinin annesi o. Bana her sabah aynı şeyi hatırlatır: Yolda kimse yoksa, yola sen çıkarsın.”"]],
        velmora: ["Yırtılan Kitap", ["“Iskar en iyi öğrencimdi. İnsanlar bunu övgü sanır. Oysa bir suç itirafıdır.”", "“Yasak rünü bana getirdiğinde elleri titriyordu. Korkudan değil; sevinçten. ‘Bakın hocam, ölüler cevap veriyor’ dedi.”", "“Onu dinleyebilirdim. Kitabı yırttım ve kapıyı gösterdim. Sırtımı döndüm ki ağladığımı görmesin. O yalnızca sırtımı gördü.”"]],
        thorgar: ["Atalar Salonu", ["“Bizim ocakta her ustanın bir heykeli olur. Birinin yüzü yoktur. Çocukken sorardım, susarlardı.”", "“O salona bir gece fenerle indim. Yüzsüz ustanın elinde bir taç vardı. Altında da bir mezar. Çekicim elimden düştü.”", "“Atam bir kral için taç dövmedi. Bir kapı için kilit dövdü. Kilidi de bir insanın başına taktı. Yüzünü neden kazıdıklarını o gece anladım.”"]],
      },
      // [en az bölüm, gereken kahramanlar, [[konuşan, söz], ...]]
      // karar: [başlık, soru, [[seçenek, sonuç, sonrası], ...]]; sonuncusu oyunun sonu
      karar: [
        ["Avludaki Kırk Asker", "Kızıl Pençe Kalesi düşünce Garrik’in kırk askeri silahlarını avluya bıraktı. Çoğu açtı, birkaçı daha çocuktu.\n\nEn yaşlısı öne çıktı: “Bizi arkada bıraktı. Ne yapacaksan yap.”\n\nAldric sustu. Söz senindi.", [["Saflarına al", "Onlara mavi pelerin verdin. İlk gece kimse uyumadı; ne onlar, ne senin nöbetçilerin.\n\nÜçüncü gün yaşlı asker surda bir çatlak buldu ve kimseye sormadan onardı.", "Garrik’in eski askerleri artık kuzey surunun nöbetçisi."], ["Sürgüne yolla", "Silahlarını aldın, üç günlük ekmek verdin. Güneye yürüdüler, dönüp bakan olmadı.\n\nYalnız en küçükleri tepede durdu ve kaleye uzun uzun baktı. Sarya’nın kuzgunu onu ormana kadar izledi.", "Güneyde kırk yabancının kurduğu yeni bir köy var. Kapısında mavi bir bayrak asılı."]]],
        ["Boş Taş", "Garrik’i nereye gömeceklerini sordular. Avluda iki taş duruyordu: biri armalı, biri boş.\n\n“Kapıyı o açtı” dedi Thorgar. “Ondan önce yıllarca o tuttu” dedi Aldric.\n\nİkisi de sana baktı.", [["Adıyla göm", "Taşa adını ve armasını kazıdılar. Aldric altına tek satır ekletti: “Kapıyı o da tuttu.”\n\nErtesi sabah mezarın üstünde bir avuç buğday vardı. Kimin bıraktığını kimse söylemedi.", "Kuzeyin beyinin mezarında her mevsim taze buğday durur."], ["Taşı boş bırak", "Taş boş kaldı. Askerler önünden sessizce geçti.\n\nAldric o gece mezarın başında tek başına durdu. Sabah taşın arkasında, yalnız arayanın göreceği yerde küçük bir arma vardı.", "Boş taşın önünden geçen her şövalye, nedenini bilmeden başını eğer."]]],
        ["Fısıldayan Asa", "Iskar’ın asası hâlâ sıcaktı. İçinde bir şey, duvarın arkasından konuşur gibi fısıldıyordu.\n\n“Kırarsan susar” dedi Velmora. “Bana verirsen dinlerim. Hangisi daha tehlikeli, bilmiyorum.”", [["Asayı kır", "Thorgar çekici bir kez indirdi. Fısıltı kesildi, meşalelerin hepsi aynı anda söndü.\n\nVelmora kırıkları topladı. “Sorularım da burada kaldı” dedi. Sesi hafiflemişti.", "Velmora yeni bir öğrenci aldı. İlk ders, soru sormak."], ["Velmora’ya emanet et", "Velmora asayı kumaşa sardı, kulesinin en üst odasına kilitledi.\n\nO günden beri pencerede geceleri bir ışık yanıyor. Bazen iki ses duyuluyor. Biri soruyor, biri susuyor.", "Kulenin en üst odasında ışık hâlâ yanıyor."]]],
        ["Örsün Başında", "Thorgar tacı eline aldı, tarttı. “Yeniden dövebilirim” dedi. “Mühür kalınlaşır. Ama taşıyan da ağırlığını duyar. Her gün, her saat.”\n\n“Ya da olduğu gibi kalır. Hafif ve ince. Dayanır mı, bilmem.”", [["Yeniden döv", "Örs sabaha dek susmadı. Taç şafakta soğudu; taşları daha koyu yanıyordu.\n\nBaşına koyduğunda dizlerin büküldü. Kimse görmedi sandın. Dördü de gördü, hiçbiri söylemedi.", "Taç ağır. Ama kapıdan hiç ses gelmiyor."], ["Olduğu gibi taşı", "Thorgar çekici yerine astı. “Dedem de böyle yapmıştı” dedi. “Ustanın işine dokunmadı.”\n\nTaç başında hafifti. İnce yerini parmağınla buldun ve ezberledin.", "Taç hafif. Bazı geceler kapıdan bir tıkırtı gelir, sonra kesilir."]]],
        ["Taç Kimin?", "Kapı kapandı, buz sustu. Taç ellerinde hâlâ ılıktı.\n\nDört yol arkadaşın bekliyor. Bu kez senden emir değil, bir cevap istiyorlar: Mührü kim taşıyacak?", [["Tacı taşı, eve dön", "Tacı başına koydun ve eve döndün. Köprüler onarıldı, tarlalar sürüldü, çocuklar surlarda oynadı.\n\nTacı geceleri neden çıkarmadığını kimse sormadı. Dördü biliyordu. Uyuduğun odanın kapısında hep biri nöbetteydi."], ["Kapıda nöbetçi kal", "Herkes güneye indi, sen kaldın. Kapının önüne bir ateş yaktın, tacı başından çıkarmadın.\n\nHer kış ilk karla birlikte dört atlı gelir, ateşin başına oturur. Kimse kral olduğunu söylemez. Kimse unutmaz da."], ["Mührü dörde böl", "“Bir baş yorulur” dedin. “Dört el yorulmaz.” Thorgar tacın dört taşını söktü, dört yüzük dövdü.\n\nO günden sonra tahtın yanında dört sandalye durur. Mühür hiç bu kadar hafif, hiç bu kadar sağlam olmamıştı."]]],
      ],
      kamp: [
        [1, ["aldric"], [["aldric", "Ateşin başında kask çıkarılır, {hitap}. Eski bir kuraldır. Burada kimse kimsenin askeri değildir."]]],
        [2, ["aldric", "sarya"], [["sarya", "Değirmenci bugün bana ekmek getirdi. Yanık kokuyordu. Hepsini yedim."], ["aldric", "Yarın bir çuval un yollarız."], ["sarya", "Un değil. Bir nöbetçi yolla."]]],
        [6, ["aldric", "thorgar"], [["thorgar", "O köprüyü kim yaptıysa ustaymış. Üç savaştır duruyor."], ["aldric", "Köprüleri severim. Geçene kadar."]]],
        [9, ["velmora", "sarya"], [["velmora", "Kuzgunların bu gece sessiz."], ["sarya", "Dinliyorlar."], ["velmora", "Neyi?"], ["sarya", "Seni."]]],
        [12, ["thorgar", "sarya"], [["thorgar", "Oklarının ucunu ben dövüyorum, bir teşekkür duymadım."], ["sarya", "Dün gece on iki kez teşekkür ettim. Hepsi hedefteydi."]]],
        [17, ["aldric", "velmora"], [["aldric", "Ölülerin arasında tanıdık bir zırh gördüm."], ["velmora", "Yüzüne baktın mı?"], ["aldric", "Hayır."], ["velmora", "İyi etmişsin."]]],
        [22, ["aldric", "thorgar"], [["aldric", "Dedemin kalesiydi. Kapısında boyumu işaretlediği çentikler vardı."], ["thorgar", "Kapıyı geri alırız. Çentikleri ben yeniden açarım. Dur bakayım, boyun kaçtı?"]]],
        [29, ["sarya", "aldric"], [["sarya", "Gülümsüyorsun, şövalye."], ["aldric", "Ateşten. Göz kamaştırıyor."], ["sarya", "Tabii."]]],
        [25, ["velmora", "thorgar"], [["thorgar", "Taç mı ağır, çekiç mi?"], ["velmora", "Çekici yere bırakabilirsin."]]],
        [20, ["aldric", "sarya"], [["aldric", "Garrik düştüğünde gülmedi. Rahatladı."], ["sarya", "Bazıları yakalanmayı bekler."]]],
        [24, ["velmora", "sarya"], [["velmora", "Ona son bir ders veremedim."], ["sarya", "Verdin. Bu kez yüzünü dönmedin."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "Bu iş bitince bir han açacağım. Adı da Kör Çekiç."], ["aldric", "Yemekler nasıl olacak?"], ["thorgar", "Sert."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "Bitti mi şimdi?"], ["velmora", "Bir kapı kapandı."], ["sarya", "Kuzeyde bir tane daha var."], ["aldric", "O zaman bu gece uyuyalım. Nöbet bende."]]],
        [14, ["sarya", "aldric"], [["sarya", "Yeni gelenlerden biri ok yapmayı soruyor."], ["aldric", "Öğret."], ["sarya", "Öğrettim bile."]], [0, 0]],
        [14, ["aldric", "sarya"], [["aldric", "O çocuk nerede şimdi?"], ["sarya", "Ormanda. Kuzgunum ona ekmek düşürüyor."], ["aldric", "Kuzgunlar ekmek çalar sanırdım."], ["sarya", "Bu gece tersi."]], [0, 1]],
        [20, ["thorgar", "aldric"], [["thorgar", "Garrik’in adını taşa ben kazıdım. Bir harfi kaydı."], ["aldric", "Gördüm."], ["thorgar", "Söylemeseydin iyiydi."]], [1, 0]],
        [20, ["thorgar", "aldric"], [["thorgar", "Taşın arkasındaki armayı kim kazıdıysa keski tutmayı bilmiyor."], ["aldric", "Öyle mi?"], ["thorgar", "Bir daha kazıyacaksa beni uyandırsın."]], [1, 1]],
        [24, ["velmora", "sarya"], [["velmora", "Kule çok sessiz."], ["sarya", "Sessizlik iyidir."], ["velmora", "Alışıyorum."]], [2, 0]],
        [24, ["sarya", "velmora"], [["sarya", "Dün gece kulede biriyle konuşuyordun."], ["velmora", "Asa bir şey istiyor."], ["sarya", "Sen ne diyorsun?"], ["velmora", "Her gece aynı şeyi. Hayır."]], [2, 1]],
        [28, ["thorgar", "velmora"], [["thorgar", "Taç ağır mı diye sordum. Hayır, dedi."], ["velmora", "Yalan."], ["thorgar", "Biliyorum. O yüzden tahtın ayaklarını sağlamlaştırdım."]], [3, 0]],
        [28, ["thorgar", "aldric"], [["thorgar", "Tacı dövmedim ya, içim rahat değil."], ["aldric", "Neden?"], ["thorgar", "İçi rahat ustadan korkacaksın."]], [3, 1]],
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
          ["Written by a Dead Hand", "Velmora laid all the letters side by side and drew a single rune over them. The ink turned violet and ran off the page.\n\n“This is Iskar’s hand,” she said. “All of it.”\n\nThe king had died on the night of the first raid. For months you had been taking orders from a dead man.\n\nThat night you opened the chest. Inside lay the crown."],
          ["The Last True Letter", "The chest had a false bottom. Beneath it lay one page in a trembling hand:\n\n“I have no child. My lords are afraid. They say someone in the north holds a gate alone; I asked the name, and the soldiers smiled as they said it. To that one I send the crown. Let it pass not by blood, but by sleepless nights.”\n\nYou closed the empty chest. The crown was no longer in it."],
          ["Not Blood, but Oath", "At the foot of the Bone Throne the name of the first ruler was carved. Thorgar read the line beneath: “The commander who held the gate.”\n\nThe first king of the dynasty was not born a king either. One night he took over the watch, and never gave it back.\n\nAldric knelt. He was not waiting for you to rise; he was waiting for you. The watch is yours, Commander."],
        ],
        youngRuler: [
          ["My Father’s Last Night", "Your father died one night, and one morning you were ruler. “Poison,” said the physicians, and the lords looked at one another.\n\nWhat stayed with you was the moment you found the room. The bed was empty, the window open. The crown lay on the floor. Not as if it had fallen. As if it had been thrown."],
          ["The Clean Cup", "The lords said Garrik had your father poisoned. In his keep you searched for the proof, and found the physician’s missing notebook.\n\n“No poison in the cup. No wound on the body. His Majesty died of fear.” Beneath it, a line pressed hard into the page: “I was asked not to say so.”\n\nThe ink smelled of the incense that burns in the council chamber."],
          ["The Third One in the Room", "You put the notebook before Velmora. For a long time she said nothing.\n\n“I was at the door that night,” she said. “He sent for me. He said: ‘The crown speaks to me.’ I told him he was tired. I told him to sleep.”\n\nFor the first time her violet eyes turned away. “I closed that door myself. Though I had heard the whisper too.”"],
          ["The Whisper", "When Iskar fell, voices spilled out of his staff. One of them you knew: your father’s.\n\n“If I wear it, the tomb stays shut. If I wear it, he hears me too. Tell my child: the crown is not heavy. The crown is awake.”\n\nYour father had not thrown the crown away in fear. He had not wanted the Bone King to learn your name from his mind."],
          ["And Still I Wear It", "When the Bone Throne fell, the hall went silent. Then you heard it too: from inside the metal, a breath, very old and very patient.\n\n“I know you,” it said. “From your father.”\n\nYou took the crown off, and everyone held their breath. You wiped your brow and put it back on.\n\n“Then know this as well,” you said. “I am not one who sleeps with the door open.”"],
        ],
        exiledHeir: [
          ["The Man Who Opened the Gate", "On the night your uncle took the throne you were still in swaddling clothes. Someone carried you out through the palace’s secret gate and gave you to a shepherd. With you he left a crown wrapped in cloth, and a ring. Then he vanished in the rain.\n\nTwenty years later the ring is on your finger. Inside it is a crest scratched away. When you showed it to Aldric, his face changed for a moment. Then he said: “I do not know it.”"],
          ["The Unfinished Letter", "In Garrik’s empty chamber half a letter lay on the table.\n\n“To the child who wears the ring,” it began. “If one day you stand at my gate, know that…” The rest was missing. The ink had ended in a single drop.\n\nThat night Aldric came to your tent. “I know the crest in your ring,” he said. “Three of us wore it. One is me. One is dead.”"],
          ["A Night of Rain", "At last Aldric told you. Your uncle had given all the guards a single order: the child in the cradle will not see morning.\n\nOne guard did not obey. He wrapped you in his cloak and opened the secret gate. He paid for it with his rank, his name and his home.\n\n“You heard his last words,” said Aldric. “‘I only opened the gate.’ We all took it for a confession. Nobody asked which gate he meant.”"],
          ["What Your Uncle Feared", "A messenger came from your uncle. In the box he brought lay a crown; it was light, and its stones were painted glass.\n\n“For twenty years I sat beneath this,” he had written. “The true one left with you that night. I could tell no one.”\n\nVelmora went pale. “For twenty years nobody carried the crown,” she said. “That is why the seal grew thin.” To hide one lie, the man who stole your throne had left the tomb ajar."],
          ["The One Who Closed It", "Behind the Bone Throne there was a gate. It stood half open, and a hundred years of cold came out of it.\n\nEveryone looked at you. You drew off the ring, hung it on the iron, and pushed with all your strength.\n\nOne man had opened a gate to save you. Another had been afraid and left a gate open. This one you closed yourself. If it is ever to open again, you will be the one to open it. Your exile is over, my lord. Welcome home."],
        ],
      },
      hatira: {
        aldric: ["The Bridge", ["“Ask me about Garrik and I will call him an outlaw. It is true. But I knew him before he was one.”", "“In the northern pass the bridge gave way beneath me. My armour was dragging me down. Everyone ran back. One man lay flat and caught my wrist.”", "“‘Let go,’ I said, ‘we will both fall.’ He laughed. ‘Then we shall stand watch down there,’ he said. Now, when I raise my sword against him, my wrist aches.”"]],
        sarya: ["Ash and Raven", ["“My village is not on the map. Not any more. I still know the way.”", "“After the fire I watched the road for three days. They had told us someone would come. On the third day I heard a sound in the ash. A raven chick.”", "“The one on my shoulder is her child. Every morning she reminds me of the same thing: if there is no one on the road, you go and stand on it yourself.”"]],
        velmora: ["The Torn Book", ["“Iskar was my finest pupil. People take that for praise. It is a confession.”", "“When he brought me the forbidden rune his hands were shaking. Not from fear; from joy. ‘Look, master,’ he said, ‘the dead answer.’”", "“I could have listened. I tore the book and pointed at the door. I turned my back so he would not see me weep. All he saw was my back.”"]],
        thorgar: ["Hall of the Ancestors", ["“In our forge every master gets a statue. One of them has no face. As a boy I asked, and they went quiet.”", "“One night I took a lantern down to that hall. The faceless master held a crown. And under it, a tomb. My hammer slipped from my hand.”", "“My forefather did not forge a crown for a king. He forged a lock for a door, and set the lock on a man’s head. That night I understood why they had chiselled off his face.”"]],
      },
      // karar: [başlık, soru, [[seçenek, sonuç, sonrası], ...]]; sonuncusu oyunun sonu
      karar: [
        ["Forty Men in the Yard", "When Redclaw Keep fell, forty of Garrik’s soldiers laid their weapons in the yard. Most were starving. A few were still boys.\n\nThe oldest stepped forward. “He left us behind. Do what you will.”\n\nAldric said nothing. The word was yours.", [["Take them in", "You gave them blue cloaks. Nobody slept that first night; not them, not your sentries.\n\nOn the third day the old soldier found a crack in the wall and mended it without asking anyone.", "Garrik’s old soldiers now keep watch on the northern wall."], ["Send them away", "You took their weapons and gave them bread for three days. They walked south and did not look back.\n\nOnly the youngest stopped on the hill and gazed at the keep for a long time. Sarya’s raven followed him to the forest.", "In the south stands a new village built by forty strangers. A blue banner hangs at its gate."]]],
        ["The Blank Stone", "They asked where Garrik should lie. Two stones stood in the yard: one bore a crest, one was blank.\n\n“He opened the gate,” said Thorgar. “For years before that he held it,” said Aldric.\n\nThey both looked at you.", [["Give him his name", "They carved his name and his crest. Beneath it Aldric had them add one line: “He held the gate too.”\n\nNext morning a handful of wheat lay on the grave. Nobody would say who had left it.", "In every season there is fresh wheat on the grave of the northern lord."], ["Leave it blank", "The stone stayed blank. The soldiers passed it in silence.\n\nThat night Aldric stood alone at the grave. By morning there was a small crest on the back of the stone, where only someone looking would find it.", "Every knight who passes the blank stone bows his head without knowing why."]]],
        ["The Whispering Staff", "Iskar’s staff was still warm. Something inside it whispered, like a voice behind a wall.\n\n“Break it and it falls silent,” said Velmora. “Give it to me and I will listen. I do not know which is more dangerous.”", [["Break the staff", "Thorgar brought the hammer down once. The whisper stopped, and every torch went out together.\n\nVelmora gathered the pieces. “My questions stay here too,” she said. Her voice was lighter.", "Velmora has taken a new pupil. The first lesson is how to ask."], ["Entrust it to Velmora", "Velmora wrapped the staff in cloth and locked it in the highest room of her tower.\n\nSince then a light burns in that window at night. Sometimes two voices can be heard. One asks. One stays silent.", "In the highest room of the tower the light still burns."]]],
        ["At the Anvil", "Thorgar took the crown and weighed it in his hand. “I can forge it again,” he said. “The seal grows thicker. But whoever wears it will feel the weight. Every day, every hour.”\n\n“Or it stays as it is. Light and thin. Will it hold? I cannot say.”", [["Forge it again", "The anvil did not rest until morning. At dawn the crown cooled, its stones burning darker.\n\nWhen you put it on, your knees gave a little. You thought nobody saw. All four did, and none of them said so.", "The crown is heavy. But not a sound comes from the gate."], ["Wear it as it is", "Thorgar hung the hammer back in its place. “My grandfather did the same,” he said. “He left the master’s work alone.”\n\nThe crown sat light on your head. Your finger found the thin place and learned it by heart.", "The crown is light. Some nights there is a tapping at the gate, and then it stops."]]],
        ["Whose Crown?", "The gate closed and the ice fell silent. In your hands the crown was still warm.\n\nYour four companions are waiting. This time they do not want an order. They want an answer: who will carry the seal?", [["Wear it and go home", "You put on the crown and went home. Bridges were mended, fields were ploughed, children played on the walls.\n\nNobody asked why you never take it off at night. Four of them knew. There was always one on watch outside your door."], ["Stay and guard the gate", "Everyone went south, and you stayed. You lit a fire before the gate and never took off the crown.\n\nEvery winter, with the first snow, four riders come and sit by the fire. Nobody says you are a king. Nobody forgets it either."], ["Divide the seal in four", "“One head grows tired,” you said. “Four hands do not.” Thorgar took four stones from the crown and forged four rings.\n\nSince that day four chairs stand beside the throne. The seal had never been so light, nor so strong."]]],
      ],
      kamp: [
        [1, ["aldric"], [["aldric", "By the fire the helmet comes off, {hitap}. It is an old rule. Here nobody is anybody’s soldier."]]],
        [2, ["aldric", "sarya"], [["sarya", "The miller brought me bread today. It smelled of smoke. I ate all of it."], ["aldric", "Tomorrow we send him a sack of flour."], ["sarya", "Not flour. Send him a sentry."]]],
        [6, ["aldric", "thorgar"], [["thorgar", "Whoever built that bridge was a master. Three battles and still standing."], ["aldric", "I like bridges. Until I am on them."]]],
        [9, ["velmora", "sarya"], [["velmora", "Your ravens are quiet tonight."], ["sarya", "They are listening."], ["velmora", "To what?"], ["sarya", "To you."]]],
        [12, ["thorgar", "sarya"], [["thorgar", "I forge the heads of your arrows and never hear a thank you."], ["sarya", "Last night I said it twelve times. Every one hit the mark."]]],
        [17, ["aldric", "velmora"], [["aldric", "Among the dead I saw armour I knew."], ["velmora", "Did you look at the face?"], ["aldric", "No."], ["velmora", "That was wise."]]],
        [22, ["aldric", "thorgar"], [["aldric", "It was my grandfather’s keep. He cut notches in the door to mark my height."], ["thorgar", "We will take the door back. I will cut the notches again. Hold on, how tall were you?"]]],
        [29, ["sarya", "aldric"], [["sarya", "You are smiling, knight."], ["aldric", "It is the fire. It dazzles."], ["sarya", "Of course."]]],
        [25, ["velmora", "thorgar"], [["thorgar", "Which is heavier, the crown or the hammer?"], ["velmora", "You can put the hammer down."]]],
        [20, ["aldric", "sarya"], [["aldric", "When Garrik fell he did not laugh. He was relieved."], ["sarya", "Some men wait to be caught."]]],
        [24, ["velmora", "sarya"], [["velmora", "I could not give him one last lesson."], ["sarya", "You did. This time you did not turn your back."]]],
        [28, ["thorgar", "aldric"], [["thorgar", "When this is over I will open an inn. The Blunt Hammer."], ["aldric", "And the food?"], ["thorgar", "Tough."]]],
        [32, ["aldric", "sarya", "velmora", "thorgar"], [["thorgar", "So is it over?"], ["velmora", "One gate is closed."], ["sarya", "There is another one in the north."], ["aldric", "Then let us sleep tonight. I will take the watch."]]],
        [14, ["sarya", "aldric"], [["sarya", "One of the new men wants to learn how arrows are made."], ["aldric", "Teach him."], ["sarya", "I already have."]], [0, 0]],
        [14, ["aldric", "sarya"], [["aldric", "Where is that boy now?"], ["sarya", "In the forest. My raven drops him bread."], ["aldric", "I thought ravens stole bread."], ["sarya", "Not tonight."]], [0, 1]],
        [20, ["thorgar", "aldric"], [["thorgar", "I carved Garrik’s name myself. One letter slipped."], ["aldric", "I saw."], ["thorgar", "You could have kept that to yourself."]], [1, 0]],
        [20, ["thorgar", "aldric"], [["thorgar", "Whoever carved that crest on the back of the stone cannot hold a chisel."], ["aldric", "Is that so?"], ["thorgar", "Next time he should wake me."]], [1, 1]],
        [24, ["velmora", "sarya"], [["velmora", "The tower is very quiet."], ["sarya", "Quiet is good."], ["velmora", "I am getting used to it."]], [2, 0]],
        [24, ["sarya", "velmora"], [["sarya", "Last night you were talking to someone in the tower."], ["velmora", "The staff wants something."], ["sarya", "And what do you say?"], ["velmora", "The same thing every night. No."]], [2, 1]],
        [28, ["thorgar", "velmora"], [["thorgar", "I asked if the crown was heavy. The answer was no."], ["velmora", "A lie."], ["thorgar", "I know. That is why I braced the legs of the throne."]], [3, 0]],
        [28, ["thorgar", "aldric"], [["thorgar", "I left the crown unforged, and I am uneasy."], ["aldric", "Why?"], ["thorgar", "Beware the smith who feels at ease."]], [3, 1]],
      ],
    },
  };
  let dl = (d) => M[d] ?? M.en,
    kimlik = (p) => (M.tr.kader[p.identity] ? p.identity : "commander"),
    gecti = (p, b) => !b || (p.bestStars?.[b] ?? 0) > 0;
  return {
    KADER_BOLUM,
    HATIRA_SEV,
    KARAR_BOLUM,
    M,
    // oyuncunun kararı: süresi yok, savaşı bekletmez, iki yolun ödülü aynıdır. p.karar = { [no]: seçenek }
    karar: (p, d) => dl(d).karar.map(([bas, soru, sec], n) => ({ n, bolum: KARAR_BOLUM[n], acik: gecti(p, KARAR_BOLUM[n]), secim: p.karar?.[n] ?? null, bas, soru, sec: sec.map(([ad, sonuc, sonrasi]) => ({ ad, sonuc, sonrasi })) })),
    // kitabın son sayfası: verilen kararların yıllar sonrası
    sonrasi: (p, d) => dl(d).karar.map((k, n) => k[2][p.karar?.[n]]?.[2]).filter(Boolean),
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
        .kamp.map(([bolum, kim, soz, kosul], n) => ({ n, bolum, kim, soz, kosul }))
        .filter((q) => gecti(p, q.bolum) && q.kim.every((h) => saf.includes(h)) && (!q.kosul || p.karar?.[q.kosul[0]] === q.kosul[1]))
        .sort((a, b) => a.bolum - b.bolum);
    },
  };
})();
if (typeof module !== "undefined") module.exports = Hikaye;
