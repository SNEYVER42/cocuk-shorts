"""Replik + kodla üretilen müzik ve efektler -> cikti/ses.wav (telifsiz, dış kaynak yok)."""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from sahneler import BAS, HIZ, OLC, SAHNELER, TOPLAM  # noqa: E402

SR = 48000
N = int(TOPLAM * SR)
rng = np.random.default_rng(3)
A = {ad: a for ad, a, _ in SAHNELER}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def koy(iz, x, t, g=1.0):
    i = int(t * SR)
    if i < 0 or i >= N:
        return
    x = x[:N - i]
    iz[i:i + len(x)] += x * g


def t_(s):
    return np.arange(int(s * SR)) / SR


def tel(m, s=.55):
    """Pizzicato tel."""
    t, f = t_(s), hz(m)
    x = sum(np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5 + 3.2 * k)) / k ** 1.25 for k in range(1, 8))
    return x * np.minimum(1, t / .003)


def can(m, s=1.3):
    """Çocuk ksilofonu/çan."""
    t, f = t_(s), hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-3.6 * t) + .35 * np.sin(2 * np.pi * f * 3.0 * t) * np.exp(-9 * t) + .12 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-18 * t)) * np.minimum(1, t / .002)


def tuba(m, s=.34):
    t, f = t_(s), hz(m)
    z = np.minimum(1, t / .02) * np.exp(-5 * t) * np.minimum(1, (s - t) / .05)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .22 * np.sin(6 * np.pi * f * t)) * z


def suz(x, alt, ust):
    F = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(F * (1 / (1 + (alt / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / ust) ** 4)), len(x))


def hisir(s=.35, alt=700, ust=5000):
    t = t_(s)
    return suz(rng.normal(0, 1, len(t)), alt, ust) * np.sin(np.pi * t / s) ** 2


def gum(s=.45, f0=85):
    t = t_(s)
    return np.sin(2 * np.pi * (f0 * t - 40 * t * t)) * np.exp(-8 * t) + .25 * suz(rng.normal(0, 1, len(t)), 60, 400) * np.exp(-14 * t)


def kayan(a, b, s):
    t = t_(s)
    f = a + (b - a) * (t / s)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / s) ** .7


def tik(f=900):
    t = t_(.07)
    return np.sin(2 * np.pi * f * t) * np.exp(-70 * t) + .4 * rng.normal(0, 1, len(t)) * np.exp(-120 * t)


muz, efk, soz = (np.zeros(N) for _ in range(3))

# ---- müzik: 112 bpm, sahneye göre akor ve çalgı ----
B = 60 / 112
AK = {"C": (48, 60, 64, 67), "F": (41, 60, 65, 69), "G": (43, 59, 62, 67), "Am": (45, 60, 64, 69), "Dm": (50, 62, 65, 69), "Em": (40, 59, 64, 67)}
YOL = dict(pencere=("C", "F"), kapi=("C", "Am", "F", "G"), cam_arasi=("Am", "Em", "F", "G"), kitap=("C", "F"), ayak=("Dm", "G"), hapsu=("Am", "F", "G", "C"),
           acilis=("F", "C", "G", "C"), golge=("Am", "F", "C", "G"), sabah=("C", "F", "G", "C"))
EZGI = (76, 79, 81, 79, 76, 74, 72, 74, 76, 76, 79, 84, 81, 79, 76, 74)
v = 0
P = BAS["s08"] + 1.94 / HIZ
for ad, a, z in SAHNELER:
    sakin = ad in ("golge",)
    n = 0
    while a + n * B < z - .05:
        t = a + n * B
        ak = AK[YOL[ad][(n // 4) % len(YOL[ad])]]
        if n % 2 == 0:
            koy(muz, tuba(ak[0] if n % 4 == 0 else ak[0] + 7), t, .55 if not sakin else .3)
        else:
            for m in ak[1:]:
                koy(muz, tel(m), t, .20)
        if not (ad == "hapsu" and t < P - .05):
            koy(muz, can(EZGI[v % 16]), t, .13)
            if n % 4 == 3:
                koy(muz, can(EZGI[(v + 1) % 16] + (0 if sakin else 12)), t + B / 2, .06)
        if sakin and n % 1 == 0:
            koy(muz, tel(ak[1 + n % 3] + 12), t + B / 2, .12)
        v += 1
        n += 1
i0, i1 = int((P - .45) * SR), int((P + .75) * SR)
muz[i0:i1] *= .12  # hapşırıkta müzik susar

# ---- efektler (görüntüyle aynı anlarda) ----
koy(efk, tik(520), .10, .5)
koy(efk, tik(430), .34, .6)
koy(efk, can(88), .45, .16)
for ad in ("kapi", "cam_arasi", "golge", "sabah"):
    koy(efk, hisir(.32), A[ad] - .05, .30)
for k in range(1, 11):
    koy(efk, gum(), A["cam_arasi"] + k * 1.15 / 2, .34) if A["cam_arasi"] + k * .575 < A["kitap"] else None
koy(efk, hisir(.6, 500, 4000), A["kitap"], .55)
for k, m in enumerate((72, 76, 79, 84, 88)):
    koy(efk, can(m), A["kitap"] + .5 + k * .08, .17)
for k in range(6):
    koy(efk, gum(.3, 70), A["kitap"] + 1.0 + k * .42, .22) if A["kitap"] + 1 + k * .42 < A["ayak"] else None
for k in range(-1, 3):
    s = A["ayak"] - .35 + 1.25 * (k + .5)
    if A["ayak"] <= s < A["hapsu"]:
        koy(efk, gum(.6, 62), s, 1.0)
koy(efk, kayan(300, 900, 1.2), P - 1.3, .05)
koy(efk, hisir(.9, 300, 7000), P - .05, .8)
koy(efk, gum(.6, 75), P, .9)
for k in range(9):
    koy(efk, hisir(.16, 2500, 9000), P + .35 + k * .13, .12)
koy(efk, hisir(1.2, 250, 2500), A["acilis"], .25)
for k, m in enumerate((60, 64, 67, 72)):
    koy(efk, can(m), BAS["s10"] - .25 + k * .07, .15)
for k in range(6):
    koy(efk, can((84, 88, 91, 96, 91, 100)[k]), BAS["s13"] + .35 + k * .10, .13)
koy(efk, hisir(1.3, 250, 2500), A["sabah"] + .5, .22)
for k in range(9):
    koy(efk, gum(.3, 66), A["sabah"] + .9 + k * .683 / 1, .16) if .9 + k * .683 < TOPLAM - A["sabah"] - .4 else None
koy(efk, hisir(.5, 400, 3500), TOPLAM - .62, .22)
koy(efk, tik(430), TOPLAM - .10, .5)

# ---- replikler: her biri aynı yüksekliğe ----
for r, o in OLC.items():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(Path(__file__).parent / "ses" / f"{r}.flac"), "-af", f"rubberband=tempo={HIZ}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    e = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same"))
    x = x * (.16 / np.sqrt(np.mean(x[e > e.max() * .15] ** 2)))
    k = int(.008 * SR)
    x[:k] *= np.linspace(0, 1, k)
    x[-k:] *= np.linspace(1, 0, k)
    koy(soz, np.tanh(x * 1.25) / 1.25, BAS[r])

rms = lambda x: np.sqrt(np.mean(x ** 2))
dol = rms(soz[np.abs(soz) > .01])
muz *= dol * 10 ** (-15 / 20) / rms(muz)
efk *= .16
# replik varken müzik ve efekt kısılır
e = np.convolve(np.abs(soz), np.ones(7200) / 7200, "same")
kis = 1 - .5 * np.clip(e / .05, 0, 1)
x = soz + muz * kis + efk * (.55 + .45 * kis)
x *= .9 / np.abs(x).max()
Path("cikti").mkdir(exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), "-ac", "2", "cikti/ses.wav"], input=x.tobytes(), check=True)
print("replik/muzik dB:", round(20 * np.log10(dol / rms(muz)), 1))
