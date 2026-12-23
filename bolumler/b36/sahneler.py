"""B36 Görünmez Duvar!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("carp", .75, [("s01", .15), ("s02", .55), ("s03", .30)]),
    ("parla", .55, [("s04", .15), ("s05", .35)]),
    ("defne", .45, [("s06", .20), ("s07", .65)]),
    ("pit", .65, [("s08", .45)]),
    ("dongu", .75, [("s09", .65)]),
])
TOPLAM, by = B.toplam, B.by


def dalga(c, t, a, x, y):
    u = t - a
    if 0 < u < .6:
        for i in range(3):
            c.new_sub_path()
            c.arc(x, y, 40 + 260 * u + i * 34, 0, 7)
            c.set_line_width(9)
            c.set_source_rgba(1, 1, 1, .8 * (1 - u / .6))
            c.stroke()


def sekme(t, a, x0, x1, once=.45):
    """a anında x1'de duvara çarpar, x0'a doğru seker."""
    if t < a:
        return ara(x0 - 160, x1, sinir((t - a + once) / once))
    u = t - a
    return x1 - 150 * (1 - math.exp(-5 * u))


def carp(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    P1, P2 = .42, s3 - .22
    x = ara(sekme(t, P1, 200, 640), 250, gecis(t, s2 - .1, s2 + .4))  # Mavi denerken kenara çekilir
    oyna(B, c, t, T, "pitir", [(0, dict(x=x, y=1680, poz="sar_sag" if t < P1 else "kork", bak=(.9, 0), duygu="gul" if t < P1 else "saskin", kasa=.9 * (t > P1), egim=.12 if t < P1 else -.12 * math.exp(-4 * (t - P1)), zip=30 if t < P1 else 0))])
    if t > s2 - .1:
        mx = sekme(t, P2, ara(190, 420, gecis(t, s2 - .1, s2 + .3)), 680, .7)
    else:
        mx = 190
    oyna(B, c, t, T, "mavi", [(0, dict(x=190 if t < s2 - .1 else mx, y=1790, bak=(.8, -.2), poz="kork" if t > P2 else "bel" if t > s2 - .1 else "dur", duygu="saskin" if t > P2 else "gul", kasa=.8 * (t > P2)))], faz=1)
    dalga(c, t, P1, 800, 1400)
    dalga(c, t, P2, 800, 1620)
    on_cali(c, t)
    baslik(c, t, "Burada", "GÖRÜNMEZ DUVAR VAR!", b2=84)


def kel(c, t, x, y, b):
    e.kelebek(k=1.2).koy(c, x, y, .5 + .1 * sin(t * 3), b * (.35 + .65 * abs(sin(t * 7))), b)


def parla(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.cayir(c, t + 5, 1.0)
    q = gecis(t, .35, 1.1)
    u = yumusak(sinir(t / .4))
    oyna(B, c, t, T, "pitir", [(0, dict(x=370, y=1660, b=.95, bak=(.7, -.7), duygu="saskin")), (s4 - .1, dict(poz="sag", kasa=.7))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=690, y=1690, bak=(.4, -.8), duygu="saskin")), (s5 - .1, dict(poz="kork", bak=(0, -1), kasa=.9))], faz=1)
    baloncuk(c, 540, 1290, 500, t, .25 + .75 * q)
    kel(c, t if t < .4 else 0, ara(1150, 905, u), ara(700, 945, u), .5)
    dalga(c, t, .4, 905, 960)
    on_cali(c, t)


def defne_(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.boyama(c, t, 1.0)
    yv = gecis(t, s7 - .2, s7 + .1)
    x = 660 + 40 * sin(t * 1.6) * yv
    c.save()
    c.translate(x, 1240)
    c.rotate(.13 * sin(t * 5) * yv)
    c.translate(-x, -1240)
    f = dict(bacak=(.5 * sin(t * 11) * yv, -.5 * sin(t * 11) * yv))
    oyna(B, c, t, T, "pitir", [(0, dict(x=x - 110, y=1510, b=.72, bak=(-.7, .3), duygu="saskin")), (s7 - .1, dict(poz="sevin", duygu="gul", bak=(0, 0)))], golge=False, **f)
    oyna(B, c, t, T, "mavi", [(0, dict(x=x + 120, y=1530, b=.80, bak=(-.8, .3), duygu="saskin")), (s7, dict(poz="tasi", duygu="saskin", kasa=.6))], faz=1, golge=False, **f)
    c.restore()
    baloncuk(c, x, 1240, 370, t * (1 + 2 * yv))
    yer_golge(c, x, 1640, 280)
    oyna(B, c, t, T, "defne", [(0, dict(x=190, y=1780, b=1.0, poz="sag", bak=(.8, -.6))), (s6 + .2, dict(poz="sasir", kasa=.3))])
    c.new_sub_path()
    c.arc(345, 1490, 34, 0, 7)
    c.set_line_width(11)
    c.set_source_rgba(*renk("#e8505b"))
    c.stroke()
    cizgi(c, [(345, 1524), (340, 1610)], 11, "#e8505b")
    for i in range(6):
        u = (t * .7 + i / 6) % 1
        baloncuk(c, 380 + 500 * u, 1470 - 700 * u - 60 * sin(i * 2 + t), 22 + 8 * (i % 3), t, 1 - u)


def pit(c, t, D, T):
    s = by("s08")
    P = .22
    m.cayir(c, t + 9, 1.0)
    if t < P:
        baloncuk(c, 540, 1300, 480, t)
    u = t - P
    if 0 < u < .6:
        for i in range(18):
            a = i * pi / 9
            r = 480 + 260 * u
            e.damla().koy(c, 540 + cos(a) * r, 1300 + sin(a) * r, a + pi / 2, .8, al=1 - u / .6)
        yazi_parca("PIT!", 190, "#ffd23f").koy(c, 540, 560, -.06, yay(u, 13, 7) * (1 - gecis(u, .45, .6)) + .001)
    y = ara(-60, 0, sinir(u / .2)) if u > 0 else -60
    k = dict(bacak=(.6, -.6))
    oyna(B, c, t, T, "pitir", [(0, dict(x=320, y=1700 + y, poz="tasi", duygu="saskin")), (P + .3, dict(poz="sevin", duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=740, y=1720 + y, b=1.1, poz="tasi", duygu="saskin", kasa=.7)), (s - .05, dict(poz="dur", duygu="gul", goz=.6, kasa=0))], faz=1)
    on_cali(c, t)


def dongu(c, t, D, T):
    s = by("s09")
    P = .45
    m.cayir(c, t + 3, 1.0)
    x = sekme(t, P, 200, 620)
    hayv(B, c, t, T, "koyun", [(0, dict(x=x, y=1650, b=1.35, zip=40 if t < P else 0, bak=(.7, 0), bas=0 if t < P else -.2 * math.exp(-4 * (t - P))))])
    dalga(c, t, P, 830, 1440)
    baloncuk(c, 1000, 1340, 230, t, .5 * gecis(t, P, P + .3))
    oyna(B, c, t, T, "pitir", [(0, dict(x=140, y=1810, b=.85, bak=(.8, -.4))), (P + .2, dict(poz="sasir", kasa=.4))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=860, y=1850, b=.9, bak=(-.6, -.5))), (P + .2, dict(poz="tut"))], faz=1)


ISLER = {"carp": carp, "parla": parla, "defne": defne_, "pit": pit, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"defne"})
