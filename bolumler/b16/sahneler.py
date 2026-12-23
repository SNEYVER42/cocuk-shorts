"""B16 Bu Yumurta Nereye Kaçıyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kac", .45, [("s01", .15), ("s02", .40)]),
    ("sapka", .55, [("s03", .20), ("s04", .45)]),
    ("catla", .55, [("s05", .75), ("s06", .20), ("s07", .40)]),
    ("orman", .55, [("s08", .30), ("s09", .50)]),
    ("dongu", .75, [("s10", .75)]),
])
TOPLAM, by = B.toplam, B.by


def yum(c, t, x, y, b, kos=1.0, egim=0.0):
    """Ayaklı yumurta; (x,y) yer."""
    f = t * 22
    yer_golge(c, x, y + 4, 110 * b)
    for s in (-1, 1):
        e.yum_ayak(k=1.3 * b).koy(c, x + s * 38 * b, y - 44 * b - 16 * b * max(0, sin(f + s * 1.57)) * kos, .5 * sin(f + s * 1.57) * kos, b)
    e.yumurta(k=1.3 * max(1, b)).koy(c, x, y - 40 * b - 12 * b * abs(sin(f)) * kos, egim + .07 * sin(f) * kos, b)


def kac(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    kay = 420 * t
    m.cayir(c, t, 1.0, kay=(kay * .5) % 300)
    yum(c, t, ara(560, 850, gecis(t, .1, D)), 1500, 1.15, egim=.10)
    oyna(B, c, t, T, "mavi", [(0, dict(x=470, y=1720, poz="sag", bak=(.9, -.4), zip=30, duygu="saskin", kasa=.7, egim=.06))], faz=1.4)
    oyna(B, c, t, T, "pitir", [(0, dict(x=180, y=1650, poz="sar_sag", bak=(.9, -.2), zip=30, egim=.08)), (s2 - .1, dict(poz="sag", x=230, kasa=.3))])
    on_cali(c, t)
    baslik(c, t, "Bu yumurta", "KAÇIYOR!")


def sapkay(c, x, y, b, r=0.0):
    d.esya("sapka", k=1.6).koy(c, x, y, r, b)


def sapka(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.meydan(c, t, 1.0)
    K = .30  # yumurta zıplayıp şapkanın altına girer
    u = sinir(t / K)
    kos = t > s4 - .3
    if t < K:
        yum(c, t, ara(1000, 640, u), 1660 - 520 * sin(pi * .62 * u), .8)
        sx, sy = 640, 1690 - 470
    else:
        v = max(0, t - s4 + .3)
        x = 640 + min(330, 420 * v) + 14 * sin(t * 12)
        y = ara(1240, 1690, sinir((t - K) / .3) ** 2)
        yum(c, t, x, y, .8, kos=.35 + .65 * kos)
        sx, sy = x, y - 150
    oyna(B, c, t, T, "mavi", [(0, dict(x=640 if t < K else 560, y=1690, b=1.1, bak=(.5, -.5), duygu="saskin", kasa=.8)), (K, dict(x=430, poz="sasir", s=.25, bak=(.8, .2))), (s4, dict(poz="sag"))], faz=1)
    sapkay(c, sx, sy, 1.05, .05 * sin(t * 14))
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1740, bak=(.8, -.2))), (s4 - .1, dict(poz="sag", kasa=.6, duygu="saskin"))])


def yavru_(c, t, T, x, y, b, yaprak=0, bak=(0, 0), duygu="gul"):
    e.yavru(yaprak, k=1.5 * max(1, b)).koy(c, x, y, .03 * sin(t * 4), b)
    yuz(c, x - 72 * b, y - 116 * b, .62 * b, B.ses("yavru", T), bak, kirp(t, .7), duygu, "#9ccb68", ara=24, q=15, asagi=32, g=28)


def catla(c, t, D, T):
    s5, s6, s7 = by("s05"), by("s06"), by("s07")
    P = s6 - .40
    m.boyama(c, t, 1.0)
    ac = yay(t - P, 11, 6)
    if ac > 0:
        d.isin(20, "#fff3c4", 5).koy(c, 560, 1330, t * .3, 1.0, al=.6)
    tit = 9 * sin(t * 46) * gecis(t, .1, .4) * (t < P)
    yer_golge(c, 560, 1570, 230)
    if ac <= 0:
        e.yumurta(k=2.6).koy(c, 560 + tit, 1550, .03 * sin(t * 30), 1.9)
        n = int(5 * gecis(t, s5, P)) + 1  # çatlak büyür
        p = [(560 + tit - 150 + i * 62, 1330 + (28 if i % 2 else -22)) for i in range(n + 1)]
        c.move_to(*p[0])
        for q in p[1:]:
            c.line_to(*q)
        c.set_line_width(9)
        c.set_line_join(1)
        c.set_source_rgba(*renk("#6b4426"))
        c.stroke()
    else:
        yavru_(c, t, T, 570, 1500 - 30 * sinir(ac), 1.75, bak=(0, .1))
        e.yumurta(1, k=2.6).koy(c, 560, 1560, 0, 1.9)
        u = sinir((t - P) / .7)
        e.yumurta(2, k=2.6).koy(c, 560 + 390 * u, 1550 - 560 * sin(pi * min(1, u * .8)) + 200 * u, 2.4 * u, 1.9, al=1 - gecis(u, .8, 1))
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1750, poz="sag", bak=(.8, -.4), duygu="saskin", kasa=.7)), (P + .2, dict(poz="sevin", duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1770, bak=(-.8, -.4), duygu="saskin", kasa=.7)), (P, dict(poz="kork")), (s7 - .1, dict(poz="tut", duygu="gul", bas=.12))], faz=1)


def orman(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    m.aksam(c, t, 1.0)
    cinar(B, c, t, T, 720, 1540, .92, don=.10, bak=(-.4, .6), k=1.4)
    yavru_(c, t, T, 330, 1720 - zipla(t, s8 + .5, 3, .3, 40), 1.0, yaprak=1 if t > s9 - .2 else 0, bak=(.6, -.8))
    oyna(B, c, t, T, "pitir", [(0, dict(x=640, y=1830, b=.85, bak=(-.7, -.5))), (s9 - .1, dict(poz="sol", kasa=.3))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1840, b=.85, bak=(-.8, -.4))), (s9 + .3, dict(poz="sevin", zip=20))], faz=1)


def dongu(c, t, D, T):
    s = by("s10")
    m.cam(c, t, 1.0)
    kos = t > s - .35
    x = 640 + 380 * sinir((t - s + .35) / 1.5) if kos else 640
    if not kos:
        yer_golge(c, x, 1580, 100)
        e.yumurta(k=1.4).koy(c, x + 6 * sin(t * 40), 1572, .06 * sin(t * 20), 1.0)
    else:
        yum(c, t, x, 1580 - zipla(t, s - .35, 1, .3, 70), 1.0, egim=.10)
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1700, bak=(.8, -.2))), (s - .2, dict(poz="sasir", duygu="saskin", kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=430, y=1760, bak=(.7, -.4))), (s - .2, dict(poz="sag", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(kac=kac, sapka=sapka, catla=catla, orman=orman, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"sapka", "orman"})
