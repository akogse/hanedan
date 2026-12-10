"""Tek tablo harita videosu -> oyuna hazır döngü + hareket maskesi.
kullanım: python3 araclar/tablo_video.py video.mp4 NO   (NO: istem paketindeki numara, ör. 04)
Çıktı: canli/tablo_<harita>.mp4 (son 1 sn ilk saniyeye karışır: atlamasız döngü), canli/tablo_<harita>_maske.png
Ölçer: resme kayma (kamera oynamış mı), hareketli alan; sorun varsa durur."""
import sys, subprocess, os, json, numpy as np, cv2
NO = {"01":"stage1_tam","02":"stage2_tam","03":"stage3_tam","04":"stage4_tam","05":"stage5_tam","06":"stage6_tam","07":"stage7_tam","08":"stage8_tam",
"09":"stage1_donus","10":"stage2_donus","11":"stage3_donus","12":"stage4_donus","13":"stage5_donus","14":"stage6_donus","15":"stage7_donus","16":"stage8_donus",
"17":"stage9_tam","18":"stage10_tam","19":"stage11_tam","20":"stage12_tam","21":"stage13_tam","22":"stage14_tam","23":"stage15_tam","24":"stage16_tam",
"25":"stage9_donus","26":"stage10_donus","27":"stage11_donus","28":"stage12_donus","29":"stage13_donus","30":"stage14_donus","31":"stage15_donus","32":"stage16_donus",
"33":"stage99_tam","34":"kizilay_tam"}
vid, no = sys.argv[1], sys.argv[2]
ad = NO[no]; R = os.path.dirname(os.path.abspath(__file__)) + "/.."
ref = cv2.imread(f"{R}/assets/tablo_{ad}.webp")
if ref is None: sys.exit(f"tablo_{ad} yok: bu harita henüz tek tablo değil")
c = cv2.VideoCapture(vid); fps = c.get(5) or 24; F = []
while True:
    ok, im = c.read()
    if not ok: break
    F.append(im)
if len(F) < fps * 3: sys.exit("video çok kısa")
g = lambda x: cv2.cvtColor(cv2.resize(x, (768, 512)), cv2.COLOR_BGR2GRAY).astype(np.float32)
kayma = max(abs(v) for v in cv2.phaseCorrelate(g(ref), g(F[0]))[0] + cv2.phaseCorrelate(g(F[0]), g(F[-1]))[0])
st = np.std(np.array([g(x) for x in F[::3]]), 0)
alan = (st > 3).mean() * 100
print(f"{no} {ad}: {len(F)} kare, kayma {kayma:.2f} px, hareketli alan %{alan:.1f}")
if kayma > 1.5: sys.exit("KAMERA/RESİM KAYMIŞ: kullanma")
if alan < 8: sys.exit("HAREKET ÇOK AZ: kullanma")
# döngü: ilk X saniye atılır, son X saniye atılan başa doğru yumuşakça karışır -> son kare ilk kareye birebir bağlanır
X = int(round(fps)); n = len(F); H, W = F[0].shape[:2]
out = f"{R}/canli/tablo_{ad}.mp4"
p = subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-",
    "-an","-c:v","libx264","-preset","veryfast","-crf","25","-pix_fmt","yuv420p","-profile:v","high","-movflags","+faststart",out], stdin=subprocess.PIPE)
for i in range(X, n):
    k = i - (n - X)
    if k >= 0:
        w = (k + 1) / (X + 1)
        fr = cv2.addWeighted(F[i], 1 - w, F[k], w, 0)
    else: fr = F[i]
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
r = subprocess.run([sys.executable, f"{R}/araclar/tablo_maske.py", out, f"{R}/canli/tablo_{ad}_maske.png"], check=True, capture_output=True, text=True).stdout
print(r.strip()); hiz = float(r.rsplit("%", 1)[1])
if hiz < 1.5:
    os.remove(out); os.remove(f"{R}/canli/tablo_{ad}_maske.png")
    sys.exit("GERÇEK AKIŞ YOK: video yalnız yüzüyor/dalgalanıyor (su, ateş, bulut akmıyor): kullanma")
print("tamam", out, os.path.getsize(out)//1024, "KB")
