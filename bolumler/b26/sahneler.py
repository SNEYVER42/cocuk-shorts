"""B26 Yazın Kar Yağar mı?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("yag", .55, [("s01", .15), ("s02", .15), ("s03", .30)]),
    ("tut", .35, [("s04", .25), ("s05", .45)]),
    ("delgec", .45, [("s06", .15), ("s07", .85)]),
    ("dongu", .55, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by


def pul(c, t, n, renkli=0.0, hiz=260, buyuk=1.0):
    for i in range(n):
        y = ((i * 233) % 2000 + hiz * (1 + (i % 4) * .18) * t) % 2020 - 50
        x = (i * 397) % 1080 + 34 * sin(t * 2 + i)
        r = ("#e8505b", "#ffd23f", "#5fb3b4", "#8d6cc0")[i % 4] if (i * 7 % 10) / 10 < renkli else "#ffffff"
        c.save()
        c.translate(x, y)
        c.scale(1, .55 + .45 * abs(sin(t * 3 + i)))
        elips(c, 2, 4, 19 * buyuk, 19 * buyuk)
        c.set_source_rgba(.2, .15, .3, .18)
        c.fill()
        elips(c, 0, 0, 19 * buyuk, 19 * buyuk)
        boya(c, r)
        c.restore()


def yag(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    gunes(B, c, t, T, 800, 480, .62, duygu="saskin" if t > s2 else "gul", bak=(-.3, .8))
    if t > s2:
        for i in range(2):
            u = (t * .8 + i * .5) % 1
            e.damla(k=1.4).koy(c, 720 + i * 170, 450 + 190 * u, 0, .8, al=1 - u)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1680, bak=(.3, -1))), (s1 - .1, dict(poz="tasi", kasa=.5))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1710, bak=(-.2, -1), b=1.1)), (s2 - .1, dict(poz="tut", duygu="uzgun", titre=4, kasa=.8)), (s3, dict(titre=0, bak=(0, -1), duygu="saskin"))], faz=1)
    if t > s2 - .2:
        d.esya("atki", k=1.6).koy(c, 780, 1462, .04, .95 * yay(t - s2 + .2, 11, 7) + .001)
    pul(c, t + 3, 40)
    baslik(c, t, "Yazın", "KAR YAĞIYOR!", y=250)


def tut(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.boyama(c, t, 1.0)
    pul(c, t + 6, 26, gecis(t, s5 - .3, s5 + .4) * .9)
    oyna(B, c, t, T, "mavi", [(0, dict(x=420, y=1740, b=1.45, poz="yukari", bak=(.6, -.6), duygu="saskin", kasa=.4))], faz=1)
    y = 1180 + 8 * sin(t * 3)
    elips(c, 706, y + 8, 84, 84)
    c.set_source_rgba(.2, .15, .3, .2)
    c.fill()
    elips(c, 700, y, 84, 84)
    boya(c, "#ffffff")
    for i in range(3):
        c.new_sub_path()
        c.arc(700, y, 108 + 12 * i, t * 2 + i * 2, t * 2 + i * 2 + .7)
        c.set_line_width(8)
        c.set_source_rgba(1, .9, .4, .8)
        c.stroke()
    oyna(B, c, t, T, "pitir", [(0, dict(x=900, y=1800, b=.95, bak=(-.4, -.6))), (s5 - .1, dict(poz="tasi", bak=(0, -1), kasa=.4))])


def delgec(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.meydan(c, t, 1.0)
    zp = abs(sin(t * 11))
    e.bulut_buyuk("#ffffff", k=1.6).koy(c, 540, 760, 0, 1.25)
    e.delgec(k=2).koy(c, 540, 660 - 70 * zp, .07 * sin(t * 11), 1.35, 1.35 * (1 - .14 * (1 - zp)))
    yuz(c, 540, 545 - 70 * zp, 1.0, B.ses("delgec", T), (.3 * sin(t * 9), .4), 0, "saskin", "#e8505b", ara=44, q=22, asagi=30, g=34)
    pul(c, t + 9, 46, .8, 330)
    dn = gecis(t, s7 - .1, s7 + .1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1720, bak=(.3, -1), duygu="saskin")), (s7 - .1, dict(poz="sevin", zip=50, duygu="gul"))], bas=.15 * sin(t * 9) * dn)
    oyna(B, c, t, T, "mavi", [(0, dict(x=770, y=1740, bak=(-.3, -1), duygu="saskin")), (s7, dict(poz="tasi", zip=40, duygu="gul"))], faz=1, bas=.15 * sin(t * 9 + 1) * dn)


def dongu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t + 12, 1.0)
    pul(c, t + 12, 12, .8, 200)
    oyna(B, c, t, T, "pitir", [(0, dict(x=480, y=1730, b=1.5, bak=(.2, .2))), (.35, dict(poz="tasi", bak=(0, .9), duygu="saskin", kasa=.8))])
    for i, (x, y) in enumerate(((410, 1228), (452, 1244), (497, 1250), (545, 1238), (566, 1300), (560, 1355))):  # delik deşik atkı
        elips(c, x, y, 12, 12)
        boya(c, "#fdf6e6")
        elips(c, x, y, 8, 8)
        boya(c, "#4a7a3c")
    oyna(B, c, t, T, "mavi", [(0, dict(x=890, y=1780, b=.95, bak=(-.7, -.4))), (s, dict(poz="tut", duygu="saskin", kasa=.6))], faz=1)


ISLER = dict(yag=yag, tut=tut, delgec=delgec, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"tut"})
