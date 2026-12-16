"""Diğer hesabın dinleyicisi: kota harcamadan GitHub'ı dakikada bir yoklar, yalnız YENİ bir şey olunca tek satır yazar.
Claude Code'da arka planda (Monitor / arka plan komutu) çalıştır; satır gelince GOREVLER.md'yi ve çekme isteği yorumlarını oku.
kullanım: python araclar/dinle.py            (depo kökünden)
Uyandıran olaylar: origin/main'de GOREVLER.md değişti (yeni not/görev) ya da origin/main'e yeni commit geldi."""
import subprocess, time, sys
def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()
son_main = git("rev-parse", "origin/main")
son_gorev = git("log", "-1", "--format=%H", "origin/main", "--", "GOREVLER.md")
print("dinliyorum", son_main[:7], flush=True)
while True:
    time.sleep(60)
    if subprocess.run(["git", "fetch", "-q", "origin"]).returncode != 0:
        continue
    m = git("rev-parse", "origin/main")
    g = git("log", "-1", "--format=%H", "origin/main", "--", "GOREVLER.md")
    if g != son_gorev:
        print("YENI_NOT", git("log", "-1", "--format=%h %s", g), flush=True)
    elif m != son_main:
        print("YENI_COMMIT", git("log", "-1", "--format=%h %s", "origin/main"), flush=True)
    son_main, son_gorev = m, g
