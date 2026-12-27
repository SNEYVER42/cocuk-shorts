"""Bölüm dosyalarının tek satırda aldığı her şey."""
import math  # noqa: F401
import dunya as d  # noqa: F401
import esyalar as e  # noqa: F401
import mekan as m  # noqa: F401
from esyalar import baloncuk, boyan, cizgi, isik, yuz  # noqa: F401
from kagit import H, W, ara, boya, elips, gecis, kat, kutu, renk, sinir, yay, yazi_parca, yol, yumusak  # noqa: F401
from kuklalar import cinar_bacak, cinar_bas, cinar_govde, defne, hayvan, mavi, pitir  # noqa: F401
from mekan import konfeti, on_cali, toz, yagmur  # noqa: F401
from oyun import durum, hayv, oyna  # noqa: F401
from sahne import Bolum, kam, kirp, siluet, yer_golge, zipla  # noqa: F401

sin, cos, pi = math.sin, math.cos, math.pi


def baslik(c, t, ust, alt, bitis=2.1, y=310, b1=100, b2=124):
    """Açılış yazısı (ebeveyn ve kapak için)."""
    y = max(y, 290)  # sahne yukarı kaydırılıyor (render.KAYDIR), yazı kesilmesin
    al = 1 - gecis(t, bitis, bitis + .3)
    if al > 0:
        q = 1 + .05 * sin(min(t, .6) / .6 * pi)
        yazi_parca(ust, b1, "#fff6dc").koy(c, 540, y, -.03, q, al=al)
        yazi_parca(alt, b2, "#ffd23f").koy(c, 540, y + 122, -.03, q, al=al)


def cinar(B, c, t, T, x, y, b=1.0, yon=1, ustu=None, faz=0.0, genlik=0.0, don=0.0, bak=(0, 0), goz=0.0, kasa=0.0, k=1.4, agiz=0.0, duygu="gul", orman=True):
    """Koca Çınar'ın tamamı; (x,y) ayak tabanı. yon=-1 sağa bakar."""
    c.save()
    c.translate(x, y)
    c.scale(b * yon, b)
    c.translate(0, -278)
    yer_golge(c, 0, 282, 520, 44, .32)

    def sirt(c):
        if orman:
            for i, (xx, yy, bb, g) in enumerate(((-330, -170, .50, 0), (-245, -240, .62, 1), (-60, -300, .55, 0), (90, -310, .64, 2), (220, -250, .66, 2), (330, -170, .52, 0))):
                (d.cam(i + 1, ("#2f6a4a", "#3f8055", "#5a9a60"), k=.95) if g == 0 else d.agac(i + 1, m.GUZ[g - 1], k=.9)).koy(c, xx, yy, .015 * sin(t * 1.5 + i) + .05 * agiz_sal, bb)
            d.orman_sirti(k=1.4).koy(c, 0, 18, 0, 1.06, 1.08)
        if ustu:
            ustu(c)
    ag = max(B.ses("cinar", T), agiz)
    agiz_sal = ag * sin(t * 24)
    cinar_govde(c, sirt, faz, genlik, k)
    cinar_bas(c, -418, -26 + 5 * sin(t * 2), k=k, don=don + .02 * sin(t * 2.4), agiz=ag, bak=bak, kirp=max(goz, kirp(t, 2.1)), kasa=kasa, duygu=duygu)
    c.restore()


def sapkali(B, c, t, T, kim, kareler, b=1.0, n=1, **ek):
    """oyna() + başında şapka (n: üst üste kaç tane)."""
    o = oyna(B, c, t, T, kim, [(kareler[0][0], {"b": b, **kareler[0][1]}), *kareler[1:]], **ek)
    zp = o["zip"] * abs(sin(t * 9 + ek.get("faz", 0)))
    for i in range(n):
        d.esya("sapka", k=1.6).koy(c, o["x"] + 6 * sin(t * 3 + i) * i, o["y"] - (420 + 62 * i) * o["b"] - zp, .03 * sin(t * 3 + i) * (i + 1), .95 * o["b"])
    return o


def fare(B, c, t, T, x, y, b=1.0, goz=0.0, bak=(0, 0), duygu="gul"):
    e.fare(k=1.6 * max(1, b)).koy(c, x, y, .03 * sin(t * 3), b)
    yuz(c, x, y - 134 * b, .72 * b, B.ses("fare", T), bak, max(goz, kirp(t, .5)), duygu, "#b8b3be", ara=28, q=17, asagi=42, g=30)


def ejder(B, c, t, T, x, y, b=1.0, kim="ejderha", bak=(0, 0), duygu="gul"):
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    e.ejderha(k=1.7).koy(c)
    yuz(c, 0, -228, .95, B.ses(kim, T), bak, kirp(t, .6), duygu, "#6dbd7a", ara=36, q=21, yanak="#f2a04a", asagi=44, g=40)
    c.restore()


def tren(B, c, t, T, x, y, b=1.7, duygu="gul", bak=(.4, .3), goz=0.0, kasa=0.0):
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    d.tren(k=2.4).koy(c, 0, 0)
    yuz(c, 170, -56, .56, B.ses("tren", T), bak, max(goz, kirp(t, .8)), duygu, "#d8453a", ara=32, q=22, yanak=None, asagi=34, g=40)
    c.restore()


def ay(B, c, t, T, x, y, b=1.0, g=.3, goz=0.0, bak=(0, 0), duygu="gul"):
    isik(c, x, y, 420 * b * (1 + .4 * g), "#fff2b8", .35 + .5 * g)
    e.ay_buyuk(k=1.7 * max(1, b)).koy(c, x, y, .03 * sin(t * 1.6), b)
    yuz(c, x, y - 6 * b, 1.3 * b, B.ses("ay", T), bak, max(goz, kirp(t, .6)), duygu, "#fbeebb", ara=44, q=22, yanak="#f3b7a0", asagi=48, g=50)


def gunes(B, c, t, T, x, y, b=1.0, goz=0.0, r=None, bak=(0, .1), duygu="gul"):
    e.gunes_buyuk(k=1.8 * max(1, b)).koy(c, x, y, t * .1 if r is None else r, b)
    yuz(c, x, y - 10 * b, 1.35 * b, B.ses("gunes", T), bak, max(goz, kirp(t, 1.1)), duygu, "#ffd75c", ara=44, q=24, yanak="#f08a4a", asagi=46, g=52)
