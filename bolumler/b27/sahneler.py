"""B27 Ayak İzleri Bizi Takip Ediyor!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("yuru", .95, [("s01", .15), ("s02", .40)]),
    ("zipla", .30, [("s03", .20), ("s04", .75)]),
    ("cik", .65, [("s05", .25), ("s06", .45)]),
    ("dongu", 1.05, [("s07", .75)]),
])
TOPLAM, by = B.toplam, B.by


def iz(c, x, y, b=1.0, al=1.0):
    """Kardaki küçük kaplumbağa izi: taban + üç parmak."""
    for dx, dy, a, z in ((0, 0, 22, 13), (-17, -15, 7, 6), (0, -19, 7, 6), (17, -15, 7, 6)):
        elips(c, x + dx * b, y + dy * b, a * b, z * b)
        c.set_source_rgba(.42, .55, .80, .75 * al)
        c.fill()


def tumsek(c, t, x, y, b=1.0, tit=0.0):
    x += tit * sin(t * 40)
    yer_golge(c, x, y + 6, 130 * b)
    yol(c, [(x - 130 * b, y + 8), (x - 96 * b, y - 80 * b), (x, y - 118 * b), (x + 96 * b, y - 80 * b), (x + 130 * b, y + 8)])
    boya(c, "#dbe7fb")
    c.set_source_rgba(.40, .55, .85, .8)
    c.set_line_width(7)
    c.stroke()


def ikili(c, t, T, x, kare1, kare2):
    oyna(B, c, t, T, "pitir", [(0, dict(x=x + 320, y=1640, **kare1[0])), *kare1[1:]])
    oyna(B, c, t, T, "mavi", [(0, dict(x=x, y=1690, **kare2[0])), *kare2[1:]], faz=1)


def yuru(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kar(c, t, 1.0 + .03 * gecis(t, 0, D))
    dur = s2 + .1
    x = ara(180, 560, sinir(t / dur))
    for i in range(12):  # peşlerindeki izler
        xi = 20 + i * 52
        if xi < x - 170:
            iz(c, xi, 1800 + 22 * (i % 2), 1.3)
    tumsek(c, t, x - 190, 1800, .75, 0)
    ad = t < dur
    oyna(B, c, t, T, "pitir", [(0, dict(x=x + 340, y=1650, poz="dur", bak=(.7, 0), zip=14 if ad else 0)), (s1 + .3, dict(bak=(-.8, .4), duygu="saskin")), (s2 - .1, dict(poz="sus", kasa=.8))], bacak=(.4 * sin(t * 12) * ad, -.4 * sin(t * 12) * ad))
    oyna(B, c, t, T, "mavi", [(0, dict(x=x + 60, y=1700, bak=(.7, 0), zip=14 if ad else 0)), (s1 - .15, dict(poz="kork", bak=(-.8, .5), duygu="saskin", kasa=.9))], faz=1, bacak=(.4 * sin(t * 12) * ad, -.4 * sin(t * 12) * ad))
    baslik(c, t, "Ayak izleri", "BİZİ TAKİP EDİYOR!", b2=92)


def zipla_(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.kar(c, t + 5, 1.05, 540, 1050)
    P = s3 + .55
    n = int(sinir((t - .4) / 1) * 3)
    for i in range(6):
        iz(c, 60 + i * 60, 1790 + 24 * (i % 2), 1.4)
    dn = t > s4 - .1
    hz = zipla(t, P + .15, 2, .4, 130)
    tumsek(c, t, 420 + (60 * sin(t * 7) if dn else 0), 1800 - hz * .8, .85)
    if t > P + .5:
        for i in range(4):
            iz(c, 330 + i * 60, 1860 - 26 * (i % 2), 1.3, gecis(t, P + .5 + .1 * i, P + .6 + .1 * i))
    oyna(B, c, t, T, "pitir", [(0, dict(x=850, y=1650, bak=(-.8, .4))), (s3 + .1, dict(poz="sevin")), (s4 - .1, dict(poz="bel", bak=(-.8, .4)))], golge=True, bas=.12 * sin(t * 9) * dn)
    oyna(B, c, t, T, "mavi", [(0, dict(x=600, y=1700 - 0, bak=(-.7, .6), duygu="saskin")), (s4 - .1, dict(poz="sol", kasa=.4, duygu="gul"))], faz=1, bas=.12 * sin(t * 9 + 1) * dn)


def yavru_(c, t, T, x, y, b, bak=(.6, -.3)):
    e.yavru(0, k=1.5 * max(1, b)).koy(c, x, y, .03 * sin(t * 4), b)
    yuz(c, x - 72 * b, y - 116 * b, .62 * b, B.ses("yavru", T), bak, kirp(t, .7), "gul", "#9ccb68", ara=24, q=15, asagi=32, g=28)


def cik(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    P = .40
    m.kar(c, t + 9, 1.0)
    if t < P:
        tumsek(c, t, 330, 1660, 1.5, 8)
    else:
        yavru_(c, t, T, 340, 1660 - zipla(t, P, 1, .35, 90), 1.5)
        u = t - P
        for i in range(12):
            a = -pi * (i + .5) / 12
            r = 520 * u
            if u < .7:
                elips(c, 340 + cos(a) * r, 1560 + sin(a) * r + 700 * u * u, 20 * (1 - u), 20 * (1 - u))
                boya(c, "#ffffff")
    oyna(B, c, t, T, "pitir", [(0, dict(x=930, y=1610, b=.92, bak=(-.8, .3), duygu="saskin")), (P + .1, dict(poz="sasir", kasa=.6, duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1720, bak=(-.8, .2), duygu="saskin", kasa=.8)), (P, dict(poz="kork")), (s6 - .1, dict(poz="sol", duygu="gul", kasa=.1))], faz=1)


def dongu(c, t, D, T):
    s = by("s07")
    m.kar(c, t + 14, 1.0)
    x = ara(260, 520, sinir(t / .9))
    ad = t < .9
    for i in range(4):  # kocaman dördüncü iz
        q = yay(t - .15 - .25 * i, 12, 7)
        if q > 0:
            iz(c, 60 + i * 130, 1830 - 30 * (i % 2), 3.2 * q)
    k = dict(bacak=(.4 * sin(t * 12) * ad, -.4 * sin(t * 12) * ad))
    yavru_(c, t, T, x - 40, 1720 - 12 * abs(sin(t * 12)) * ad, .9, (.6, 0) if ad else (-.8, .4))
    oyna(B, c, t, T, "pitir", [(0, dict(x=x + 420, y=1610, b=.92, bak=(.7, 0), zip=14 if ad else 0)), (s - .2, dict(poz="sol", bak=(-.8, .5), duygu="saskin", kasa=.9))], **k)
    oyna(B, c, t, T, "mavi", [(0, dict(x=x + 170, y=1700, b=.95, bak=(.7, 0), zip=14 if ad else 0)), (s - .1, dict(poz="kork", bak=(-.8, .5), duygu="saskin", kasa=.9))], faz=1, **k)


ISLER = dict(yuru=yuru, zipla=zipla_, cik=cik, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"zipla"})
