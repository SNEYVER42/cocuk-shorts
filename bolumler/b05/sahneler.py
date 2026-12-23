"""B05 Tren Neden Zınk Diye Durdu?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("dur", .75, [("s01", .12), ("s02", .10), ("s03", .08), ("s04", .25)]),
    ("iz", .35, [("s05", .15), ("s06", .35)]),
    ("gec", .30, [("s07", .10), ("s08", .55), ("s09", .75)]),
    ("gecti", .25, [("s10", .95)]),
    ("dongu", .45, [("s11", .15), ("s12", .55)]),
])
TOPLAM, by = B.toplam, B.by


def ray(c, y):
    for i in range(-2, 16):
        kutu(c, i * 84, y - 6, 46, 24, 4)
        boya(c, "#8a5a34")
    for yy in (y - 10, y + 10):
        cizgi(c, [(-300, yy), (540, yy), (1400, yy)], 9, "#6d7480")


def cit(c, y):
    for yy in (y - 120, y - 60):
        kutu(c, -40, yy, 1200, 24, 6)
        boya(c, "#fdf6e6")
    for i in range(8):
        kat(c, lambda c: yol(c, [(i * 156 - 10, y + 10), (i * 156 - 10, y - 170), (i * 156 + 14, y - 200), (i * 156 + 38, y - 170), (i * 156 + 38, y + 10)], False), "#fdf6e6", 4)


def tren_(c, t, T, x, y, b=1.7, sars=0.0, duygu="saskin", bak=(.4, .5), kasa=0):
    c.save()
    c.translate(x + sars, y)
    c.scale(b, b)
    d.tren(k=2.4).koy(c, 0, 0)
    yuz(c, 170, -56, .56, B.ses("tren", T), bak, kirp(t, .8), duygu, "#d8453a", ara=32, q=22, yanak=None, asagi=34, g=40)
    c.restore()


def duman(c, x, y, t, hiz=1.0):
    for i in range(4):
        u = (t * .5 * hiz + i / 4) % 1
        d.bulut("#f4f0ea", ip=False, k=.7).koy(c, x - 110 * u * hiz, y - 60 - 190 * u, 0, .22 + .38 * u, al=1 - u)


def dur(c, t, D, T):
    fren = sinir(t / .5)
    x = ara(-200, 590, 1 - (1 - fren) ** 2)
    sars = 22 * math.exp(-7 * (t - .5)) * sin((t - .5) * 46) if t > .5 else 0
    m.ciftlik(c, t, 1.0 + .03 * gecis(t, .5, D))
    ray(c, 1240)
    duman(c, x + 320, 1040, t if t < .5 else .5, 1)
    tren_(c, t, T, x, 1240, sars=sars, bak=(ara(.4, -.6, gecis(t, by("s03"), by("s03") + .2)), .5), kasa=.7)
    s1, s2, s3, s4 = (by(s) for s in ("s01", "s02", "s03", "s04"))
    oyna(B, c, t, T, "pitir", [(0, dict(b=.82, x=200, y=1815, poz="dur", bak=(.8, -.6))), (.5, dict(poz="kork", duygu="saskin", kasa=.8)), (s2, dict(poz="bel")), (s3, dict(poz="sag", kasa=.3))])
    oyna(B, c, t, T, "mavi", [(0, dict(b=.82, x=500, y=1835, bak=(.6, -.7))), (.5, dict(poz="sasir", duygu="saskin", kasa=.9)), (s3 - .1, dict(poz="sag", duygu="gul", kasa=.4)), (s4, dict(poz="sus", duygu="saskin"))], faz=1.3)
    cit(c, 1900)
    baslik(c, t, "Tren neden", "DURDU?")


def iz(c, t, D, T):
    m.ciftlik(c, t + 4, 1.06, 640, 1150, kay=120)
    ray(c, 1240)
    tren_(c, t, T, 130, 1240, 1.9, bak=(.9, .7), kasa=.8)
    for i in range(16):  # parlak iz
        elips(c, 640 + i * 12, 1300 - i * 3, 12, 6)
        c.set_source_rgba(1, 1, 1, .5 + .4 * sin(t * 7 + i))
        c.fill()
    e.salyangoz().koy(c, 900, 1255, 0, 1.2 * gecis(t, .2, .3) + .001)
    s = by("s06")
    oyna(B, c, t, T, "pitir", [(0, dict(b=.82, x=300, y=1835, poz="sag", bak=(.9, -.4), duygu="saskin", kasa=.6))])
    oyna(B, c, t, T, "mavi", [(0, dict(b=.82, x=640, y=1845, poz="dur", bak=(.8, -.5))), (s - .1, dict(poz="sus", duygu="saskin", kasa=.9))], faz=1)
    cit(c, 1900)


def salyan(c, t, T, x, y, b, sapka=True, duygu="gul", bak=(.6, 0)):
    c.save()
    c.translate(x, y)
    c.scale(b * (1 + .06 * sin(t * 6)), b * (1 - .05 * sin(t * 6)))
    e.salyangoz(sapka, k=3.2).koy(c)
    yuz(c, 74, -66, .5, B.ses("salyangoz", T), bak, kirp(t, 1.1), duygu, "#f0c98d", ara=14, q=13, yanak=None, asagi=26, g=30)
    c.restore()


def gec(c, t, D, T):
    u = t / D
    c.save()
    m.ciftlik(c, t * 3, 1.25, 540, 1180)
    c.restore()
    c.set_source_rgba(1, .55, .25, .20 * u)  # güneş kayar, akşam rengi
    c.paint()
    ray(c, 1240)
    tren_(c, t, T, -60, 1240, 2.0, bak=(.9, .3), kasa=.3)
    salyan(c, t, T, ara(430, 700, u), ara(1290, 1225, u), 2.5, sapka=False)
    s8, s9 = by("s08"), by("s09")
    oyna(B, c, t, T, "pitir", [(0, dict(b=.82, x=190, y=1855, poz="dur", bak=(.8, -.6))), (s8 - .1, dict(poz="sevin", kasa=.4)), (s9, dict(poz="bel"))])
    oyna(B, c, t, T, "mavi", [(0, dict(b=.82, x=500, y=1875, bak=(.7, -.6))), (s9 - .2, dict(poz="tut", goz=.45, bas=.12)), (s9 + 1.2, dict(goz=1, bas=.2))], faz=2)
    if t > s9 + .3:
        d.koyun(k=2).koy(c, 930, 1700, 0, 1.6)
        for i in range(3):
            v = ((t - s9) * .6 + i / 3) % 1
            yazi_parca("z", 80, "#ffffff").koy(c, 960 + 60 * v, 1560 - 170 * v, .2, .5 + .6 * v, al=1 - v)
    cit(c, 1910)


def gecti(c, t, D, T):
    m.ciftlik(c, t + 9, 1.0)
    ray(c, 1240)
    kal = max(0, t - .9)
    duman(c, 780 + 260 * kal, 1040, t, 1.5)
    tren_(c, t, T, 480 + 420 * kal * kal + 60 * kal, 1240, duygu="gul", bak=(.5, 0))
    konfeti(c, t - .25, 540, 1250, 26, 1.1)
    oyna(B, c, t, T, "pitir", [(0, dict(b=.82, x=210, y=1825, poz="sevin", zip=36, bak=(.6, -.5)))])
    oyna(B, c, t, T, "mavi", [(0, dict(b=.82, x=520, y=1845, poz="sevin", zip=30, bak=(.5, -.5)))], faz=1)
    hayv(B, c, t, T, "koyun", [(0, dict(x=860, y=1845, b=1.1, zip=26, bak=(-.4, -.4), agiz=.3))])
    cit(c, 1910)


def dongu(c, t, D, T):
    s, s2 = by("s11"), by("s12")
    don = gecis(t, s + .5, s + .9)
    m.ciftlik(c, t + 12, 1.0)
    ray(c, 1240)
    x = ara(180, 210, sinir(t / .4))
    sars = 20 * math.exp(-7 * (t - s2 + .1)) * sin((t - s2 + .1) * 46) if t > s2 - .1 else 0
    tren_(c, t, T, x, 1240, 1.7, sars=sars, bak=(.9, .3), duygu="saskin" if t > s else "gul", kasa=.7 * (t > s))
    c.save()
    c.translate(ara(850, 800, don), 1265)
    c.scale(ara(1, -1, don) if abs(ara(1, -1, don)) > .05 else .05, 1)
    salyan(c, t, T, 0, 0, 2.0, sapka=False, duygu="saskin", bak=(.3, -.6))
    c.restore()
    e.salyangoz  # şapka rayın öbür yanında
    d.esya("sapka").koy(c, 600, 1330, -.2, .42)
    oyna(B, c, t, T, "pitir", [(0, dict(b=.82, x=230, y=1825, bak=(.9, -.5))), (s + .3, dict(poz="sasir", duygu="saskin", kasa=.7))])
    oyna(B, c, t, T, "mavi", [(0, dict(b=.82, x=540, y=1845, bak=(.8, -.5))), (s2 - .1, dict(poz="kork", duygu="uzgun", kasa=.9))], faz=1)
    cit(c, 1910)


ISLER = dict(dur=dur, iz=iz, gec=gec, gecti=gecti, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"iz"})
