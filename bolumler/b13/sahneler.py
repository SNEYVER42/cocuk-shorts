"""B13 Koca Dağ Neden Horluyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("horla", .95, [("s01", .20), ("s02", .35)]),
    ("cek", .55, [("s03", .50), ("s04", .85)]),
    ("kabuk", .45, [("s05", .30), ("s06", .25)]),
    ("fare", .35, [("s07", .15), ("s08", .20)]),
    ("besik", .30, [("s09", 1.15)]),
    ("dongu", 1.25, [("s10", .75)]),
])
TOPLAM, by = B.toplam, B.by
N = 1.9  # bir soluk (sn)


def soluk(t):
    """+1 veriyor (dışarı iter), -1 alıyor (içeri çeker)."""
    return sin(2 * pi * t / N)


def dag_(c, t, x, y, b):
    s = soluk(t)
    d.dag("#8a7a9c", k=1.6).koy(c, x, y, 0, b * (1 - .015 * s), b * (1 - .05 * s))
    c.save()
    c.translate(x, y - 6)
    c.scale(b, b)
    yol(c, [(-120, 0), (-104, -120), (0, -176), (104, -120), (120, 0)])
    boya(c, "#3a2c48")
    c.restore()


def yel(c, t, x, y, guc):
    """Mağaradan çıkan/giren soluk çizgileri."""
    s = soluk(t)
    for i in range(9):
        a = -.9 + i * .225
        u = (t * 1.6 + i * .37) % 1
        u = u if s > 0 else 1 - u
        r = 140 + 620 * u
        c.set_source_rgba(1, 1, 1, .7 * guc * abs(s) * (1 - u))
        c.set_line_width(9)
        c.set_line_cap(1)
        c.move_to(x + sin(a) * r, y + cos(a) * r * .7)
        c.line_to(x + sin(a) * (r + 80), y + cos(a) * (r + 80) * .7)
        c.stroke()


def horr(c, t, x, y, b=1.0):
    s = soluk(t)
    if s > .1:
        yazi_parca("HOOORRR!", 150, "#ffd23f").koy(c, x, y - 40 * s, -.06 + .02 * sin(t * 40), b * (.7 + .4 * s))


def horla(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    g = soluk(t)
    m.guz(c, t, 1.0)
    dag_(c, t, 560, 1300, 1.35)
    yel(c, t, 560, 1200, 1)
    d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740, 1330)
    for i in range(16):
        v = (t * .9 + i / 16) % 1
        a = -1.3 + (i * 7 % 16) / 16 * 2.6
        r = 200 + 700 * v
        d.yaprak(("#c2643a", "#e6c25a", "#8a9a4e")[i % 3], tur=i % 2).koy(c, 560 + sin(a) * r, 1180 + cos(a) * r * .55, t * 5 + i, 1.1, al=max(0, g))
    oyna(B, c, t, T, "pitir", [(0, dict(x=270, y=1690, poz="sasir", duygu="saskin", bak=(.5, -.7), kasa=.8, egim=0))], bas=-.06 * g)
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1710, duygu="saskin", bak=(-.4, -.7), kasa=.8, poz="kork")), (s2 - .15, dict(poz="sus", bak=(-.8, 0)))], faz=1)
    if t < .95 or t > 2.0:
        horr(c, t, 540, 470)
    baslik(c, t, "Koca dağ neden", "HORLUYOR?", bitis=.02) if False else None


def cek(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    g = soluk(t + .95)
    kay = -110 * g
    m.cam(c, t, 1.0, egim=-.06 * g)
    dag_(c, t + .95, 860, 1330, 1.1)
    yel(c, t + .95, 860, 1230, 1)
    d.tepe(12, "#5f8a56", w=2600, ot="#48734f", dalga=30).koy(c, 640, 1360)
    px = 330 - kay * .9
    oyna(B, c, t, T, "pitir", [(0, dict(x=px, y=1700, poz="kork", duygu="saskin", bak=(.8, -.2), kasa=.9, egim=-.12 * g))])
    # Mavi dala tutunup bayrak gibi sallanır
    cizgi(c, [(-40, 1010), (120, 1000), (300, 1040)], 34, "#6b3f2a")
    d.yaprak("#4f8c49", 2).koy(c, 210, 990, .4, 1.6)
    tut = gecis(t, s4 - .3, s4)
    c.save()
    c.translate(ara(560, 300, tut), ara(1500, 1050, tut))
    c.rotate(tut * (-1.25 + .22 * g + .08 * sin(t * 15)))
    mavi(c, 0, ara(250, 470, tut), 1.0, k=1.2, kol1=ara(.5, 2.95, tut), kol2=ara(-.5, -2.95, tut), agiz=B.ses("mavi", T), duygu="saskin", bak=(.3, .2), kasa=.9, bacak=(.4 * sin(t * 15), .4 * sin(t * 15 + .8)))
    c.restore()


def kabukt(c, t, x, y, b, r=0.0):
    s = soluk(t)
    yer_golge(c, x, y + 8, 260 * b)
    e.deniz_kabugu(k=1.6 * max(1, b)).koy(c, x, y, r, b * (1 + .03 * s), b * (1 - .04 * s))


def kabuk(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    d.gok(("#4b3a5c", "#6b5579", "#8f7590"), boyali=.05).koy(c, 540, 960)  # mağaranın içi
    for i, (x, b) in enumerate(((90, 1.6), (330, 1.0), (760, 1.1), (1010, 1.7))):
        yol(c, [(x - 70 * b, -40), (x + 70 * b, -40), (x, 330 * b)], False)
        boya(c, ("#5c486c", "#544263")[i % 2])
    isik(c, 540, 1200, 620, "#ffe0b0", .45)
    d.tepe(12, "#7a6583", dalga=16).koy(c, 540, 1370)
    kabukt(c, t, 600, 1560, 1.15)
    c.save()  # delikten çıkan kuyruk
    c.translate(400, 1500)
    c.rotate(.2 * sin(t * 4))
    cizgi(c, [(20, -40), (-40, -10), (-90, -40), (-120, 0)], 15, "#d99a9a")
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1740, poz="sag", bak=(.8, -.2), duygu="saskin", kasa=.6))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1760, bak=(-.8, -.3), duygu="saskin", poz="sus")), (s6 - .1, dict(poz="sasir", kasa=.7, duygu="gul"))], faz=1)


def fare_(c, t, T, x, y, b, uyku=0.0, duygu="gul", bak=(0, 0)):
    e.fare(k=1.6 * max(1, b)).koy(c, x, y, .03 * sin(t * 3), b)
    yuz(c, x, y - 134 * b, .72 * b, max(B.ses("fare", T), .3 * uyku * max(0, soluk(t))), bak, uyku, duygu, "#b8b3be", ara=28, q=17, asagi=42, g=30)


def fare(c, t, D, T):
    s7, s8 = by("s07"), by("s08")
    d.gok(("#4b3a5c", "#6b5579", "#8f7590"), boyali=.05).koy(c, 540, 960)
    isik(c, 540, 1150, 760, "#ffe0b0", .55)
    d.tepe(12, "#7a6583", dalga=16).koy(c, 540, 1420)
    e.deniz_kabugu(k=2).koy(c, 640, 1560, 0, 1.45)
    fare_(c, t, T, 470, 1600 - 30 * yay(t - .1, 9, 6), 1.5, 1 - gecis(t, .15, .4), bak=(.6 * sin(t * 2), -.3))
    oyna(B, c, t, T, "mavi", [(0, dict(x=880, y=1790, bak=(-.8, -.4))), (s8 - .1, dict(poz="tut", bas=.12, kasa=.2))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=160, y=1800, bak=(.8, -.4)))])


def besik(c, t, D, T):
    s = by("s09")
    P = s + 1.05
    m.cayir(c, t, 1.0)
    q = gecis(t, P - .3, P + .1)
    sal = .16 * sin(t * 3) * q
    c.save()
    c.translate(560, 1600)
    c.rotate(sal)
    if q >= .5:
        c.save()
        c.translate(0, -230)
        fare_(c, t, T, 0, 110, 1.05, 1)
        c.restore()
        c.save()
        c.scale(1.05, -.62)
        e.deniz_kabugu(k=1.6).koy(c, 0, 250, 0, 1)
        c.restore()
        e.battaniye(k=.5).koy(c, 10, -150, 0, .26, .22)
    else:
        e.deniz_kabugu(k=1.6).koy(c, 0, 0, q * 3, 1.05)
        fare_(c, t, T, -330, 60, .9, 0, bak=(.7, -.2))
    c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=220, y=1770, poz="sag", bak=(.7, -.3))), (P, dict(poz="sar_sag"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1770, poz="tasi", bak=(-.7, -.4))), (P, dict(poz="sar_sol", bak=(-.6, 0)))], faz=1)
    on_cali(c, t)


def dongu(c, t, D, T):
    s = by("s10")
    g = soluk(t)
    m.guz(c, t + 4, 1.0)
    c.save()
    c.translate(700, 1640)
    mavi(c, 0, 0, 1.35, k=1.5, bas=.22, kirp=1.05, agiz=.75 * max(0, g), duygu="saskin", kol1=.3, kol2=-.3, egim=.04 * g)
    c.restore()
    yel(c, t, 690, 1330, .8)
    for i in range(12):
        v = (t * .9 + i / 12) % 1
        a = -1.6 + (i * 7 % 12) / 12 * 3.2
        d.yaprak(("#c2643a", "#e6c25a", "#8a9a4e")[i % 3], tur=i % 2).koy(c, 690 + sin(a) * (200 + 600 * v), 1300 - cos(a) * 300 * v, t * 5 + i, 1.1, al=max(0, g))
    horr(c, t, 540, 470)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1720, poz="sasir", bak=(.8, -.1), duygu="saskin", kasa=.8, egim=0)), (s - .1, dict(poz="kork"))], bas=-.08 * max(0, g))


ISLER = dict(horla=horla, cek=cek, kabuk=kabuk, fare=fare, besik=besik, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kabuk", "besik"})
