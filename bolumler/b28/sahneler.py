"""B28 Mavi Balona Sarılabilir mi?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("sari", .95, [("s01", .15), ("s02", .75), ("s03", .30)]),
    ("kac", .45, [("s04", .25), ("s05", .50)]),
    ("kagit", .45, [("s06", .55), ("s07", .60)]),
    ("dongu", .55, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by
RB = ("#e8505b", "#ffd23f", "#5fb3b4", "#8d6cc0", "#f2943c")


def pirt(c, t, a, x, y, r, yon=1):
    """Havası kaçan balon: kıvrıla kıvrıla uçup söner."""
    u = t - a
    if 0 < u < 1.3:
        q = 1.4 * (1 - .55 * u)
        e.balon(r, k=2).koy(c, x + yon * 330 * sin(u * 5.5) * (.3 + u * .6), y - 620 * u + 120 * sin(u * 12), sin(u * 14) * .9 + yon * u * 2, q, q, al=1 - gecis(u, 1.05, 1.3))
        for i in range(4):
            v = u - .06 * i
            if v > 0:
                elips(c, x + yon * 330 * sin(v * 5.5) * (.3 + v * .6), y - 620 * v + 120 * sin(v * 12) + 130, 10, 10)
                c.set_source_rgba(1, 1, 1, .5 * (1 - i / 4))
                c.fill()


def sari_(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.meydan(c, t, 1.0 + .03 * gecis(t, 0, D))
    P1, P2 = .55, B.son("s02") + .35
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1710, b=1.2, poz="tut", goz=1.05)), (P1, dict(goz=0, poz="sasir", duygu="saskin", kasa=.9, bak=(0, -1))), (s2 + .3, dict(poz="tut", duygu="gul", kasa=0, bak=(0, -.2))), (P2, dict(poz="kork", duygu="uzgun", bak=(0, -1), kasa=.6))], faz=1)
    if t < P1:
        e.balon("#e8505b", k=2).koy(c, 560, 1500, .04 * sin(t * 6), 1.4)
    if s2 + .2 < t < P2:
        q = gecis(t, s2 + .2, s2 + .6)
        e.balon("#ffd23f", k=2).koy(c, ara(300, 560, q), ara(1350, 1500, q), .04 * sin(t * 6), 1.4)
    pirt(c, t, P1, 560, 1400, "#e8505b")
    pirt(c, t, P2, 560, 1400, "#ffd23f", -1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1760, bak=(.7, -.3))), (P1, dict(bak=(.5, -1), duygu="saskin")), (s2 - .05, dict(poz="sag", duygu="gul", bak=(.8, -.2))), (P2, dict(poz="sasir", bak=(.5, -1), duygu="saskin"))])
    baslik(c, t, "Mavi balona", "SARILABİLİR Mİ?", b2=106)


def kac(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.aksam(c, t, 1.0)
    for i in range(6):  # sıra sıra kaçan balonlar
        x = ara(520, 1250, sinir(t / D) * 1.0) + i * 130 - 300
        y = 930 - 46 * abs(sin(t * 6 + i)) - 46 * (i % 2)
        r = RB[i % 5]
        cizgi(c, [(x, y + 110), (x - 12, y + 160), (x + 8, y + 210)], 5, "#fdf6e6")
        e.balon(r, k=1.4).koy(c, x, y, .16, .95)
        yuz(c, x, y - 40, .5, .25, (-.7, 0), 0, "saskin", r, ara=34, q=20, asagi=34, g=30)
    oyna(B, c, t, T, "mavi", [(0, dict(x=330, y=1690, b=1.15, poz="yukari", bak=(.8, -.7))), (s5 - .3, dict(poz="dur", duygu="uzgun", bak=(0, .7), bas=.10))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=760, y=1800, b=.9, bak=(.3, -1), poz="sasir", duygu="saskin", kasa=.6)), (s5, dict(poz="dur", bak=(-.8, 0), duygu="uzgun"))])


def kagit_(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.atolye(c, t, 1.0)
    P = s7 - .3
    q = yay(t - .15, 8, 5)
    u = yumusak(sinir((t - P + .35) / .35))
    oyna(B, c, t, T, "mavi", [(0, dict(x=360, y=1740, b=1.25, duygu="uzgun", bak=(.7, -.2))), (P, dict(poz="tut", duygu="gul", goz=1.05)), (s7 + .1, dict(goz=0, bak=(0, .3), kasa=.3)), (s7 + .9, dict(goz=1.05))], faz=1)
    e.kagit_balon(k=2).koy(c, ara(700, 360, u), ara(1230, 1520, u) - 70 * sin(pi * u), .05 * sin(t * 3), max(.05, q) * 1.35, (max(.05, q) if q < 1 else 1) * 1.35)
    oyna(B, c, t, T, "defne", [(0, dict(x=850, y=1720, b=1.05, poz="sol", bak=(-.6, -.2)))])
    konfeti(c, t - s7, 360, 1250, 18, .8)


def dongu(c, t, D, T):
    s = by("s08")
    m.meydan(c, t + 6, 1.0)
    oyna(B, c, t, T, "mavi", [(0, dict(x=540, y=1730, b=1.35, poz="sevin", bak=(0, 0))), (.4, dict(poz="kork", duygu="saskin", kasa=.9, bak=(.9, -.6)))], faz=1, bas=.16 * sin(t * 9) * (t > .4))
    e.kagit_balon(k=2).koy(c, 775 + 20 * sin(t * 9) * (t > .4), 1290 + 12 * sin(t * 9), .2 * sin(t * 9) * (t > .4), 1.2)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1780, b=.95, bak=(.8, -.4))), (s, dict(poz="sasir", kasa=.3))])


ISLER = dict(sari=sari_, kac=kac, kagit=kagit_, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kac"})
