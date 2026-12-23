"""B12 Bu Kağıt Neden Kaçıyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kac", .75, [("s01", .15), ("s02", .30)]),
    ("kurba", .75, [("s03", .75)]),
    ("kus", .55, [("s04", .35), ("s05", .55)]),
    ("kon", .85, [("s06", .55)]),
    ("resim", .55, [("s07", .15), ("s08", .45)]),
    ("dongu", .65, [("s09", .75)]),
])
TOPLAM, by = B.toplam, B.by
SARI, TURU = "#f7c93a", "#f2943c"


def kagit3(c, ad, x, y, b=1.0, r=0.0, q=1.0, renk_=SARI, yon=1, goz=True, bak=(0, 0)):
    """Canlı kağıt; q katlanma anında 0'a iner."""
    d.golge_sekil(ad, k=1.8, r=renk_).koy(c, x, y, r, b * yon * max(.04, q), b * (1.12 - .12 * q))
    if goz and q > .5:
        gx, gy, a = dict(kare=(0, -10, 34), kurbaga=(0, -30, 34), kus=(148, -32, 0), ucak=(60, -20, 0))[ad]
        c.save()
        c.translate(x, y)
        c.rotate(r)
        c.scale(b * yon, b)
        if a:
            yuz(c, gx, gy, .8, .1, bak, 0, "gul", renk_, ara=a, q=16, yanak=None)
        else:
            elips(c, gx, gy, 6, 6)
            boya(c, "#2b2430")
        c.restore()


def masali(c, x, b=1.1):
    e.calisma_masa(k=1.4).koy(c, x, 1560, 0, b)


def kac(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.atolye(c, t, 1.0 + .03 * gecis(t, 0, D))
    masali(c, 560)
    if t < .55:
        kagit3(c, "kare", 560, 1120 - 40 * abs(sin(t * 16)), .85, .14 * sin(t * 30))
    else:
        u = (t - .55)
        x = ara(560, 1300, sinir(u / 1.6))
        kagit3(c, "kare", x, ara(1120, 1640, sinir(u / .35) ** 2) - 130 * abs(sin(u * 8)), .85, .25 * sin(u * 8), bak=(.6, 0))
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1740, bak=(.8, -.4))), (s1 - .15, dict(poz="sag", duygu="saskin", kasa=.8)), (s2, dict(bak=(.8, 0)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=470, y=1780, b=.95, bak=(.5, -.6), duygu="saskin")), (s2 - .1, dict(poz="bel", kasa=.8, bak=(-.5, -.3)))], faz=1)
    baslik(c, t, "Bu kağıt neden", "KAÇIYOR?")


def kurba(c, t, D, T):
    s = by("s03")
    kay = 420 * t
    m.boyama(c, t, 1.0, kay=kay * .5)
    P = .55
    q = abs(cos(pi * sinir((t - P) / .3)))
    ad = "kare" if t < P + .15 else "kurbaga"
    u = max(0, t - P - .3)
    h = 330 * abs(sin(u * 5.2)) if ad == "kurbaga" else 110 * abs(sin(t * 9))
    x = 760 + 90 * sin(t * 1.7)
    yer_golge(c, x, 1650, 150 - h * .2)
    kagit3(c, ad, x, 1540 - h, 1.15, .18 * cos(u * 5.2) * (u > 0), q)
    kos = 0
    oyna(B, c, t, T, "pitir", [(0, dict(x=220, y=1700, poz="sar_sag", bak=(.9, -.2), duygu="saskin", kasa=.5, zip=34, egim=.08)), (s - .1, dict(poz="sag", kasa=.8))], faz=kos)
    oyna(B, c, t, T, "mavi", [(0, dict(x=430, y=1800, b=.9, poz="sag", bak=(.8, -.4), zip=30, duygu="saskin"))], faz=1.4)
    on_cali(c, t, boyali=.1)


def mavi_sapka(c, x, y, b, r=0.0):
    d.esya("sapka", k=1.6).koy(c, x, y, r, b)


def kus(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.meydan(c, t, 1.0)
    P = .22
    q = abs(cos(pi * sinir((t - P) / .3)))
    ad = "kurbaga" if t < P + .15 else "kus"
    K = s5 - .30  # şapkayı kapar
    u = sinir((t - P - .3) / (K - P - .3))
    v = max(0, t - K)
    if t < P + .3:
        x, y = 830, 1250
    elif t < K:
        x, y = ara(830, 560, u) + 160 * sin(pi * u), ara(1250, 1135, u) - 260 * sin(pi * u)
    else:
        x, y = 560 + 190 * sin(v * 2.2), 1135 - 420 * sinir(v / .7) + 60 * sin(v * 5)
    kan = 1 + .3 * sin(t * 28)
    oyna(B, c, t, T, "pitir", [(0, dict(x=210, y=1720, bak=(.8, -.5), duygu="saskin", kasa=.6)), (s4, dict(poz="yukari"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1690, b=1.15, bak=(.5, -.6), duygu="saskin", kasa=.7)), (s4, dict(poz="sasir")), (K, dict(poz="tasi", bak=(.2, -1), kasa=1, zip=60))], faz=1)
    d.golge_sekil(ad, k=1.8, r=SARI).koy(c, x, y, .1 * sin(t * 6), (1.1 if t < K else 1.1 * (1 if cos(v * 2.2) > 0 else -1)) * max(.05, q), 1.1 * (kan if ad == "kus" else 1))
    mavi_sapka(c, *((560, 1690 - 1.15 * 420) if t < K else (x, y + 95)), .95, 0 if t < K else .2 * sin(t * 9))


def kon(c, t, D, T):
    s = by("s06")
    m.aksam(c, t, 1.0)
    u = yumusak(sinir((t - .05) / .95))
    x, y = ara(1200, 700, u), ara(500, 1165, u) - 130 * sin(pi * u)
    kan = 1 + .3 * sin(t * 28) * (1 - u)
    oyna(B, c, t, T, "defne", [(0, dict(x=470, y=1700, b=1.2, poz="sag", bak=(.8, -.5))), (1.0, dict(bak=(.8, -.1)))])
    d.golge_sekil("kus", k=1.8, r=SARI).koy(c, x, y - 60, .04 * sin(t * 4), -1.0, kan)
    if u < 1:
        mavi_sapka(c, x, y + 30, .8, .2 * sin(t * 9))
    else:
        mavi_sapka(c, x - 110, y + 120 + 260 * sinir((t - 1.0) / .4) ** 2, .8, 0) if t < 1.4 else None
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1790, bak=(-.3, -.9), poz="tasi", kasa=.6)), (1.4, dict(poz="dur", kasa=0))], faz=1)
    if t >= 1.4:
        mavi_sapka(c, 900, 1790 - 420 - zipla(t, 1.4, 1, .3, 20), .85)
    oyna(B, c, t, T, "pitir", [(0, dict(x=150, y=1790, bak=(.8, -.7)))])


def resim(c, t, D, T):
    s7, s8 = by("s07"), by("s08")
    m.atolye(c, t + 5, 1.0)
    q = yay(t - .1, 9, 6)
    c.save()
    c.translate(560, 860)
    c.scale(max(.05, q), 1 + .1 * (1 - min(1, q)))
    kat(c, lambda c: kutu(c, -270, -290, 540, 580, 8), SARI, 9)
    for a in ((-270, 0, 270, 0), (0, -290, 0, 290)):  # kat izleri
        c.set_source_rgba(.6, .4, 0, .18)
        c.set_line_width(4)
        c.move_to(*a[:2])
        c.line_to(*a[2:])
        c.stroke()
    mavi(c, 0, 235, 1.0, k=1.4, agiz=.5, kol1=1.9, kol2=-1.9)
    mavi_sapka(c, 0, -185, .85)
    c.restore()
    konfeti(c, t - .35, 560, 800, 18, .8)
    oyna(B, c, t, T, "defne", [(0, dict(x=210, y=1730, poz="yukari", bak=(.6, -.7)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=560, y=1760, bak=(0, -1), duygu="saskin", kasa=.7)), (s8 - .1, dict(poz="sevin", duygu="gul", zip=36))], faz=1)
    mavi_sapka(c, 560, 1760 - 425 - (36 * abs(sin(t * 9 + 1)) if t > s8 + .1 else 0), .9)
    oyna(B, c, t, T, "pitir", [(0, dict(x=900, y=1770, b=.95, bak=(-.5, -.8), poz="sol"))])


def dongu(c, t, D, T):
    s = by("s09")
    m.oda(c, t, 1.0)
    masali(c, 560, 1.0)
    if t < s - .1:
        kagit3(c, "kare", 560, 1150 - 40 * abs(sin(t * 16)) * (t > .2), .8, .14 * sin(t * 30) * (t > .2), renk_=TURU)
    else:
        u = t - s + .1
        kagit3(c, "kare", ara(560, 1350, sinir(u / 1.7)), ara(1150, 1650, sinir(u / .35) ** 2) - 130 * abs(sin(u * 8)), .85, .25 * sin(u * 8), renk_=TURU, bak=(.6, 0))
    oyna(B, c, t, T, "pitir", [(0, dict(x=200, y=1740, bak=(.7, -.4))), (s - .1, dict(poz="kork", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=470, y=1790, b=.95, bak=(.4, -.7))), (s, dict(poz="sasir", duygu="saskin", kasa=.8))], faz=1)
    mavi_sapka(c, 470, 1790 - 400, .8)


ISLER = dict(kac=kac, kurba=kurba, kus=kus, kon=kon, resim=resim, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kurba", "resim"})
