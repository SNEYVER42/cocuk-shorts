"""B33 Ağaçta Çorap Büyümüş!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("agac", .40, [("s01", .15), ("s02", .55)]),
    ("islak", .45, [("s03", .15), ("s04", .45)]),
    ("cinar", .65, [("s05", .20), ("s06", .20), ("s07", .30)]),
    ("yuru", .45, [("s08", .65)]),
    ("dongu", .50, [("s09", .75)]),
])
TOPLAM, by = B.toplam, B.by
RC = (("#e8505b", "#fdf6e6"), ("#4c79b4", "#ffd23f"), ("#5cab4a", "#fdf6e6"), ("#8d6cc0", "#ffb3c7"))


def dal(c, y=640):
    kat(c, lambda c: yol(c, [(-60, 1500), (30, 1200), (40, y + 60), (10, y - 200), (150, y - 200), (170, y + 40), (190, 1200), (260, 1500)]), "#7a5232", 9)
    cizgi(c, [(120, y), (560, y + 30), (1140, y - 10)], 54, "#7a5232")
    for i, x in enumerate((60, 300, 520, 760, 980)):
        d.agac(i + 2, ("#4f8c49", "#67a653", "#86bf62"), k=1.2).koy(c, x, y + 130 - 40 * (i % 2), 0, 1.0) if False else d.cali(i + 2, ("#4f8c49", "#67a653"), k=1.8).koy(c, x, y - 10 - 30 * (i % 2), .02, 1.5)


def agac(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.cayir(c, t, 1.0)
    dal(c)
    gor = gecis(t, s2 - .1, s2 + .3)
    for i, x in enumerate((430, 620, 800, 980)):
        q = yay(t + .4 if i == 0 else t - s2 - .12 * i, 9, 6)
        if q > 0:
            e.corap(*RC[i], k=1.5).koy(c, x, 700, .07 * sin(t * 2.4 + i), 1.05 * q)
    oyna(B, c, t, T, "mavi", [(0, dict(x=350, y=1770, b=1.05, bak=(.3, -1), duygu="saskin", kasa=.8)), (s1, dict(poz="yukari"))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=760, y=1770, bak=(-.2, -1), duygu="saskin")), (s2 - .1, dict(poz="tasi", bak=(.3, -1), kasa=.5, duygu="gul"))])
    baslik(c, t, "Ağaçta", "ÇORAP BÜYÜMÜŞ!", y=200, b1=92, b2=104)


def islak(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.boyama(c, t, 1.0)
    e.corap(*RC[0], k=2.6).koy(c, 620, 470, .04 * sin(t * 2), 2.6)
    for i in range(4):
        u = (t * 1.1 + i * .25) % 1
        e.damla(k=1.6).koy(c, 560 + (i * 83) % 260, ara(1280, 1600, u * u), 0, 1.0, al=1 - gecis(u, .85, 1))
    oyna(B, c, t, T, "mavi", [(0, dict(x=310, y=1760, b=1.05, bak=(.7, -1))), (s3 - .15, dict(poz="kork", goz=.5, duygu="saskin", kasa=.7)), (s4, dict(goz=0))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=860, y=1780, b=.95, bak=(-.5, -1))), (s4 - .1, dict(poz="bel"))])


def cinar_(c, t, D, T):
    s5, s6, s7 = by("s05"), by("s06"), by("s07")
    m.cam(c, t, 1.0)
    egil = .05 * sin(t * 2) * (1 - gecis(t, .4, .8))
    c.save()
    c.translate(0, 0)
    cinar(B, c, t, T, 700, 1500, .95, don=ara(-.25, .12, gecis(t, .1, s5)) + egil, bak=(-.2, .7), kasa=.2)
    for i, (x, y) in enumerate(((470, 1010), (610, 960), (800, 960), (950, 1010))):  # sırttaki dallarda kuruyan çoraplar
        ruz = .5 * gecis(t, s7 + .4, s7 + .7) * (1 + .3 * sin(t * 20))
        e.corap(*RC[i], k=.8).koy(c, x, y, .06 * sin(t * 3 + i) - ruz, .42)
    cizgi(c, [(430, 1000), (700, 946), (1000, 1000)], 8, "#fdf6e6")
    c.restore()
    oyna(B, c, t, T, "mavi", [(0, dict(x=360, y=1800, bak=(0, -.8), duygu="saskin", kasa=.8)), (s6 - .1, dict(poz="sasir", duygu="gul", kasa=.3))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=800, y=1820, b=.95, bak=(-.3, -.8), duygu="saskin", kasa=.6)), (s7 - .1, dict(poz="yukari_sol", duygu="gul", bak=(-.1, -1)))])
    if t > s7 + .35:
        for i in range(6):
            u = (t * 1.8 + i / 6) % 1
            cizgi(c, [(780 - 60 * i % 90, 1330 - 330 * u), (760 + 40 * (i % 3) - 30, 1290 - 330 * u)], 8, "#ffffff")


def yuru(c, t, D, T):
    s = by("s08")
    m.boyama(c, t, 1.0, kay=90 * t)
    f = t * 5
    zp = 12 * abs(sin(f))
    x = 660 - 20 * t
    cinar(B, c, t, T, x, 1490 - zp - 26, .9, faz=f, genlik=.10, don=.08, bak=(-.3, .5))
    for i, xx in enumerate((-300, -120, 150, 320)):  # rengârenk çoraplı ayaklar
        ad = sin(f + i * pi / 2)
        e.corap(*RC[i], k=1).koy(c, x + xx * .9 + 20 * ad, 1400 - 26 * max(0, ad), 0, .58)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1800, b=.9, poz="sus", bak=(.4, -.8), zip=14))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=720, y=1820, b=.95, poz="sus", bak=(0, -.8), zip=14))], faz=1)
    for i in range(3):
        u = (t * .8 + i / 3) % 1
        yazi_parca("şşş", 60, "#ffffff").koy(c, 180 + i * 330, 1560 - 60 * u, 0, .8, al=.8 * (1 - u))


def dongu(c, t, D, T):
    s = by("s09")
    m.cayir(c, t + 8, 1.0)
    dal(c)
    d.esya("sapka", k=4.5).koy(c, 640, 860, .08 * sin(t * 2.4), 4.2 * yay(t - .1, 9, 6) + .001)
    oyna(B, c, t, T, "mavi", [(0, dict(x=350, y=1770, b=1.05, bak=(.3, -1))), (s - .1, dict(poz="yukari", duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=800, y=1770, bak=(-.2, -1))), (s, dict(poz="sasir", duygu="saskin", kasa=.8))])


ISLER = dict(agac=agac, islak=islak, cinar=cinar_, yuru=yuru, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"islak", "yuru"})
