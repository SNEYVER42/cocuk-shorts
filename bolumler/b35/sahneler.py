"""B35 Bütün Kasaba Neden Paketlendi?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("paket", .40, [("s01", .15), ("s02", .15), ("s03", .30)]),
    ("gul", .35, [("s04", .20), ("s05", .45)]),
    ("ac", .75, [("s06", .25), ("s07", .55)]),
    ("dongu", .75, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by
EV = ((140, 1150, 260, 300, "#e8505b", "#ffd23f"), (430, 1130, 210, 260, "#5fb3b4", "#fdf6e6"), (690, 1130, 210, 250, "#8d6cc0", "#ffd23f"), (950, 1150, 260, 310, "#4c79b4", "#ffb3c7"))


def zemin(c, t):
    d.gok(("#8fd3e8", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
    d.gunes(True, 13).koy(c, 880, 330, t * .05)
    d.bulut(cikartma=12, ip=False).koy(c, 240 + 8 * t, 360)
    d.tepe(4, "#9fd184").koy(c, 540, 1040)


def yer(c):
    d.tepe(12, "#ecd9ad", dalga=8).koy(c, 540, 1180)


def tren_paket(c, t, x, y, q=1.0):
    e.paket(560, 190, "#67b35a", "#ffd23f").koy(c, x, y, .01 * sin(t * 12), q)


def paket_(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    with kam(c, 1.0 + .03 * gecis(t, 0, D), 540, 960):
        zemin(c, t)
        for i, (x, y, w, h, r, r2) in enumerate(EV):
            e.paket(w, h, r, r2).koy(c, x, y, .02 * sin(t * 3 + i), 1.0)
        yer(c)
    ses = B.ses("tren", T)
    tren_paket(c, t, 640 + 6 * sin(t * 40) * (ses > .1), 1470)
    oyna(B, c, t, T, "mavi", [(0, dict(x=300, y=1790, bak=(.2, -1), duygu="saskin", kasa=.8)), (s1, dict(poz="yukari_sol"))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=800, y=1830, b=.85, bak=(-.4, -.8), duygu="saskin")), (s2 - .1, dict(poz="sol", kasa=.7))])
    baslik(c, t, "Bütün kasaba", "PAKET OLDU!")


def gul(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.boyama(c, t, 1.0)
    e.paket(330, 380, "#e8505b", "#ffd23f", k=2).koy(c, 850, 1420, .02 * sin(t * 3), 1.2)
    cizgi(c, [(850, 960), (650, 1090), (560 + 14 * sin(t * 3), 1330)], 26, "#ffd23f")
    oyna(B, c, t, T, "mavi", [(0, dict(x=270, y=1760, b=1.1, poz="bel", bak=(.7, -.2)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=700, y=1770, b=1.1, bak=(-.9, -.4), goz=.4)), (s5 - .1, dict(poz="yukari_sol", goz=0, bak=(-.5, -.3)))], bas=.05 * sin(t * 14) * (t > s4))


def ac(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    P = .30
    zemin(c, t + 5)
    u = max(0, t - P)
    for i, (x, y, w, h, r, r2) in enumerate(EV):
        q = yay(t - P - .06 * i, 9, 6)
        if q > 0:
            d.kucuk_ev(("#c8372f", "#4c79b4", "#e9a93c", "#3f8f8a")[i], k=1.8).koy(c, x, y, 0, 1.7 * q)
        if u < 1:
            e.paket(w, h, r, r2).koy(c, x + (i - 1.5) * 260 * u, y - 700 * u + 300 * u * u, (i - 1.5) * u * 1.4, 1 - .4 * u, al=1 - gecis(u, .5, .95))
    yer(c)
    hz = 40 * (t > P)
    tren(B, c, t, T, 560, 1370, 1.3)
    hayv(B, c, t, T, "koyun", [(0, dict(x=130, y=1530, b=1.0, zip=hz, agiz=.6))])
    hayv(B, c, t, T, "tavuk", [(0, dict(x=960, y=1530, b=1.0, zip=hz, agiz=.6))], faz=1)
    konfeti(c, t - P, 540, 1050, 40, 1.3)
    konfeti(c, t - s7, 540, 1350, 26, 1.0)
    oyna(B, c, t, T, "defne", [(0, dict(x=250, y=1800, b=.92, poz="sevin", bak=(.6, -.1), zip=20))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=850, y=1820, b=.9, poz="sevin", bak=(-.6, -.1), zip=30))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=550, y=1810, b=1.05, poz="kork", duygu="saskin", kasa=.9)), (s7 - .1, dict(poz="tasi", duygu="gul", zip=30, kasa=.3))], faz=1)


def dongu(c, t, D, T):
    s = by("s08")
    m.kasaba(c, t, 1.0)
    P = .35
    if t < P:
        oyna(B, c, t, T, "pitir", [(0, dict(x=340, y=1700, b=1.05, poz="yukari", bak=(.3, -1)))])
        cizgi(c, [(470, 1100), (440, 1240), (450, 1330)], 24, "#ffd23f")
    else:
        q = yay(t - P, 10, 6)
        yer_golge(c, 340, 1704, 200)
        e.paket(330, 420, "#f2843c", "#ffd23f", k=1.6).koy(c, 340 + 5 * sin(t * 26), 1700, .03 * sin(t * 13), max(.05, q))
        for sx in (-1, 1) if q > .8 else ():  # paketin üstünden kulaklar
            kat(c, lambda c: yol(c, [(340 + sx * 60, 1290), (340 + sx * 125, 1150), (340 + sx * 150, 1300)], False), "#dc6824", 5)
        if q > .8:
            yuz(c, 340, 1420, 1.35, .15, (.7, -.1), kirp(t, .5), "saskin", "#f2843c", ara=52, q=26, yanak=None, asagi=60, g=40)
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1730, b=1.1, bak=(-.7, -.2))), (P + .1, dict(poz="kork", duygu="saskin", kasa=.9)), (B.son("s08"), dict(poz="tut", duygu="gul"))], faz=1)


ISLER = {"paket": paket_, "gul": gul, "ac": ac, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"gul"})
