"""B30 Herkes Neden Dondu?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("don", .35, [("s01", .20), ("s02", .45)]),
    ("goz", .55, [("s03", .15), ("s04", .15), ("s05", .35)]),
    ("dans", .45, [("s06", .20), ("s07", .55)]),
    ("dongu", .75, [("s08", .85)]),
])
TOPLAM, by = B.toplam, B.by


def don(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.meydan(c, 0, 1.0 + .03 * gecis(t, 0, D))
    tren(B, c, 0, T, 500, 1300, 1.2, bak=(0, 0))
    hayvan(c, "koyun", 760, 1420, 1.15, k=1.4, agiz=.6, bak=(0, -.3))  # havada kalmış
    yer_golge(c, 760, 1600, 100)
    hayvan(c, "tavuk", 960, 1600, 1.1, k=1.4, egim=.18, bak=(0, -.3), agiz=.5)
    for i in range(9):  # havada asılı konfeti
        d.yaprak(("#e8505b", "#ffd23f", "#5fb3b4")[i % 3], 1.4, i % 2).koy(c, 560 + (i * 97) % 480, 860 + (i * 71) % 420, i, 1.1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1720, bak=(.8, -.4), duygu="saskin", kasa=.9)), (s1, dict(poz="kork"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=430, y=1770, bak=(.7, -.5), duygu="saskin", kasa=.7)), (s2 - .2, dict(x=560, poz="yukari", bak=(.6, -.9), s=.4))], faz=1)
    baslik(c, t, "Herkes neden", "DONDU?")


def goz(c, t, D, T):
    s3, s4, s5 = by("s03"), by("s04"), by("s05")
    m.boyama(c, 0, 1.0)
    kp = 1.05 * (.12 < t < .38)
    hayvan(c, "tavuk", 760, 1330, 1.55, k=1.9, bak=(-.8 * gecis(t, .05, .15), 0), kirp=kp)
    tit = 7 * sin(t * 46) * gecis(t, s4, s4 + .6)
    tren(B, c, t, T, 330 + tit, 1290, 1.35, bak=(.4, .6), duygu="gul", kasa=.5)
    oyna(B, c, t, T, "mavi", [(0, dict(x=430, y=1790, bak=(.7, -.7))), (s3 - .1, dict(poz="yukari", duygu="saskin", kasa=.9)), (s4 + .3, dict(poz="yukari_sol", bak=(-.3, -.9), duygu="gul", kasa=0))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=930, y=1860, b=.78, bak=(-.5, -.8))), (s4 - .1, dict(poz="yukari_sol", kasa=.2))], bas=.08 * sin(t * 20) * (t > s4))


def dans_(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.meydan(c, t, 1.0)
    tren(B, c, t, T, 500, 1300 - 14 * abs(sin(t * 9)), 1.2)
    hayv(B, c, t, T, "koyun", [(0, dict(x=240, y=1520, b=1.15, zip=60, agiz=.5))], faz=2)
    hayv(B, c, t, T, "tavuk", [(0, dict(x=810, y=1540, b=1.35, zip=40, bak=(-.2, .3)))], faz=1)
    konfeti(c, t - .1, 540, 900, 34, 1.2)
    oyna(B, c, t, T, "pitir", [(0, dict(x=480, y=1870, b=.76, bak=(.1, -.8), duygu="saskin")), (s7 - .1, dict(poz="sevin", zip=50, duygu="gul"))], bas=.14 * sin(t * 9) * (t > s7))
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1880, b=.8, bak=(.1, -.8), duygu="saskin")), (s7, dict(poz="tasi", zip=40, duygu="gul"))], faz=1, bas=.14 * sin(t * 9 + 1) * (t > s7))


def dongu(c, t, D, T):
    s = by("s08")
    K = .50
    td = min(t, K)
    m.meydan(c, td + 5, 1.0)
    hayvan(c, "koyun", 210, 1580, 1.1, k=1.4, zip=60 * abs(sin(td * 9)), agiz=.5)
    hayvan(c, "tavuk", 900, 1450, 1.15, k=1.4, egim=.12 * sin(td * 9))
    y = 1700 - 200 * sin(pi * min(td / K, 1) * .5)
    yer_golge(c, 420, 1702, 110)
    pitir(c, 420, y, 1.15, k=1.4, kol1=(2.45, .25), kol2=(-1.2, -.6), bacak=(.5, -.4), agiz=.6, bak=(0, 0), egim=.12, kuyruk=.4)
    oyna(B, c, t, T, "mavi", [(0, dict(x=790, y=1840, b=.95, poz="tasi", zip=40)), (K + .1, dict(poz="kork", zip=0, bak=(-.8, -.6), duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(don=don, goz=goz, dans=dans_, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"goz"})
