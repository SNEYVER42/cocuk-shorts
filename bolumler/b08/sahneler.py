"""B08 Ormandaki Dev Düğme Kimin?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("gel", .55, [("s01", .20), ("s02", .30)]),
    ("cek", .45, [("s03", .15), ("s04", .75)]),
    ("dik", .55, [("s05", .15), ("s06", .35)]),
    ("ort", .95, [("s07", .55)]),
    ("dongu", .75, [("s08", .30), ("s09", .55)]),
])
TOPLAM, by = B.toplam, B.by


def dugme_(c, x, y, b, r=0.0):
    yer_golge(c, x, y + 200 * b, 190 * b)
    e.dugme(k=1.4).koy(c, x, y, r, b)


def ipl(c, pts, kal=12):
    cizgi(c, [(x, y + 4) for x, y in pts], kal, "#8f2320")
    cizgi(c, pts, kal - 4, "#e8504a")


def gel(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    q = sinir(t / .5)
    x = ara(1350, 690, 1 - (1 - q) ** 2)
    sars = 10 * math.exp(-7 * (t - .5)) * sin((t - .5) * 44) if t > .5 else 0
    m.cam(c, t, 1.0 + .03 * gecis(t, .5, D), 540, 960 + sars)
    ipl(c, [(x + 40, 1330), (900, 1250), (1200, 1290)])
    dugme_(c, x, 1330, 1.05, (x - 690) * .006)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1680, bak=(.9, -.3), poz="kork", duygu="saskin", kasa=.8)), (s2, dict(poz="dur"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=480, y=1740, bak=(.8, -.5), poz="kork", duygu="saskin", kasa=.8)), (s2 - .1, dict(poz="yukari", bak=(.6, -.8), kasa=.5))], faz=1)
    toz(c, t - .5, 690, 1540, 260)
    baslik(c, t, "Bu dev düğme", "KİMİN?")


def cek(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    hizli = gecis(t, s4 - .25, s4 + .1)
    kay = 1500 * max(0, t - s4 + .2) * hizli
    m.cam(c, t, 1.0, kay=kay % 460 if hizli else 0, egim=.05 * hizli)
    ger = gecis(t, .1, .5)
    y = 1500 - 14 * abs(sin(t * 16)) * hizli
    ipl(c, [(640, y - 60), (880, ara(1500, y - 150, ger)), (1200, y - 240)], 14)
    if hizli:
        for i in range(7):
            x = ((i * 311) - 2600 * t) % 1500 - 300
            cizgi(c, [(x, 700 + i * 130), (x + 210, 700 + i * 130)], 8, "#ffffff")
    c.save()
    c.translate(520, y)
    c.scale(1.7, .55)
    e.dugme(k=1.8).koy(c, 0, 0, t * 1.2 * hizli)
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=360, y=1500, poz="sag", bak=(.9, 0), duygu="saskin", kasa=.6)), (s4 - .2, dict(poz="kork", egim=-.12))], golge=False)
    oyna(B, c, t, T, "mavi", [(0, dict(x=650, y=1530, bak=(.8, .2), kasa=.5, duygu="saskin")), (s4 - .2, dict(poz="sarkar", egim=-.14, titre=3, kasa=.9))], golge=False, faz=1)


def dik(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    m.cam(c, t + 3, 1.0)
    # yere yayılan dev battaniye
    c.save()
    c.translate(560, 1560)
    c.scale(1.0, .42)
    e.battaniye().koy(c, 0, 0, 0, 1.05)
    c.restore()
    dugme_(c, 240, 1700, .5)
    el = sin(t * 8)
    ipl(c, [(300, 1690), (520, 1560), (760 + 20 * el, 1330 - 30 * el)], 10)
    oyna(B, c, t, T, "defne", [(0, dict(x=780, y=1560, b=1.05, poz="tut", bak=(-.3, .6))), (s5 + .3, dict(bak=(-.8, 0))), (s6, dict(poz="sag"))])
    cizgi(c, [(700 + 20 * el, 1290 - 30 * el), (740 + 20 * el, 1360 - 30 * el)], 9, "#cfd6de")  # iğne
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1590, poz="sasir", bak=(.8, -.1), kasa=.6)), (s6, dict(poz="dur", kasa=0))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=460, y=1780, b=.95, bak=(.6, -.5), bas=.1)), (s6, dict(bak=(.7, -.5)))], faz=1)


def ort(c, t, D, T):
    s = by("s07")
    q = yumusak(sinir((t - .1) / .75))
    m.aksam(c, t, 1.0, gunes=False)

    def ustu(c):
        e.battaniye(k=1.4).koy(c, 0, ara(-900, 20, q), .02 * sin(t * 2), 1.02)
        if q > .97:
            e.dugme(k=.8).koy(c, -300, -90, 0, .34 * yay(t - .9, 12, 7) + .001)
    c.save()
    cinar(B, c, t, T, 640, 1560, .95, don=.05, bak=(-.2, -.3), goz=1.05 * gecis(t, s - .1, s + .15) * (1 - gecis(t, s + 1.6, s + 1.8)), ustu=None)
    c.translate(640, 1560 - 278 * .95)
    c.scale(.95, .95)
    ustu(c)
    for i, x in enumerate((-250, -60, 120, 270)):  # battaniyeden taşan ağaç tepeleri
        d.cam(i + 1, ("#2f6a4a", "#3f8055", "#5a9a60"), k=1).koy(c, x, -250 + abs(x) * .28, .02 * sin(t * 1.6 + i), .42)
    c.restore()
    oyna(B, c, t, T, "defne", [(0, dict(x=200, y=1790, b=.8, poz="tasi", bak=(.7, -.7))), (.9, dict(poz="sevin"))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=520, y=1810, b=.8, poz="tasi", bak=(.2, -.9))), (.9, dict(poz="sevin", zip=22))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=850, y=1810, b=.8, poz="tasi", bak=(-.2, -.9))), (.9, dict(poz="sevin", zip=18))], faz=1)


def dongu(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    m.cam(c, t + 6, 1.0)
    kop = s8 - .35
    esne = gecis(t, 0, .3) * (1 - gecis(t, kop + .3, kop + .6))
    c.save()
    c.translate(300, 0)
    cinar(B, c, t, T, 640, 1480, .85, agiz=.9 * esne, goz=1.05 * esne, don=-.10 * esne)
    c.translate(640, 1480 - 278 * .85)
    c.scale(.85, .85)
    e.battaniye(k=1.3).koy(c, 0, 20, 0, 1.02 + .03 * esne)
    c.restore()
    u = max(0, t - kop)
    if u == 0:
        e.dugme(k=.8).koy(c, 685, 1160, 0, .3 + .02 * esne)
    else:
        v = sinir(u / 1.5)
        dugme_(c, ara(685, 540, v), 1160 - 420 * sin(pi * sinir(u / .6)) * (u < .6) + ara(0, 330, sinir(u / .6) ** 2) + 60 * abs(sin(u * 6)) * (u > .6) * (1 - v), ara(.3, .8, v), -u * 5 * (1 - v))
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1770, bak=(.8, -.5))), (kop, dict(poz="sasir", duygu="saskin", kasa=.7)), (s9, dict(poz="kork", bak=(.6, -.1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=870, y=1790, bak=(-.2, -.7))), (kop, dict(poz="kork", duygu="saskin", kasa=.9, bak=(-.5, -.6)))], faz=1)


ISLER = dict(gel=gel, cek=cek, dik=dik, ort=ort, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"dik", "ort"})
