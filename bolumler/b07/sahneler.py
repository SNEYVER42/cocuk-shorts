"""B07 Sudan Korkan Kağıt Gemi"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kac", .45, [("s01", .10), ("s02", .15)]),
    ("konus", .30, [("s03", .15), ("s04", .30)]),
    ("damla", .85, [("s05", .45)]),
    ("yuzer", .95, [("s06", .25), ("s07", .30)]),
    ("tur", .95, [("s08", .65)]),
    ("dongu", .55, [("s09", .85)]),
])
TOPLAM, by = B.toplam, B.by


def su(c, t, y=1500, al=1.0):
    """Sokaktaki uzun su birikintisi."""
    c.save()
    c.translate(600, y)
    c.scale(1, .30)
    c.arc(0, 0, 520, 0, 7)
    c.restore()
    c.set_source_rgba(*renk("#6fb7dd", al))
    c.fill_preserve()
    c.set_line_width(10)
    c.set_source_rgba(1, 1, 1, .5 * al)
    c.stroke()
    for i in range(6):
        u = (t * .9 + i / 6) % 1
        elips(c, 240 + (i * 173) % 720, y - 70 + (i * 61) % 150, 14 + 70 * u, 4 + 18 * u)
        c.set_source_rgba(1, 1, 1, .6 * (1 - u) * al)
        c.set_line_width(5)
        c.stroke()


def gemi_(c, t, T, x, y, b=1.0, duygu="gul", bak=(0, 0), r=0.0, kasa=0, titre=0.0):
    c.save()
    c.translate(x + titre * sin(t * 40), y)
    c.rotate(r)
    c.scale(b, b)
    e.gemi(k=1.6).koy(c)
    yuz(c, 0, -34, .95, B.ses("gemi", T), bak, kirp(t, .5), duygu, "#fdfefe", ara=36, q=20, asagi=32, g=42)
    c.restore()


def semsiye(c, x, y, b=1.0, r=0.0):
    d.esya("semsiye", k=2).koy(c, x, y, r, b)


def kac(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kasaba(c, t, 1.0 + .03 * gecis(t, 0, D))
    c.set_source_rgba(.35, .45, .6, .25)
    c.paint()
    oyna(B, c, t, T, "pitir", [(0, dict(x=860, y=1640, poz="sasir", duygu="saskin", bak=(-.6, -.4), kasa=.5))])
    gx = ara(1250, 610, gecis(t, s2 - .3, s2 + .5))
    gemi_(c, t, T, gx, 1660 - 60 * abs(sin(t * 12)) * (t > s2 - .3 and t < s2 + .5), .95, "saskin", (-.6, -.3), .12 * sin(t * 12) * (t < s2 + .5), titre=3)
    semsiye(c, 390, 1180, 2.5 * yay(t - s1 - .3, 10, 7) + .001, .04 * sin(t * 2))
    oyna(B, c, t, T, "mavi", [(0, dict(x=300, y=1690, poz="yukari", bak=(.2, -1), duygu="saskin", kasa=.8)), (s2, dict(bak=(.8, -.1)))], faz=1)
    yagmur(c, t, int(46 * gecis(t, .05, .7)))
    baslik(c, t, "Kağıt gemi", "SUDAN KORKTU!")


def konus(c, t, D, T):
    s4 = by("s04")
    m.kasaba(c, t, 1.12, 560, 1100)
    c.set_source_rgba(.35, .45, .6, .25)
    c.paint()
    yagmur(c, t, 40)
    semsiye(c, 700, 960, 3.2, .03 * sin(t * 2))
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1730, b=1.15, poz="sag", bak=(.9, .1), kasa=.4)), (s4, dict(poz="dur", kasa=.6))])
    gemi_(c, t, T, 740, 1640, 1.5, "uzgun" if t > s4 - .1 else "saskin", (-.8, -.2), .03 * sin(t * 3), titre=2)


def damla(c, t, D, T):
    s = by("s05")
    m.kasaba(c, t, 1.3, 540, 1250)
    gemi_(c, t, T, 540, 1560, 2.1, "saskin", (0, -1 if t < .55 else -.3), .02 * sin(t * 3))
    u = t / .55
    if u < 1:
        e.damla(k=3).koy(c, 540, ara(-100, 1190, u * u), 0, 2.2)
    else:  # damla boncuk gibi kayar
        v = sinir((t - .55) / .8)
        for i in range(3):
            e.damla(k=3).koy(c, 540 + ara(0, 330 + 40 * i, v), 1190 + ara(0, 380, v * v) + i * 20, 2.0 * v, 1.3 - .3 * i, al=1 - gecis(v, .8, 1))
        for i in range(6):
            a = -pi * (i + .5) / 6
            r = 130 * sinir((t - .55) / .25)
            elips(c, 540 + cos(a) * r, 1190 + sin(a) * r, 9, 9)
            c.set_source_rgba(*renk("#5fa9d6", 1 - sinir((t - .55) / .35)))
            c.fill()
    oyna(B, c, t, T, "pitir", [(0, dict(x=130, y=1830, poz="dur", bak=(.8, -.6), kasa=.3)), (s - .1, dict(poz="sag", kasa=.6))], b=1)


def yuzer(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.boyama(c, t, 1.0)
    su(c, t, 1520)
    dok = gecis(t, .1, .55)
    gemi_(c, t, T, ara(880, 560, yumusak(sinir((t - .55) / 1.6))), ara(1380, 1480, dok) + 8 * sin(t * 4) * dok, 1.35, "gul" if t > s6 - .1 else "saskin", (0, ara(.9, 0, gecis(t, .7, 1.0))), .05 * sin(t * 3) * dok)
    oyna(B, c, t, T, "defne", [(0, dict(x=1300, y=1760)), (s7 - .6, dict(x=880, s=.55, bak=(-.7, -.3))), (s7, dict(poz="sol"))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1800, poz="sevin", bak=(.7, -.4), zip=20))])


def tur(c, t, D, T):
    s = by("s08")
    m.cayir(c, t, 1.0)
    su(c, t, 1500)
    a = t * 1.5
    gx, gy = 560 + 200 * cos(a), 1470 + 40 * sin(a)
    bin_ = gecis(t, .15, .7)
    gemi_(c, t, T, gx, gy, 1.2, "gul", (cos(a), 0), .06 * sin(t * 4))
    e.ugur(k=2).koy(c, ara(900, gx + 60, bin_), ara(1380, gy - 85, bin_) - 200 * sin(pi * bin_), 0, 1.0)
    kutu(c, -20, 1760, 1120, 300, 10)  # kaldırım
    boya(c, "#cfc3ae")
    for i in range(9):
        kutu(c, i * 130 - 20, 1766, 120, 70, 10)
        boya(c, "#ddd2bd")
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1850, poz="sevin", zip=28, bak=(.5, -.7)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1860, poz="dur", bak=(-.3, -.7))), (s - .1, dict(poz="sol", kasa=.3))], faz=1)
    konfeti(c, t - .7, 560, 1300, 18, .8)


def dongu(c, t, D, T):
    s = by("s09")
    m.kasaba(c, t, 1.0)
    al = 1 - gecis(t, .05, .5)
    if al > 0:
        su(c, t, 1520, al)
    z = zipla(t, s + 1.75, 3, .28, 120)
    gemi_(c, t, T, 560, 1560 - z, 1.35, "saskin" if t < s + 1.7 else "gul", (.8 * sin(t * 6), .5) if t < s + 1.6 else (0, -1), .05 * sin(t * 5))
    if t > s + 1.45:
        e.damla(k=2).koy(c, 560, ara(-60, 1250, sinir((t - s - 1.45) / .35) ** 2), 0, 1.6, al=1 - gecis(t, s + 1.78, s + 1.9))
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1760, bak=(.8, -.2), poz="bel"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1770, bak=(-.8, -.2), kasa=.3))], faz=1)


ISLER = dict(kac=kac, konus=konus, damla=damla, yuzer=yuzer, tur=tur, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"yuzer"})
