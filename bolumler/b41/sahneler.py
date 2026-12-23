"""B41 Fotoğraftaki Fazla Kişi Kim?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("cit", .65, [("s01", .55), ("s02", .45)]),
    ("dizil", .55, [("s03", .15), ("s04", .45)]),
    ("makine", .45, [("s05", .20), ("s06", .30)]),
    ("hep", .55, [("s07", 1.35)]),
    ("dongu", .55, [("s08", .95)]),
])
TOPLAM, by = B.toplam, B.by


def goz2(c, x, y, b, t=0.0):
    yuz(c, x, y, b, 0, (.2 * sin(t * 3), 0), kirp(t, .5), "gul", "#33456e", ara=50, q=30, yanak=None, asagi=999, g=1)


def kare(c, t, x, y, b, r, ic):
    """Beyaz kenarlı fotoğraf; ic(c): 600x640 içerik, (0,0) ortası."""
    c.save()
    c.translate(x, y)
    c.rotate(r)
    c.scale(b, b)
    kat(c, lambda c: kutu(c, -350, -390, 700, 860, 10), "#fdfcf6", 11)
    c.save()
    c.rectangle(-310, -350, 620, 660)
    c.clip()
    ic(c)
    c.restore()
    c.restore()


def poz(c, t, yakin=0):
    """Fotoğrafın içi: Pıtır, Mavi ve arkadaki fazladan gözler."""
    c.save()
    c.scale(.62, .62)
    c.translate(-540, -1290)
    m.kasaba(c, 0, 1.0)
    b = (1.0, 1.9)[yakin]
    x, y = ((820, 1060), (560, 1010))[yakin]
    elips(c, x, y, 120 * b, 74 * b)
    c.set_source_rgba(*renk("#33456e"))
    c.fill()
    goz2(c, x, y, 1.05 * b)
    pitir(c, 330, 1720, 1.0, kol1=(2.45, .25), kol2=(-.3, -.25), agiz=.3)
    mavi(c, 720, 1740, 1.05, kol1=.4, kol2=-2.5, agiz=.3)
    c.restore()


def bas_(c, t, a):
    """Deklanşör: kısa, yumuşak kararma (parlama yok)."""
    u = t - a
    if 0 < u < .16:
        c.set_source_rgba(.12, .12, .25, .35 * sin(pi * u / .16))
        c.paint()


def cit(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kasaba(c, t, 1.0)
    P2 = B.son("s01") + .20
    q = yay(t - .15, 9, 6)
    if t < P2:
        kare(c, t, 540, 760, .95 * max(.05, q), -.05, lambda c: poz(c, t, 0))
    else:
        kare(c, t, 540, 760, .95, -.05, lambda c: poz(c, t, 0))
        kare(c, t, 560, 780, 1.0 * max(.05, yay(t - P2 - .1, 9, 6)), .05, lambda c: poz(c, t, 1))
    bas_(c, t, .02)
    bas_(c, t, P2)
    oyna(B, c, t, T, "pitir", [(0, dict(x=270, y=1790, bak=(.4, -1))), (s1 - .1, dict(poz="yukari", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1810, bak=(-.4, -1))), (s2 - .1, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    baslik(c, t, "Bu gözler", "KİMİN?", y=190, bitis=1.7)


def dizil(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.meydan(c, t, 1.0)
    tren(B, c, t, T, 560, 1240, 1.25)
    for i, (tur, x) in enumerate((("koyun", 170), ("tavuk", 930))):
        hayv(B, c, t, T, tur, [(0, dict(x=x, y=1490, b=1.05, zip=10))], faz=i)
    fare(B, c, t, T, 760, 1480, .7)
    oyna(B, c, t, T, "defne", [(0, dict(x=520, y=1540, b=.88, bak=(0, .2)))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1780, b=1.0, bak=(.6 * sin(t * 5), -.4), poz="sag")), (s3 + .5, dict(poz="sevin")), (s4 + .4, dict(poz="sasir", duygu="saskin", bak=(0, 0), kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=750, y=1800, b=1.05, bak=(-.4, -.3))), (s4 - .1, dict(poz="yukari", bak=(0, .1), duygu="saskin", kasa=.9))], faz=1)


def mak(c, t, T, x, y, b=1.0, duygu="gul", bak=(0, 0)):
    e.makine(k=1.8 * max(1, b)).koy(c, x, y, .03 * sin(t * 3), b)
    # gözler flaş kutusunun altında, ağız objektifin altında
    yuz(c, x, y - 58 * b, 1.0 * b, 0, bak, kirp(t, .6), duygu, "#5fb3b4", ara=96, q=28, yanak="#f49a9a", asagi=999, g=1)
    a = B.ses("makine", T)
    elips(c, x, y + 98 * b, 24 * b, (5 + 15 * a) * b)
    boya(c, "#7a2f3a")


def makine_(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    m.boyama(c, t, 1.0)
    mak(c, t, T, 560, 1080 - 20 * zipla(t, .1, 1, .3, 1), 1.55, "uzgun" if t < s6 else "gul", bak=(.1, .5))
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1780, bak=(.6, -.8), duygu="saskin", kasa=.8, poz="sasir")), (s6 - .1, dict(poz="sag", duygu="gul", kasa=.1))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=850, y=1800, bak=(-.6, -.8), duygu="saskin", kasa=.8)), (s5 + .6, dict(poz="tut", duygu="gul", kasa=0))], faz=1)


def grup(c, t, T, canli=True):
    """Bütün kadro yay biçiminde; üstte boş gökyüzü."""
    t2 = t if canli else 0
    m.aksam(c, t2, 1.0, gunes=False)
    cinar(B, c, t2, T, 700, 1330, .86, don=.08, bak=(-.1, .3))
    e.kardan(k=1).koy(c, 90, 1330, 0, .55)
    yuz(c, 90, 1074, .55, .2, (.2, 0), 0, "gul", "#ffffff", ara=36, q=17, asagi=52, g=44)
    ejder(B, c, t2, T, 960, 1400, .62)
    hayv(B, c, t2, T, "koyun", [(0, dict(x=170, y=1530, b=.95, agiz=.3))])
    hayv(B, c, t2, T, "tavuk", [(0, dict(x=930, y=1560, b=.95, agiz=.3))])
    e.penguen(k=1).koy(c, 330, 1520, 0, .55)
    yuz(c, 330, 1390, .52, .3, (0, 0), 0, "gul", "#fdfeff", ara=36, q=19, asagi=54, g=30)
    e.kostebek(k=1).koy(c, 780, 1530, 0, .62)
    yuz(c, 780, 1430, .56, .3, (0, 0), 0, "gul", "#6b5a63", ara=34, q=18, asagi=36, g=34)
    oyna(B, c, t2, T, "defne", [(0, dict(x=560, y=1580, b=.85, poz="sevin"))])
    mak(c, t2, T, 560, 1640, .72)
    fare(B, c, t2, T, 400, 1700, .55)
    e.yavru(0, k=1.2).koy(c, 730, 1720, 0, .62)
    yuz(c, 685, 1648, .4, .3, (0, 0), 0, "gul", "#9ccb68", ara=24, q=15, asagi=32, g=28)
    oyna(B, c, t2, T, "pitir", [(0, dict(x=230, y=1810, b=.88, poz="sevin", zip=16))])
    oyna(B, c, t2, T, "mavi", [(0, dict(x=870, y=1820, b=.95, poz="sevin", zip=16))], faz=1)


def hep(c, t, D, T):
    s = by("s07")
    grup(c, t, T)
    P = B.son("s07") + .15
    bas_(c, t, P)
    q = yay(t - P - .15, 9, 6)
    if q > 0:
        def ic(c):
            c.save()
            c.scale(.575, .575)
            c.translate(-540, -1180)
            grup(c, 1.0, -9, False)
            c.restore()
        kare(c, t, 540, 900, 1.35 * max(.05, q), -.04, ic)


def dongu(c, t, D, T):
    s = by("s08")
    m.meydan(c, t, 1.0)

    def ic(c):
        c.save()
        c.scale(.575, .575)
        c.translate(-540, -1180)
        grup(c, 1.0, -9, False)
        q = gecis(t, .15, .45)
        elips(c, 300, 790, 170 * q + .1, 92 * q + .1)
        c.set_source_rgba(*renk("#4a3f78"))
        c.fill()
        if q > .6:
            goz2(c, 300, 790, 1.5, t)
        c.restore()
    kare(c, t, 540, 780, 1.12, .03 * sin(t * 2), ic)
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1820, b=1.05, bak=(-.4, -1))), (s - .15, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=260, y=1820, b=.95, bak=(.4, -1))), (s, dict(poz="yukari", duygu="saskin", kasa=.9))])


ISLER = {"cit": cit, "dizil": dizil, "makine": makine_, "hep": hep, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"makine"})
