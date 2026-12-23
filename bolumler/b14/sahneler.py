"""B14 Ay'a Uzanan Dev Atkı"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("or", .55, [("s01", .20), ("s02", .35)]),
    ("cek", .45, [("s03", .55)]),
    ("ay", .45, [("s04", .20), ("s05", .35)]),
    ("parlak", .35, [("s06", .30)]),
    ("kis", .30, [("s07", .55)]),
    ("uyku", .40, [("s08", .60)]),
    ("dongu", .45, [("s09", .30), ("s10", .65)]),
])
TOPLAM, by = B.toplam, B.by


def orgu(c, pts, kal=70):
    """Çizgili uzun atkı."""
    cizgi(c, [(x, y + 7) for x, y in pts], kal, "#8f2320")
    cizgi(c, pts, kal, "#e8504a")
    c.save()
    c.set_dash([34, 58])
    c.set_line_cap(0)
    c.move_to(*pts[0])
    if len(pts) == 3:
        (x0, y0), (x1, y1), (x2, y2) = pts
        c.curve_to(ara(x0, x1, .67), ara(y0, y1, .67), ara(x2, x1, .67), ara(y2, y1, .67), x2, y2)
    else:
        for p in pts[1:]:
            c.line_to(*p)
    c.set_line_width(kal - 14)
    c.set_source_rgba(*renk("#fdf6e6"))
    c.stroke()
    c.restore()


def ay_(c, t, T, x, y, b, g=1.0, duygu="gul", bere=False, bak=(0, 0), goz=0.0):
    isik(c, x, y, 420 * b * (1 + .4 * g), "#fff2b8", .35 + .5 * g)
    e.ay_buyuk(bere, k=1.7).koy(c, x, y, .03 * sin(t * 1.6), b)
    yuz(c, x, y - 6 * b, 1.3 * b, B.ses("ay", T), bak, max(goz, kirp(t, .6)), duygu, "#fbeebb", ara=44, q=22, yanak="#f3b7a0", asagi=48, g=50)


def gece_pencere(c):
    d.gok(("#232d5e", "#4a5891", "#8a8fc0"), w=900, h=900).koy(c, 0, 0)
    for i in range(7):
        e.yildiz().koy(c, -140 + i * 47, -110 + (i * 53) % 130, 0, .16)


def or_(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.oda(c, t, 1.0 + .03 * gecis(t, 0, D), disari=gece_pencere)
    kay = 24 * sin(t * 3)
    orgu(c, [(790, 1470), (520, 1290 + kay), (545, 930)], 78)
    orgu(c, [(790, 1470), (610, 1610), (300, 1560)], 78)
    oyna(B, c, t, T, "defne", [(0, dict(x=850, y=1640, b=1.05, poz="tut", bak=(-.2, .7))), (s1 + .6, dict(bak=(-.8, 0))), (s2, dict(poz="sol", bak=(-.6, -.5)))])
    for s in (-1, 1):  # şişler
        a = .35 * s + .12 * sin(t * 14 + s)
        cizgi(c, [(812 + s * 26, 1400), (812 + s * 26 + sin(a) * 130, 1400 - cos(a) * 130)], 10, "#c9955a")
    oyna(B, c, t, T, "mavi", [(0, dict(x=300, y=1740, bak=(.6, -.6), duygu="saskin", kasa=.6)), (s1, dict(poz="sag")), (s2, dict(poz="sasir", bak=(.8, -.2), duygu="gul"))], faz=1)
    baslik(c, t, "Bu dev atkı", "KİMİN?")


def cek(c, t, D, T):
    s = by("s03")
    m.kasaba(c, t, 1.0, gece=1)
    ger = gecis(t, .1, .5)
    sal = 30 * sin(t * 18) * gecis(t, .3, .5)
    orgu(c, [(420 + sal * .4, 1420), (ara(200, 560, ger) + sal, 900), (770, 60)], 74)
    c.save()
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1660, poz="tut", bak=(.5, -.8))), (.35, dict(poz="yukari", egim=.10, duygu="saskin", kasa=.9, bak=(.6, -1)))])
    c.restore()
    oyna(B, c, t, T, "defne", [(0, dict(x=610, y=1700, poz="tut", bak=(0, -.6))), (.35, dict(poz="tasi", bak=(.2, -1), duygu="saskin", kasa=.6))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1730, bak=(-.4, -.6))), (.4, dict(poz="kork", bak=(-.2, -1), duygu="saskin", kasa=.9))], faz=1)


def gokyuzu(c, t, renkler=("#1f2856", "#3b4a86", "#7b86bd")):
    d.gok(renkler, boyali=.05).koy(c, 540, 960)
    m.yildizlar(c, t, 34, 0, 1500)


def ay(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    gokyuzu(c, t)
    sar = yay(t - .1, 8, 6)
    ay_(c, t, T, 560, 800, 1.55, .3 + .3 * gecis(t, s5, s5 + .5), "saskin" if t < s4 + .5 else "gul", bak=(ara(-.4, 0, gecis(t, s4, s4 + .4)), .5))
    orgu(c, [(ara(100, 270, sar), 1010), (560, 1210), (ara(1000, 850, sar), 1000)], 96)
    orgu(c, [(690, 1130), (770, 1400), (600, 2000)], 80)
    for x, b in ((60, 1.5), (960, 1.7)):
        d.bulut("#c9d3ea", ip=False, k=1.6).koy(c, x + 12 * sin(t), 1560, 0, b)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1860, b=.95, poz="yukari", bak=(.5, -1))), (s5 - .1, dict(poz="sevin", zip=30))])
    oyna(B, c, t, T, "defne", [(0, dict(x=880, y=1880, b=.95, poz="yukari_sol", bak=(-.5, -1))), (s5, dict(poz="sevin"))])


def parlak(c, t, D, T):
    g = gecis(t, 0, .35)
    m.oda(c, t, 1.0, disari=gece_pencere)
    isik(c, 540, 830, 1250, "#fff6c8", .95 * g)
    for i in range(9):
        a = i * .7 + .1 * sin(t * 2)
        c.move_to(540, 830)
        c.line_to(540 + cos(a) * 1500, 830 + sin(a) * 1500)
        c.line_to(540 + cos(a + .22) * 1500, 830 + sin(a + .22) * 1500)
        c.close_path()
        c.set_source_rgba(1, .97, .75, .30 * g)
        c.fill()
    # yatak
    kutu(c, 180, 1500, 760, 210, 30)
    boya(c, "#8a5a34")
    kutu(c, 220, 1430, 200, 100, 44)
    boya(c, "#fdf6e6")
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1640, b=1.1, poz="kork", goz=.0, duygu="saskin", kasa=.7, bak=(0, -.3))), (.35, dict(poz=((2.2, .9), (-2.2, -.9)), goz=.55, duygu="uzgun", bas=-.10))], faz=1, golge=False)
    kutu(c, 170, 1600, 780, 230, 46)
    boya(c, "#4c79b4")
    for i in range(5):
        elips(c, 260 + i * 150, 1710, 26, 26)
        boya(c, "#fdf6e6")


def kis(c, t, D, T):
    s = by("s07")
    gokyuzu(c, t)
    P = B.son("s07") + .1
    g = 1 - gecis(t, P, P + .4)
    ay_(c, t, T, 540, 800, 1.6, g, "saskin" if t < P else "gul", bak=(0, .5))
    if g > 0:
        c.set_source_rgba(1, .97, .75, .28 * g)
        c.paint()
    orgu(c, [(260, 1010), (540, 1220), (830, 1000)], 100)
    c.save()  # ışık düğmesinin ipi
    y = 1400 + 90 * zipla(t, P - .1, 1, .3, 1)
    cizgi(c, [(790, 900), (820, 1150), (820, y)], 8, "#fdf6e6")
    elips(c, 820, y + 26, 26, 30)
    boya(c, "#ffd23f")
    c.restore()
    for x, b in ((80, 1.7), (540, 1.5), (980, 1.8)):
        d.bulut("#c9d3ea", ip=False, k=1.6).koy(c, x + 12 * sin(t + x), 1720, 0, b)


def uyku(c, t, D, T):
    s = by("s08")
    m.kasaba(c, t, 1.0, gece=.85)
    ay_(c, t, T, 540, 430, .75, .15, goz=1.05)
    orgu(c, [(420, 520), (540, 610), (670, 515)], 54)
    kutu(c, 150, 1480, 780, 190, 30)
    boya(c, "#8a5a34")
    n = sin(t * 2.6)
    oyna(B, c, t, T, "pitir", [(0, dict(x=340, y=1640, b=.95, poz="dur", goz=1.05, bas=.12))], golge=False)
    oyna(B, c, t, T, "mavi", [(0, dict(x=720, y=1640, b=1.05, poz="dur", goz=.4, bak=(0, -.2))), (B.son("s08") - .2, dict(goz=1.05, bas=-.12))], faz=1, golge=False)
    c.save()
    c.translate(540, 1690)
    c.scale(1, 1 + .03 * n)
    e.battaniye().koy(c, 0, 0, 0, .86, .62)
    c.restore()


def dongu(c, t, D, T):
    s9, s10 = by("s09"), by("s10")
    m.kasaba(c, t, 1.0, gece=1)
    ay_(c, t, T, 830, 420, .55, .2, bak=(-.8, .1))
    orgu(c, [(745, 490), (830, 555), (925, 485)], 42)
    tit = 7 * sin(t * 44)
    zp = zipla(t, s9, 1, .3, 60)
    isik(c, 400, 640 - zp, 330, "#ffe37a", .5)
    e.yildiz(k=3).koy(c, 400 + tit, 640 - zp, .06 * sin(t * 20), 2.3 * (1 + .12 * (zp > 0)))
    yuz(c, 400 + tit, 646 - zp, .85, B.ses("yildiz", T), (0, .2), .9 * (s9 < t < s9 + .4), "uzgun", "#ffd95c", ara=32, q=18, asagi=36, g=36)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1670, bak=(.2, -.6))), (s9 + .3, dict(poz="sasir", bak=(.2, -1), duygu="saskin", kasa=.8))])
    oyna(B, c, t, T, "defne", [(0, dict(x=610, y=1700, bak=(-.2, -.6))), (s9 + .4, dict(poz="yukari_sol", bak=(-.4, -1)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1730, bak=(-.5, -.6))), (s9 + .35, dict(poz="kork", bak=(-.6, -1), duygu="saskin", kasa=.8))], faz=1)


ISLER = {"or": or_, "cek": cek, "ay": ay, "parlak": parlak, "kis": kis, "uyku": uyku, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"cek", "kis"})
