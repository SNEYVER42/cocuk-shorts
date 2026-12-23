"""B17 Koltukta Bir Bulut Oturuyor!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("koltuk", .55, [("s01", .20), ("s02", .35)]),
    ("yagar", .45, [("s03", .40), ("s04", .45)]),
    ("uzgun", .40, [("s05", .45)]),
    ("gidik", .35, [("s06", .15), ("s07", .45)]),
    ("veda", .55, [("s08", .65)]),
    ("dongu", .95, [("s09", .70)]),
])
TOPLAM, by = B.toplam, B.by


def bul(c, t, T, x, y, b, duygu="gul", r="#fbfcff", bak=(0, 0), es=0.0, goz=0.0, ses="bulut"):
    n = .03 * sin(t * 3.2) + es
    e.bulut_buyuk(r, k=1.5 * max(1, b)).koy(c, x, y, 0, b * (1 + n), b * (1 - n))
    yuz(c, x, y, 1.1 * b, B.ses(ses, T) if ses else .2, bak, max(goz, kirp(t, .9)), duygu, r, ara=42, q=22, yanak="#f4a9b4", asagi=46, g=48)


def yagis(c, t, x, y0, y1, gen, n=16):
    for i in range(n):
        u = (t * 1.9 + (i * .37) % 1) % 1
        e.damla().koy(c, x - gen / 2 + (i * 173) % gen, ara(y0, y1, u), 0, .62, al=1 - gecis(u, .9, 1))


def koltuk(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.oda(c, t, 1.0 + .03 * gecis(t, 0, D))
    d.koltuk(k=1.7).koy(c, 640, 1560, 0, 1.45)
    bul(c, t, T, 640, 1240, .95, "uzgun", "#dfe6f2", bak=(-.5, .2))
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1690, poz="sag", bak=(.9, -.4), duygu="saskin", kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1780, bak=(-.6, -.6), duygu="saskin")), (s2 - .1, dict(poz="bel", bak=(-.9, -.2), kasa=.5))], faz=1)
    baslik(c, t, "Koltukta", "BULUT VAR!")


def yagar(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.oda(c, t, 1.08, 540, 1100)
    bul(c, t, T, 540, 720, 1.15, "uzgun", "#aebbd3", bak=(0, .6))
    yagis(c, t, 540, 860, 1700, 760, 24)
    ac = s4 - .35
    for i, (x, r) in enumerate(((150, "#e8505b"), (390, "#ffd23f"), (690, "#8d6cc0"), (940, "#f2943c"))):
        q = yay(t - ac - .1 * i, 10, 6)
        e.saksi_cicek(r, q > .3, k=1.6).koy(c, x, 1840 if i % 3 else 1800, .03 * sin(t * 2 + i), 1.0 + .25 * q)
    oyna(B, c, t, T, "pitir", [(0, dict(x=270, y=1640, poz="tasi", bak=(.4, -1), duygu="saskin", kasa=.8)), (s4, dict(poz="dur", bak=(0, .4), duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1650, poz="kork", bak=(-.4, -1), duygu="saskin", kasa=.8)), (s4 - .1, dict(poz="sol", bak=(-.3, .7), duygu="gul"))], faz=1)


def uzgun(c, t, D, T):
    s = by("s05")
    d.gok(("#7f93c0", "#b8c3dd", "#f0dfd0"), boyali=.085).koy(c, 540, 960)
    for i in range(3):  # uzaklaşan arkadaşlar
        bul(c, t + i, T, 230 + i * 300 + 40 * t, 420 + 60 * (i % 2), .28, ses=None)
    c.set_source_rgba(.5, .55, .7, .15)
    c.paint()
    bul(c, t, T, 540, 1080, 1.75, "uzgun", "#dfe6f2", bak=(.3, -.7 if t < s + .5 else .3))
    u = (t * .8) % 1
    e.damla(k=1.6).koy(c, 430, ara(1110, 1420, u * u), 0, 1.1, al=1 - gecis(u, .8, 1))
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1840, b=.95, bak=(.4, -1), duygu="uzgun"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=850, y=1850, b=.95, bak=(-.4, -1), duygu="uzgun"))], faz=1)


def gidik(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.boyama(c, t, 1.0)
    q = gecis(t, s6, s7 + .4)
    kal = gecis(t, s7 + .3, D)
    es = .06 * sin(t * 24) * (t > s6)
    r = "#eef2fa" if t < s7 else "#ffffff"
    bul(c, t, T, 540 + 10 * sin(t * 30) * (t > s6 + .3), ara(1150, 860, kal), 1.35 + .15 * q, "gul" if t > s6 + .4 else "uzgun", r, es=es, goz=.9 * (t > s6 + .5) * (t < s7 + .6))
    el = 40 * sin(t * 26) * (t > s6 - .1)
    oyna(B, c, t, T, "mavi", [(0, dict(x=270, y=1690, poz="yukari", bak=(.6, -.8)))], faz=1, bas=.004 * el)
    oyna(B, c, t, T, "pitir", [(0, dict(x=820, y=1680, poz="yukari_sol", bak=(-.6, -.8)))], bas=.004 * el)
    if kal < .3:
        for s in (-1, 1):
            x0 = 540 + s * 170
            cizgi(c, [(540 + s * 235, 1420), (x0 + s * 30, 1340), (x0 + el * .5, 1265)], 34, "#38558a" if s < 0 else "#dc6824")
            elips(c, x0 + el * .5, 1258, 27, 25)
            boya(c, "#263a62" if s < 0 else "#7c4128")
    konfeti(c, t - s7 - .1, 540, 1000, 20, .9, ("#ffffff", "#ffd23f", "#5fb3b4"))


def veda(c, t, D, T):
    s = by("s08")
    m.meydan(c, t, 1.0)
    u = yumusak(sinir(t / D))
    for i in range(3):
        bul(c, t + i, T, 640 + i * 170, 330 + 50 * (i % 2), .30, ses=None)
    bul(c, t, T, ara(420, 500, u), ara(1000, 450, u), ara(.95, .42, u), "gul", "#ffffff", bak=(.2, .8))
    for i, x in enumerate((90, 1000)):
        e.saksi_cicek(("#e8505b", "#ffd23f")[i], True, k=1.6).koy(c, x, 1700, .03 * sin(t * 2 + i), 1.2)
    el = .35 * sin(t * 12)
    oyna(B, c, t, T, "pitir", [(0, dict(x=330, y=1700, poz=((.3, .25), (-2.5 + el, -.3)), bak=(.2, -1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=740, y=1720, poz=((2.5 + el, .3), (-.3, -.25)), bak=(-.2, -1)))], faz=1)


def dongu(c, t, D, T):
    s = by("s09")
    m.oda(c, t, 1.0)
    d.koltuk(k=1.7).koy(c, 640, 1560, 0, 1.45)
    for i, (x, y, b) in enumerate(((640, 1230, .72), (400, 1290, .5), (890, 1290, .52), (250, 640, .55), (820, 610, .62), (540, 850, .5))):
        q = yay(t - .05 - .13 * i, 10, 6)
        if q > 0:
            bul(c, t + i, T, x, y + 14 * sin(t * 3 + i), b * q, "gul", ("#ffffff", "#dfe6f2", "#f4e6ee")[i % 3], bak=(-.3, .5), ses=None)
    oyna(B, c, t, T, "mavi", [(0, dict(x=880, y=1770, bak=(-.4, -.7))), (.6, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1720, bak=(.7, -.5))), (.7, dict(poz="sasir", duygu="saskin", kasa=.8))])


ISLER = dict(koltuk=koltuk, yagar=yagar, uzgun=uzgun, gidik=gidik, veda=veda, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"uzgun", "veda"})
