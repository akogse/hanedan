"""N142-7 yorum nöbeti sınaması (uydurma örnek veri, ağ yok). Kullanım: python araclar/yorum_testi.py"""
import json, os, tempfile, unittest
import yorum_nobeti as Y

ORNEK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yorum_ornek.csv')

class Nobet(unittest.TestCase):
    def test_basliklar(self):
        for metin, bek in [('PAY-TO-WIN', 'pay to win'), ('GEÇİLMİYOR', 'geçilmiyor'), ('gecilmiyor', 'geçilmiyor'), ('çok para istiyor', 'para'),
                           ('Too many ADS', 'reklam'), ('Reklamlar bıktırdı', 'reklam'), ("can't beat this", 'geçilmiyor')]:
            self.assertIn(bek, Y.basliklar(metin), metin)
        for metin in ['Paraşütçü askerler güzel', 'Kaleme ad verdim', 'Adamlar hızlı', 'Great download']:
            self.assertEqual(Y.basliklar(metin), [], metin)

    def test_ornek_artis(self):
        h = Y.haftalik(Y.oku(ORNEK))
        self.assertEqual(len(h), 5)
        self.assertEqual({u[0] for u in Y.uyarilar(h)}, {'geçilmiyor'})
        # artış haftası olmadan sakin
        sakin = {k: h[k] for k in sorted(h)[:4]}
        self.assertEqual(Y.uyarilar(sakin), [])
        ilk = h[sorted(h)[0]]
        self.assertEqual((ilk['anma']['reklam'], ilk['sikayet']['reklam']), (2, 1))

    def test_bicimler_ve_bozuk_dosya(self):
        with tempfile.TemporaryDirectory() as d:
            def yaz(ad, veri, kod='utf-8'):
                p = os.path.join(d, ad)
                open(p, 'w', encoding=kod).write(veri)
                return p
            play = yaz('p.csv', 'Review Submit Date and Time,Star Rating,Review Title,Review Text\n2027-02-01T10:00:00Z,1,,geçilmiyor\n', 'utf-16')
            apple = yaz('a.json', json.dumps({'data': [{'attributes': {'createdDate': '2027-02-02T10:00:00-07:00', 'rating': 2, 'title': 'x', 'body': 'too hard'}}]}))
            for p in (play, apple):
                (_, _, metin), = Y.oku(p)
                self.assertEqual(Y.basliklar(metin), ['geçilmiyor'])
            with self.assertRaises(ValueError):
                Y.oku(yaz('b.csv', 'a,b\n1,2\n'))

    def test_ag_yok(self):
        k = open(Y.__file__, encoding='utf-8').read()
        self.assertNotRegex(k, r'(?m)^\s*(import|from)\s.*\b(urllib|requests|http|socket)\b')

if __name__ == '__main__':
    unittest.main()
