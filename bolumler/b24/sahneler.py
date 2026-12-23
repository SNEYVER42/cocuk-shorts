"""B24 Yankı Neden Yanlış Cevap Verdi?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("bagir", .35, [("s01", .25), ("s02", .15), ("s03", .15), ("s04", .15), ("s05", .30)]),
    ("say", .30, [("s06", .20), ("s07", .15), ("s08", .35)]),
    ("cik", .85, [("s09", .15), ("s10", .40)]),
    ("dongu", .35, [("s11", .35), ("s12", .55)]),
])
TOPLAM, by = B.toplam, B.by


def dag_(c, t, y, b, uyan=0.0):
    d.dag("#8a7a9c", k=1.6).koy(c, 560, y, 0, b, b * (1 + .02 * uyan * sin(t * 30)))
    c.save()
    c.translate(560, y - 6)
    c.scale(b, b)
    yol(c, [(-120, 0), (-104, -120), (0, -176), (104, -120), (120, 0)])
    boya(c, "#3a2c48")
    c.restore()


def perde(c, y, b, q):
    """Mağara ağzındaki katlı kağıt perde; q 0 kapalı, 1 açık (yanlara toplanır)."""
    for s in (-1, 1):
        g = ara(118, 24, q)
        for i in range(4):
            x0, x1 = s * (118 - g * i / 4), s * (118 - g * (i + 1) / 4)
            kat(c, lambda c: yol(c, [(560 + x0 * b, y), (560 + x1 * b, y), (560 + x1 * b, y - 150 * b), (560 + x0 * b, y - 120 * b)], False), ("#c58ad6", "#a86fc0")[i % 2], 3)


def ses_dalga(c, t, kim, T, x, y, yon=1):
    a = B.ses(kim, T)
    if a > .05:
        for i in range(3):
            u = (t * 1.6 + i / 3) % 1
            c.new_sub_path()
            c.arc(x, y, 60 + 260 * u, (-.6 if yon > 0 else 2.55), (.6 if yon > 0 else 3.75))
            c.set_line_width(12)
            c.set_source_rgba(1, 1, 1, .8 * (1 - u))
            c.stroke()


def bagir(c, t, D, T):
    s1, s2, s3, s4, s5 = (by(f"s0{i}") for i in range(1, 6))
    m.guz(c, t, 1.0 + .04 * gecis(t, 0, D))
    dag_(c, t, 1300, 1.3)
    perde(c, 1292, 1.3, .06 * B.ses("yanki", T))
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1330)
    c.save()
    c.translate(560, 1180)
    c.rotate(pi / 2)
    ses_dalga(c, t, "yanki", T, 0, 0)
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=280, y=1690, poz="yukari", bak=(.5, -.8))), (s2, dict(poz="sasir", duygu="saskin", kasa=.6)), (s4, dict(poz="bel")), (s5, dict(poz="sasir", kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1720, bak=(-.4, -.7))), (s3 - .1, dict(poz="kork", duygu="saskin", kasa=.9, bak=(-.8, 0))), (s5, dict(bak=(-.4, -.8)))], faz=1)
    baslik(c, t, "Yankı neden", "KONUŞTU?")


def say(c, t, D, T):
    s6, s7, s8 = by("s06"), by("s07"), by("s08")
    m.guz(c, t + 5, 1.1, 560, 1000)
    hik = B.son("s07") - .25
    dag_(c, t, 1390, 1.75, uyan=hik < t < hik + .3)
    perde(c, 1380, 1.75, .3 * math.exp(-6 * (t - hik)) if t > hik else .05 * B.ses("yanki", T))
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1420)
    konfeti(c, t - hik, 560, 1250, 10, .6)
    for i in range(3):  # Mavi parmakla sayar
        a = s6 + .05 + i * .42
        if a < t < a + .6:
            yazi_parca(str(i + 1), 190, "#ffd23f").koy(c, 300 + i * 220, 460, 0, yay(t - a, 13, 7))
    for i in range(2):
        a = s7 + .05 + i * .42
        if a < t < a + .6:
            yazi_parca(str(i + 4), 190, "#c58ad6").koy(c, 420 + i * 220, 460, 0, yay(t - a, 13, 7))
    oyna(B, c, t, T, "mavi", [(0, dict(x=300, y=1760, b=1.1, poz="yukari", bak=(.5, -.7))), (hik, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=820, y=1750, bak=(-.4, -.6))), (s8 - .1, dict(poz="sasir", duygu="saskin", kasa=.8))])


def cik(c, t, D, T):
    s9, s10 = by("s09"), by("s10")
    m.guz(c, t + 9, 1.1, 560, 1000)
    dag_(c, t, 1390, 1.75)
    ac = yumusak(sinir((t - .1) / .45))
    q = yay(t - .4, 9, 6)
    if q > 0:
        ejder(B, c, t, T, 560, ara(1560, 1400, sinir(q)), .95, kim="yanki", bak=(0, .3))
    perde(c, 1380, 1.75, ac)
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1420)
    konfeti(c, t - .45, 560, 1150, 30, 1.1)
    oyna(B, c, t, T, "mavi", [(0, dict(x=250, y=1770, bak=(.6, -.6), duygu="saskin", kasa=.6)), (s10 - .1, dict(poz="tut", duygu="gul", kasa=0))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=870, y=1770, bak=(-.6, -.6), poz="sasir", kasa=.6)), (s9 + .3, dict(poz="sevin", kasa=.2))])


def dongu(c, t, D, T):
    s11, s12 = by("s11"), by("s12")
    m.guz(c, t + 14, 1.0)
    dag_(c, t, 1300, 1.3, uyan=B.ses("dag", T))
    uy = gecis(t, s12 - .15, s12)
    yuz(c, 560, 850, 1.5, B.ses("dag", T), (0, .8), ara(1.05, .35, uy) if uy else 1.05, "uzgun", "#8a7a9c", ara=60, q=26, yanak=None, asagi=60, g=60) if uy else None
    ejder(B, c, t, T, 860, 1420, .5, kim="yanki", bak=(-.6, -.6))
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1330)
    ejder(B, c, t, T, 880, 1560, .6, kim="yanki", bak=(-.6, -.8))
    oyna(B, c, t, T, "pitir", [(0, dict(x=280, y=1700, poz="tasi", bak=(.5, -.8))), (s12 - .1, dict(poz="sus", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=590, y=1760, bak=(0, -.8))), (s12 - .1, dict(poz="kork", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(bagir=bagir, say=say, cik=cik, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"cik"})
