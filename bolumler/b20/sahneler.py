"""B20 Fener Sönünce Ne Oldu?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("son", .75, [("s01", .20), ("s02", .35)]),
    ("tek", .35, [("s03", .20), ("s04", .45)]),
    ("resim", .55, [("s05", .20), ("s06", .30)]),
    ("biz", .75, [("s07", .55)]),
    ("ev", .35, [("s08", 1.05)]),
    ("dongu", 1.05, [("s09", .65)]),
])
TOPLAM, by = B.toplam, B.by


def nokta(c, x, y, b=1.0, al=1.0):
    isik(c, x, y, 62 * b, "#ffe37a", .9 * al)
    elips(c, x, y, 8 * b, 8 * b)
    c.set_source_rgba(1, .98, .75, al)
    c.fill()


def bocek_(c, t, T, x, y, b=1.0, ses=False, bak=(0, 0), yon=1):
    y += 12 * sin(t * 4 + x)
    isik(c, x + 14 * b * yon, y + 8 * b, 170 * b, "#ffe37a", .7 + .15 * sin(t * 7 + x))
    c.save()
    c.translate(x, y)
    c.scale(b * yon, b * (1 + .06 * sin(t * 40)))
    e.bocek(k=1.6 * max(1, b)).koy(c)
    c.restore()
    if b > .9:
        yuz(c, x - 28 * b * yon, y - 2 * b, .36 * b, B.ses("bocek", T) if ses else 0, bak, kirp(t, .9), "gul", "#6b4a2a", ara=26, q=18, yanak=None, asagi=30, g=26)


def koyu(c, al):
    c.set_source_rgba(.06, .09, .26, al)
    c.paint()


def fener_(c, t, x, y, b, yan, sal=0.0):
    if yan > 0:
        isik(c, x, y + 100 * b, 520 * b, "#ffc95a", .85 * yan)
    e.fener(yan > .4, k=1.6 * max(1, b)).koy(c, x, y, sal, b)


def son(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    K = .48
    yan = (1 - gecis(t, K, K + .08)) * (1 if t < .25 or t > .33 else .3)
    m.yazgece(c, t, 1.0)
    koyu(c, .16 + .30 * (1 - yan))
    fener_(c, t, 560, 1290, 1.15, yan, .05 * sin(t * 3))
    oyna(B, c, t, T, "pitir", [(0, dict(x=330, y=1680, poz="sag", bak=(.6, .1))), (K, dict(duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=790, y=1710, bak=(-.6, 0))), (K, dict(poz="kork", duygu="saskin", kasa=.8)), (s2 - .2, dict(poz="sasir", bak=(0, .1)))], faz=1)
    p = gecis(t, s2 - .3, s2 - .05)
    if p:  # burnun üstünde ışık
        isik(c, 790, 1402, 130 * p, "#ffe37a", .55 * p)
        bocek_(c, t, T, 805, 1395, .5 * p)
    baslik(c, t, "Fener sönünce", "NE OLDU?")


def tek(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.yazgece(c, t, 1.12, 540, 1200)
    koyu(c, .34)
    oyna(B, c, t, T, "mavi", [(0, dict(x=740, y=1760, b=1.3, poz="dur", bak=(-.2, -.5), kasa=.4)), (s4 - .1, dict(poz="yukari_sol", bak=(-.5, -.9)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=280, y=1740, b=1.1, poz="sag", bak=(.8, -.4)))])
    bocek_(c, t, T, 590, 1130, 1.2, bak=(-.3, .2))
    for i in range(18):
        q = gecis(t, s4 - .2 + .05 * i, s4 + .3 + .05 * i)
        if q:
            a = i * 2.4
            bocek_(c, t + i, T, ara(540 + cos(a) * 1000, 90 + (i * 397) % 920, q), ara(500 + sin(a) * 900, 330 + (i * 251) % 620, q), .42 + .08 * (i % 3), yon=1 if i % 2 else -1)


def halka(n, f):
    return [f(i / n * 2 * pi) for i in range(n)]


def yildiz_(n):
    k = [(sin(i * pi / 5) * (1 if i % 2 == 0 else .45), -cos(i * pi / 5) * (1 if i % 2 == 0 else .45)) for i in range(10)]
    return [(ara(k[int(u) % 10][0], k[(int(u) + 1) % 10][0], u % 1), ara(k[int(u) % 10][1], k[(int(u) + 1) % 10][1], u % 1)) for u in (i * 10 / n for i in range(n))]


KALP = halka(44, lambda a: (.062 * 16 * sin(a) ** 3, -.062 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a))))
YILDIZ = yildiz_(44)


def resim(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    m.yazgece(c, t, 1.0)
    koyu(c, .40)
    q = gecis(t, .05, .6)
    r = gecis(t, s6 - .3, s6 + .2)
    for i in range(44):
        x, y = ara(YILDIZ[i][0], KALP[i][0], r), ara(YILDIZ[i][1], KALP[i][1], r)
        nokta(c, ara((i * 197) % 1080, 540 + 300 * x, q) + 5 * sin(t * 4 + i), ara((i * 311) % 1300, 680 + 300 * y, q) + 5 * cos(t * 4 + i), 1.0)
    bocek_(c, t, T, 560, 1180, 1.35, ses=True, bak=(0, .1))
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1700, poz="yukari", bak=(.5, -1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=860, y=1730, poz="tasi", bak=(-.5, -1), duygu="saskin"))], faz=1)


def yuz_nokta(tur):
    """Işık noktalarıyla portre: tur 0 Mavi (yuvarlak kulak), 1 Pıtır (sivri kulak, kuyruk)."""
    p = halka(26, lambda a: (cos(a) * 1.0, sin(a) * .86))
    if tur == 0:
        p += [(s * (.86 + .34 * cos(a)), -.72 + .34 * sin(a)) for s in (-1, 1) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.2) if not (s * cos(a) < -.3 and sin(a) > 0)]
    else:
        p += [(s * x, y) for s in (-1, 1) for x, y in ((.92, -.55), (.95, -.86), (.96, -1.2), (.74, -1.04), (.5, -.92))]
    p += [(s * .38, -.12) for s in (-1, 1)] + [(-.26, .36), (-.12, .45), (.04, .47), (.18, .42), (.3, .32)]
    return p


def biz(c, t, D, T):
    s = by("s07")
    m.yazgece(c, t, 1.0)
    koyu(c, .46)
    for j, (cx, tur) in enumerate(((290, 1), (790, 0))):
        for i, (x, y) in enumerate(yuz_nokta(tur)):
            q = gecis(t, .05 + .008 * i, .5 + .008 * i)
            nokta(c, ara((i * 197 + j * 400) % 1080, cx + 185 * x, q) + 3 * sin(t * 4 + i), ara((i * 311) % 1300, 720 + 185 * y, q) + 3 * cos(t * 4 + i), .8)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1690, poz="sasir", bak=(0, -1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1710, bak=(0, -1), duygu="saskin")), (s - .1, dict(poz="sevin", duygu="gul", zip=30))], faz=1)


def ev(c, t, D, T):
    s = by("s08")
    P = s + .9
    m.yazgece(c, t, 1.0)
    koyu(c, .26)
    yan = gecis(t, P, P + .4)
    isik(c, 560, 1380, 560, "#ffd34a", .75 * yan)
    cizgi(c, [(250, 1560), (560, 1590), (870, 1560)], 26, "#7a5232")
    for i, (x, b) in enumerate(((350, 1.25), (560, 1.6), (770, 1.25))):
        e.kagit_ev(yan > .3 + .2 * i, k=2).koy(c, x, 1560, 0, b * yay(t - .1 * i - .05, 9, 6) + .001)
    for i in range(12):
        q = gecis(t, P + .04 * i, P + .5 + .04 * i)
        x0, y0 = 90 + (i * 397) % 920, 330 + (i * 251) % 600
        if q < 1:
            bocek_(c, t + i, T, ara(x0, (350, 560, 770)[i % 3], q), ara(y0, 1470, q), .45 * (1 - .6 * q), yon=1 if i % 2 else -1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1800, poz="sag", bak=(.8, -.5))), (P, dict(poz="sevin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1800, bak=(-.8, -.5))), (P, dict(poz="tut", bas=.12))], faz=1)


def dongu(c, t, D, T):
    s = by("s09")
    K = .78
    yan = (1 - gecis(t, K, K + .08)) * (1 if t < .55 or t > .63 else .3)
    m.yazgece(c, t, 1.0)
    koyu(c, .16 + .34 * (1 - yan))
    fener_(c, t, 560, 1290, 1.15, yan, .05 * sin(t * 3))
    oyna(B, c, t, T, "pitir", [(0, dict(x=330, y=1680, poz="sevin", bak=(.6, .1))), (K, dict(poz="sag", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=790, y=1710, bak=(-.6, 0))), (K, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(son=son, tek=tek, resim=resim, biz=biz, ev=ev, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"resim"})
