# N98 kalite geçidi: her ekran+durumu açar, yazı/düğme yerleşimini ölçer, ihlalleri listeler ve işaretli görüntü bırakır.
# Kullanım: python araclar/kalite_gecidi.py [tr,en] [932x430,844x390] [durum,durum]   (Chrome + playwright gerekir)
import collections, json, os, sys, re, threading, functools, http.server, socketserver
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'gecit')
DILLER = (sys.argv[1] if len(sys.argv) > 1 else 'tr,en').split(',')
BOYLAR = (sys.argv[2] if len(sys.argv) > 2 else '932x430,844x390').split(',')
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else None
# N180: içerik varyantı (GECIT_VARYANT=uzun|kilitli): araclar/kalite_kayit_<v>.json temel kaydın üstüne biner; sonuç/mandal anahtarı '<dil>+<v>_<boy>'
VARYANT = os.environ.get('GECIT_VARYANT', '')

class Sessiz(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Sunucu(socketserver.ThreadingMixIn, socketserver.TCPServer):
    daemon_threads = True

M = "window.__game.scene.getScene('Map')"
B = "window.__game.scene.getScene('Battle')"
H = "window.__game.scene.getScene('Hud')"

# (ad, sahne grubu, js, bekleme ms)
HARITA = [
    ('harita', ''), ('takvim', 'window.takvimHazir=()=>!0; s.takvimAc()'), ('harita_dar', 's.dunyaGenis=false; s.setScroll(-99999)'), ('harita_bas', 's.focusOn(ce[0].mapPos.x)'), ('harita_devam', 'P().snapshot={stageId:16,wave:3}; s.drawResume()'), ('kahraman', 's.heroPanel()'),
    ('canta', 's.cantaPanel()'), ('emanet', 's.sanSalonu("emanet")'), ('run', 's.sanSalonu("run")'),
    ('ustalik', 's.sanSalonu("usta")'), ('basarim', 's.sanSalonu("basarim")'), ('magaza_hazine', 's.magaza("hazine")'),
    ('magaza_ayricalik', 's.magaza("ayricalik")'), ('zafer_teklifi', 'P().magaza={}; P().teklif={ilkAn:Date.now(),enGec:Date.now(),saat:48,gosterildi:!1}; s.zaferTeklifi()'), ('magaza_teklif', 'P().magaza={}; P().teklif={ilkAn:Date.now(),enGec:Date.now(),saat:48,gosterildi:!0}; s.magaza("hazine")'), ('magaza_teklif_doldu', 'P().magaza={}; P().teklif={ilkAn:1,enGec:1,saat:48,gosterildi:!0}; s.magaza("hazine")'), ('etkinlik', 's.etkinlikler()'), ('etkinlik_kilit', 'P().bestStars={}; s.etkinlikler()'), ('etkinlik_talim', 's.etkinlikler("mini")'),
    ('ayarlar', 's.settings()'), ('tac_agaci', 's.tacAgaci()'), ('brifing_1', 's.stagePanel(ce.find(e=>e.id===1))'),
    ('brifing_5', 's.stagePanel(ce.find(e=>e.id===5))'), ('brifing_16', 's.stagePanel(ce.find(e=>e.id===16))'),
    ('brifing_32', 's.stagePanel(ce.find(e=>e.id===32))'), ('vakayiname', 's.vakayiname()'),
    ('detay_aldric', 's.heroDetay("aldric")'), ('detay_sarya', 's.heroDetay("sarya")'), ('detay_thorgar', 's.heroDetay("thorgar")'), ('detay_velmora', 's.heroDetay("velmora")'),
    ('guc', 's.gucPanel()'), ('mini_ors', 'P().mini={}; s.miniOrs()'), ('mini_okcu', 'P().mini={}; s.miniOkcu()'), ('mini_mahzen', 'P().mini={}; s.miniMahzen()'), ('canta_dolu', 'P().canta=[0,1,2,3,4,5,6,7].map(i=>ganimetUret(i%3,"aldric")); s.cantaPanel("aldric")'), ('run_sec', 's.sanSalonu("run"); P().runler=[{t:"ates",s:1},{t:"ayaz",s:2},{t:"altin",s:3}]; s.runSec(()=>{})'), ('reklam', 'reklamIzle(s,"takvim")'), ('secim', 's.secimPanel(ce.find(e=>e.tur==="secim"))'), ('murekkep', 's.inkPanel(ce.find(e=>e.tur==="mabet")??ce.find(e=>e.id===8))'),
    ('harita_ilk2', 's.children.list.filter(o=>o.depth===940).forEach(o=>{const g=o.list.find(c=>c.type==="Text"&&c.input); g?g.emit("pointerup",{},0,0,{stopPropagation(){}}):o.destroy()}); P().rehber={}; P().bestStars={}; s.rehberAcik=false; s.rehberGosterildi=false; s.rehberKontrol(); const kk=s.children.list.filter(o=>o.depth===940).pop(); const zz=kk.list.find(o=>o.type==="Zone"); zz.emit("pointerup"); zz.emit("pointerup")'), ('harita_ilk', 's.children.list.filter(o=>o.depth===940).forEach(o=>{const g=o.list.find(c=>c.type==="Text"&&c.input); g?g.emit("pointerup",{},0,0,{stopPropagation(){}}):o.destroy()}); P().rehber={}; P().bestStars={}; s.rehberAcik=false; s.rehberGosterildi=false; s.rehberKontrol()'),  # N219: rehber kartini sonraki ekranlara sizdirdigi icin listenin SONUNDA
]
SONUC = "h.tut=null; b.ended=true; h.endSequence(%s)"
SAVAS = [
    ('ogretici_1', 1, 'h.tut=null; h.startBasicsTutorial(); ', 1800),
    ('ogretici_2', 1, 'h.tut=null; h.startBasicsTutorial(); h.tut.i=0; h.nextTut()', 1800),
    ('ogretici_3', 1, 'h.tut=null; h.startBasicsTutorial(); h.tut.i=1; h.nextTut()', 1800),
    ('ogretici_4', 1, 'h.tut=null; h.startBasicsTutorial(); h.tut.i=2; h.nextTut()', 1800),
    ('ogretici_5', 1, 'h.tut=null; h.startBasicsTutorial(); h.tut.i=3; h.nextTut()', 1800),
    ('ogretici_6', 1, 'h.tut=null; h.startBasicsTutorial(); h.tut.i=4; h.nextTut()', 1800),
    ('savas', 5, '', 1500), ('duraklat', 5, 'h.openPause()', 1500),
    ('yeni_dusman', 5, 'h.newEnemyCard("armoredBandit")', 1200),
    ('zafer', 5, SONUC % "{victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}}", 9000),
    ('zafer_basarim', 5, SONUC % "{victory:true,stars:3,hpPct:100,stageId:5,rapor:{puan:999999,yeni:true,zMax:999}}" + "; setTimeout(()=>basarimDuyur(h,'ilk_zafer'),2500)", 6500),  # N171: başarım bildirimi sonuç panelinin üstünü örtmesin
    ('yenilgi', 5, SONUC % "{victory:false,stars:0,hpPct:0,stageId:12,rapor:{puan:0,kalan:12,sonDalga:true,tehdit:'armoredBandit'}}", 8000),
    ('sonsuz', 99, '', 1500),
    ('perde_karti', 5, 'h.perdeKart(2)', 3500), ('emanet_toreni', 9, 'h.emanetToreni("kuzgun_tuyu",()=>{})', 5000),
    ('kisla_bilgi', 32, 'b.gold=99999; b.build(0,"barracks"); setTimeout(()=>h.towerInfo(b.towers[0]),6500)', 9000), ('dal_bilgi', 32, 'b.gold=99999; b.build(0,"archer"); setTimeout(()=>{const t=b.towers[0]; t.upgrade(); t.upgrade(); t.takeBranch(t.def.branches[0].id); setTimeout(()=>h.towerInfo(t),6000)},6500)', 16000),
    ('konusma', 5, 'h.dialogue(hikaye(5).pre)', 2500), ('sonsuz_son', 99, 'h.sonsuzSon({victory:false})', 8000),
    ('kule_bilgi', 16, 'b.gold=9999; b.build(0,"archer"); setTimeout(()=>h.towerInfo(b.towers[0]),6500)', 9000), ('ikinci_sans', 5, 'h.ikinciSansSor(()=>{})', 1500),
    ('kule_menu', 16, 'b.gold=9999; b.build(0,"archer"); setTimeout(()=>b.openTowerMenu(0),7000)', 10000), ('kur_menu', 16, 'b.gold=9999; b.openBuildMenu(0)', 1500), ('kur_secili', 16, 'b.gold=9999; b.openBuildMenu(0,"archer")', 1500),
]

GIRIS = [('acilis', None), ('giris_kimlik', 'stepIdentity()'), ('giris_isim', 'stepName()'), ('giris_kahraman', 'stepHero()')]

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ek_denetim as E
EK = os.environ.get('EK') == '1'
PERF = os.environ.get('PERF') == '1'

OLC = r"""() => {
  const g = window.__game, W = g.scale.width, HH = g.scale.height, hepsi = [];
  const sahneler = g.scene.getScenes(true).filter(s => !['Arka','Boot'].includes(s.scene.key));
  for (const sc of sahneler) {
    const cam = sc.cameras.main, wv = cam.worldView;
    const gez = (o, alfa, derinlik) => {
      if (!o.visible || alfa * (o.alpha ?? 1) < 0.08) return;
      const a = alfa * (o.alpha ?? 1);
      if (o.type === 'Container') { o.list.forEach(c => gez(c, a, derinlik)); return; }
      if (!o.getBounds) return;
      let b; try { b = o.getBounds(); } catch (e) { return; }
      const sbt = o.scrollFactorX === 0, z = cam.zoom;
      const x = sbt ? b.x : (b.x - wv.x) * z, y = sbt ? b.y : (b.y - wv.y) * z, bw = b.width * (sbt ? 1 : z), bh = b.height * (sbt ? 1 : z);
      const m = o.getWorldTransformMatrix ? o.getWorldTransformMatrix() : null;
      const oy = m ? Math.hypot(m.c, m.d) * (sbt ? 1 : z) : 1;
      hepsi.push({ sahne: sc.scene.key, tur: o.type, x, y, w: bw, h: bh, key: o.texture?.key ?? '', metin: o.type === 'Text' ? o.text : '',
        punto: o.type === 'Text' ? parseFloat(o.style.fontSize) * oy : 0, fs: o.type === 'Text' ? parseFloat(o.style.fontSize) : 0, osc: o.scaleX ?? 1, oy, sx: m ? Math.hypot(m.a, m.b) * (sbt ? 1 : z) : 1, yer: o.__yer || '',
        renk: o.type === 'Text' ? String(o.style.color) : '', kontur: o.type === 'Text' && o.style.strokeThickness > 0 ? String(o.style.stroke) : '', alfa: a, ton: o.type === 'Text' && o.tintTopLeft !== 16777215 ? o.tintTopLeft : -1 });
    };
    [...sc.children.list].map((o, i) => [o, i]).sort((p, q) => (p[0].depth - q[0].depth) || (p[1] - q[1])).forEach(([o]) => gez(o, 1, o.depth));
  }
  // üstte tam ekran perde varsa altındakiler denetlenmez
  let bas = 0;
  hepsi.forEach((o, i) => { if (!o.metin && o.tur !== 'Zone' && o.x <= W * 0.02 && o.y <= HH * 0.02 && o.x + o.w >= W * 0.98 && o.y + o.h >= HH * 0.98) bas = i + 1; });
  return { W, H: HH, ust: hepsi.slice(bas), okuma: typeof OKUMA_PX !== 'undefined' ? OKUMA_PX : 39 };
}"""

YAMA = """() => {
  const F = Phaser.GameObjects.GameObjectFactory.prototype;
  for (const ad of ['graphics','rectangle','circle','ellipse','triangle','line','star','polygon']) {
    const eski = F[ad];
    F[ad] = function (...a) { const o = eski.apply(this, a); const s = (new Error().stack || '').split('\\n')[2] || ''; o.__yer = ad + ':' + (s.match(/:(\\d+):\\d+\\)?$/) || [,''])[1]; return o; };
  }
}"""

# N166: açık modal pencerenin (üst kat, ilk öğe karartma hariç) alfası 1 ve açılış hareketi bitmiş olmalı
MODAL_HAZIR = "(()=>{const s=window.__game.scene.getScene('Map'); if(!s||!s.scene.isActive()) return true; const m=(s.modal||[]).slice(1); if(!m.length) return true; return !s._aciliyor && m.every(o=>(o.alpha??1)>=0.99) && s.tweens.getTweensOf(m).length===0})()"
MODAL_VAR = "(()=>{const s=window.__game.scene.getScene('Map'); return !!s&&(s.modal||[]).length>1})()"
MODAL_TANI = "(()=>{const s=window.__game.scene.getScene('Map'); const m=(s.modal||[]).slice(1); return {simdi:Date.now(), acilis:(s.__pa||[]).map(t=>Date.now()-t), aciliyor:s._aciliyor, oge:m.map((o,i)=>[i,o.type,o.alpha,s.tweens.getTweensOf(o).length]).filter(x=>x[2]<0.99||x[3]>0)}})()"
EMOJI = re.compile(u'[\u2139\u2194-\u21ff\u2300-\u23ff\u2460-\u24ff\u25a0-\u27bf\u2b00-\u2bff\U0001F000-\U0001FAFF]')

def ic_alan(o):
    k, x, y, w, h, sx = o['key'], o['x'], o['y'], o['w'], o['h'], o['sx']
    if k.startswith('dg_k_'):
        return (x + 24 * sx, y + h * 0.10, x + w - 24 * sx, y + h * 0.90)
    if k.startswith('dg_'):
        kap = {'dg_tehlike': 170}.get(k, 182)
        return (x + kap * sx, y + h * 0.10, x + w - kap * sx, y + h * 0.90)
    if k == 'panel_kucuk':  # N124: görünen çerçeve kalınlığı (us(): doku eni × 0.112 × ölçek) + 6 nefes payı; sabit 22-34 px kaçırıyordu
        m = 1024 * 0.112 * sx + 6
        return (x + m, y + min(m, 40), x + w - m, y + h - m)
    if k == 'ui_bilgi_karti':
        return (x + w * 0.02, y + h * 0.10, x + w * 0.98, y + h * 0.90)
    if k.startswith('panel_') or k == 'bilgi_balonu':
        return (x + 22, y + 18, x + w - 22, y + h - 18)
    if k in ('menu_ad_plakasi', 'agac_ad_plakasi', 'z_fiyat_plakasi', 'yuk_ipucu_panel'):
        return (x + w * 0.06, y + h * 0.08, x + w * 0.94, y + h * 0.92)
    return None

def _par(r, g, b):
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r / 255) + 0.7152 * f(g / 255) + 0.0722 * f(b / 255)

def _renk(s):
    m_ = re.match(r'#([0-9a-fA-F]{6})', s or '')
    return tuple(int(m_.group(1)[i:i + 2], 16) for i in (0, 2, 4)) if m_ else None

def rol(o, u, i):
    t = o['metin'].strip(); cx, cy = o['x'] + o['w'] / 2, o['y'] + o['h'] / 2
    for k in reversed(u[:i]):
        if k['x'] <= cx <= k['x'] + k['w'] and k['y'] <= cy <= k['y'] + k['h'] and k['key']:
            if k['key'].startswith('dg_'): return 'dugme'
            if k['key'].startswith('panel_') and cy < k['y'] + 90: return 'pencere_basligi'
            break
    if re.fullmatch(r'[+×−-]?[%₺$]?[\d.,]+[%×]?', t): return 'deger'
    return 'govde' if len(t) > 28 else 'etiket'

def kontrast(im, o, k):
    """WCAG oranı: yazı rengi ile (konturluysa kontur, değilse yazının çevresindeki görüntünün ortanca) zemin parlaklığı."""
    fg = _renk(o['renk'])
    if not fg: return None
    zemin = _renk(o['kontur'])
    if zemin is None:
        kutu = (max(0, int(o['x'] * k)), max(0, int(o['y'] * k)), min(im.width, int((o['x'] + o['w']) * k)), min(im.height, int((o['y'] + o['h']) * k)))
        if kutu[2] - kutu[0] < 4 or kutu[3] - kutu[1] < 4: return None
        px = list(im.crop(kutu).resize((60, 20)).getdata())
        uzak = [p for p in px if sum(abs(a - b) for a, b in zip(p, fg)) > 110] or px
        uzak.sort(key=lambda p: _par(*p)); zemin = uzak[len(uzak) // 2]
    a, b = _par(*fg), _par(*zemin)
    return round((max(a, b) + 0.05) / (min(a, b) + 0.05), 2)

def kaplar(d):
    """Her yazının hemen altındaki görsel: 'yazı/rakam taşıyan kap' listesi."""
    u, sonuc = d['ust'], set()
    for i, o in enumerate(u):
        if not o['metin'].strip(): continue
        cx, cy = o['x'] + o['w'] / 2, o['y'] + o['h'] / 2
        for k in reversed(u[:i]):
            if k['key'] and not k['metin'] and k['x'] <= cx <= k['x'] + k['w'] and k['y'] <= cy <= k['y'] + k['h']:
                sonuc.add(k['key']); break
    return sonuc

def yazi_dok(png, d, k):
    im = Image.open(png).convert('RGB'); u = d['ust']; out = []
    for i, o in enumerate(u):
        if not o['metin'].strip() or o['alfa'] < 0.55 or o['x'] > d['W'] or o['y'] > d['H'] or o['x'] + o['w'] < 0: continue
        out.append({'rol': rol(o, u, i), 'metin': o['metin'].strip().replace('\n', ' ')[:40], 'punto': round(o['punto']), 'fs': o.get('fs'), 'osc': round(o.get('osc') or 0, 3), 'oy': round(o.get('oy') or 0, 3), 'kontrast': kontrast(im, o, k), 'renk': o['renk'], 'kontur': bool(o['kontur'])})
    return out

YUVA = {k: v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yuvalar.json'), encoding='utf-8')).items() if k[0] != '_'}

YUVASIZ_IZIN = re.compile(r'(panel_|vinyet_|dg_|ikon_|ui_|brf_zemin|sahne_|harita_|arka|zemin|perde|z_isik|ganimet_|kahraman_[a-z]+_portre)')  # çerçeve/düğme/zemin: yuvası ic_alan'da ya da dekor

def yuva_denetle(d, ekle):
    # N130-B: yazı/ikon, üstüne konduğu görselin iç yuvasında ve dikeyde ortada olmalı (yalnız çerçeve taşması yetmez)
    W, HH, u = d['W'], d['H'], d['ust']
    for i, t in enumerate(u):
        yazi = t['metin'].strip() not in ('', '!')
        if not yazi and not t['key'].startswith('ikon_'): continue
        cx, cy = t['x'] + t['w'] / 2, t['y'] + t['h'] / 2
        if not (0 <= cx <= W and 0 <= cy <= HH): continue
        for o in reversed(u[:i]):
            if o['metin'] or o['key'] in ('', '__WHITE', '__DEFAULT') or o['key'].startswith('ikon_') or o['w'] * o['h'] > 0.6 * W * HH or o['alfa'] < 0.35: continue
            if not (o['x'] <= cx <= o['x'] + o['w'] and o['y'] <= cy <= o['y'] + o['h']): continue
            if o['key'] not in YUVA:
                # N174: yazı taşıyan görselin iç yuvası yuvalar.json'da yoksa kırmızı (eskiden sessizce atlanıyordu); yuvasız izinli: dekor/zemin/ikon
                if yazi and not YUVASIZ_IZIN.match(o['key']): ekle('yuva', t, f"{o['key']} yuvasi_yok (araclar/yuvalar.json'a iç yuva ekle)")
                break
            # mürekkep kutusu: yazı kutusunun üst/alt iç boşluğu (satır yüksekliğinin ~%20'si) sayılmaz
            if yazi:
                sh = t['h'] / (t['metin'].count('\n') + 1); x0, x1, y0, y1 = t['x'] + 3, t['x'] + t['w'] - 3, t['y'] + 0.22 * sh, t['y'] + t['h'] - (0.3 if re.fullmatch(r'[^a-zçğıöşüA-ZÇĞİÖŞÜ]+', t['metin']) else 0.22) * sh
            else:
                x0, x1, y0, y1 = t['x'] + 0.1 * t['w'], t['x'] + 0.9 * t['w'], t['y'] + 0.1 * t['h'], t['y'] + 0.9 * t['h']
            sl = YUVA[o['key']]
            yv = [(o['x'] + a * o['w'], o['y'] + b * o['h'], o['x'] + c * o['w'], o['y'] + e * o['h']) for a, b, c, e in sl]
            if o['key'] == 'z_fiyat_plakasi' and o['tur'] == 'NineSlice':  # köşeler sabit: iç yuva piksel payıyla
                m = o['sx']; yv = [(o['x'] + 30 * m, o['y'] + 18 * m, o['x'] + o['w'] - 30 * m, o['y'] + o['h'] - 18 * m)]
            a, b, c, e = min(yv, key=lambda k: max(k[0] - x0, x1 - k[2], 0) + max(k[1] - y0, y1 - k[3], 0))
            tasma = max(a - x0, x1 - c, b - y0, y1 - e)
            kacik = (y0 + y1) / 2 - (b + e) / 2
            if tasma > 4: ekle('yuva', t, f"{o['key']} tasma {round(tasma)}px")
            elif abs(kacik) > max(6, 0.2 * (e - b)) and (y1 - y0) > 0.3 * (e - b): ekle('yuva', t, f"{o['key']} dikey kacik {round(kacik)}px")
            break

def dugme_cerceve(d, ekle):
    """A0: düğme kutusu, altındaki panelin İÇ dikdörtgeninden taşıyorsa (kesişim: çerçeve çizgisine biniyor ya da dışında) ihlal."""
    W, HH, u = d['W'], d['H'], d['ust']
    for i, o in enumerate(u):
        if not o['key'].startswith('dg_') or o['metin'] or o['alfa'] < 0.55: continue
        cx, cy = o['x'] + o['w'] / 2, o['y'] + o['h'] / 2
        if not (0 <= cx <= W and 0 <= cy <= HH): continue
        for p in reversed(u[:i]):
            if p['metin'] or not p['key'] or p['key'].startswith(('dg_', 'ikon_')) or p['alfa'] < 0.55: continue
            if not (p['x'] <= cx <= p['x'] + p['w'] and p['y'] <= cy <= p['y'] + p['h']): continue
            ic = ic_alan(p)
            if not ic or p['w'] * p['h'] < 1.5 * o['w'] * o['h']: continue
            tasma = max(ic[0] - o['x'], o['x'] + o['w'] - ic[2], ic[1] - o['y'], o['y'] + o['h'] - ic[3])
            if tasma > 4: ekle('dugme_cerceve', o, f"{o['key']} / {p['key']} {round(tasma)}px")
            break

PLAKASIZ = re.compile(r'[+×−-]?[%₺$]?\d[\d.,]*[%×]?')

def plakasiz_sayi(d, ekle):
    """A0: plakasız sayı: yalnız rakamdan oluşan yazının altında yazı taşıyan bir görsel (plaka/rozet/kurdele) yok; ikon ve tam ekran zemin plaka sayılmaz."""
    W, HH, u = d['W'], d['H'], d['ust']
    for i, t in enumerate(u):
        m = t['metin'].strip()
        if not m or t['alfa'] < 0.55 or not PLAKASIZ.fullmatch(m): continue
        cx, cy = t['x'] + t['w'] / 2, t['y'] + t['h'] / 2
        if not (0 <= cx <= W and 0 <= cy <= HH): continue
        if not any(k['key'] and not k['metin'] and k['key'] not in ('__WHITE', '__DEFAULT') and not k['key'].startswith('ikon_') and k['alfa'] >= 0.35
                   and k['w'] * k['h'] <= 0.35 * W * HH and k['x'] <= cx <= k['x'] + k['w'] and k['y'] <= cy <= k['y'] + k['h'] for k in u[:i]):
            ekle('plakasiz_sayi', t, m[:20])

def denetle(d):
    W, HH, u = d['W'], d['H'], d['ust']
    ihl = []
    def ekle(tur, o, ek=''):
        ihl.append({'tur': tur, 'metin': o.get('metin', '')[:60], 'kutu': [round(o['x']), round(o['y']), round(o['w']), round(o['h'])], 'ek': ek})
    yazilar = [(i, o) for i, o in enumerate(u) if o['metin'].strip() not in ('', '!')]  # '!': düğme köşesine bilerek binen bildirim rozeti
    for i, t in yazilar:
        # sığmadığı için '…' ile kesilmiş yazı (bilgi kaybı)
        if t['metin'].rstrip().endswith('…') and len(t['metin']) > 25: ihl.append({'tur': 'kesik', 'metin': t['metin'].replace('\n', ' ')[-60:], 'kutu': [round(t['x']), round(t['y']), round(t['w']), round(t['h'])], 'ek': ''})
        x0, y0, x1, y1 = t['x'], t['y'], t['x'] + t['w'], t['y'] + t['h']
        if x1 < 0 or y1 < 0 or x0 > W or y0 > HH: continue
        if re.fullmatch(r'\d{1,2}', t['metin'].strip()): continue
        if EMOJI.search(t['metin']): ekle('simge', t, EMOJI.search(t['metin']).group())
        if x0 < 16 or x1 > W - 16 or y0 < 4 or y1 > HH - 4: ekle('kenar', t)
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for o in reversed(u[:i]):
            ic = ic_alan(o) if o['key'] else None
            if o['key'].startswith('panel_') and cy < o['y'] + 80: continue  # başlık şeridi panelin tepesine oturur
            if ic and o['x'] <= cx <= o['x'] + o['w'] and o['y'] <= cy <= o['y'] + o['h']:
                tasma = max(ic[0] - x0, x1 - ic[2], ic[1] - y0 - 4, y1 - ic[3] - 4)
                if tasma > 4: ekle('tasma', t, f"{o['key']} {round(tasma)}px")
                break
    # N130-B envanteri: her yazının altındaki en üst görsel ve yazının o görselin neresinde durduğu (oran)
    d['zemin'] = []
    for i, t in enumerate(u):
        if t['metin'].strip() in ('', '!'): continue
        cx, cy = t['x'] + t['w'] / 2, t['y'] + t['h'] / 2
        if not (0 <= cx <= W and 0 <= cy <= HH): continue
        for o in reversed(u[:i]):
            if o['metin'] or o['key'] in ('', '__WHITE', '__DEFAULT') or o['w'] * o['h'] > 0.6 * W * HH or o['alfa'] < 0.35: continue
            if o['x'] <= cx <= o['x'] + o['w'] and o['y'] <= cy <= o['y'] + o['h']:
                r = lambda v, a0, n: round((v - a0) / max(n, 1), 3)
                d['zemin'].append([o['key'], r(t['x'], o['x'], o['w']), r(t['y'], o['y'], o['h']), r(t['x'] + t['w'], o['x'], o['w']), r(t['y'] + t['h'], o['y'], o['h']),
                                   t['metin'].replace('\n', ' ')[:30], round(t['x']), round(t['y']), round(t['w']), round(t['h']), round(o['w']), round(o['h'])])
                break
    yuva_denetle(d, ekle)
    for n, (i, a) in enumerate(yazilar):
        for j, b in yazilar[n + 1:]:
            ox = min(a['x'] + a['w'], b['x'] + b['w']) - max(a['x'], b['x'])
            oy = min(a['y'] + a['h'], b['y'] + b['h']) - max(a['y'], b['y'])
            if ox > 3 and oy > max(8, 0.22 * min(a['h'], b['h'])) and ox * oy > 0.10 * min(a['w'] * a['h'], b['w'] * b['h']):
                if a['metin'] == b['metin'] and abs(a['x'] - b['x']) < 12: continue
                ekle('binisme', a, b['metin'][:40])
    for o in u:
        if o['key'] == '__MISSING': ekle('eksik_doku', o)
    dugme_cerceve(d, ekle); plakasiz_sayi(d, ekle)
    kucuk = sorted({(round(t['punto']), t['metin'][:40]) for _, t in yazilar if t['punto'] < d['okuma'] * OLCEK * 0.99})
    cizim = sorted({o['yer'] for o in u if o['tur'] in ('Graphics', 'Rectangle', 'Arc', 'Ellipse', 'Triangle', 'Line', 'Star', 'Polygon') and o['yer']})
    return ihl, kucuk, cizim

def isaretle(png, d, ihl, yol, k):
    im = Image.open(png).convert('RGB'); c = ImageDraw.Draw(im)
    renk = {'tasma': (255, 60, 60), 'binisme': (255, 0, 255), 'kenar': (255, 160, 0), 'simge': (0, 255, 255), 'eksik_doku': (0, 255, 0), 'kesik': (255, 255, 0), 'yuva': (255, 255, 255), 'dugme_cerceve': (255, 128, 0), 'plakasiz_sayi': (128, 128, 255), 'zemin_yok': (255, 0, 0)}
    for v in ihl:
        if os.environ.get('TEMIZ'): continue  # bağımsız göz işaretsiz kare görür
        x, y, w, h = v['kutu']; c.rectangle([x * k, y * k, (x + w) * k, (y + h) * k], outline=renk.get(v['tur'], (255, 0, 0)), width=4)
    (im if os.environ.get("TAM") else im.resize((im.width // 2, im.height // 2), 1)).save(yol, quality=85)

def dokum_yaz():
    """N105: bütün ihlaller.json dosyalarından yazı dökümü; kural dışı = punto < OKUMA_PX ya da kontrast < 4.5"""
    import glob, collections
    sat = []; ozet = collections.defaultdict(lambda: [0, 0, 0, set()])
    for f in sorted(glob.glob(os.path.join(CIKTI, '*_*x*', 'ihlaller.json'))):
        yer = os.path.basename(os.path.dirname(f))
        for ad, v in json.load(open(f, encoding='utf-8')).items():
            for y in v.get('yazi', []):
                o = ozet[y['rol']]; o[0] += 1; o[3].add(y['punto'])
                k = y['punto'] < 39 * OLCEK; z = y['kontrast'] is not None and y['kontrast'] < 4.5
                o[1] += k; o[2] += z
                if k or z: sat.append(f"| {yer} | {ad} | {y['rol']} | {y['metin'].replace('|', '/')} | {y['punto']} | {y['kontrast']} |")
    o = ['# N105 yazı dökümü (betikle: araclar/kalite_gecidi.py)', '', '| rol | yazı sayısı | küçük (<39) | kontrast <4.5 | farklı boy sayısı |', '|---|---|---|---|---|']
    o += [f"| {r} | {v[0]} | {v[1]} | {v[2]} | {len(v[3])} |" for r, v in sorted(ozet.items())]
    o += ['', '## Kural dışı satırlar', '', '| dil_boy | ekran | rol | metin | punto | kontrast |', '|---|---|---|---|---|---|'] + sat
    open(os.path.join(KOK, 'notlar', 'inceleme', 'yazi_dokumu.md'), 'w', encoding='utf-8').write('\n'.join(o) + '\n')

KONTRAST_ESIK = 4.25
OLCEK = 1.0  # N171: okunurluk eşiği ekrana göre ölçülür: 39 x min(w/932, h/430) (<=1); 932x430'da değişmez
SINIFLAR = ['tasma', 'binisme', 'kenar', 'yuva', 'eksik_doku', 'simge', 'kesik', 'kucuk', 'kontrast', 'dugme_cerceve', 'plakasiz_sayi', 'rol_boyutu', 'zemin_yok']
MANDAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gecit_mandal.json')

def rol_beklenen():
    """araclar/yazi_rolleri.json varsa rolün hedef puntosu; yoksa None (ölçülen ortanca kullanılır)."""
    try: j = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yazi_rolleri.json'), encoding='utf-8'))
    except Exception: return {}
    out = {}
    for k, v in (j.get('roller', j) if isinstance(j, dict) else {}).items():
        if isinstance(v, (int, float)): out[k] = float(v)
        elif isinstance(v, dict):
            for a in ('punto', 'boy', 'px', 'size'):
                if isinstance(v.get(a), (int, float)): out[k] = float(v[a]); break
    return out

def rol_izinli():
    try: j = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yazi_rolleri.json'), encoding='utf-8'))
    except Exception: return {}
    return {k: v['izinli_fs'] for k, v in j.get('gecit_sinifi', {}).items() if isinstance(v, dict) and 'izinli_fs' in v}

def siniflar(sonuc, sec=None):
    """A0: bir dil_boy turunun sonuçlarından sınıf başına bulgu sayısı (mandalla karşılaştırılır)."""
    c = {k: 0 for k in SINIFLAR}; roller = {}
    for ad, v in sonuc.items():
        if sec and ad not in sec: continue
        for h in v.get('ihlal', []):
            if h['tur'] in c: c[h['tur']] += 1
        c['kucuk'] += len(v.get('kucuk', []))
        for y in v.get('yazi', []):
            # kontrast: zemin rengi yazının çevresindeki görüntünün ortancasından örneklenir (ölçüm gürültüsü ~0,2); 4,25 altı sayılır, 4,25-4,5 arası yalnız dökümde (yazi_dokumu.md)
            if y['kontrast'] is not None and y['kontrast'] < KONTRAST_ESIK: c['kontrast'] += 1
            roller.setdefault(y['rol'], []).append(y['punto'])
    izin = rol_izinli(); ayrinti = {}
    # N171: hedef araclar/yazi_rolleri.json gecit_sinifi tablosudur (ortanca degil); etkin boy (fs x olcek) izinli boylardan birine %5 icinde olmali
    sayim = collections.Counter(); ekranlar = {}
    for ad, v in sonuc.items():
        if sec and ad not in sec: continue
        for y in v.get('yazi', []):
            iz = izin.get(y['rol'])
            if not iz: continue
            e = y['fs'] * y.get('osc', 1)
            if not any(abs(e / a - 1) <= 0.05 for a in iz): sayim[(y['rol'], y['fs'])] += 1; ekranlar.setdefault((y['rol'], y['fs']), []).append(ad)
    for (r, fs), n in sayim.items():
        if n >= 3: ayrinti[r] = ayrinti.get(r, 0) + n; c['rol_boyutu'] += 1; print('ROL_BOYUTU', r, 'fs', fs, 'x', n, 'ekranlar', sorted(set(ekranlar[(r, fs)])), flush=True)
    c['_rol_ayrinti'] = ayrinti
    return c

def mandal_degerlendir(sayac, tam):
    """Mandal: tavan = bugünkü sayı. Aşan kırmızı; azalan tavanı indirir (artış yok); kayıtsız dil_boy tavanı 0."""
    try: m = json.load(open(MANDAL, encoding='utf-8'))
    except Exception: m = {}
    kur = os.environ.get('MANDAL_KUR') == '1'; kirmizi = []; degisti = False
    for dilboy, c in sayac.items():
        tav = m.setdefault(dilboy, {}) if (kur or dilboy in m) else {}
        for sinif, n in c.items():
            if sinif.startswith('_'): continue
            t = tav.get(sinif, 0)
            if kur and tam: tav[sinif] = n; degisti = True; continue
            if n > t: kirmizi.append((dilboy, sinif, n, t))
            elif n < t and tam and dilboy in m: tav[sinif] = n; degisti = True; print(f'mandal indi: {dilboy} {sinif} {t} -> {n}')
    if degisti:
        m['_aciklama'] = 'A0 mandal: sınıf başına tavan = bugünkü bulgu sayısı; artamaz, azalınca kalite_gecidi.py tavanı kendisi indirir; hedef 0. İlk kurulum: MANDAL_KUR=1.'
        json.dump(m, open(MANDAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    return kirmizi

def main():
    global OLCEK
    srv = Sunucu(('127.0.0.1', 0), functools.partial(Sessiz, directory=KOK))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    adres = f'http://127.0.0.1:{srv.server_address[1]}/index.html'
    kayit = json.load(open(os.path.join(KOK, 'araclar', 'kalite_kayit.json'), encoding='utf-8'))
    if VARYANT: kayit = {**kayit, **json.load(open(os.path.join(KOK, 'araclar', f'kalite_kayit_{VARYANT}.json'), encoding='utf-8'))}
    toplam = {}; sayac = {}
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True, args=['--ignore-gpu-blocklist', '--enable-gpu-rasterization'])
        for dil in DILLER:
            for boy in BOYLAR:
                cw, ch = map(int, boy.split('x')); OLCEK = min(1.0, cw / 932, ch / 430); klasor = os.path.join(CIKTI, f'{dil}{"+" + VARYANT if VARYANT else ""}_{boy}'); os.makedirs(klasor, exist_ok=True)
                sv = dict(kayit, lang=dil)
                ctx = br.new_context(viewport={'width': cw, 'height': ch}, device_scale_factor=3, service_workers='block'); pg = ctx.new_page(); hata = []
                pg.on('pageerror', lambda e: hata.append(str(e)[:200]))
                pg.add_init_script("if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('hanedan-kusatmasi-save-v1',%s)}" % json.dumps(json.dumps(sv)))
                pg.goto(adres)
                pg.wait_for_function("window.__game&&window.__game.scene.getScene('Opening')?.waiting===true", timeout=90000)
                pg.wait_for_function("window.__game.textures.exists('kule_zemin')&&!window.__game.scene.isActive('Arka')", timeout=150000)
                pg.evaluate(YAMA)
                sonuc = {}
                def cek(ad, bek, modal_bekle=False):
                    # N166: modal pencere tam açık değilken (açılış hareketi/yarı saydam) kare çekilmez; zemin ölçülür.
                    # modal_bekle: pencere görseli sonradan yüklenip geç açılabilir (sayfaIste): önce pencerenin VAR olması beklenir
                    if modal_bekle:
                        try: pg.wait_for_function(MODAL_VAR, timeout=40000)
                        except Exception: pass
                    try: pg.wait_for_function(MODAL_HAZIR, timeout=12000)
                    except Exception: pass
                    pg.wait_for_timeout(bek); png = os.path.join(klasor, '_tmp.png'); pg.locator('canvas').first.screenshot(path=png)
                    d = pg.evaluate(OLC); ihl, kucuk, cizim = denetle(d)
                    dokum = yazi_dok(png, d, cw * 3 / d['W'])
                    panel = pg.evaluate("()=>(document.body.innerText.match(/HATA #\\d+[^\\n]*/g)||[]).slice(0,2)")
                    for h in hata[:2] + panel: ihl.append({'tur': 'eksik_doku', 'metin': h, 'kutu': [0, 0, 10, 10], 'ek': 'hata'})
                    if not pg.evaluate(MODAL_HAZIR): ihl.append({'tur': 'zemin_yok', 'metin': 'modal pencere 12 sn sonra tam açık değil: ' + str(pg.evaluate(MODAL_TANI)), 'kutu': [0, 0, 10, 10], 'ek': 'panel_zemini_var'})
                    hata.clear(); k = cw * 3 / d['W']
                    isaretle(png, d, ihl, os.path.join(klasor, ad + '.jpg'), k); os.remove(png)
                    sonuc[ad] = {'ihlal': ihl, 'kucuk': kucuk, 'cizim': cizim, 'yazi': dokum}
                    sonuc[ad]['kap'] = sorted(kaplar(d))  # N122: yazı taşıyan görseller (cam kapsamı bundan çıkar)
                    sonuc[ad]['zemin'] = d.get('zemin', [])
                    say = {}
                    for v in ihl: say[v['tur']] = say.get(v['tur'], 0) + 1
                    print(dil, boy, ad, say, 'kucuk', len(kucuk), 'cizim', len(cizim), flush=True)
                    if PERF:
                        try: sonuc[ad]['perf'] = E.perf_olc(pg)
                        except Exception as e: sonuc[ad]['perf'] = {'hata': str(e)[:200]}
                        print(dil, ad, 'PERF', sonuc[ad]['perf'], flush=True)
                    if EK:
                        try: sonuc[ad]['ek'] = E.denetle_ek(pg, hata, ad)
                        except Exception as e: sonuc[ad]['ek'] = {'hata': str(e)[:200]}
                        print(dil, ad, 'EK', {k: v for k, v in sonuc[ad]['ek'].items() if v}, flush=True); hata.clear()
                def ac_harita():
                    pg.evaluate("()=>{const g=window.__game; window.basarimKontrol=()=>{}; window.takvimHazir=()=>false; P().rehber={ilk:1,z1:1,z2:1,z3:1,z4:1,z5:1,z6:1,z7:1,z8:1,hz:1,el:1,vaka:1}; j(); g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Map');}")
                    pg.wait_for_function("window.__game.scene.isActive('Map')&&!window.__game.scene.getScene('Map').load.isLoading()", timeout=60000); pg.wait_for_timeout(5000)
                if not SEC or any(a in SEC for a, _ in HARITA):
                    ac_harita()
                    pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); const o=s.pencereAc.bind(s); s.__pa=[]; s.pencereAc=function(){s.__pa.push(Date.now()); return o()}}")  # N166 tanı: pencere kaç kez ve ne zaman açıldı
                    for ad, js in HARITA:
                        if SEC and ad not in SEC: continue
                        if EK: pg.evaluate(E.SES_KUR); pg.evaluate("()=>{window.__game.scene.getScene('Map').children.list.filter(o=>o.depth>=190&&o.active).forEach(o=>o.destroy()); window.__ses.length=0}")
                        try: pg.evaluate(f"()=>{{const s={M}; if (typeof USTKAT !== 'undefined') USTKAT.splice(0).forEach(u => u.acik() && u.kapat()); s.closeModal(); s.devamKap?.destroy?.(); {js}}}")
                        except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}; continue
                        # brifing gibi görseli sonradan yüklenen pencere açılış hareketinin ortasında (yarı saydam) çekilmesin
                        if js:
                            try: pg.wait_for_function(f"(()=>{{const s={M}; return s.modal?.length>0 && !s._aciliyor}})()", timeout=8000)
                            except Exception: pass
                        cek(ad, 2500, bool(js) and not ad.startswith('harita_ilk'))  # N186: harita_ilk = ilk ziyaret rehber diyalogu (modal degil)
                        if ad == 'harita':
                            try: print(dil, boy, 'SUTUN_BOSLUK', pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); const cs=s.children.list.filter(o=>o.type==='Container'&&o.depth===61&&Math.abs(o.scaleX-0.82)<0.05&&o.y<900).sort((a,b)=>b.y-a.y); const c=cs[0]; const pl=c.list.find(o=>o.type==='NineSlice'&&o.texture.key==='z_fiyat_plakasi'); const ust=s.scale.height*0+1080-72-52, pa=c.y+(pl.y+pl.displayHeight/2)*c.scaleY; return {plaka_alt: Math.round(pa), ayarlar_ust: ust, bosluk: Math.round(ust-pa), n: s.altDugme.length}}"), flush=True)
                            except Exception as e: print('sutun olcum hata', str(e)[:100])
                        # N176-2: ekranın sol kenarında yarım kalan bölüm düğümü (kesik düğüm)
                        try:
                            yarim = pg.evaluate("()=>{const s=window.__game.scene.getScene('Map'); if(!s||!s.nodes||s.modal?.length) return []; const o=[]; s.nodes.forEach((n,id)=>{if(n.alpha<0.95) return; let x0=1e9,x1=-1e9; const gez=(l)=>l.forEach(c=>{if(c.list&&c.visible!==false){gez(c.list);return} if(!c.visible||(c.alpha??1)<0.1||c.type==='Graphics') return; const b=c.getBounds(); if(b.width>0&&b.width<420){x0=Math.min(x0,b.x);x1=Math.max(x1,b.right)}}); gez(n.list); if(x0<-1&&x1>1) o.push(id)}); return o}")
                            if yarim and ad in sonuc and 'ihlal' in sonuc[ad]:
                                sonuc[ad]['ihlal'].append({'tur': 'kenar', 'metin': 'dugum_yarim ' + str(yarim), 'kutu': [0, 0, 10, 10], 'ek': 'sol kenarda yarim bolum dugumu'}); print(dil, boy, ad, 'DUGUM_YARIM', yarim, flush=True)
                        except Exception as e: print('dugum olcum hata', str(e)[:80])
                for ad, sid, js, bek in SAVAS:
                    if SEC and ad not in SEC: continue
                    try:
                        pg.evaluate("(sid)=>{const s=P(); s.snapshot=null; s.tutorialDone=new Proxy({},{get:()=>true,set:()=>true}); s.seenTowers=Object.keys(oe); s.seenEnemies=Object.keys(Te); const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Battle',{stageId:sid});}", sid)
                        pg.wait_for_function("(()=>{const b=window.__game.scene.getScene('Battle'); return !!(b&&b.stage&&b.stage.buildSpots&&!b.load.isLoading()&&b.cameras.main.alpha>0.99)})()", timeout=90000); pg.wait_for_timeout(3500)
                        if EK: pg.evaluate(E.SES_KUR); pg.evaluate("()=>{window.__ses.length=0}")
                        if js: pg.evaluate(f"()=>{{const h={H}, b={B}; {js}}}")
                        cek(ad, bek)
                    except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}
                # N174: giriş akışı (kimlik / isim / kahraman): Intro sahnesi doğrudan sürülür (taze kayıt gerekmez)
                for ad, adim in GIRIS:
                    if SEC and ad not in SEC: continue
                    if adim is None:  # N186/F49: açılış (Opening) ekranı
                        try:
                            pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Opening',{fade:false})}")
                            pg.wait_for_timeout(6000); cek(ad, 1500)
                        except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}
                        continue
                    try:
                        pg.evaluate("()=>{const g=window.__game; g.scene.getScenes(true).forEach(x=>x.scene.key!=='Arka'&&g.scene.stop(x.scene.key)); g.scene.start('Intro',{fade:false})}")
                        pg.wait_for_function("(()=>{const s=window.__game.scene.getScene('Intro'); return !!(s&&s.sys.isActive()&&s.layer&&s.layer.list.length>2)})()", timeout=60000); pg.wait_for_function("(()=>{const s=window.__game.scene.getScene('Intro'); return !s.load.isLoading() && ['kimlik_kart_cercevesi','kimlik_commander','kimlik_exiledHeir','kimlik_youngRuler','kimlik_metin_plakasi'].every(k=>s.textures.exists(k))})()", timeout=60000); pg.wait_for_timeout(2500)
                        if adim: pg.evaluate(f"()=>{{const s=window.__game.scene.getScene('Intro'); s.{adim}}}"); pg.wait_for_timeout(2500)
                        cek(ad, 1500)
                    except Exception as e: print(dil, boy, ad, 'ACILMADI', str(e)[:120], flush=True); sonuc[ad] = {'acilmadi': str(e)[:200]}
                if SEC:  # kısmi koşu tam turun sonuçlarını ezmesin: üstüne işlenir
                    try: sonuc = {**json.load(open(os.path.join(klasor, 'ihlaller.json'), encoding='utf-8')), **sonuc}
                    except Exception: pass
                json.dump(sonuc, open(os.path.join(klasor, 'ihlaller.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
                sayac[f'{dil}{"+" + VARYANT if VARYANT else ""}_{boy}'] = siniflar(sonuc, SEC)
                print('SINIFLAR', dil, boy, sayac[f'{dil}_{boy}'], flush=True)
                ctx.close()
        br.close()
    srv.shutdown()
    dokum_yaz()
    import cam_uret  # N121: cam her plakaya tam oturuyor mu
    cam = cam_uret.denetle(); toplam['cam_oturmasi'] = len(cam); print('cam oturması', cam or 'sorun yok')
    import gerileme  # N130-A: düzeltilmiş kusurların kilidi (kendi headless oturumu; yukarıdaki tarayıcı kapandıktan sonra)
    ger = gerileme.calistir()
    for ad, kusur, x in ger: print('gerileme KIRMIZI', ad, kusur, '->', x)
    toplam['gerileme'] = len(ger)
    kirmizi = mandal_degerlendir(sayac, not SEC)
    for dilboy, sinif, n, t in kirmizi: print(f'KIRMIZI geçit {dilboy} {sinif}: {n} bulgu > mandal tavanı {t}')
    toplam['mandal_asan'] = len(kirmizi)
    print('TOPLAM', toplam)
    if any(v for v in toplam.values() if isinstance(v, (int, float))): sys.exit(1)  # A0: her bulgu sınıfı geçidi durdurur (mandal tavanı dışında yeni bulgu yok)

if __name__ == '__main__': main()
