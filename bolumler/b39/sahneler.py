"""B39 Bu Tırtıl Neden Bitmiyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("gec", .75, [("s01", .55), ("s02", .45)]),
    ("dolan", .45, [("s03", .55), ("s04", .35)]),
    ("kovala", .45, [("s05", .15), ("s06", .15), ("s07", .40)]),
    ("kelebek", .85, [("s08", .45)]),
    ("dongu", .85, [("s09", .65)]),
])
TOPLAM, by = B.toplam, B.by
RT = ("#7fb457", "#f7c548", "#e8505b", "#5fb3b4", "#8d6cc0", "#f2943c")


def bas(c, t, T, x, y, b=1.0, bak=(.7, 0), duygu="gul"):
    e.tirtil_bas(k=1.8 * max(1, b)).koy(c, x, y, .05 * sin(t * 9), b)
    yuz(c, x, y, b, B.ses("tirtil", T), bak, kirp(t, .6), duygu, "#9ccb68", ara=34, q=20, asagi=36, g=36)


def halka(c, t, x, y, i, b=1.0):
    e.tirtil_halka(RT[i % 6], k=1.4 * max(1, b)).koy(c, x, y - 16 * b * abs(sin(t * 7 - i * .7)), 0, b)


def gec(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kasaba(c, t, 1.0 + .03 * gecis(t, 0, D))
    kay = (520 * t) % 118
    for i in range(12):
        j = i + int(520 * t / 118)
        halka(c, t, 1240 - i * 118 + kay - 118, 1330, 600 - j if False else (i - int(520 * t / 118)) % 6, 1.0)
    say = int(t * 4)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1770, bak=(.8 * sin(t * 5), -.7))), (s1 - .1, dict(poz="sasir", duygu="saskin", kasa=.8))], bas=.1 * sin(t * 5))
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1790, b=1.05, bak=(.8 * sin(t * 6), -.7), duygu="saskin")), (s2 - .1, dict(poz="kork", kasa=.9))], faz=1, bas=.12 * sin(t * 6))
    baslik(c, t, "Bu tırtıl", "NEDEN BİTMİYOR?", b2=104)


def dolan(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.meydan(c, t, 1.0)
    d.agac(4, ("#4f8c49", "#67a653", "#86bf62"), k=1.6).koy(c, 540, 1360, .01 * sin(t), 1.7)
    N = 22
    f = t * 1.15
    on = []
    for i in range(N):  # ağacın çevresinde sarmal; arkadakiler önce
        a = f - i * .42
        y = 1330 - 300 + 14 * i if False else 1400 - i * 24
        on.append((sin(a), 540 + cos(a) * 300, y + sin(a) * 60, i))
    for s, x, y, i in sorted(on):
        if s < 0:
            continue
        halka(c, t, x, y, i, .72) if i else None
    if t > s4 - .5:
        q = yay(t - s4 + .4, 9, 6)
        cizgi(c, [(760, 1430), (850, 1450), (890, 1440)], 90, "#7fb457")
        bas(c, t, T, 890, 1420, 1.15 * q, bak=(.8, 0))
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1790, bak=(.5, -.6), poz="bel", duygu="saskin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=600, y=1820, bak=(.2, -.7))), (s4 - .1, dict(poz="sag", bak=(.8, -.6), kasa=.6))], faz=1)


def kovala(c, t, D, T):
    s5, s6, s7 = by("s05"), by("s06"), by("s07")
    m.boyama(c, t, 1.0)
    N = 15
    P = s7 + .05
    hiz = 1.8 * (1 - gecis(t, P - .3, P))
    a0 = 1.8 * min(t, P - .3) + (.27 if t > P else .9 * max(0, t - P + .3)) if False else 1.8 * min(t, P)
    ar = .395 if t < P else .40
    def yer(i):
        a = -a0 + i * ar
        return 540 + 330 * cos(a), 1080 + 270 * sin(a)
    for i in range(N - 1, 0, -1):
        x, y = yer(i)
        halka(c, t if t < P else P, x, y, i, .82)
    x, y = yer(0)
    lx, ly = yer(N - 1 + (0 if t < P else 1))
    bk = (lx - x, ly - y)
    u = max(1, math.hypot(*bk))
    bas(c, t, T, x, y, 1.05, bak=(bk[0] / u, bk[1] / u), duygu="gul")
    oyna(B, c, t, T, "mavi", [(0, dict(x=330, y=1790, bak=(.3, -1), duygu="saskin")), (s6 - .1, dict(poz="tasi", kasa=.4, duygu="gul"))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=770, y=1800, b=.95, bak=(-.3, -1))), (s6 + .4, dict(poz="sevin"))])


def kel(c, t, T, x, y, b, i=0, yuzu=True):
    a = abs(sin(t * 8 + i))
    e.kelebek(RT[(i + 5) % 6], RT[(i + 3) % 6], k=1.5 * max(1, b)).koy(c, x, y, .1 * sin(t * 3 + i), b * (.35 + .65 * a), b)
    if yuzu:
        elips(c, x, y - 84 * b, 50 * b, 48 * b)
        boya(c, "#9ccb68")
        yuz(c, x, y - 90 * b, .55 * b, .3, (0, 0), 0, "gul", "#9ccb68", ara=32, q=19, asagi=34, g=34)


def kelebek_(c, t, D, T):
    s = by("s08")
    m.cayir(c, t, 1.0)
    P = .55
    if t < P:  # yumak olur
        r = t * 9
        for i in range(12):
            a = r + i * .52
            q = 130 * (1 - .5 * t / P)
            halka(c, 0, 540 + cos(a) * q, 1230 + sin(a) * q, i, .7)
        bas(c, t, T, 540, 1230, .9)
    else:
        q = yay(t - P, 8, 5)
        d.isin(20, "#fff3c4", 5).koy(c, 540, 1100, t * .3, 1.0, al=.5)
        kel(c, t, T, 540 + 90 * sin((t - P) * 2), 1180 - 330 * sinir((t - P) / 1.2), 1.7 * max(.05, q))
        konfeti(c, t - P, 540, 1200, 28, 1.1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=280, y=1740, bak=(.4, -.6), duygu="saskin")), (s - .1, dict(poz="yukari", bak=(.4, -1), kasa=.6, duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1760, bak=(-.4, -.6), duygu="saskin")), (P, dict(poz="tasi", bak=(-.4, -1), kasa=.6))], faz=1)
    on_cali(c, t)


def dongu(c, t, D, T):
    s = by("s09")
    m.kasaba(c, t + 4, 1.0)
    kay = 430 * t
    for i in range(16):
        x = -160 - i * 215 + kay + 900
        if -200 < x < 1280:
            kel(c, t, T, x, 760 + 70 * sin(t * 2.6 - i * .8), .72, i)
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1710, bak=(.7 * sin(t * 4), -1))), (s - .1, dict(poz="sasir", duygu="saskin", kasa=.9))], bas=.08 * sin(t * 4))
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1740, b=1.05, bak=(.7 * sin(t * 4), -1), duygu="saskin")), (s, dict(poz="kork", kasa=.8))], faz=1, bas=.08 * sin(t * 4))


ISLER = {"gec": gec, "dolan": dolan, "kovala": kovala, "kelebek": kelebek_, "dongu": dongu}


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kovala"})
