# N186: Paket 11c-2.. yeniden boyama girdi paketleri (görsel çizmez). Her harita için: tuval/düzen/oyun alanı/maske (harita_tuval.uret), ortak stil kesiti (harita_stil: s8t), istem.md (TR+EN), çıktı adı kuralı.
# Kullanım: python -E araclar/harita_paket.py gun1|gun2|<anahtar,anahtar>   -> notlar/inceleme/paket11/11c2/<gun>/<harita>/
import json, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_denetim as HD, harita_tuval as TV
KOK = HD.KOK
GUN = {'gun1': [14, 10, 4], 'gun2': [16, 8, 7, 15, 1, 9, 11, 13]}
ALAN = {14: ([60, 1110], 'öneri A (onay_bekleyen "Tasarım kararı"): alan [60,1110]; alt kol girişi alt menünün arkasında başlar')}   # onaya bağlı; onay gelmezse mevcut alan (-36,1320)
def hikaye_bolumu(no, en=False):
    """N189: dönüş haritasının bölüm anlatısı (araclar/hikaye_dolgu.json; anahtar = bölüm no = 2*harita). Yoksa 'ANLATI YOK' uyarısı: inceleyen onaylamadan paket gönderilmez."""
    try: H = json.load(open(os.path.join(KOK, 'araclar', 'hikaye_dolgu.json'), encoding='utf-8'))
    except Exception: H = {}
    h = H.get(str(2 * no))
    if not h: return f"> **ANLATI YOK**: bölüm {2 * no} için `araclar/hikaye_dolgu.json` girdisi yok (3 cümle + nesne listesi: hikaye32.py'den çıkarılıp inceleyen onayına sunulacak). Bu paket anlatısız GÖNDERİLMEZ."
    if en: return '> THE STORY OF THIS MAP: ' + ' '.join(h['en']) + '\n>\n> (Object list, TR: ' + ' '.join(h['nesneler']) + ' ' + h['yok'] + ')'
    return '> BU HARİTANIN HİKÂYESİ: ' + ' '.join(h['tr']) + '\n>\n' + '\n'.join('> - ' + n for n in h['nesneler']) + '\n> - YOK: ' + h['yok'] + '\n> - ' + h['atmosfer']

HAVA_TR = {'gece': 'gece', 'firtina': 'fırtına', 'kis': 'kış'}

def kol_metni(d, en=False):
    """yolun kenardan giren kolları (başlangıç noktasından): sol/üst/alt; hepsi ortak noktada birleşip sağdaki kale önü düzlüğüne"""
    yon = []
    for p in d['paths']:
        x, y = p[0]
        yon.append('sol' if x <= 10 else 'üst' if y < 120 else 'alt' if y > 1250 else 'sağ')
    ad = {'sol': ('left edge', 'sol kenar'), 'üst': ('top', 'üst kenar'), 'alt': ('bottom', 'alt kenar'), 'sağ': ('right', 'sağ')}
    tek = len(set(map(tuple, (p[-3:] for p in d['paths'])))) == 1
    uniq = []
    for y in yon:
        if y not in uniq: uniq.append(y)
    n = len(d['paths'])
    if en: return f"{n} path(s) enter from the " + ', '.join(ad[y][0] for y in yon) + (' and merge before running' if n > 1 and tek else '') + " to the large flat forecourt on the right"
    return f"{n} yol kolu " + ', '.join(ad[y][1] for y in yon) + (' kenarından girip birleşir ve' if n > 1 and tek else ' kenarından girer ve') + " sağdaki büyük düz kale önü düzlüğüne uzanır"

def istem(no, d, pre, hava, N, alan_not):
    ad = f'tablo_stage{no}_donus_yeni.png'; hv = HAVA_TR.get(hava, hava)
    tr = f"""> Dört görsel ekledim. (1) Şimdiki {hv} savaş sahnesi: atmosferi, gökyüzünü, uzak plan ve ufku, dekoru (çit, ateş, duman, kaya, ağaç, kristal; sahnede ne varsa), ışığı ve rengi AYNEN koru. (2) Sadece düzen kılavuzu: kahverengi şerit yolun TAM konumu ve genişliğidir ({kol_metni(d)}), gri elipsler {N} plakanın TAM yeridir, sağdaki büyük kutu yolun bittiği kale önü düzlüğüdür. (3) Aynı düzenin sahne üzerindeki numaralı hâli. (4) Yol ve plaka stil referansı (başka bir haritadan kesit): yolun zeminle kaynaşması ve taş halkalı plaka dili.
>
> Şimdiki sahneyi bu düzene göre YENİDEN BOYA, tek bir bütün resim olarak: yol sahnenin içine boyanmış olsun, üzerine yapıştırılmış bir doku ya da şerit gibi görünmesin. Yolun kenarları çevre zeminle (toprak, çamur, taş, kar ya da sahnede ne varsa), çit/ağaç köküyle kaynaşsın (yumuşak, düzensiz kenar; keskin kesik çizgi yok); yol yüzeyinde tekerlek izi, ayak izi, çamur, çakıl olsun; yolun rengi ve doku inceliği çevre zeminle aynı ışıkta ve aynı ayrıntı düzeyinde olsun (düz, bulanık, dokusuz şerit olmasın). Dokuda TEKRAR, AYNA ya da simetri kopyası OLMASIN; yol kolları birbirinin aynası gibi görünmesin, birleşme/kesişme noktası artı ya da yıldız işareti gibi durmasın, doğal bir kavşak olsun.
>
> {N} plakanın her birini kılavuzdaki gri elipsin yerine, 4. görseldeki taş halkalı plakalarla AYNI dilde boya: perspektifle yatık elips, çevresi taş çerçeveli, içi kaldırım taşı, kenarında zeminin taşa karışması, plakanın altında zemine oturan yumuşak gölge. Plakalar çevre zeminden net ayrılsın (koyu taş çerçeve ve gölge; koyu zeminde bile görünür), gri disk kopyası gibi birbirinin aynısı olmasın: her plakada taşların dizilişi farklı olsun, ama boy ve konum kılavuzdakiyle aynı kalsın (elips 307x141 piksel / 3072x2048 ölçeğinde).
>
> Yol sağda, kale önü düzlüğünde (sağdaki büyük kutu) boyalı olarak BİTSİN: yol eriyip soluk bir daireye dönüşmesin; düzlük yolla aynı toprak/zemin malzemesinden, kenarları çevreyle kaynaşan düz bir avlu olsun, içinde ağaç, kaya, çit, plaka, yazı ya da yapı OLMASIN (oyun oraya kale çizer). Kutunun içini boş ve sakin bırak.
>
> Yeni yapı, insan, hayvan, yazı, logo, ek yol, ek plaka ekleme. Plaka sayısı tam {N}. Kılavuz çizgileri, numaralar, kutu ya da renkli işaretler sahnede GÖRÜNMESİN. Ekranın kenarlarındaki %8'lik şeritte önemli detay (yol, plaka) olmasın; manzara kenarlara doğru kesintisiz sürsün. Çıktı: tek PNG, 3:2 (3072x2048 ya da verebildiğin en büyük 3:2), sıkıştırmasız."""
    en = f"""> I attached four images. (1) The current {hava} battle scene: keep its atmosphere, sky, background and horizon, decor (fences, fires, smoke, rocks, trees, crystals, whatever is there), lighting and colour EXACTLY. (2) A layout-only guide: the brown band is the EXACT position and width of the road ({kol_metni(d, True)}), the grey ellipses are the EXACT places of {N} plates, the large box on the right is the flat forecourt where the road ends in front of the castle. (3) The same layout numbered over the scene. (4) A style reference crop from another map: how the road blends with the ground, and the stone-ring plate language.
>
> REPAINT the current scene to follow this layout, as ONE single, whole painting: the road must be painted INTO the scene, not look like a texture or strip pasted on top. Road edges must blend with the surrounding ground (soil, mud, stone, snow or whatever is there) and with fences/roots (soft irregular edges, no sharp cut lines); the road surface should show wheel ruts, footprints, mud, gravel; its colour and texture detail must match the ground in the same light and the same level of detail (not a flat, blurry, textureless strip). NO tiling, NO mirrored or symmetric texture copies; road arms must not mirror each other and the junction must not look like a plus or star: make it a natural fork/crossing.
>
> Paint each of the {N} plates at the guide ellipse's place in the SAME visual language as the plates in image 4: a perspective-tilted ellipse, stone-framed, cobblestone inside, ground blending into the stone at the rim, and a soft contact shadow so it sits on the ground. Plates must clearly separate from the ground (dark stone frame and shadow; visible even on dark ground) and must not be identical grey-disc copies: stone layout differs per plate, but size and position match the guide (ellipse 307x141 px at 3072x2048).
>
> The road must END, painted, on the right in the castle forecourt (the large box): it must not fade into a pale circle; make the forecourt a flat yard of the same ground material as the road, blending at its edges, with NO trees, rocks, fences, plates, text or buildings inside (the game draws the castle there). Keep the box interior empty and calm.
>
> Do not add buildings, people, animals, text, logos, extra roads or extra plates. Exactly {N} plates. Guide lines, numbers, boxes or coloured marks must NOT appear in the scene. Keep important details (road, plates) out of the outer 8% strip at the left and right edges; let the landscape continue to the edges. Output: a single PNG, 3:2 (3072x2048 or the largest 3:2 you can give), uncompressed."""
    return f"""# Paket 11c-2 / {pre}: {no}. harita dönüş yeniden boyama (N186; şablon 11c-1 prototipi, `../../11c1/istem.md`)

Üretildi: `python -E araclar/harita_paket.py` (görsel çizilmedi). Anahtar: `harita_stage{no}_donus`, {N} plaka, hava: {hv}. Kale kutusu = kale görselinin kapladığı alan (oyun orada kale çizer).

## ChatGPT'ye verilecek dosyalar (yükleme sırası)
1. `{pre}_simdiki.jpg` (şimdiki sahne: korunacak atmosfer)
2. `{pre}_duzen_temiz_1536.jpg` (sadece düzen: yol şeridi, plaka elipsleri, kale önü düzlüğü kutusu)
3. `{pre}_ref_duzen_1536.jpg` (numaralı düzen + 4 ekran oranının görüş bandı; TURUNCU numara = eski yerinden uzağa (>400 birim) taşınan yeni plaka yeri)
4. `../../ortak/s8t_stil_plaka_yol.jpg` (ORTAK stil kesiti: s8 tam, boyalı yol + taş halkalı plaka; kesitteki kahraman, can barı ve kale kenarı yok sayılır)
İsteğe bağlı: `{pre}_oyun_alani_1536.jpg` (görüş dışı karartılmış).
{('NOT (alan bandı): ' + alan_not) if alan_not else ''}

## Hikâye dolgusu (N189: istemin BAŞINA konur; inceleyen onayı: {'bekliyor' if 'ANLATI YOK' in hikaye_bolumu(no) else 'bkz. hikaye_dolgu.json durum'})
{hikaye_bolumu(no)}

## İstem (Türkçe)
{tr}

## Prompt (English; BAŞINA yukarıdaki 'THE STORY OF THIS MAP' eklenir)
{hikaye_bolumu(no, True)}
>
{en}

## Çıktı kuralı
- Dosya adı: `{ad}`; klasör: `notlar/inceleme/paket11/11c2/gelen/`. 3:2; 3:2 değilse `harita_baglama.py` merkezden kırpar ve raporlar.
- Bağlama: `python -E araclar/harita_baglama.py notlar/inceleme/paket11/11c2/gelen/{ad} harita_stage{no}_donus --yaz`; sonra `harita_ekran.py <bölüm> --etiket sonra`, `harita_denetim.py --mandal`.
- Tolerans: plaka merkezi <=12, yol ekseni <=16 birim; dışındaysa dönüşe ayrı yol/yuva verisi + bot32 koşusu. Boyalı plaka onaylanınca TABLO `plakaBoyali: true`.
"""

def uret(no, gun):
    k = f'harita_stage{no}_donus'; pre = f's{no}d'; V = HD.veri(); d = V[k]
    klasor = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c2', gun, pre)
    alan, alan_not = ALAN.get(no, (None, ''))
    yj = os.path.join(KOK, 'notlar', 'inceleme', 'yuva_yarar', f'yuva_yarar_{k}.json'); yo = json.load(open(yj, encoding='utf-8')) if os.path.exists(yj) else None
    spots = [tuple(q) for q in yo['yeni_spots']] if yo else None; dikkat = [int(x) for x in (yo or {}).get('dikkat', [])]
    TV.uret(k, klasor, pre, alan, spots=spots, isaret=dikkat)
    if spots: d = dict(d, spots=spots)
    open(os.path.join(klasor, 'yuva_notu.md'), 'w', encoding='utf-8').write(f"# Yuva düzeni (N189 yuva_yarar_oneri)\n\nBu paketteki düzen `notlar/inceleme/yuva_yarar/yuva_yarar_{k}.json` ({len(spots) if spots else len(d['spots'])} plaka). Eski yuva sayısı: {yo['eski_sayi'] if yo else '-'}. Turuncu halkalı numaralar ({', '.join(map(str, dikkat)) or 'yok'}) eskiden >{400} birim uzakta: yeni plaka yeri olarak verilir (dönüş yeniden boyandığı için zemin sorunu yok); yuva verisi onaydan sonra TABLO'ya yazılır.\n")
    hv = V[k]['kaleHava'] or HD.HAVA.get(no)
    open(os.path.join(klasor, 'istem.md'), 'w', encoding='utf-8').write(istem(no, d, pre, hv, len(d['spots']), alan_not))
    return klasor

if __name__ == '__main__':
    a = sys.argv[1] if len(sys.argv) > 1 else 'gun1'
    liste = GUN.get(a) or [int(x) for x in a.split(',')]; gun = a if a in GUN else 'ek'
    ortak = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c2', gun, '..', 'ortak'); os.makedirs(ortak, exist_ok=True)
    for f in ('s8t_stil_plaka_yol.jpg', 's8t_stil_plaka_yol.json'):
        shutil.copy(os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1', f), os.path.join(ortak, f))
    for no in liste: print(uret(no, gun))
