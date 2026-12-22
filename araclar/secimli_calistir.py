# N225: dönüş haritalari icin (catal secimi gerekli: ornegin s12d = bolum 24, {23: 11}) gercek index.html'i __OLC_SECIM ile sunar ve komutu OLC_URL ile calistirir.
# Kullanim: python -X utf8 -E araclar/secimli_calistir.py '{"23": 11}' <komut ve argumanlari...>   (komut araclar/ icindeki .py)
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import resim_olc_hepsi as R
secim = json.loads(sys.argv[1]); secim = {int(k): v for k, v in secim.items()}
html = open(os.environ.get('HTML_YOL') or os.path.join(R.KOK, 'index.html'), encoding='utf-8').read().replace('<head>', '<head><script>window.__OLC_SECIM=%s</script>' % json.dumps(secim), 1)
srv, url = R.sunucu_baslat(html, '__yok__', b'')
e = dict(os.environ, OLC_URL=url, PYTHONIOENCODING='utf-8')
sys.exit(subprocess.run([sys.executable, '-X', 'utf8', '-E'] + sys.argv[2:], env=e, cwd=R.KOK).returncode)
