"""B11 Zıplayan Kutuda Kim Var?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("hik", .45, [("s01", .15), ("s02", .15), ("s03", .25)]),
    ("konf", .55, [("s04", .20), ("s05", .35)]),
    ("ac", .35, [("s06", .75), ("s07", .12), ("s08", .35)]),
    ("resim", .75, [("s09", .85)]),
    ("dongu", .65, [("s01'", .20), ("s10", .70)]),
])
TOPLAM, by = B.toplam, B.by


def kutu3(c, x, y, b, hop=0.0, kap=0.0, r=0.0, esne=0.0):
    """kap: kapak açıklığı 0..1."""
    c.save()
    c.translate(x, y - hop)
    c.rotate(r)
    c.scale(b * (1 + esne), b * (1 - esne))
    e.kutu_(k=1.6).koy(c)
    e.kapak(k=1.6).koy(c, 150 * kap * .5, -232 - 150 * kap, .5 * kap)
    c.restore()


def hop_(t, a, boy=150):
    u = (t - a) / .42
    return boy * sin(pi * u) if 0 < u < 1 else 0


def hik(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.atolye(c, t, 1.0 + .04 * gecis(t, 0, D))
    e.calisma_masa(k=1.4).koy(c, 560, 1560, 0, 1.15)
    h = hop_(t, s1) + hop_(t, s3 - .1) + hop_(t, .02, 60)
    kutu3(c, 560, 1235, .95, h, .25 * (h > 20), .10 * sin(t * 22) * (h > 5), .06 * math.exp(-8 * max(0, t - s1 - .42)) * sin(max(0, t - s1 - .42) * 30))
    oyna(B, c, t, T, "pitir", [(0, dict(x=190, y=1740, bak=(.8, -.6), duygu="saskin")), (s2 - .1, dict(poz="sag", kasa=.7))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1750, bak=(-.8, -.7), duygu="saskin")), (s3 - .1, dict(poz="kork", kasa=.9, titre=2))], faz=1)
    baslik(c, t, "Zıplayan kutuda", "KİM VAR?")


def konf(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.boyama(c, t, 1.0, gok=("#8d6cc0", "#e8a0b8", "#ffe2b0"))
    d.isin(20, "#fff3c4", 5).koy(c, 540, 1100, t * .2, 1.0, al=.5)
    yer_golge(c, 540, 1610, 240)
    acik = .55 * yay(t - .12, 12, 6)
    kutu3(c, 540, 1600, 1.5, hop_(t, .05, 90), acik, .03 * sin(t * 20))
    konfeti(c, t - .15, 540, 1200, 34, 1.15)
    p = gecis(t, s5 - .35, s5 - .1)
    if p:  # görünen pati
        c.save()
        c.translate(420, 1235 - 70 * p)
        c.rotate(.12 * sin(t * 12))
        cizgi(c, [(0, 80), (0, 10)], 54, "#5cab6a")
        elips(c, 0, 0, 42, 38)
        boya(c, "#6dbd7a")
        for i in (-1, 0, 1):
            elips(c, i * 22, -30, 10, 13)
            boya(c, "#f7ecc4")
        c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=150, y=1790, poz="sevin", bak=(.7, -.7), zip=24)), (s5, dict(poz="sasir", zip=0))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1790, bak=(-.7, -.7), poz="sasir", duygu="saskin")), (s5 - .1, dict(poz="sol", kasa=.7))], faz=1)


def ejder(c, t, T, x, y, b, hop=0.0, bak=(0, 0), duygu="gul"):
    c.save()
    c.translate(x, y - hop)
    c.scale(b, b)
    e.ejderha(k=1.7).koy(c)
    yuz(c, 0, -228, .95, B.ses("ejderha", T), bak, kirp(t, .6), duygu, "#6dbd7a", ara=36, q=21, yanak="#f2a04a", asagi=44, g=40)
    c.restore()


def ac(c, t, D, T):
    s6, s7, s8 = by("s06"), by("s07"), by("s08")
    P = s7 - .45
    m.atolye(c, t + 4, 1.08, 560, 1150)
    q = yay(t - P, 10, 6)
    hk = s7 + .75
    if q > 0:
        ejder(c, t, T, 560, ara(1500, 1235, sinir(q)), 1.15 * min(1, sinir(q) + .2), hop_(t, hk, 80), (-.2, -.1), "gul")
    e.calisma_masa(k=1.4).koy(c, 560, 1560, 0, 1.15)
    c.save()  # kutunun ön yüzü
    c.rectangle(0, 1080 if q <= 0 else 1090, 1080, 300)
    c.clip()
    kutu3(c, 560, 1235, .95, 0, 0) if q <= 0 else e.kutu_(k=1.6).koy(c, 560, 1235, 0, .95, .60)
    c.restore()
    if q > 0:
        e.kapak(k=1.6).koy(c, ara(560, 850, sinir(q)), ara(1015, 1330, sinir(q) ** 2), 1.2 * sinir(q), .95)
    konfeti(c, t - hk - .1, 560, 950, 26, 1.0)
    oyna(B, c, t, T, "defne", [(0, dict(x=250, y=1740, poz="sasir", bak=(.6, -.2))), (P - .25, dict(poz="sag", bak=(.8, -.3)))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=900, y=1780, b=.95, bak=(-.7, -.4), duygu="saskin")), (s8 - .1, dict(poz="sevin", kasa=.4, zip=20, duygu="gul"))])


def resim(c, t, D, T):
    s = by("s09")
    m.atolye(c, t + 8, 1.0)
    q = gecis(t, .15, .75)
    yer_golge(c, 560, 1500, 300)
    e.resim(q >= .98, k=1.8).koy(c, 560, 980, .02 * sin(t * 2), 1.35)
    if q < .98:
        for i in range(40):
            u = sinir(q * 1.5 - (i % 10) * .05)
            a = pi * (i + .5) / 40
            r = (300, 250, 200, 150)[i % 4]
            d.yaprak(("#e8505b", "#f2943c", "#f7c548", "#67b35a", "#4c8fd0")[i % 5], 1.4, 1).koy(c, ara(930, 560 + cos(a) * r, u), ara(1500, 1130 - sin(a) * r, u), u * 5, .9)
    ejder(c, t, T, 860, 1660, .9, hop_(t, .1, 60), (-.6, -.7))
    oyna(B, c, t, T, "defne", [(0, dict(x=230, y=1720, poz="sasir", bak=(.6, -.6), duygu="saskin")), (s - .1, dict(poz="sevin", duygu="gul", kasa=.3))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=520, y=1790, b=.9, bak=(.1, -.9))), (s + .8, dict(poz="tasi"))], faz=1)


def dongu(c, t, D, T):
    s1, s2 = by("s01'"), by("s10")
    m.oda(c, t, 1.0)
    h = hop_(t, s1, 120) + hop_(t, s2 + .5, 90)
    c.save()
    c.translate(540, 760 - h)
    c.rotate(.12 * sin(t * 24) * (h > 4))
    e.resim(True, k=1.6).koy(c, 0, 0, 0, .95)
    c.restore()
    konfeti(c, t - s1 - .1, 540, 700, 14, .7)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1690, bak=(.5, -.8))), (s1 + .1, dict(poz="sasir", duygu="saskin", kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=840, y=1700, bak=(-.4, -.8))), (s1 + .15, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(hik=hik, konf=konf, ac=ac, resim=resim, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"resim"})
