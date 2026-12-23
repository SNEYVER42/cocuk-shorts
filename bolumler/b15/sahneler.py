"""B15 Gökkuşağının Mavisi Nerede?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kayip", .45, [("s01", .12), ("s02", .15), ("s03", .35)]),
    ("kovala", .35, [("s04", .20), ("s05", .75)]),
    ("yuva", .45, [("s06", .25), ("s07", .45)]),
    ("tamam", .35, [("s08", 1.05), ("s09", .55)]),
    ("dongu", .85, [("s10", .15), ("s11", .50)]),
])
TOPLAM, by = B.toplam, B.by
MAVI = "#4c8fd0"


def serit(c, x, y, t, uz=420, kal=44):
    """Uçan mavi şerit."""
    p = [(x + i * uz / 14, y + 40 * sin(t * 9 - i * .75) * (.3 + i / 14)) for i in range(15)]
    for r, q, dy in (("#2f5f95", kal, 7), (MAVI, kal, 0)):
        c.move_to(p[0][0], p[0][1] + dy)
        for a, b in p[1:]:
            c.line_to(a, b + dy)
        c.set_line_width(q)
        c.set_line_join(1)
        c.set_line_cap(0)
        c.set_source_rgba(*renk(r))
        c.stroke()


def kusak(c, x, y, b, eksik):
    e.gokkusagi(eksik, k=.9 * max(1, b)).koy(c, x, y, 0, b)
    for s in (-1, 1):
        d.bulut("#ffffff", ip=False, k=1.3).koy(c, x + s * 370 * b, y + 14, 0, 1.0 * b)


def kayip(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    kusak(c, 540, 1040, 1.0, 3)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1660, poz="yukari", bak=(.3, -1), duygu="saskin", kasa=.7)), (s2 + .1, dict(bak=(.8, 0), poz="dur")), (s3, dict(poz="yukari", bak=(.4, -.7)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1700, bak=(-.3, -.7))), (s1 + .9, dict(poz="sasir", duygu="saskin", bak=(-.8, 0))), (s2 - .05, dict(poz="tasi", zip=24)), (s3 + .4, dict(poz="dur", zip=0, bak=(-.2, -1)))], faz=1)
    baslik(c, t, "Gökkuşağının mavisi", "KAYIP!", b1=84, y=250)


def kovala(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.boyama(c, t, 1.0, kay=170 * t)
    serit(c, ara(520, 700, gecis(t, 0, D)), 760 + 90 * sin(t * 2.3), t, 460)
    oyna(B, c, t, T, "mavi", [(0, dict(x=590, y=1690, poz="yukari", bak=(.6, -1), zip=30, duygu="saskin")), (s5, dict(poz="sar_sag", egim=.08))], faz=1.3)
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1650, poz="sag", bak=(.8, -.7), zip=34)), (s5 - .1, dict(poz="sar_sag", egim=.10, zip=60, kasa=.4))])
    on_cali(c, t, boyali=.1)


def yuva_(c, t, T, x, y, b, dolu=MAVI):
    e.serce(k=1.6 * b).koy(c, x, y - 34 * b - 8 * b * abs(sin(t * 5)), 0, 1.25 * b)
    yuz(c, x - 14 * b, y - 150 * b - 8 * b * abs(sin(t * 5)), .62 * b, B.ses("serce", T), (-.3, .2), kirp(t, .8), "gul", "#a8a3ad", ara=24, q=14, yanak=None, asagi=30, g=26)
    e.yuva(dolu, k=1.6 * b).koy(c, x, y, 0, 1.35 * b)


def yuva(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.guz(c, t, 1.05)
    cizgi(c, [(1200, 1010), (900, 1090), (360, 1130)], 62, "#6b4426")
    cizgi(c, [(640, 1110), (560, 1010), (430, 960)], 30, "#6b4426")
    for i, (x, y) in enumerate(((380, 1090), (440, 940), (900, 1040), (1020, 1010), (560, 1150))):
        d.yaprak(m.GUZ[i % 3][0], 2.2, i % 2).koy(c, x, y, i * 1.1 + .1 * sin(t * 2 + i), 2.2)
    yuva_(c, t, T, 730, 1070, 1.25)
    cizgi(c, [(600, 1080), (560 + 14 * sin(t * 3), 1180), (590 + 20 * sin(t * 3), 1290)], 24, MAVI)
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1740, bak=(.7, -.9), poz="sus"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1790, bak=(.4, -1), duygu="saskin")), (s7 - .1, dict(poz="yukari", kasa=.4, duygu="gul"))], faz=1)


def tamam(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    P = s9 - .55
    m.cayir(c, t + 5, 1.0)
    q = yumusak(sinir((t - P) / .5))
    kusak(c, 540, 1040, 1.0, 3)
    if q > 0:
        c.save()
        c.new_sub_path()
        c.arc(540, 1040, 470 - 3 * 46, pi, pi + pi * q)
        c.set_line_width(45)
        c.set_source_rgba(*renk(MAVI))
        c.stroke()
        c.restore()
        for s in (-1, 1):
            d.bulut("#ffffff", ip=False, k=1.3).koy(c, 540 + s * 370, 1054, 0, 1.0)
    konfeti(c, t - P - .4, 540, 900, 30, 1.1)
    if q <= 0:
        serit(c, 340, 1400, t * .5, 330, 44)
    oyna(B, c, t, T, "defne", [(0, dict(x=290, y=1690, b=1.05, poz="sag", bak=(.7, -.1))), (P - .1, dict(poz="sevin", bak=(.3, -1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=880, y=1720, poz="sol", bak=(-.8, -.3))), (P, dict(poz="tasi", bak=(-.3, -1), zip=26))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=570, y=1820, b=.85, bak=(0, -.8))), (s9 - .1, dict(poz="sevin", zip=44, bak=(0, -.9)))])


def dongu(c, t, D, T):
    s10, s11 = by("s10"), by("s11")
    m.boyama(c, t, 1.0)
    dus = gecis(t, .25, .6)
    kusak(c, 540, 1000, .95, 1 if dus > 0 else -1)
    if 0 < dus:
        u = sinir((t - .25) / 1.1)
        c.save()
        c.translate(540 + 560 * u, 1000 - 500 * sin(pi * u * .6))
        c.rotate(u * 2.5)
        c.new_sub_path()
        c.arc(0, 200, 400, pi * 1.2, pi * 1.8)
        c.set_line_width(42)
        c.set_source_rgba(*renk("#f2943c", 1 - gecis(u, .8, 1)))
        c.stroke()
        c.restore()
    oyna(B, c, t, T, "mavi", [(0, dict(x=280, y=1700, bak=(.4, -.8))), (.4, dict(poz="kork", duygu="saskin", kasa=.9, bak=(.4, -1))), (s11, dict(bak=(.8, 0)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=760, y=1680, bak=(-.3, -.8))), (s10 + .3, dict(poz="sasir", bak=(-.8, 0))), (s11 - .1, dict(poz="tasi", zip=26, kasa=.3))])


ISLER = dict(kayip=kayip, kovala=kovala, yuva=yuva, tamam=tamam, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"yuva"})
