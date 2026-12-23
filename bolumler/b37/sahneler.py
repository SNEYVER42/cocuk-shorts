"""B37 Çimenler Neden Gülüyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("adim", .45, [("s01", .12), ("s02", .15), ("s03", .30)]),
    ("dur", .75, [("s04", .20), ("s05", .35)]),
    ("alt", .55, [("s06", .15), ("s07", .30)]),
    ("orgu", .75, [("s08", .45)]),
    ("dongu", .35, [("s09", .20), ("s10", .60)]),
])
TOPLAM, by = B.toplam, B.by


def cimen(c, t, y, gulus=0.0, n=9, b=1.0, orgu=False):
    """Yüzlü çimen tutamları; gulus titretir."""
    for i in range(n):
        x = 60 + i * 1000 / (n - 1)
        yy = y + 26 * (i % 2)
        sal = .05 * sin(t * 2 + i) + .13 * gulus * sin(t * 24 + i)
        c.save()
        c.translate(x, yy)
        c.rotate(sal)
        c.scale(b, b)
        for k in range(7):
            a = (k - 3) * .22
            yol(c, [(-15 + (k - 3) * 11, 10), ((k - 3) * 13 + 90 * sin(a) * 1.0, -150 + 16 * abs(k - 3)), (15 + (k - 3) * 11, 10)], False)
            boya(c, ("#4f9a45", "#67b353", "#86c95f")[(k + i) % 3])
        if orgu:
            for k in range(3):
                kat(c, lambda c: elips(c, 0, -70 - k * 34, 24 - k * 3, 20), "#86c95f", 3)
            for s in (-1, 1):
                yol(c, [(0, -172), (s * 34, -194), (s * 34, -152)], False)
                boya(c, ("#e8505b", "#ffd23f", "#8d6cc0")[i % 3])
        yuz(c, 0, -48, .62, max(gulus * (.5 + .5 * sin(t * 18 + i)), 0), (0, 0), .95 if gulus > .3 else kirp(t, i * .7), "gul", "#67b353", ara=26, q=15, yanak="#f49a9a", asagi=30, g=34)
        c.restore()


def adim(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    g = max(B.ses("cimen", T) * 1.4, .7 * (s3 + .2 < t < B.son("s03") + .3))
    x = ara(150, 330, gecis(t, 0, .4))
    oyna(B, c, t, T, "pitir", [(0, dict(x=x, y=1640, bak=(.6, .5))), (s1 + .1, dict(poz="sasir", duygu="saskin", kasa=.8, bak=(.3, .9)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1680, bak=(-.5, .5))), (s3 - .15, dict(poz="kork", bak=(0, .9), duygu="saskin", kasa=.9, zip=20))], faz=1)
    cimen(c, t, 1820, min(1, g), 6, 1.75)
    baslik(c, t, "Çimenler neden", "GÜLÜYOR?")


def dur(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.boyama(c, t, 1.0)
    g = min(1, .8 * (t < .7) + .8 * (t > B.son("s04")))
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1640, b=1.05, poz="bel", bak=(0, .8), duygu="saskin")), (s4, dict(poz="sasir"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=770, y=1660, b=1.1, bak=(-.3, .8), duygu="saskin")), (s5 - .1, dict(poz="sus", bak=(-.6, .6), kasa=.8))], faz=1)
    cimen(c, t, 1820, g, 6, 1.75)


def alt(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    d.gok(("#8ccfe6", "#c9e9ea")).koy(c, 540, 960)
    d.tepe(9, "#79bb62").koy(c, 540, 560)
    ac_ = yumusak(sinir((t - .05) / .45))
    # toprak kesiti: yırtılan kağıt
    kat(c, lambda c: kutu(c, -40, 760, 1160, 1300, 4), "#8a5f41", 8)
    for i in range(26):
        elips(c, (i * 197) % 1080, 860 + (i * 151) % 1040, 22, 14, i)
        boya(c, ("#a9774f", "#734c31")[i % 2])
    kat(c, lambda c: elips(c, 560, 1330, 440 * ac_ + 1, 330 * ac_ + 1), "#d9a87a", 9)
    g = 1.0
    for i in range(9):  # kökler
        x = 60 + i * 120
        sal = 14 * sin(t * 20 + i)
        cizgi(c, [(x, 760), (x + sal, 860), (x - 14 + sal * 1.4, 960 + 50 * (i % 3))], 11, "#fdf6e6")
        cizgi(c, [(x, 830), (x + 30 + sal, 900)], 7, "#fdf6e6")
    if ac_ > .5:
        q = yay(t - .3, 9, 6)
        e.kostebek(k=2).koy(c, 560, 1600, .03 * sin(t * 6), 1.55 * q)
        yuz(c, 560, 1600 - 250 * q, 1.45 * q, B.ses("kostebek", T), (.2 * sin(t * 5), -.4), kirp(t, .7), "gul", "#6b5a63", ara=34, q=18, asagi=36, g=34)
        fx = 700 + 60 * sin(t * 10)  # fırça
        cizgi(c, [(735, 1470), (fx, 1150)], 24, "#e8505b")
        kat(c, lambda c: kutu(c, fx - 64, 1080, 128, 44, 12), "#e8505b", 4)
        for k in range(7):
            cizgi(c, [(fx - 52 + k * 17, 1080), (fx - 52 + k * 17, 1030)], 7, "#fdf6e6")
    cimen(c, t, 775, g, 6, 1.6)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1850, b=.8, bak=(.6, -.6), duygu="saskin", poz="sasir")), (s7 - .1, dict(poz="sevin", zip=24, duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1860, b=.9, bak=(-.6, -.6), duygu="saskin")), (s7, dict(poz="tut", duygu="gul"))], faz=1)


def orgu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t + 6, 1.0)
    oyna(B, c, t, T, "mavi", [(0, dict(x=730, y=1640, b=1.1, bak=(-.2, .7))), (s - .1, dict(poz="tasi", kasa=.4, bak=(0, .5)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1630, bak=(.3, .7), poz="sag")), (.5, dict(poz="sevin", zip=20))])
    cimen(c, t, 1850, .25 * (t < .5), 5, 2.0, orgu=t > .3)
    konfeti(c, t - .3, 540, 1500, 22, .9)


def dongu(c, t, D, T):
    s9, s10 = by("s09"), by("s10")
    m.boyama(c, t + 6, 1.0)
    kik = t > s9 - .1
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1680, b=1.35, bak=(.8, -.1))), (s9 - .05, dict(poz="tasi", goz=.9, titre=6))], faz=1, bas=.08 * sin(t * 22) * kik)
    fx = 900 + 26 * sin(t * 12)
    cizgi(c, [(1100, 1560), (fx + 40, 1400)], 26, "#e8505b")
    kat(c, lambda c: kutu(c, fx - 30, 1320, 52, 150, 14), "#e8505b", 4)
    for k in range(7):
        cizgi(c, [(fx - 30, 1334 + k * 20), (fx - 78, 1334 + k * 20)], 7, "#fdf6e6")
    oyna(B, c, t, T, "pitir", [(0, dict(x=220, y=1700, bak=(.8, -.1))), (s10 - .1, dict(poz="sasir", duygu="saskin", kasa=.7))])
    cimen(c, t, 1850, .0, 6, 1.5)


ISLER = {"adim": adim, "dur": dur, "alt": alt, "orgu": orgu, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"dur", "orgu"})
