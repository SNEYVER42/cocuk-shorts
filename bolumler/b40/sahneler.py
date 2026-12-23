"""B40 Yerde Neden Gökyüzü Var?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("yerde", .45, [("s01", .30), ("s02", .40)]),
    ("salla", .45, [("s03", .65), ("s04", .45)]),
    ("topla", .65, [("s05", .20), ("s06", .35)]),
    ("gule", .30, [("s07", .55)]),
    ("dongu", .55, [("s08", .85)]),
])
TOPLAM, by = B.toplam, B.by


def ayna(c, x, y, rx, ry, ic, kiv=0.0):
    """Yerdeki parlak kağıt; ic(c): içinde görünen ters dünya. kiv: sağdan kıvrılma 0..1."""
    c.save()
    g = x + rx - 2 * rx * kiv
    c.rectangle(x - rx - 20, y - ry - 20, g - x + rx + 20, 2 * ry + 40)
    c.clip()
    kat(c, lambda c: elips(c, x, y, rx, ry), "#eaf6ff", 7)
    c.save()
    elips(c, x, y, rx - 12, ry - 9)
    c.clip()
    d.gok(("#fbf0d2", "#a9d8ef", "#5fa9d6"), w=1300, h=900).koy(c, x, y)
    for i in range(3):
        d.bulut("#ffffff", ip=False, k=1.2).koy(c, x - rx * .7 + i * rx * .7, y + ry * (.3 if i % 2 else -.2), pi, .75, .55)
    ic(c)
    for i in range(3):
        c.move_to(x - rx + 150 * i + 60, y + ry)
        c.line_to(x - rx + 150 * i + 180, y - ry)
        c.line_to(x - rx + 150 * i + 215, y - ry)
        c.line_to(x - rx + 150 * i + 95, y + ry)
        c.close_path()
        c.set_source_rgba(1, 1, 1, .14)
        c.fill()
    c.restore()
    c.restore()
    if kiv > 0:  # rulo
        kat(c, lambda c: kutu(c, g - 34, y - ry * .95, 68 + 50 * kiv, ry * 1.9, 34), "#cfe3f0", 7)


def ters(c, x, y, ciz, b=1.0):
    """(x,y)'deki ayakların altına baş aşağı yansıma."""
    c.save()
    c.translate(x, y)
    c.scale(1, -.78)
    c.translate(-x, -y)
    ciz()
    c.restore()


def yerde(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    gir = gecis(t, s2 - .45, s2 - .1)
    kp = [(0, dict(x=ara(200, 430, gir), y=1450, b=.95, bak=(.4, .8))), (s2 - .4, dict(bas=.14, bak=(.1, 1))), (s2, dict(poz="sasir", duygu="saskin", kasa=.9))]

    def ic(c):
        if gir > .3:
            ters(c, 430, 1490, lambda: oyna(B, c, t, T, "pitir", kp, golge=False))
    ayna(c, 560, 1640, 470, 190, ic)
    oyna(B, c, t, T, "pitir", kp)
    oyna(B, c, t, T, "mavi", [(0, dict(x=870, y=1430, bak=(-.4, .9), duygu="saskin")), (s1 - .15, dict(poz="kork", kasa=.9, titre=3)), (s2, dict(titre=0))], faz=1)
    baslik(c, t, "Yerde neden", "GÖKYÜZÜ VAR?")


def salla(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.boyama(c, t, 1.0)
    el = .35 * sin(t * 12)
    kp = [(0, dict(x=330, y=1360, b=1.0, poz=((.3, .25), (-2.45 + el, -.3)), bak=(.2, .9))), (s4, dict(poz="dur"))]
    q = gecis(t, s4 - .5, s4 - .15)
    km = [(0, dict(x=ara(1000, 760, q), y=1370, b=1.05, bak=(-.4, .8), duygu="saskin")), (s4 - .1, dict(poz="sasir", bak=(0, 1), kasa=.9, duygu="uzgun"))]

    def ic(c):
        ters(c, 330, 1400, lambda: oyna(B, c, t, T, "pitir", kp, golge=False))
        if q > .2:
            ters(c, 760, 1410, lambda: oyna(B, c, t, T, "mavi", km, faz=1, golge=False))
    ayna(c, 540, 1620, 520, 250, ic)
    oyna(B, c, t, T, "pitir", kp)
    oyna(B, c, t, T, "mavi", km, faz=1)


def topla(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    m.cayir(c, t + 6, 1.0)
    k = ara(0, .5, yumusak(sinir((t - .1) / .7))) + .05 * gecis(t, s6, s6 + .8)
    ayna(c, 480, 1640, 440, 180, lambda c: None, k)
    gx = 480 + 440 - 880 * k
    oyna(B, c, t, T, "pitir", [(0, dict(x=160, y=1420, b=.82, bak=(.7, .3), duygu="saskin", kasa=.6)), (s6 - .1, dict(poz="sevin", duygu="gul", kasa=.2))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=440, y=1410, b=.82, bak=(.6, .3), duygu="saskin", kasa=.6)), (s6, dict(duygu="gul"))], faz=1)
    oyna(B, c, t, T, "defne", [(0, dict(x=gx + 260, y=1720, b=1.05, poz="sol", bak=(-.6, .5))), (s5, dict(bak=(-.7, -.2), poz="tut"))])


def gule(c, t, D, T):
    s = by("s07")
    m.aksam(c, t, 1.0)
    el = .3 * sin(t * 12)
    km = [(0, dict(x=540, y=1370, b=1.25, poz=((.3, .25), (-2.45 + el, -.3)), bak=(0, .9)))]
    ayna(c, 540, 1620, 440, 220, lambda c: ters(c, 540, 1405, lambda: oyna(B, c, t, T, "mavi", km, faz=1, golge=False)))
    oyna(B, c, t, T, "mavi", km, faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=150, y=1420, b=.85, bak=(.7, .5)))])


def dongu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t + 3, 1.0)
    P = .35
    if t < P:
        ayna(c, 540, 1640, 440, 200, lambda c: None, .2 + .8 * t / P)
    el = .35 * sin(t * 12)
    c.push_group()
    ters(c, 540, 1420, lambda: oyna(B, c, t, T, "mavi", [(0, dict(x=540, y=1380, b=1.2, poz=((.3, .25), (-2.45 + el, -.3)), bak=(0, 0), goz=0))], faz=1, golge=False, ses="yok"))
    c.pop_group_to_source()
    c.paint_with_alpha(.72)
    oyna(B, c, t, T, "mavi", [(0, dict(x=540, y=1370, b=1.2, bak=(0, .4))), (s - .15, dict(poz="kork", duygu="saskin", kasa=.9, bak=(0, 1)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=150, y=1430, b=.88, bak=(.7, .3))), (s, dict(poz="sasir", duygu="saskin", kasa=.9, bak=(.7, .8)))])
    oyna(B, c, t, T, "defne", [(0, dict(x=930, y=1440, b=.92, bak=(-.7, .5))), (s + .1, dict(poz="sasir", duygu="saskin", kasa=.6))])


ISLER = {"yerde": yerde, "salla": salla, "topla": topla, "gule": gule, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"salla"})
