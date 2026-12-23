"""B23 Pıtır Neden Küçüldü?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kat", .75, [("s01", .75), ("s02", .35)]),
    ("bin", .35, [("s03", .20), ("s04", .35)]),
    ("iz", .35, [("s05", .20), ("s06", .30)]),
    ("ac", .95, [("s07", .45)]),
    ("dongu", .75, [("s08", .65)]),
])
TOPLAM, by = B.toplam, B.by


def boy(t, a, b0, b1):
    """a anında katlanır: b0'dan b1'e, ortada yassılaşır."""
    u = sinir((t - a) / .28)
    return ara(b0, b1, u), abs(cos(pi * u))


def pit(c, t, T, x, y, b, yassi=1.0, iz=True, **kw):
    c.save()
    c.translate(x, y)
    c.scale(1, max(.05, yassi))
    c.translate(-x, -y)
    oyna(B, c, t, T, "pitir", [(0, dict(x=x, y=y, b=b, **kw))])
    if iz:  # kat izi
        cizgi(c, [(x - 90 * b, y - 190 * b), (x + 90 * b, y - 190 * b)], 5 * b, "#b9571a")
    c.restore()


def kat_(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.atolye(c, t, 1.0 + .04 * gecis(t, 0, D))
    P1, P2 = .35, B.son("s01") + .30
    b, y = boy(t, P1, 1.15, .62) if t < P2 else boy(t, P2, .62, .26)
    pit(c, t, T, 330, 1690, b, y, iz=t > P1 + .2, bak=(.7, -.8 if t > P1 else 0), duygu="saskin" if t > P1 else "gul", poz="kork" if t > P1 else "dur", kasa=.8 * (t > P1))
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1720, b=1.25, bak=(-.7, 0))), (P1, dict(poz="sasir", duygu="saskin", kasa=.8, bak=(-.7, .5))), (P2, dict(poz="kork", bak=(-.6, .9)))], faz=1)
    baslik(c, t, "Pıtır neden", "KÜÇÜLDÜ?")


def ugur(c, t, x, y, b):
    e.ugur(k=2.2 * b).koy(c, x, y - 10 * abs(sin(t * 16)), .05 * sin(t * 16), b)


def bin_(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.cayir(c, t, 1.25, 540, 1150, kay=70 * t)
    x = ara(260, 760, t / D)
    ugur(c, t, x, 1560, 2.6)
    pit(c, t, T, x, 1470 - 10 * abs(sin(t * 16)), .42, iz=True, poz="yukari", bak=(.8, 0), kasa=.2)
    oyna(B, c, t, T, "mavi", [(0, dict(x=120, y=1790, b=1.15, bak=(.8, -.3), duygu="saskin")), (s4 - .1, dict(poz="sar_sag", egim=.08, x=260, s=.8, kasa=.8))], faz=1)
    on_cali(c, t)


def iz(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    m.boyama(c, t, 1.0)
    pit(c, t, T, 430, 1640, .75, bak=(.6, -.5), poz="sasir")
    q = .5 + .5 * sin(t * 9)
    cizgi(c, [(362, 1497), (498, 1497)], 9 + 4 * q, "#ffe37a")
    oyna(B, c, t, T, "mavi", [(0, dict(x=170, y=1760, poz="sag", bak=(.7, -.2), duygu="saskin", kasa=.5)), (s6, dict(poz="dur", duygu="gul", bak=(.9, -.4)))], faz=1)
    oyna(B, c, t, T, "defne", [(0, dict(x=1250, y=1720)), (.2, dict(x=800, s=.5, bak=(-.7, .1))), (s6 - .1, dict(poz="sol"))])


def ac(c, t, D, T):
    s = by("s07")
    m.boyama(c, t + 4, 1.0)
    b, y = boy(t, .15, .75, .95) if t < .5 else boy(t, .5, .95, 1.25)
    d.isin(20, "#fff3c4", 5).koy(c, 540, 1300, t * .3, 1.0, al=.5 * gecis(t, .5, .8))
    pit(c, t, T, 540, 1700, b, y, iz=t < .7, poz="sevin" if t > .75 else "sasir", zip=34 if t > .8 else 0, bak=(0, 0))
    oyna(B, c, t, T, "defne", [(0, dict(x=880, y=1740, poz="sol", bak=(-.7, -.2))), (.8, dict(poz="sevin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=190, y=1770, poz="sag", bak=(.7, -.3))), (.8, dict(poz="sevin", zip=22))], faz=1)
    konfeti(c, t - .7, 540, 1200, 24, 1.0)


def dongu(c, t, D, T):
    s = by("s08")
    m.atolye(c, t + 6, 1.0)
    b, y = boy(t, .35, 1.25, .62)
    x = 740
    c.save()
    c.translate(x, 1720)
    c.scale(1, max(.05, y))
    c.translate(-x, -1720)
    oyna(B, c, t, T, "mavi", [(0, dict(x=x, y=1720, b=b, bak=(-.6, 0 if t < .4 else -.8), duygu="saskin" if t > .4 else "gul", poz="kork" if t > .4 else "dur", kasa=.8 * (t > .4)))], faz=1)
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=310, y=1690, b=1.15, bak=(.6, 0))), (.45, dict(poz="sasir", duygu="saskin", kasa=.8, bak=(.7, .5)))])


ISLER = dict(kat=kat_, bin=bin_, iz=iz, ac=ac, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"bin", "ac"})
