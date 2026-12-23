"""B10 Kardan Adam Neden Titriyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("usu", .45, [("s01", .15), ("s02", .30)]),
    ("atki", .35, [("s03", .55), ("s04", .25)]),
    ("batt", .85, [("s05", .45)]),
    ("tepe", .40, [("s06", .55)]),
    ("yap", .35, [("s07", 1.15)]),
    ("isin", .35, [("s08", .30), ("s09", .55)]),
    ("dongu", .45, [("s01'", .60)]),
])
TOPLAM, by = B.toplam, B.by


def kardan_(c, t, T, x, y, b=1.0, titre=1.0, atki=0.0, batt=0.0, bak=(0, 0), duygu="uzgun", pembe=0.0, agiz=None, sapka=True, kasa=.6):
    x += 7 * titre * sin(t * 44)
    yer_golge(c, x, y + 6, 170 * b)
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    c.rotate(.012 * titre * sin(t * 39))
    e.kardan(k=1.4 * max(1, b)).koy(c)
    if batt:
        for i in range(3):
            g = _bat(i)
            g.koy(c, 0, -96 - i * 92, .04 * (-1) ** i, ara(1.6, 1, batt), batt)
    if atki:
        d.esya("atki", k=1.8).koy(c, 0, -384, .03, ara(1.7, .92, atki), atki * 1.15)
    if sapka:
        d.esya("sapka", k=1.6).koy(c, 6, -556, .06, 1.0)
    yuz(c, 0, -466, 1.0, B.ses("kardan", T) if agiz is None else agiz, bak, kirp(t, .9), duygu, "#ffffff", ara=36, q=17, yanak="#f49a9a" if pembe > .3 else None, asagi=52, g=44)
    e.havuc(k=1.5).koy(c, 0, -446, .1, .75)
    if pembe:
        for s in (-1, 1):
            elips(c, s * 62, -430, 20, 14)
            c.set_source_rgba(*renk("#f2878c", .75 * pembe))
            c.fill()
    c.restore()


def _bat(i):
    @e.P(420, 190, 210, 95)
    def f(c, i):
        yol(c, [(-190, -60), (190, -60), (200, 60), (0, 84), (-200, 60)])
        boya(c, ("#d8655a", "#e8a93c", "#5fb3b4")[i])
        for x in range(-150, 180, 60):
            elips(c, x, 0, 13, 13)
            boya(c, "#fdf6e6")
    if i not in _ONB:
        _ONB[i] = f(i)
    return _ONB[i]


_ONB = {}


def usu(c, t, D, T):
    s2 = by("s02")
    m.kar(c, t, 1.0 + .04 * gecis(t, 0, D))
    kardan_(c, t, T, 720, 1600, 1.15, bak=(-.3, 0))
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1720, b=.95, bak=(.8, -.3), duygu="saskin", kasa=.5))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=430, y=1760, bak=(.7, -.6))), (s2 - .1, dict(poz="sag", duygu="saskin", kasa=.7))], faz=1)
    baslik(c, t, "Kardan adam", "NEDEN ÜŞÜYOR?", b2=112)


def atki(c, t, D, T):
    s = by("s03")
    m.kar(c, t + 3, 1.10, 600, 1150)
    tak = yay(t - s - .5, 10, 7)
    kardan_(c, t, T, 640, 1660, 1.3, titre=1, atki=tak, bak=(-.6, .2))
    if tak <= 0:
        d.esya("atki", k=1.8).koy(c, 350 + 20 * sin(t * 6), 1330, -.2, 1.1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1740, poz="sag", bak=(.8, -.5))), (s + .6, dict(poz="bel")), (by("s04") + .2, dict(poz="sasir", kasa=.7, duygu="saskin"))])


def batt(c, t, D, T):
    s = by("s05")
    m.kar(c, t + 6, 1.0)
    kardan_(c, t, T, 620, 1640, 1.35, titre=1.1, atki=1, batt=yay(t - .1, 9, 6) + .001, bak=(.1, 0))
    toz(c, t - .3, 620, 1640, 260)
    oyna(B, c, t, T, "mavi", [(0, dict(x=220, y=1760, poz="yukari", bak=(.7, -.7))), (s - .1, dict(poz="kork", duygu="uzgun", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=960, y=1780, b=.9, bak=(-.7, -.5), poz="bel", kasa=.4))])


def cocuklar(c, t, x, y, b):
    """Karşı tepede kayan oyuncular."""
    for i, (kim, dx) in enumerate((("koyun", 0), ("defne", 190), ("tavuk", 360))):
        z = 40 * abs(sin(t * 6 + i))
        c.save()
        c.translate(x + dx * b * 2.2, y - z * b)
        if kim == "defne":
            defne(c, 0, 0, b, kol1=(2.4 + .3 * sin(t * 12), .2), kol2=(-2.4, -.2), agiz=.5)
        else:
            hayvan(c, kim, 0, 0, b * 1.1, agiz=.4)
        c.restore()
    v = (t * .8) % 1
    elips(c, x + 400 * b * v, y - 260 * b - 220 * b * sin(pi * v), 22 * b * 1.6, 22 * b * 1.6)
    boya(c, "#ffffff")


def tepe(c, t, D, T):
    s = by("s06")
    m.kar(c, t + 9, 1.0)
    d.tepe(5, "#e6edf8", w=1500, dalga=30, boyali=.04).koy(c, 760, 1090)
    cocuklar(c, t, 470, 1140, .42)
    d.tepe(12, "#f4f7fc", dalga=22, boyali=.04).koy(c, 540, 1360)
    kardan_(c, t, T, 330, 1700, 1.25, titre=.8, atki=1, batt=1, bak=(.9, -.8))
    oyna(B, c, t, T, "pitir", [(0, dict(x=760, y=1760, bak=(-.6, -.4))), (s - .1, dict(poz="yukari", bak=(.2, -.8), kasa=.5))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=980, y=1800, b=.9, bak=(-.6, -.4))), (s + .3, dict(bak=(-.4, -.9)))], faz=1)


def yap(c, t, D, T):
    s = by("s07")
    P = s + 1.0
    m.kar(c, t + 12, 1.0)
    kardan_(c, t, T, 330, 1640, 1.2, titre=.6 * (1 - gecis(t, P + .6, P + 1)), atki=1, bak=(.9, .3), duygu="uzgun" if t < P + .7 else "gul")
    # küçük kardan adam: toplar üst üste
    for i, (dy, q) in enumerate(((-66, 88), (-168, 62), (-250, 52))):
        v = sinir((t - P - .22 * i) / .25)
        if v > 0:
            elips(c, 740, ara(500, 1690 + dy, v * v), q * (1 + .12 * (1 - v)), q)
            boya(c, "#ffffff")
            c.set_source_rgba(.55, .65, .85, .35)
            c.set_line_width(4)
            elips(c, 740, ara(500, 1690 + dy, v * v), q, q)
            c.stroke()
    if t > P + .75:
        yuz(c, 740, 1432, .62, 0, (-.8, -.2), 0, "gul", "#ffffff", ara=30, q=15, asagi=44, g=36)
        e.havuc().koy(c, 740, 1446, .1, .5 * yay(t - P - .75, 10, 7))
    oyna(B, c, t, T, "pitir", [(0, dict(x=560, y=1800, b=.9, poz="yukari", bak=(-.4, -.5))), (P, dict(poz="sag"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=950, y=1790, b=.95, bak=(-.6, -.3))), (P, dict(poz="tasi", bak=(-.5, -.8)))], faz=1)


def isin(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    m.kar(c, t + 15, 1.0)
    zp = 40 * abs(sin(t * 8))
    kardan_(c, t, T, 330, 1640 - zp, 1.2, titre=0, atki=1, bak=(.8, 0), duygu="gul", pembe=gecis(t, .1, .5), kasa=0)
    kardan_(c, t + 1, T, 700, 1690 - 30 * abs(sin(t * 8 + 1)), .62, titre=0, bak=(-.8, -.2), duygu="gul", pembe=.6, agiz=.4, sapka=False, kasa=0)
    v = (t * 1.1) % 1
    elips(c, ara(430, 640, v), 1250 - 160 * sin(pi * v), 34, 34)
    boya(c, "#ffffff")
    konfeti(c, t - .15, 540, 1250, 20, .9, ("#ffffff", "#ffd23f", "#e8505b"))
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1780, poz="sevin", bak=(-.5, -.4))), (s9 - .25, dict(poz="tut", duygu="saskin", kasa=.9, titre=5, bak=(0, .2)))], faz=1)
    if t > s9 - .3:  # Mavi buz tuttu
        c.set_source_rgba(.7, .88, 1, .32)
        elips(c, 930, 1610, 180, 200)
        c.fill()


def dongu(c, t, D, T):
    s = by("s01'")
    m.kar(c, t + 18, 1.0 + .10 * gecis(t, .2, D), 580, 1000)
    with kam(c, 1.0 + .10 * gecis(t, .2, D), 580, 1000):
        kardan_(c, t, T, 330, 1640, 1.2, titre=0, atki=1, bak=(.8, .3), duygu="saskin", pembe=1, agiz=0)
        kardan_(c, t, T, 700, 1690, .75, titre=1.2 * gecis(t, s - .3, s), bak=(ara(0, .8, gecis(t, s, s + .3)), -.6), duygu="uzgun" if t > s - .3 else "gul", sapka=False)
        oyna(B, c, t, T, "mavi", [(0, dict(x=960, y=1790, bak=(-.8, -.1))), (s + .1, dict(poz="sasir", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(usu=usu, atki=atki, batt=batt, tepe=tepe, yap=yap, isin=isin, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"tepe", "isin"})
