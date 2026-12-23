"""B22 Şapkadan Şapka Çıkıyor!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("cikar", .55, [("s01", .35), ("s02", .45)]),
    ("kule", .35, [("s03", .25), ("s04", .35)]),
    ("herkes", .45, [("s05", .45)]),
    ("fare", .45, [("s06", .20), ("s07", .45)]),
    ("dongu", .55, [("s08", .65)]),
])
TOPLAM, by = B.toplam, B.by


def sap(c, x, y, b, r=0.0):
    d.esya("sapka", k=1.6 * max(1, b)).koy(c, x, y, r, b)


def cikar(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kasaba(c, t, 1.0 + .03 * gecis(t, 0, D))
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1690, bak=(.8, -.5))), (s2 - .1, dict(poz="sevin", zip=30))])
    sapkali(B, c, t, T, "mavi", [(0, dict(x=640, y=1720, bak=(0, -.9), poz="tasi")), (s1, dict(duygu="saskin", kasa=.7))], b=1.3, faz=1)
    for i, a in enumerate((.25, s2 + .1, s2 + .55, s2 + 1.0)):  # çıkan şapkalar yana uçar
        u = t - a
        if 0 < u < .9:
            s = -1 if i % 2 else 1
            sap(c, 640 + s * 520 * u, 1174 - 520 * u + 900 * u * u, 1.23, s * u * 4)
    baslik(c, t, "Şapkadan", "ŞAPKA ÇIKTI!")


def kule(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.boyama(c, t, 1.0)
    n = int(ara(3, 14, gecis(t, 0, s3)))
    P = s4 - .25
    sal = .10 * sin(t * 5) * gecis(t, s3 - .3, s3)
    oyna(B, c, t, T, "mavi", [(0, dict(x=540, y=1740, poz="tasi", bak=(0, -1), duygu="saskin", kasa=.8, b=1.05)), (P, dict(poz="kork"))], faz=1)
    for i in range(n):
        y = 1740 - 441 - 62 * i
        if t < P:
            sap(c, 540 + sal * (i * 62) * (1 + i * .04), y, 1.0, sal * i * .35)
        else:
            u = t - P
            vx = ((i * 37) % 13 - 6) * 75
            sap(c, 540 + vx * u, y - 160 * u + 760 * u * u, 1.0, u * ((i % 5) - 2) * 2)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1780, b=.9, bak=(.6, -1))), (s3 - .1, dict(poz="sasir", duygu="saskin", kasa=.8))])


def herkes(c, t, D, T):
    s = by("s05")
    m.meydan(c, t, 1.0)
    tren(B, c, t, T, 520, 1330, 1.25)
    hayv(B, c, t, T, "koyun", [(0, dict(x=180, y=1590, b=1.05, zip=16, bak=(.3, -.6), agiz=.2))])
    hayv(B, c, t, T, "tavuk", [(0, dict(x=900, y=1590, b=1.05, zip=16, bak=(-.3, -.6), agiz=.2))])
    for i, (x, y, b) in enumerate(((735, 1195, .55), (180, 1300, .75), (900, 1310, .65))):
        q = sinir((t - .1 - .15 * i) / .3)
        sap(c, x, ara(-100, y, q * q) - 16 * abs(sin(t * 9)) * (i > 0) * (q >= 1), b, .08 * sin(t * 4 + i))
    oyna(B, c, t, T, "pitir", [(0, dict(x=380, y=1850, b=.78, poz="sevin", bak=(.2, -.4), zip=30))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=680, y=1860, b=.85, bak=(0, -.3), duygu="saskin")), (s, dict(poz="tasi", duygu="gul"))], faz=1)


def fare_(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.cayir(c, t, 1.0)
    P = s6 - .25
    q = yay(t - P, 10, 6)
    tit = 8 * sin(t * 40) * (t < P)
    if q > 0:
        fare(B, c, t, T, 540, 1600, 1.25 * min(1.05, q), bak=(ara(0, .7, gecis(t, s7, s7 + .2)), 0))
    sap(c, 540 + tit, ara(1545, 1350, min(1.1, q)) if q > 0 else 1545, ara(1.7, 1.25, sinir(q)), .05 * sin(t * 30) * (t < P))
    oyna(B, c, t, T, "pitir", [(0, dict(x=180, y=1720, b=.95, bak=(.8, -.1), duygu="saskin")), (P, dict(poz="sasir", kasa=.5, duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=890, y=1740, bak=(-.8, -.1), duygu="saskin")), (s7 - .1, dict(poz="sol", duygu="gul"))], faz=1)
    on_cali(c, t)


def dongu(c, t, D, T):
    s = by("s08")
    m.kasaba(c, t, 1.0)
    fare(B, c, t, T, 540, 1680, 1.7, bak=(0, -.9), duygu="saskin" if t > .3 else "gul")
    sap(c, 540, 1285, 1.45)
    u = t - .25
    if 0 < u < 1:
        sap(c, 540 + 520 * u, 1210 - 420 * u + 800 * u * u, 1.45, u * 4)
    oyna(B, c, t, T, "pitir", [(0, dict(x=160, y=1760, b=.9, bak=(.7, -.2))), (s, dict(poz="sasir", kasa=.7, duygu="saskin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1770, b=.95, bak=(-.7, -.2))), (s, dict(poz="kork", kasa=.7, duygu="saskin"))], faz=1)


ISLER = dict(cikar=cikar, kule=kule, herkes=herkes, fare=fare_, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kule", "fare"})
