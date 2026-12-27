"""python motor/render.py bolumler/b01 kare 0 40 80      -> cikti/kare_*.jpg
python motor/render.py bolumler/b01 parca 2 10         -> cikti/p02.mp4 (10 parçanın 2'ncisi, sessiz)
python motor/render.py bolumler/b01 sure               -> toplam süre"""
import importlib.util
import subprocess
import sys
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from kagit import H, S, W, KAGIT  # noqa: E402

FPS = 24
KAYDIR = 190  # sahne yukarı alınır: YouTube başlığı ve düğmeleri ekranın alt %15'ini kaplar
OW, OH = int(W * S), int(H * S)
b = Path(sys.argv[1])
sp = importlib.util.spec_from_file_location("sahneler", b / "sahneler.py")
m = importlib.util.module_from_spec(sp)
sp.loader.exec_module(m)
N = int(round(m.TOPLAM * FPS))
CIK = Path("cikti")
CIK.mkdir(exist_ok=True)

# ekranda sabit ışık: köşeler hafif koyu, sol üst hafif aydınlık
yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32)
d = ((xx / OW - .5) / .75) ** 2 + ((yy / OH - .47) / .78) ** 2
ISIK = np.clip(1.035 - .20 * d ** 1.6 + .03 * (1 - xx / OW - yy / OH), 0, 1.06)
ISIK = cv2.merge([np.clip(ISIK * 128, 0, 255).astype(np.uint8)] * 3)


def kare(i):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, OW, OH)
    c = cairo.Context(s)
    c.scale(S, S)
    c.translate(0, -KAYDIR)
    m.ciz(c, i / FPS)
    a = np.frombuffer(s.get_data(), np.uint8).reshape(OH, OW, 4)
    dolu = np.flatnonzero(a[..., 3].min(1) > 64)[-1] + 1  # en alttaki çizili satır; tahta ek yerleri yarı saydam olabilir
    a = a[..., :3]
    if dolu < OH * .9:
        print("UYARI altta geniş boşluk", b, i, dolu, flush=True)
    y = dolu - 40  # kaydırınca altta kalan çizilmemiş ince şerit yerine zemin aynalanır
    a = cv2.copyMakeBorder(a[:y], 0, OH - y, 0, 0, cv2.BORDER_REFLECT)
    return cv2.multiply(a, ISIK, scale=1 / 128)


if __name__ == "__main__":
    is_ = sys.argv[2]
    if is_ == "sure":
        print(m.TOPLAM)
    elif is_ == "kare":
        for i in sys.argv[3:]:
            cv2.imwrite(str(CIK / f"kare_{int(i):04d}.jpg"), cv2.resize(kare(int(i)), None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA))
    else:
        p, n = int(sys.argv[3]), int(sys.argv[4])
        a, z = N * p // n, N * (p + 1) // n
        f = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(CIK / f"p{p:02d}.mp4")], stdin=subprocess.PIPE)
        for i in range(a, z):
            f.stdin.write(kare(i).tobytes())
        f.stdin.close()
        sys.exit(f.wait())
