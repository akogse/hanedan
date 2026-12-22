"""N176: ses ve video sikistirma olcumu (Actions, ffmpeg). Ses: mp3 -> AAC (m4a) 64/96 kbps ve Opus (ogg) 48/64 kbps; ölçü: boyut, süre farkı, birleşik LUFS (EBU R128) ve gerçek tepe (dBTP) farkı.
Video: mp4 -> x264 crf 22/26/30 (aynı çözünürlük/kare hızı); ölçü: boyut, süre, SSIM ve PSNR (ffmpeg). Çıktı: cikti/medya.md"""
import glob, json, os, re, subprocess, sys, tempfile
def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)
def sure(f):
    return float(sh('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout.strip() or 0)
def lufs(f):
    r = sh('ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-').stderr
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', r); p = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)
    return (float(i[-1]) if i else None, float(p[-1]) if p else None)
tmp = tempfile.mkdtemp(); os.makedirs('cikti', exist_ok=True); o = ['# Ses ve video sıkıştırma ölçümü', '']
mp3 = sorted(glob.glob('www/ses/*.mp3')); toplam = sum(map(os.path.getsize, mp3))
o += ['## Ses (%d mp3, %.1f MB)' % (len(mp3), toplam / 1048576), '', '| ayar | toplam MB | orana | en kötü LUFS farkı (dB) | en kötü tepe farkı (dB) | en kötü süre farkı (ms) |', '|---|---|---|---|---|---|']
ORN = mp3[::max(1, len(mp3) // 40)]  # LUFS için 40 örnek (hepsini kodlar, ölçümü örneklerde yapar)
AYAR = {'aac64': ('m4a', ['-c:a', 'aac', '-b:a', '64k']), 'aac96': ('m4a', ['-c:a', 'aac', '-b:a', '96k']), 'opus48': ('ogg', ['-c:a', 'libopus', '-b:a', '48k']), 'opus64': ('ogg', ['-c:a', 'libopus', '-b:a', '64k'])}
ref = {f: (lufs(f), sure(f)) for f in ORN}
for ad, (uz, arg) in AYAR.items():
    sz = 0; dl = dp = ds = 0
    for f in mp3:
        c = os.path.join(tmp, ad + '_' + os.path.basename(f)[:-4] + '.' + uz)
        sh('ffmpeg', '-y', '-v', 'error', '-i', f, '-vn', *arg, c); sz += os.path.getsize(c)
        if f in ref:
            (l0, p0), s0 = ref[f]; l1, p1 = lufs(c); s1 = sure(c)
            if None not in (l0, l1): dl = max(dl, abs(l1 - l0))
            if None not in (p0, p1): dp = max(dp, abs(p1 - p0))
            ds = max(ds, abs(s1 - s0) * 1000)
    o.append('| %s | %.1f | %.2f | %.2f | %.2f | %.0f |' % (ad, sz / 1048576, sz / toplam, dl, dp, ds))
br = [sh('ffprobe', '-v', 'error', '-show_entries', 'format=bit_rate', '-of', 'csv=p=0', f).stdout.strip() for f in ORN[:8]]
o += ['', 'mp3 bit hızı örnekleri (bps): ' + ', '.join(br), '']
vid = sorted(set(glob.glob('www/**/*.mp4', recursive=True))); vt = sum(map(os.path.getsize, vid))
o += ['## Video (%d mp4, %.1f MB)' % (len(vid), vt / 1048576), '', '| ayar | toplam MB | orana | en düşük SSIM | en düşük PSNR (dB) | en kötü süre farkı (ms) |', '|---|---|---|---|---|---|']
for crf in (22, 26, 30):
    sz = 0; ms = 1.0; mp = 99.0; ds = 0
    for f in vid:
        c = os.path.join(tmp, 'v%d_%s' % (crf, os.path.basename(f)))
        sh('ffmpeg', '-y', '-v', 'error', '-i', f, '-c:v', 'libx264', '-preset', 'slow', '-crf', str(crf), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', c)
        sz += os.path.getsize(c)
        r = sh('ffmpeg', '-hide_banner', '-i', c, '-i', f, '-lavfi', '[0:v][1:v]ssim;[0:v][1:v]psnr', '-f', 'null', '-').stderr
        s = re.findall(r'SSIM.*All:([\d.]+)', r); p = re.findall(r'PSNR.*average:([\d.inf]+)', r)
        if s: ms = min(ms, float(s[-1]))
        if p and p[-1] != 'inf': mp = min(mp, float(p[-1]))
        ds = max(ds, abs(sure(c) - sure(f)) * 1000)
    o.append('| crf%d | %.1f | %.2f | %.4f | %.1f | %.0f |' % (crf, sz / 1048576, sz / vt, ms, mp, ds))
open('cikti/medya.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('\n'.join(o))
