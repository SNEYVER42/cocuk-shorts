"""B31 Ay'ı Kim Isırdı?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("isir", .45, [("s01", .20), ("s02", .40)]),
    ("fare", .40, [("s03", .15), ("s04", .45), ("s05", .35)]),
    ("yorgan", .55, [("s06", .20), ("s07", .55)]),
    ("dongu", .85, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by


def ortulu(c, ciz, x, y, q, kapa, r="#2b3a72", isir=False):
    """ciz'in üstüne lacivert yorgan; kapa 0..1 ne kadarı örtülü. isir: kenarı tırtıklı görünür."""
    ciz()
    c.save()
    c.arc(x, y, q + 6, 0, 7)
    c.clip()
    ust = ara(-q * 1.1, q * 1.1, 1 - kapa)
    c.translate(x, y)
    c.rotate(-.5)
    c.move_to(-q * 1.5, ust)
    for i in range(9):
        a = -q * 1.5 + i * q * .375
        c.curve_to(a + q * .06, ust - q * .16, a + q * .3, ust - q * .16, a + q * .375, ust)
    c.line_to(q * 2, q * 2)
    c.line_to(-q * 2, q * 2)
    c.close_path()
    c.set_source_rgba(*renk(r))
    c.fill()
    if not isir:
        for i in range(14):
            xx, yy = -q + (i * 97) % (2 * q), ust + 40 + (i * 61) % (1.6 * q)
            elips(c, xx, yy, 7, 7)
            c.set_source_rgba(1, .93, .6, .9)
            c.fill()
    c.restore()


def isir(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.yazgece(c, t, 1.0 + .03 * gecis(t, 0, D), ay=False)
    ortulu(c, lambda: ay(B, c, t, T, 540, 620, 1.05, 0, bak=(-.3, .2), goz=.5), 540, 620, 215, .30, "#5566a6", True)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1680, poz="yukari", bak=(.4, -1), duygu="saskin", kasa=.9)), (s2 + .2, dict(bak=(.8, .6), poz="dur"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1710, bak=(-.4, -1), duygu="saskin", kasa=.7)), (s2 - .1, dict(poz="sol", bak=(-.5, .9)))], faz=1)
    for i in range(8):  # kırıntılar
        elips(c, 460 + i * 32, 1770 + 20 * (i % 3), 13, 9, i)
        boya(c, ("#d99a52", "#e8b878")[i % 2])
    baslik(c, t, "Ay'ı kim", "ISIRDI?", y=230)


def kurabiye(c, x, y, b, isirik=0):
    kat(c, lambda c: elips(c, x, y, 62 * b, 58 * b), "#d99a52", 4)
    for i in range(6):
        elips(c, x + 34 * b * cos(i * 1.05), y + 32 * b * sin(i * 1.05), 8 * b, 8 * b)
        boya(c, "#6b3f2a")


def fare_(c, t, D, T):
    s3, s4, s5 = by("s03"), by("s04"), by("s05")
    m.yazgece(c, t + 5, 1.08, 540, 1050, ay=False)
    ortulu(c, lambda: ay(B, c, t, T, 540, 560, .85, 0, bak=(-.3, .2), goz=.5), 540, 560, 175, ara(.32, .52, gecis(t, by("s05") - .4, by("s05") + .2)), "#5a6aaa", True)
    fare(B, c, t, T, 540, 1610, 1.5, bak=(-.6 if t < s5 else .6, -.4), duygu="saskin" if t < s4 else "gul")
    kurabiye(c, 540, 1540, 1.1)
    for i in range(6):
        elips(c, 420 + i * 48, 1650 + 14 * (i % 2), 11, 8)
        boya(c, "#d99a52")
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1760, poz="bel", bak=(.7, 0))), (s4, dict(poz="sasir")), (s5, dict(bak=(.6, -1), duygu="saskin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=880, y=1780, bak=(-.7, -.1))), (s5 - .1, dict(poz="yukari_sol", bak=(-.2, -1), duygu="saskin", kasa=.9))], faz=1)


def yorgan(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    d.gok(("#1f2856", "#3b4a86", "#7b86bd"), boyali=.05).koy(c, 540, 960)
    m.yildizlar(c, t, 34, 0, 1500)
    k = ara(.10, .27, gecis(t, .1, .5)) + .36 * gecis(t, B.son("s06"), B.son("s06") + .6)
    ortulu(c, lambda: ay(B, c, t, T, 540, 800, 2.1, .3, goz=ara(.3, 1.05, gecis(t, B.son("s06"), B.son("s06") + .4)), bak=(0, .5)), 540, 800, 430, k)
    for s in (-1, 1):
        d.bulut("#c9d3ea", ip=False, k=1.6).koy(c, 540 + s * 430, 1540, 0, 1.6)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1860, b=.95, bak=(.3, -1), poz="sasir")), (s7 - .1, dict(poz=((.3, .25), (-2.5 + .3 * sin(t * 10), -.3))))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1870, bak=(-.3, -1), duygu="saskin")), (s7, dict(poz="tut", duygu="gul"))], faz=1)


def dongu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t, 1.0)
    y = ara(1000, 620, yumusak(sinir(t / .6)))
    isik(c, 540, y, 520, "#ffe37a", .6)
    ortulu(c, lambda: gunes(B, c, t, T, 540, y, 1.15, goz=.5, r=0), 540, y, 262, .30 * gecis(t, .4, .7) + .001, "#6fb4e0", True)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1690, bak=(.4, -1))), (s, dict(poz="sasir", duygu="saskin", kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=790, y=1720, bak=(-.4, -1))), (s - .15, dict(poz="yukari_sol", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(isir=isir, fare=fare_, yorgan=yorgan, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"yorgan"})
