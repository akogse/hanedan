"""Elmas Pazari gorselleri gelene kadar yerlerinde baska cizimler duruyor: biri hala ayniysa KIRMIZI (ana oyuna alinmaz)."""
import hashlib, os, sys
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
oz = lambda f: hashlib.md5(open(os.path.join(A, f + '.webp'), 'rb').read()).hexdigest()
k = [a for a, b in dict(tas_cirak='run_ayaz_1', tas_usta='run_ates_2', tas_kral='run_altin_3', ors_sandigi='buyuk_sandik').items() if oz(a) == oz(b)]
print('GECICI GORSEL: ' + ', '.join(k) if k else 'TEMIZ'); sys.exit(1 if k else 0)
