"""B21 Dev Saklanabilir mi?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("ara", .45, [("s01", .15), ("s02", .15), ("s03", .30)]),
    ("nerede", .35, [("s04", .15), ("s05", .12), ("s06", .30)]),
    ("kurabiye", .35, [("s07", .35), ("s08", .30)]),
    ("sobe", .35, [("s09", .20), ("s10", .45)]),
    ("dongu", .35, [("s11", .75)]),
])
TOPLAM, by = B.toplam, B.by


def sakli(c, t, x=700, y=1230, b=1.0, hop=0.0, goz_=(0, 0), agiz=0.0, sars=0.0):
    """Saklandığını sanan dev: sırtındaki orman ve gözleri tepenin ardından görünür."""
    c.save()
    c.translate(x + sars, y - hop + 110)
    c.scale(.95 * b, .95 * b)

    def sirt(c):
        for i, (xx, yy, bb, g) in enumerate(((-330, -170, .50, 0), (-245, -240, .62, 1), (-60, -300, .55, 0), (90, -310, .64, 2), (220, -250, .66, 2), (330, -170, .52, 0))):
            (d.cam(i + 1, ("#2f6a4a", "#3f8055", "#5a9a60"), k=.95) if g == 0 else d.agac(i + 1, m.GUZ[g - 1], k=.9)).koy(c, xx, yy, .02 * sin(t * 2 + i) + sars * .004, bb)
        d.orman_sirti(k=1.4).koy(c, 0, 18, 0, 1.06, 1.08)
    cinar_govde(c, sirt, 0, 0, 1.4)
    c.restore()
    c.save()
    c.translate(x - 330 * b + sars, y - 40 * b - hop)
    cinar_bas(c, 0, 0, .8 * b, k=1.4, bak=goz_, kirp=kirp(t, 1.4), agiz=agiz, boyun=False)
    c.restore()


def tepe_on(c, y=1330):
    d.tepe(12, "#5f8a56", w=2600, ot="#48734f", dalga=24).koy(c, 640, y)


def ara_(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cam(c, t, 1.0 + .03 * gecis(t, 0, D))
    sakli(c, t, 720, 1190, 1.0, goz_=(-.3, .6))
    tepe_on(c)
    oyna(B, c, t, T, "pitir", [(0, dict(x=840, y=1700, poz=((2.2, 1.5), (-2.2, -1.5)), goz=1.05, bas=.12)), (s1 + .9, dict(poz="sevin", goz=0, bas=0, bak=(-.3, -.2))), (s3 - .1, dict(poz="sus", bak=(-.8, 0)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=470, y=1750, bak=(.6, 0))), (s2 - .1, dict(poz="yukari_sol", bak=(-.4, -.9), duygu="saskin", kasa=.7)), (s3 + .3, dict(poz="sus", bak=(.8, -.2)))], faz=1)
    baslik(c, t, "Bir dev", "SAKLANABİLİR Mİ?", b2=98, y=280)


def nerede(c, t, D, T):
    s4, s5, s6 = by("s04"), by("s05"), by("s06")
    m.guz(c, t, 1.0)
    gul = gecis(t, s5, s5 + .1) * (1 - gecis(t, D - .1, D))
    sars = 12 * sin(t * 30) * gul
    c.save()
    c.translate(0, sars * .6)
    sakli(c, t, 700, 1210, 1.05, hop=24 * abs(sin(t * 12)) * gul, goz_=(-.6, .5), agiz=B.ses("cinar", T), sars=sars)
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1330)
    for i in range(12):
        u = (t - s5) * 1.1 - i * .05
        if 0 < u < 1.2:
            d.yaprak(m.GUZ[i % 3][0], tur=i % 2).koy(c, 200 + (i * 173) % 800, 760 + 700 * u, u * 6 + i, 1.2)
    oyna(B, c, t, T, "pitir", [(0, dict(x=840, y=1700, poz=((.3, .3), (-1.9, -1.6)), bak=(.8, -.2))), (s6, dict(poz="sasir", titre=3))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=470, y=1750, bak=(.7, .0), poz="bel")), (s5, dict(duygu="saskin", kasa=.5)), (s6 - .1, dict(poz="kork", titre=5, kasa=.9))], faz=1)
    c.restore()


def tabak(c, x, y, b=1.0):
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    elips(c, 0, 14, 150, 30)
    boya(c, "#fdf6e6")
    for i, (xx, yy) in enumerate(((-70, -6), (0, -10), (70, -6), (-36, -46), (36, -46), (0, -84))):
        kat(c, lambda c: elips(c, xx, yy, 44, 30), "#d99a52", 3)
        for k in range(3):
            elips(c, xx - 18 + k * 17, yy - 6 + 10 * (k % 2), 5, 5)
            boya(c, "#6b3f2a")
    c.restore()


def kurabiye(c, t, D, T):
    s7, s8 = by("s07"), by("s08")
    P = s8 - .30
    m.cam(c, t + 4, 1.05, 560, 1150)
    q = yay(t - P, 8, 5.5)
    if q <= 0:
        sakli(c, t, 700, 1190, 1.0, goz_=(-.2, 1), hop=20 * gecis(t, s7 + .8, s7 + 1.1))
        tepe_on(c)
    else:
        tepe_on(c)
        cinar(B, c, t, T, 700, ara(1700, 1500, q), 1.0, don=.10 - .2 * min(1, q), bak=(-.3, .8), kasa=.4)
        toz(c, t - P, 640, 1480, 330)
    oyna(B, c, t, T, "mavi", [(0, dict(x=420, y=1790, b=1.05, poz="tut", bak=(.5, .3))), (P, dict(duygu="saskin", kasa=.8, bak=(.2, -.8)))], faz=1)
    tabak(c, 420, 1640, .85)
    oyna(B, c, t, T, "pitir", [(0, dict(x=900, y=1820, b=.95, bak=(-.7, .1), poz="sus")), (P, dict(poz="sasir", bak=(-.3, -.9)))])


def sobe(c, t, D, T):
    s9, s10 = by("s09"), by("s10")
    m.boyama(c, t, 1.0)
    cinar(B, c, t, T, 760, 1420, .9, don=.04 * sin(t * 4), bak=(-.2, .6), agiz=.5 * (t < s9 + .8) * abs(sin(t * 7)))
    konfeti(c, t - s9 - .1, 560, 1050, 28, 1.1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=800, y=1820, b=.9, poz="sol", bak=(-.4, -.8))), (s9, dict(poz="sevin", zip=50)), (s10, dict(poz="dur", zip=0))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=400, y=1820, poz="sevin", zip=24, bak=(0, -.9))), (s10, dict(poz="dur", zip=0)), (s10 + .7, dict(poz="sasir", duygu="saskin", kasa=.6))], faz=1)


def dongu(c, t, D, T):
    s = by("s11")
    m.cam(c, t + 8, 1.0)
    cinar(B, c, t, T, 740, 1430, .8, goz=1.05, don=.12)  # gözlerini yumup sayar
    x = 330 + 210 * sin(t * 5)
    oyna(B, c, t, T, "mavi", [(0, dict(x=330, y=1760, poz="kork", duygu="saskin", kasa=.9, bak=(-.6, 0))), (.4, dict(x=620, bak=(.6, 0), s=.45)), (1.0, dict(x=380, bak=(-.6, 0), s=.45)), (1.7, dict(x=560, bak=(.6, 0), s=.45))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=860, y=1800, poz="sasir", bak=(-.6, 0))), (.5, dict(x=960, s=.4)), (1.1, dict(x=820, s=.4)), (1.8, dict(x=930, s=.4))])
    for i, xx in enumerate((60, 1020)):
        d.cali(i + 3, k=1.5).koy(c, xx, 1960, .02 * sin(t * 2 + i), 1.7)


ISLER = {"ara": ara_, "nerede": nerede, "kurabiye": kurabiye, "sobe": sobe, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"nerede"})
