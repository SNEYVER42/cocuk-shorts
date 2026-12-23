"""Kodla üretilen müzik, efekt ve replik karışımı -> cikti/ses.wav (telifsiz, dış kaynak yok). B02'den beri ortak."""
import subprocess
from pathlib import Path

import numpy as np

SR = 48000
rng = np.random.default_rng(3)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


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


def islik(m, s=.5):
    """Hafif titreşimli ıslık/flüt."""
    t, f = t_(s), hz(m)
    faz = 2 * np.pi * (f * t + .004 * f * np.sin(2 * np.pi * 5.5 * t) / 5.5)
    return (np.sin(faz) + .18 * np.sin(2 * faz)) * np.minimum(1, t / .04) * np.minimum(1, (s - t) / .08)


def akordeon(m, s=.3):
    t, f = t_(s), hz(m)
    x = sum(np.sin(2 * np.pi * f * k * t * d) / k for k in (1, 2, 3, 4) for d in (1, 1.004))
    return .5 * x * np.minimum(1, t / .03) * np.minimum(1, (s - t) / .06)


def boing(a=180, b=420, s=.4):
    t = t_(s)
    f = a + (b - a) * (t / s) + 40 * np.sin(2 * np.pi * 17 * t) * np.exp(-4 * t)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-5 * t)


def kagit(s=.16):
    """Kağıt katlama hışırtısı."""
    return hisir(s, 1800, 9000)


AK = {"C": (48, 60, 64, 67), "F": (41, 60, 65, 69), "G": (43, 59, 62, 67), "Am": (45, 60, 64, 69), "Dm": (50, 62, 65, 69), "Em": (40, 59, 64, 67), "D": (50, 62, 66, 69), "Bm": (47, 59, 62, 66), "A": (45, 61, 64, 69), "Bb": (46, 58, 62, 65), "Gm": (43, 58, 62, 67)}


class Miks:
    def __init__(self, bolum):
        self.b, self.n = bolum, int(bolum.toplam * SR)
        self.muz, self.efk, self.soz = (np.zeros(self.n) for _ in range(3))
        self.a = {ad: a for ad, a, _ in bolum.sahneler}

    def _koy(self, iz, x, t, g):
        i = int(t * SR)
        if 0 <= i < self.n:
            x = x[:self.n - i]
            iz[i:i + len(x)] += x * g

    def e(self, x, sahne, t, g=1.0):
        """Efekt: sahnenin t. saniyesinde."""
        self._koy(self.efk, x, self.a[sahne] + t, g)

    def muzik(self, bpm, yol, ezgi, ses=can, olcu=2, ton=0, g=.13):
        """yol: sahne -> akorlar. olcu: 2 = polka, 3 = vals. ezgi: MIDI ya da None (sus)."""
        v, vur = 0, 60 / bpm
        for ad, a, z in self.b.sahneler:
            for n in range(int((z - a - .05) / vur) + 1):
                t = a + n * vur
                ak = [m + ton for m in AK[yol[ad][(n // (olcu * 2)) % len(yol[ad])]]]
                if n % olcu == 0:
                    self._koy(self.muz, tuba(ak[0] if n % (2 * olcu) == 0 else ak[0] + 7), t, .5)
                else:
                    for m in ak[1:]:
                        self._koy(self.muz, tel(m), t, .18)
                m = ezgi[v % len(ezgi)]
                if m:
                    self._koy(self.muz, ses(m + ton), t, g)
                v += 1

    def sus(self, a, z, k=.12):
        """Müziği mutlak a..z saniyeleri arasında yumuşakça kısar."""
        t = np.arange(self.n) / SR
        self.muz *= 1 - (1 - k) * np.clip((t - a) / .05, 0, 1) * np.clip((z - t) / .15, 0, 1)

    def bitir(self):
        for r, o in self.b.olc.items():
            raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(self.b.klasor / "ses" / f"{o['dosya']}.flac"), "-af", f"rubberband=tempo={self.b.hiz}", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
            x = np.frombuffer(raw, np.float32).astype(np.float64)
            e = np.sqrt(np.convolve(x ** 2, np.ones(4800) / 4800, "same"))
            x = x * (.16 / np.sqrt(np.mean(x[e > e.max() * .15] ** 2)))
            k = int(.008 * SR)
            x[:k] *= np.linspace(0, 1, k)
            x[-k:] *= np.linspace(1, 0, k)
            self._koy(self.soz, np.tanh(x * 1.25) / 1.25, self.b.bas[r], 1)
        rms = lambda x: np.sqrt(np.mean(x ** 2))
        dol = rms(self.soz[np.abs(self.soz) > .01])
        muz, efk = self.muz * dol * 10 ** (-10 / 20) / rms(self.muz), self.efk * .20
        e = np.convolve(np.abs(self.soz), np.ones(7200) / 7200, "same")
        kis = 1 - .55 * np.clip(e / .05, 0, 1)  # replik varken müzik ve efekt kısılır
        x = self.soz + muz * kis + efk * (.55 + .45 * kis)
        x *= .9 / np.abs(x).max()
        Path("cikti").mkdir(exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", str(SR), "-ac", "2", "cikti/ses.wav"], input=x.tobytes(), check=True)


def horul(s=1.0):
    t = t_(s)
    return suz(rng.normal(0, 1, len(t)), 70, 420) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 26 * t))) * np.sin(np.pi * t / s) ** .8 * 2.2


def plip(f=900):
    t = t_(.14)
    return np.sin(2 * np.pi * (f * t + 2600 * t * t)) * np.exp(-26 * t)


STIL = dict(  # bpm, akorlar, ezgi, çalgı, ölçü, ezgi yüksekliği
    vals=(164, ("C", "Am", "F", "G"), (79, None, 76, 77, None, 74, 76, None, 72, 74, None, None), can, 3, .13),
    polka=(136, ("G", "D", "C", "G"), (79, 78, 79, None, 74, None, 76, 78, 79, None, 83, None, 81, 78, 74, None), akordeon, 2, .055),
    sinsi=(122, ("Am", "Dm", "Am", "E"), (69, None, 71, None, 72, 71, 69, None, 74, None, 72, None, 71, None, 68, None), islik, 2, .10),
    ninni=(96, ("F", "C", "Dm", "C"), (77, None, 76, 72, None, 74, 77, None, 76, 74, 72, None), can, 3, .12),
    kosu=(150, ("D", "A", "Bm", "G"), (78, 81, 78, 74, 76, 78, 76, None, 74, 78, 81, 83, 81, 78, 76, None), islik, 2, .09),
    deniz=(108, ("C", "Em", "F", "G"), (84, None, 79, None, 83, 79, 76, None, 77, None, 81, None, 79, None, 74, None), can, 2, .12),
    mars=(120, ("F", "Bb", "C", "F"), (77, 77, 81, None, 82, 81, 79, None, 84, 82, 81, 79, 77, None, 72, None), akordeon, 2, .055),
    kis=(112, ("C", "G", "Am", "F"), (88, None, 86, 84, 83, None, 84, 86, 81, None, 83, 84, 79, None, None, None), can, 2, .10),
    caz=(126, ("Gm", "C", "F", "Bb"), (74, None, 77, 79, None, 82, None, 81, 79, None, 77, None, 74, 72, None, None), islik, 2, .09),
)
AK["E"] = (40, 59, 64, 68)
EF = dict(gum=lambda: gum(.5, 72), pat=lambda: gum(.3, 105), tik=lambda: tik(480), boing=lambda: boing(), hop=lambda: boing(280, 640, .24), kagit=lambda: kagit(.16), hisir=lambda: hisir(.45),
          ruzgar=lambda: hisir(1.2, 250, 2200), yukari=lambda: kayan(400, 1200, .5) * .5, asagi=lambda: kayan(1100, 320, .55) * .5, can=lambda: can(88) * .4, pir=lambda: sum((np.pad(can(n, .7), (int(i * .06 * SR), int((5 - i) * .06 * SR))) for i, n in enumerate((79, 83, 86, 91, 95, 98)))) * .3,
          horul=lambda: horul(), plip=lambda: plip() * .6, cuf=lambda: hisir(.22, 300, 3000), alkis=lambda: sum(np.pad(hisir(.05, 900, 5000), (int(i * .083 * SR), int((13 - i) * .083 * SR))) for i in range(14)) * .8)


def kur(bolum, stil, efekt, ton=0):
    """Bölümün bütün sesi: hazır müzik stili + [(sahne, sn, efekt adı, şiddet)]."""
    mk = Miks(bolum)
    bpm, ak, ezgi, calgi, olcu, g = STIL[stil]
    i = {ad: n for n, (ad, _, _) in enumerate(bolum.sahneler)}
    mk.muzik(bpm, {ad: ak[n % 2 * 2:] + ak[:n % 2 * 2] for ad, n in i.items()}, ezgi, calgi, olcu, ton, g)
    for sahne, t, ad, g in efekt:
        for tt in (t if isinstance(t, (list, tuple)) else (t,)):
            mk.e(EF[ad](), sahne, tt, g)
    mk.bitir()
