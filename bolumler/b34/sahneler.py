"""B34 Gökyüzünden Bir Parça Düştü!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("dus", .85, [("s01", .15), ("s02", .35)]),
    ("takil", .55, [("s03", .15), ("s04", .15), ("s05", .35)]),
    ("bul", .55, [("s06", .45)]),
    ("tak", .95, [("s07", .55)]),
    ("dongu", .65, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by
HX, HY = 560, 560


def delik(c, x=HX, y=HY, b=1.0, r="#fdf6e6"):
    """Gökyüzündeki yapboz boşluğu: arkası düz kâğıt."""
    e.yapboz(c, x, y, 110 * b)
    c.set_source_rgba(*renk(r))
    c.fill_preserve()
    c.set_line_width(10)
    c.set_source_rgba(.2, .3, .45, .45)
    c.stroke()


def dus(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    K = .30
    m.boyama(c, t * .3, 1.0 + .03 * gecis(t, 0, D))
    tit = 6 * sin(t * 50) * (t < K)
    if t > K:
        delik(c)
        u = t - K
        x, y = HX + 120 * u, HY + 60 * u + 1900 * u * u
        if y < 1560:
            e.parca_gok(k=1.6).koy(c, x, y, u * 3, 1.0)
        else:
            e.parca_gok(k=1.6).koy(c, 640, 1590, 1.9, 1.0, .5)
    else:
        delik(c)
        e.parca_gok(k=1.6).koy(c, HX + tit, HY, .03 * sin(t * 40))
    toz(c, t - K - .70, 640, 1620, 220)
    oyna(B, c, t, T, "pitir", [(0, dict(x=230, y=1720, bak=(.4, -1))), (.5, dict(poz="kork", duygu="saskin", kasa=.9, bak=(.6, -.2)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1750, bak=(-.4, -1))), (.5, dict(poz="kork", duygu="saskin", kasa=.8)), (s2 - .1, dict(poz="yukari_sol", bak=(-.5, -1)))], faz=1)
    baslik(c, t, "Gökyüzünden", "PARÇA DÜŞTÜ!", y=880, b1=92, b2=112, bitis=1.9)


def bul_(c, t, T, x, y, b, duygu="gul", bak=(0, 0), r="#fbfcff"):
    n = .03 * sin(t * 3.2)
    e.bulut_buyuk(r, k=1.5 * max(1, b)).koy(c, x, y, 0, b * (1 + n), b * (1 - n))
    yuz(c, x, y, 1.1 * b, B.ses("bulut", T), bak, kirp(t, .9), duygu, r, ara=42, q=22, yanak="#f4a9b4", asagi=46, g=48)


def takil(c, t, D, T):
    s3, s4, s5 = by("s03"), by("s04"), by("s05")
    m.boyama(c, t * .3 + 2, 1.12, 540, 880)
    delik(c, 600, 560, 1.3)
    x = ara(-200, 410, 1 - (1 - sinir(t / .5)) ** 2)
    bul_(c, t, T, x + 7 * sin(t * 30) * (t > .5), 570, .95, "saskin", bak=(.7, .1))
    oyna(B, c, t, T, "pitir", [(0, dict(x=240, y=1740, bak=(.3, -1), duygu="saskin")), (s4 - .1, dict(poz="bel", bak=(.8, 0)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=800, y=1780, bak=(-.4, -1), duygu="saskin")), (s4 + .5, dict(bak=(-.8, 0))), (s5 - .1, dict(poz="sasir", bak=(.7, -.6), duygu="gul"))], faz=1)


def bul(c, t, D, T):
    s = by("s06")
    m.cayir(c, t, 1.0)
    k = [(0, dict(x=600, y=1720, b=1.35, bak=(.6, -.3))), (.2, dict(x=600))]
    q = gecis(t, .1, .4)
    c.save()  # sırtına takılı parça: gövdenin arkasından taşar
    e.parca_gok(k=2).koy(c, 720 + 30 * q, 1390, .35 + .05 * sin(t * 5), 1.35)
    c.restore()
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1720, b=1.3, bak=(-.6, 0))), (s, dict(poz="kork", duygu="saskin", kasa=.9, bak=(.9, 0)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1750, bak=(.8, -.2), duygu="saskin")), (s - .15, dict(poz="sag", kasa=.7))])
    on_cali(c, t)


def tak(c, t, D, T):
    s = by("s07")
    P = .80
    m.boyama(c, t * .3 + 5, 1.0)
    u = yumusak(sinir(t / P))
    x, y = ara(840, HX, u), ara(1300, HY, u) - 90 * sin(pi * u)
    if t < P:
        delik(c)
    e.parca_gok(k=1.6).koy(c, x, y, ara(.5, 0, u), 1 + .12 * math.exp(-8 * max(0, t - P)) * (t > P))
    if t < P + .7:  # turna taşır
        v = max(0, t - P)
        d.turna("#e8505b", k=2).koy(c, x + 700 * v, y - 175 - 300 * v, .1, 1.6, 1.6 * (1 + .25 * sin(t * 22)))
    if t > P:
        for i in range(10):
            a = i * .63
            r = 170 + 200 * (t - P)
            d.yaprak("#ffd23f", 1.4, 1).koy(c, HX + cos(a) * r, HY + sin(a) * r, a, 1.3, al=max(0, 1 - (t - P) * 1.6))
    bul_(c, t, T, ara(230, 620, yumusak(sinir((t - P - .25) / (D - P - .25)))), 860, .85, "gul", bak=(.6, 0))
    oyna(B, c, t, T, "pitir", [(0, dict(x=290, y=1720, bak=(.4, -1))), (P, dict(poz="sevin", zip=30))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1750, bak=(-.4, -1), poz="tasi")), (P, dict(poz="sevin", zip=30))], faz=1)


def dongu(c, t, D, T):
    s = by("s08")
    m.boyama(c, t * .3 + 8, 1.0)
    P = .35
    delik(c, 560, 1560, 1.0) if t > P else None
    u = max(0, t - P)
    y = 1560 - 700 * sin(min(1, u / .9) * pi) * .6
    if t > P:
        e.yapboz  # çimen parçası
        e.parca_gok("#67a653", False, k=1.6).koy(c, 560 + 230 * min(1, u / .9), y, u * 4 if u < .9 else 3.6, 1.0)
    oyna(B, c, t, T, "mavi", [(0, dict(x=880, y=1770, bak=(-.6, .1))), (P + .1, dict(poz="kork", duygu="saskin", kasa=.9, bak=(-.7, -.3)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=210, y=1740, bak=(.6, .1))), (P + .15, dict(poz="sasir", duygu="saskin", kasa=.9))])


ISLER = dict(dus=dus, takil=takil, bul=bul, tak=tak, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"bul"})
