"""Bölümlerin ortak sahne araçları: replik zamanlaması, ağız, kamera, yer gölgesi, sahne geçişi (B02'den beri)."""
import json
import math
from contextlib import contextmanager
from pathlib import Path

import cairocffi as cairo

from kagit import H, W, sinir, yumusak

FPS = 24
KALDIR = -40  # Shorts arayüzü alt şeridi kapattığı için sahneler yukarı alınır


class Bolum:
    """plan: [(sahne adı, önce sn, [(replik ya da None, sonraki boşluk sn)])]. "s01'" = s01'in ikinci kullanımı."""

    def __init__(self, dosya, plan, hiz=1.12):
        self.klasor, self.hiz = Path(dosya).parent, hiz
        olc = json.loads((self.klasor / "olcum.json").read_text())
        self.olc, self.bas, self.sahneler = {}, {}, []
        t = 0.0
        for ad, on, rep in plan:
            a = t
            t += on
            for r, bos in rep:
                if r:
                    o = olc[r.rstrip("'")]
                    self.olc[r] = dict(o, sure=o["sure"] / hiz, dosya=r.rstrip("'"))
                    self.bas[r] = t
                    t += self.olc[r]["sure"]
                t += bos
            t = math.ceil(t * FPS) / FPS
            self.sahneler.append((ad, a, t))
        self.toplam = t

    def by(self, r):
        """Repliğin, bulunduğu sahne içindeki başlangıcı."""
        return next(self.bas[r] - a for _, a, z in self.sahneler if a <= self.bas[r] < z)

    def son(self, r):
        return self.by(r) + self.olc[r]["sure"]

    def ses(self, kim, T):
        """Ses zarfından ağız açıklığı (0..1), 3 kareye yumuşatılmış."""
        for r, o in self.olc.items():
            z = o["zarf"]
            i = (T - self.bas[r]) * FPS * self.hiz
            if o["kim"] == kim and -1 <= i < len(z) + 1:
                v = sum(z[int(i) + k] * w for k, w in ((-1, .2), (0, .5), (1, .3)) if 0 <= int(i) + k < len(z))
                return sinir((v / (max(z) * .75)) ** .75) if v > max(z) * .05 else 0
        return 0

    def ciz(self, c, T, isler, kaydir=()):
        """isler: ad -> f(c, t, D, T). kaydir: kağıt sayfa gibi yandan gelen sahneler."""
        c.save()
        c.translate(0, KALDIR)
        i = next((i for i, (_, a, z) in enumerate(self.sahneler) if a <= T < z), len(self.sahneler) - 1)
        ad, a, z = self.sahneler[i]
        t = T - a
        if ad in kaydir and t < .30:
            on, oa, oz = self.sahneler[i - 1]
            isler[on](c, oz - oa - .001, oz - oa, oz - .001)
            x = W * (1 - yumusak(t / .30))
            g = cairo.LinearGradient(x - 70, 0, x, 0)
            g.add_color_stop_rgba(0, .1, .05, .05, 0)
            g.add_color_stop_rgba(1, .1, .05, .05, .45)
            c.set_source(g)
            c.rectangle(x - 70, 0, 70, H + 200)
            c.fill()
            c.rectangle(x, 0, W, H + 200)
            c.clip()
            c.translate(x, 0)
        isler[ad](c, t, z - a, T)
        c.restore()


def kirp(t, f=0.0, ara_=2.9):
    x = (t + f) % ara_
    return math.sin(math.pi * x / .2) if x < .2 else 0


def zipla(t, a, n=2, sure=.36, boy=60):
    """a anından başlayarak n kez zıplama yüksekliği."""
    u = (t - a) / sure
    return boy * abs(math.sin(math.pi * u)) if 0 < u < n else 0


@contextmanager
def kam(c, z=1.0, x=W / 2, y=H / 2, p=1.0, r=0.0):
    """x,y: bakılan nokta; p: paralaks (0 = sabit arka plan)."""
    c.save()
    c.translate(W / 2, H / 2)
    c.rotate(r)
    q = 1 + (z - 1) * p
    c.scale(q, q)
    c.translate(-W / 2 - (x - W / 2) * p, -H / 2 - (y - H / 2) * p)
    yield
    c.restore()


def yer_golge(c, x, y, rx, ry=None, al=.28):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry or rx * .2)
    g = cairo.RadialGradient(0, 0, .1, 0, 0, 1)
    g.add_color_stop_rgba(0, .1, .06, .1, al)
    g.add_color_stop_rgba(1, .1, .06, .1, 0)
    c.set_source(g)
    c.arc(0, 0, 1, 0, 7)
    c.fill()
    c.restore()


def siluet(c, cizen, r=(.20, .17, .32), al=.8):
    """cizen(c)'in çizdiği her şeyi tek renk gölgeye çevirir."""
    c.push_group()
    cizen(c)
    p = c.pop_group()
    c.set_source_rgba(*r, al)
    c.mask(p)
