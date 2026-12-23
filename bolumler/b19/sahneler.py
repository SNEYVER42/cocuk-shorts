"""B19 Yere Düşmek İstemeyen Kar Tanesi"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("fren", .55, [("s01", .15), ("s02", .35)]),
    ("yakin", .35, [("s03", .20), ("s04", .35)]),
    ("yaprak", .35, [("s05", .85)]),
    ("damla", .75, [("s06", .55)]),
    ("cicek", .65, [("s07", .20), ("s08", .45)]),
    ("dongu", .75, [("s09", .20), ("s01'", .55)]),
])
TOPLAM, by = B.toplam, B.by


def tane(c, t, T, x, y, b, duygu="saskin", bak=(0, .4), r=0.0, ses=True, kasa=.5):
    e.kar_tanesi("#eaf4ff", k=2 * max(1, b)).koy(c, x, y, r, 1.25 * b)
    elips(c, x, y, 58 * b, 56 * b)
    boya(c, "#ffffff")
    yuz(c, x, y - 4 * b, .72 * b, B.ses("kar", T) if ses else 0, bak, kirp(t, .8), duygu, "#ffffff", ara=26, q=16, yanak="#f4b4c4", asagi=32, g=30)


def fren(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kar(c, t, 1.0 + .03 * gecis(t, 0, D))
    q = sinir(t / .5)
    y = ara(-100, 760, 1 - (1 - q) ** 2) + 26 * sin(t * 9) * math.exp(-1.2 * t)
    x = 560 + 30 * sin(t * 2)
    for s in (-1, 1):  # fren izleri
        for i in range(4):
            c.set_source_rgba(1, 1, 1, .75 * (1 - i / 4) * (1 - gecis(t, 1.4, 1.9)))
            c.set_line_width(9)
            c.move_to(x + s * (50 + i * 16), y - 130 - i * 40)
            c.line_to(x + s * (50 + i * 16), y - 170 - i * 40)
            c.stroke()
    tane(c, t, T, x, y, 1.35, r=.2 * sin(t * 14) * math.exp(-t))
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1690, bak=(.4, -1))), (s2 - .15, dict(poz="yukari", duygu="saskin", kasa=.7))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1720, bak=(-.3, -1))), (s2, dict(poz="sasir", duygu="saskin", kasa=.7))], faz=1)
    baslik(c, t, "Kar tanesi", "FREN YAPTI!", y=270)


def yakin(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.kar(c, t + 3, 1.15, 600, 1150)
    y = 1010 - 60 * gecis(t, s4 - .1, s4 + .2)
    tane(c, t, T, 640 + 5 * sin(t * 38), y, 1.6, "uzgun", bak=(ara(-.7, 0, gecis(t, s4, s4 + .2)), .6))
    oyna(B, c, t, T, "mavi", [(0, dict(x=290, y=1730, b=1.25, poz="yukari", bak=(.7, -.8)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=870, y=1810, b=.95, bak=(-.5, -1))), (s4, dict(poz="tasi", duygu="saskin", kasa=.4))])


def yap(c, x, y, b=1.0, r=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(r)
    c.scale(b, b)
    kat(c, lambda c: yol(c, [(-190, 0), (-60, -76), (150, -30), (220, 14), (120, 60), (-70, 64)]), "#5c9a50", 7)
    cizgi(c, [(-180, 0), (20, 4), (210, 14)], 8, "#3f7a3c")
    c.restore()


def yaprak(c, t, D, T):
    s = by("s05")
    P = s + 1.0
    m.kar(c, t + 6, 1.0)
    u = yumusak(sinir((t - P) / .6))
    oyna(B, c, t, T, "pitir", [(0, dict(x=430, y=1790, b=.95, poz="tasi", bak=(.3, -1)))])
    yap(c, 440, 1075 + 14 * zipla(t, P + .55, 1, .3, 1), 1.15, .02 * sin(t * 2))
    tane(c, t, T, ara(720, 440, u), ara(620, 975, u) + 10 * sin(t * 4) * (1 - u), 1.1, "saskin" if t < P + .3 else "gul", bak=(-.5, .7))
    oyna(B, c, t, T, "mavi", [(0, dict(x=870, y=1760, bak=(-.5, -1))), (P, dict(poz="sol"))], faz=1)


def damla(c, t, D, T):
    s = by("s06")
    m.cayir(c, t, 1.0)  # bahar güneşi
    d.gunes(True, 13).koy(c, 830, 330, t * .08, 1.15)
    er = gecis(t, .1, .6)
    yap(c, 560, 1080, 1.7, ara(0, .16, gecis(t, .6, 1.0)))
    if er < 1:
        tane(c, t, T, 560, 930 + 20 * er, 1.4 * (1 - .5 * er), "gul")
    kay = sinir((t - 1.0) / 1.1) ** 2
    if er > .3:
        x, y = ara(560, 900, sinir(kay * 1.6)), ara(1000, 1080, sinir(kay * 1.6)) + 640 * max(0, kay - .6) / .4
        e.damla(k=3).koy(c, x, y, 0, 2.3 * er)
        yuz(c, x, y + 10, .55, 0, (.3, .3), 0, "gul", "#5fa9d6", ara=24, q=15, yanak=None, asagi=28, g=26)
    oyna(B, c, t, T, "mavi", [(0, dict(x=290, y=1760, bak=(.5, -1), duygu="saskin")), (s - .1, dict(poz="yukari", kasa=.5, duygu="gul"))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=620, y=1830, b=.95, poz="tasi", bak=(.2, -1))), (1.2, dict(poz="dur", bak=(.8, -.4)))])


def cicek(c, t, D, T):
    s7, s8 = by("s07"), by("s08")
    m.boyama(c, t, 1.0)
    q = yay(t - .1, 7, 5)
    d.isin(20, "#fff3c4", 5).koy(c, 560, 1130, t * .25, 1.0, al=.5)
    e.kardelen(k=2.6).koy(c, 560, 1640, .04 * sin(t * 2.4), 2.0 * max(.02, q))
    if q > .7:
        yuz(c, 560 - 18 * sin(t * 2.4), 1640 - 430 * q, 1.0, B.ses("kardelen", T), (0, .1), kirp(t, .6), "gul", "#f4fbee", ara=32, q=18, asagi=34, g=34)
    konfeti(c, t - .3, 560, 1150, 22, .9, ("#ffffff", "#ffd23f", "#f4b4c4"))
    oyna(B, c, t, T, "pitir", [(0, dict(x=220, y=1730, bak=(.7, -.6), poz="sasir")), (s8 - .1, dict(poz="sevin", zip=26))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1750, bak=(-.7, -.6), poz="sasir")), (s8, dict(poz="tut", bas=.1))], faz=1)


def dongu(c, t, D, T):
    s9, s1 = by("s09"), by("s01'")
    m.kar(c, t + 9, 1.0, yagis=False)
    dur = gecis(t, s1 - .1, s1 + .15)
    for i in range(15):
        y0 = -200 - (i * 211) % 900
        y = min(y0 + 760 * t, 330 + (i * 251) % 720)
        x = 90 + (i * 397) % 920
        tane(c, t + i, T, x, y + 8 * sin(t * 8 + i), .62 + .12 * (i % 3), "saskin", bak=(0, .8), r=.2 * sin(t * 5 + i), ses=dur > 0)
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1720, bak=(-.2, -1))), (s9 - .2, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1690, bak=(.2, -1))), (s9, dict(poz="tasi", duygu="saskin", kasa=.8))])


ISLER = dict(fren=fren, yakin=yakin, yaprak=yaprak, damla=damla, cicek=cicek, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"yakin", "cicek"})
