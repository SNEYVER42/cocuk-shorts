"""B38 Sepetten Kim Çıktı?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("sepet", .45, [("s01", .15), ("s02", .45), ("s03", .25)]),
    ("golge", .15, [("s04", .55), ("s05", .15), ("s06", .55)]),
    ("kar", .75, [("s07", .55)]),
    ("kay", .30, [("s08", .15), ("s09", .55)]),
    ("dongu", .55, [("s10", .75)]),
])
TOPLAM, by = B.toplam, B.by


def pen(c, t, T, x, y, b=1.0, r=0.0, duygu="gul", bak=(0, 0), goz=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(r)
    c.scale(b, b)
    e.penguen(k=1.6 * max(1, b)).koy(c)
    yuz(c, 0, -238, .95, B.ses("penguen", T), bak, max(goz, kirp(t, .8)), duygu, "#fdfeff", ara=36, q=19, yanak="#f49a9a", asagi=54, g=30)
    c.restore()


def buz(c, t, x, y, al=1.0, n=10):
    for i in range(n):
        u = (t * 1.1 + i / n) % 1
        a = -.4 - 2.3 * (i * 7 % n) / n
        d.bulut("#e6f4ff", ip=False, k=.6).koy(c, x + cos(a) * 330 * u, y + sin(a) * 330 * u, 0, .22 + .4 * u, al=al * (1 - u) * .9)


def sepet(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.ciftlik(c, t, 1.0 + .03 * gecis(t, 0, D))
    P = s3 - .30
    tit = 6 * sin(t * 42) * (t < P)
    yer_golge(c, 600, 1546, 230)
    q = yay(t - P, 9, 6)
    if q > 0:
        pen(c, t, T, 600, ara(1640, 1450, sinir(q)), 1.05, duygu="uzgun", bak=(0, .1))
    e.sepet(t < P, k=2).koy(c, 600 + tit, 1540, .02 * sin(t * 40) * (t < P), 1.35)
    if t >= P:
        u = t - P
        yol(c, [(600 + 500 * u - 170, 1290 - 500 * u), (600 + 500 * u + 160, 1240 - 500 * u), (600 + 500 * u + 190, 1370 - 420 * u), (600 + 500 * u - 120, 1400 - 480 * u)])
        c.set_source_rgba(*renk("#e8505b", max(0, 1 - u * 1.3)))
        c.fill()
    buz(c, t, 600, 1290, 1 if t < P else .4)
    oyna(B, c, t, T, "mavi", [(0, dict(x=210, y=1770, bak=(.8, -.2))), (.35, dict(poz="tut", titre=5, duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=920, y=1790, b=.95, bak=(-.7, -.2), duygu="saskin")), (s2 - .1, dict(poz="sol", kasa=.7)), (P, dict(poz="sasir"))])
    baslik(c, t, "Sepette", "KİM VAR?")


def golge_(c, t, D, T):
    s4, s5, s6 = by("s04"), by("s05"), by("s06")
    m.cayir(c, t, 1.0)
    d.gunes(True, 13).koy(c, 860, 360, t * .1, 1.2)
    kac = gecis(t, s5 - .3, s5 + .1)
    gx = ara(560, 900, kac)
    elips(c, gx, 1530, 210, 46)  # kaçan gölge
    c.set_source_rgba(.15, .3, .2, .38)
    c.fill()
    px = ara(330, 560, gecis(t, .2, .55))
    pen(c, t, T, px, 1530 - 14 * abs(sin(t * 12)) * (t < .6), 1.0, duygu="uzgun", bak=(ara(0, .8, kac), .4), goz=.35)
    for i in range(3):
        u = (t * .9 + i / 3) % 1
        e.damla().koy(c, px - 60 + 60 * i, 1160 + 200 * u, 0, .7, al=1 - u)
    yel = gecis(t, s6 - .1, s6 + .1)
    a = .5 * sin(t * 13) * yel
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1780, bak=(.6, -.3))), (s4 - .05, dict(poz="sasir", duygu="saskin", kasa=.8)), (s6 - .1, dict(poz="sag", duygu="gul"))])
    if yel:
        c.save()
        c.translate(400, 1500)
        c.rotate(.5 + a)
        for k in range(7):  # yelpaze
            c.save()
            c.rotate((k - 3) * .2)
            yol(c, [(0, 0), (-26, -190), (26, -190)], False)
            boya(c, ("#e8505b", "#fdf6e6")[k % 2])
            c.restore()
        c.restore()
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1800, bak=(-.6, -.3), duygu="saskin")), (s5 - .1, dict(poz="yukari_sol", bak=(-.1, -.4), kasa=.8))], faz=1)


def kar_(c, t, D, T):
    s = by("s07")
    m.atolye(c, t, 1.0)
    P = .40
    q = yay(t - P, 8, 5)
    if t < P:
        d.golge_sekil("kare", k=2, r="#eaf4ff").koy(c, 560, 1080, pi / 4 + .1 * sin(t * 20), .8)
        for sx in (-1, 1):  # makas
            c.save()
            c.translate(730, 1130)
            c.rotate(-.9 + sx * (.12 + .12 * sin(t * 30)))
            cizgi(c, [(0, 0), (-150, 0)], 15, "#cfd6de")
            c.restore()
    else:
        e.kar_tanesi("#f4faff", k=5).koy(c, 560, 1000, .3 * sin(t), 5.0 * max(.05, q) * .85)
        konfeti(c, t - P, 560, 1000, 20, 1.0, ("#ffffff", "#cfe6ff"))
    oyna(B, c, t, T, "defne", [(0, dict(x=560, y=1760, b=1.1, poz="tasi", bak=(0, -.8))), (s, dict(bak=(.3, 0)))])
    pen(c, t, T, 200, 1720 - 30 * abs(sin(t * 9)) * (t > P), .75, duygu="saskin" if t < s else "gul", bak=(.6, -.7))
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1800, bak=(-.5, -.9), duygu="saskin")), (P, dict(poz="tasi", kasa=.7))], faz=1)


def kay_(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    m.kar(c, t, 1.0, kay=140 * t)
    yer_golge(c, 640, 1500, 260)
    pen(c, t, T, 560 + 40 * sin(t * 2), 1430, 1.0, 1.35, "gul", (0, -.4))
    for i in range(8):
        u = (t * 1.7 + i / 8) % 1
        elips(c, 480 - 420 * u, 1470 - 80 * u * (i % 3), 16 * (1 - u) + 4, 16 * (1 - u) + 4)
        c.set_source_rgba(1, 1, 1, .9 * (1 - u))
        c.fill()
    c.save()  # Mavi de karnının üstünde kayar
    x = ara(-300, 480, yumusak(sinir((t - s9 + .5) / .8)))
    c.translate(x, 1720)
    c.rotate(1.15)
    oyna(B, c, t, T, "mavi", [(0, dict(x=0, y=160, b=1.05, poz="tasi", bak=(0, -.8)))], faz=1, golge=False)
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=900, y=1800, b=.9, poz="sevin", zip=24, bak=(-.7, -.2)))])


def dongu(c, t, D, T):
    s = by("s10")
    m.ciftlik(c, t + 7, 1.0)
    pen(c, t, T, 230, 1520, .85, bak=(.8, .2), duygu="saskin")
    yer_golge(c, 680, 1546, 230)
    e.sepet(True, k=2).koy(c, 680 + 6 * sin(t * 42) * (t > .25), 1540, .02 * sin(t * 40) * (t > .25), 1.35)
    if t > .3:
        buz(c, t, 680, 1290)
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1830, b=.85, bak=(.7, -.4))), (.4, dict(poz="sasir", kasa=.7, duygu="saskin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1820, bak=(-.6, -.4))), (.35, dict(poz="kork", duygu="saskin", kasa=.9, titre=4))], faz=1)


ISLER = {"sepet": sepet, "golge": golge_, "kar": kar_, "kay": kay_, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"golge", "kar"})
