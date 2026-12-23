"""B32 Koyun Neden Gıdaklıyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("karis", .30, [("s01", .15), ("s02", .15), ("s03", .15), ("s04", .35)]),
    ("tren", .75, [("s05", .15), ("s06", .20), ("s07", .45)]),
    ("serce", .55, [("s08", .85), ("s09", .50)]),
    ("dongu", .40, [("s10", .15), ("s11", .65)]),
])
TOPLAM, by = B.toplam, B.by


def balon_(c, t, x, y, ad, b=1.0, yon=1, sal=0.0):
    """Resimli konuşma balonu: içinde sesin gerçek sahibi."""
    r = dict(koyun="#5cab4a", tavuk="#e8505b", tren="#4c79b4", kus="#f2943c")[ad]
    c.save()
    c.translate(x, y + 8 * sin(t * 3 + x))
    c.rotate(sal)
    c.scale(b, b)

    def sekil(c, q):
        yol(c, [(yon * -30, 100), (yon * -110, 190), (yon * 40, 110)], False)
        c.new_sub_path()
        c.save()
        c.scale(1.28, 1)
        c.arc(0, 0, 122 + q, 0, 7)
        c.restore()
    c.set_source_rgba(.2, .15, .3, .2)
    c.translate(5, 9)
    sekil(c, 6)
    c.fill()
    c.translate(-5, -9)
    sekil(c, 12)
    c.set_source_rgba(*renk(r))
    c.fill()
    c.save()
    c.scale(1.28, 1)
    c.arc(0, 0, 118, 0, 7)
    c.restore()
    c.set_source_rgba(*renk("#fffdf5"))
    c.fill()
    if ad in ("koyun", "tavuk"):
        hayvan(c, ad, 0, 92, .52 if ad == "koyun" else .60, k=1.2)
    elif ad == "tren":
        d.tren(k=1.2).koy(c, -70, 40, 0, .85) if False else None
        c.save()
        c.rectangle(-140, -100, 280, 200)
        c.clip()
        d.tren(k=1.8).koy(c, -150, 50, 0, 1.15)
        c.restore()
    else:
        e.serce(k=1.2).koy(c, 0, 70, 0, .85)
        yuz(c, -9, -9, .4, 0, (0, 0), 0, "gul", "#a8a3ad", ara=24, q=14, yanak=None, asagi=30, g=26)
    c.restore()


def karis(c, t, D, T):
    s1, s2, s3, s4 = (by(f"s0{i}") for i in range(1, 5))
    m.ciftlik(c, t, 1.0 + .03 * gecis(t, 0, D))
    hayv(B, c, t, T, "koyun", [(0, dict(x=300, y=1420, b=1.35, bak=(.2, .3)))])
    hayv(B, c, t, T, "tavuk", [(0, dict(x=790, y=1420, b=1.35, bak=(-.2, .3)))], faz=1)
    balon_(c, t, 390, 790, "tavuk", yay(t - s1 + .1, 10, 7) + .001)
    if t > s3 - .15:
        balon_(c, t, 800, 790, "koyun", yay(t - s3 + .1, 10, 7) + .001)
    oyna(B, c, t, T, "pitir", [(0, dict(x=240, y=1840, b=.82, bak=(.2, -.9))), (s1 + .4, dict(poz="sasir", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1850, b=.92, bak=(-.2, -.9))), (s3 + .3, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    baslik(c, t, "Koyun neden", "GIDAKLADI?", y=260)


def tren_(c, t, D, T):
    s5, s6, s7 = by("s05"), by("s06"), by("s07")
    m.ciftlik(c, t + 5, 1.05, 540, 1000)
    x = ara(-300, 520, 1 - (1 - sinir(t / .7)) ** 2)
    for i in range(-2, 16):
        kutu(c, i * 84, 1384, 46, 24, 4)
        boya(c, "#8a5a34")
    cizgi(c, [(-300, 1386), (540, 1386), (1400, 1386)], 8, "#6d7480")
    tren(B, c, t, T, x, 1384, 1.6, duygu="saskin")
    balon_(c, t, x + 230, 940, "kus", yay(t - s5 + .1, 10, 7) + .001)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1830, b=.85, bak=(.4, -.9), duygu="saskin")), (s6 - .1, dict(poz="sevin", duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=720, y=1840, b=.95, bak=(-.1, -.8))), (s7 - .1, dict(poz="yukari", bak=(.1, -1), kasa=.6))], faz=1)


def serce(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    m.boyama(c, t, 1.0)
    D1 = B.son("s08") + .15
    q = yumusak(sinir((t - D1) / .5))
    cizgi(c, [(-20, 560), (540, 620), (1100, 560)], 8, "#fdf6e6")
    hayv(B, c, t, T, "koyun", [(0, dict(x=280, y=1470, b=1.3, bak=(.4, -.6))), (s9 - .1, dict(bak=(0, 0), zip=22))])
    hayv(B, c, t, T, "tavuk", [(0, dict(x=800, y=1470, b=1.3, bak=(-.4, -.6))), (s9 + .5, dict(zip=22))], faz=1)
    kv = 130 * sin(pi * q)
    balon_(c, t, ara(300, 780, q), 860 - kv, "tavuk", .95)
    balon_(c, t, ara(780, 300, q), 860 + kv, "koyun", .95)
    sx, sy = 540 + 300 * sin(t * 1.6) * (1 - q), 560 - 10 * abs(sin(t * 6))
    e.serce(k=2).koy(c, 540, 600, 0, 1.25)
    yuz(c, 526, 484, .62, B.ses("serce", T), (0, .5), kirp(t, .8), "gul", "#a8a3ad", ara=24, q=14, yanak=None, asagi=30, g=26)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1860, b=.82, bak=(.3, -1), poz="bel")), (D1, dict(poz="tasi"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1870, b=.92, bak=(-.3, -1))), (D1, dict(poz="tasi"))], faz=1)


def dongu(c, t, D, T):
    s, s2 = by("s10"), by("s11")
    m.ciftlik(c, t + 11, 1.0)
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1740, b=1.4)), (B.son("s10"), dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    balon_(c, t, 700, 830, "tren", yay(t - s + .1, 10, 7) + .001)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1720, bak=(.8, -.1))), (s2 - .1, dict(poz="sasir", duygu="saskin", kasa=.9))])


ISLER = dict(karis=karis, tren=tren_, serce=serce, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"serce"})
