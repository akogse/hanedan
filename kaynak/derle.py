"""kaynak/vakayiname.js + kaynak/arayuz.js + kaynak/oyun.js + kaynak/sablon.html -> index.html. Kullanim: python3 kaynak/derle.py"""
import os, re, json
k = os.path.dirname(os.path.abspath(__file__))
kok = os.path.dirname(k)
sablon = open(os.path.join(k, 'sablon.html'), encoding='utf-8').read()
oyun = open(os.path.join(k, 'oyun.js'), encoding='utf-8').read()
# isimsiz analitik ayrı dosyada; oyundan önce gelir
oyun = open(os.path.join(k, 'analitik.js'), encoding='utf-8').read() + '\n' + oyun
# gelir kuralları (N142: teklif, son direniş, uzak ayar)
# hikâye: metinler ve ekranları
oyun = open(os.path.join(k, 'hikaye.js'), encoding='utf-8').read().replace('if (typeof module !== "undefined") module.exports = Hikaye;', '') + open(os.path.join(k, 'hikaye_ekran.js'), encoding='utf-8').read() + '\n' + oyun
oyun = open(os.path.join(k, 'gelir.js'), encoding='utf-8').read() + oyun
# ilk bölümlerin dersleri
oyun = open(os.path.join(k, 'ogretici.js'), encoding='utf-8').read() + '\n' + oyun
# sade ana ekran, kart sayfaları ve savaş öncesi pencere
oyun = open(os.path.join(k, 'ana_ekran.js'), encoding='utf-8').read() + '\n' + open(os.path.join(k, 'pencereler.js'), encoding='utf-8').read() + '\n' + oyun
# dört kahramanlı boss savaşı (sahne sınıfları oyun kurulmadan önce tanımlı olmalı)
# Vorgath ligi; Firebase kimliği derleyen ortamdan gelir (HK_FB_PROJE, HK_FB_ANAHTAR), depoda durmaz. Yoksa lig kapalıdır
oyun = open(os.path.join(k, 'lig.js'), encoding='utf-8').read() + '\n' + open(os.path.join(k, 'ittifak.js'), encoding='utf-8').read() + '\n' + open(os.path.join(k, 'hesap.js'), encoding='utf-8').read() + '\n' + oyun
if os.environ.get('HK_FB_PROJE'): oyun = 'var FB_AYAR = ' + json.dumps({'proje': os.environ['HK_FB_PROJE'], 'anahtar': os.environ.get('HK_FB_ANAHTAR', '')}) + ';\n' + oyun
oyun = open(os.path.join(k, 'boss.js'), encoding='utf-8').read() + '\n' + open(os.path.join(k, 'duello.js'), encoding='utf-8').read() + '\n' + open(os.path.join(k, 'saatli.js'), encoding='utf-8').read() + '\n' + oyun
oyun = open(os.path.join(k, 'vakayiname.js'), encoding='utf-8').read() + oyun
# arayüz bileşenleri; iç yuvalar geçidin okuduğu dosyadan gömülür (tek kaynak)
import json
yuvalar = json.load(open(os.path.join(kok, 'araclar', 'yuvalar.json'), encoding='utf-8'))
yuvalar.pop('_aciklama', None)
oyun = 'const YUVALAR = ' + json.dumps(yuvalar, separators=(',', ':')) + ';\n' + open(os.path.join(k, 'arayuz.js'), encoding='utf-8').read() + oyun
# N150: kozmetik görsel listesi (assets/kozmetik/); oyun listede olmayan dosyayı istemez
import sys
sys.path.insert(0, k)
sys.dont_write_bytecode = True
import kozmetik_liste
oyun = kozmetik_liste.satir(kok) + oyun
assert '</script' not in oyun.lower()
# N87: kodla çizilen yedek kutu yok; bu görseller eksikse derleme durur
eksik = [g for g in ('panel_kucuk', 'konusma_kutusu') if not os.path.exists(os.path.join(kok, 'assets', g + '.webp'))]
assert not eksik, f'zorunlu gorsel eksik: {eksik}'
assert sablon.count('/*OYUN_KODU*/') == 1
# üst düzey ad çakışması kontrolü: derlenmiş kodda adlar kısa; yeni bir "var X" eskisinin üstüne yazmasın
from collections import Counter
adlar, blok = [], None
for satir in oyun.split('\n'):
    if blok:
        if satir == '}': blok = None
        continue
    m = re.match(r'^(class|function) ([A-Za-z_$][\w$]*)', satir)
    if m:
        adlar.append(m.group(2)); blok = not satir.rstrip().endswith('}'); continue
    m = re.match(r'^(?:var|let|const) ([A-Za-z_$][\w$]*)', satir) or re.match(r'^  ([A-Za-z_$][\w$]*) =', satir)
    if m: adlar.append(m.group(1))
cift = [a for a, n in Counter(adlar).items() if n > 1]
assert not cift, f"ayni ust duzey ad birden fazla tanimlanmis: {cift}"
# her varlık adresine içerik parmak izi: değişen dosya yeni adres alır, değişmeyen telefonda önbellekte kalır
import hashlib
def izli(m_):
    yol = m_.group(1)
    tam = os.path.join(kok, yol)
    if not os.path.exists(tam): return m_.group(0)
    return '"' + yol + '?v=' + hashlib.md5(open(tam, 'rb').read()).hexdigest()[:8] + '"'
oyun = re.sub(r'"((?:assets|ses|canli|acilis)/[^"?]+)"', izli, oyun)
open(os.path.join(kok, 'index.html'), 'w', encoding='utf-8').write(sablon.replace('/*OYUN_KODU*/', oyun))
# servis calisani onbellek surumunu her derlemede yenile
sw = os.path.join(kok, 'sw.js'); t = open(sw).read()
import time
t = re.sub(r"const V = 'hanedan-\d+'", f"const V = 'hanedan-{int(time.time())}'", t)
open(sw, 'w').write(t)
print('index.html derlendi')
# N376 OLCUM KAPISI: bagli (takim.acik) her haritanin guncel ve gecen kapi kaydi olmali. index.html yukarida yazildi (olcum onu kullanir),
# ama kapidan gecmeyen harita acik kaldigi surece derleme BASARISIZ doner. Olcmek icin: python araclar/harita_kapisi.py --bagli
import subprocess
r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(kok, 'araclar', 'harita_kapisi.py'), '--denetle'])
if r.returncode:
    print('derle: HARITA KAPISI gecilmedi (cikis %d)' % r.returncode)
    sys.exit(r.returncode)
