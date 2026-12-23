"""Bölüm dosyalarının tek satırda aldığı her şey."""
import math  # noqa: F401
import dunya as d  # noqa: F401
import esyalar as e  # noqa: F401
import mekan as m  # noqa: F401
from esyalar import cizgi, isik, yuz  # noqa: F401
from kagit import H, W, ara, boya, elips, gecis, kat, kutu, renk, sinir, yay, yazi_parca, yol, yumusak  # noqa: F401
from kuklalar import cinar_bacak, cinar_bas, cinar_govde, defne, hayvan, mavi, pitir  # noqa: F401
from mekan import konfeti, on_cali, toz, yagmur  # noqa: F401
from oyun import durum, hayv, oyna  # noqa: F401
from sahne import Bolum, kam, kirp, siluet, yer_golge, zipla  # noqa: F401

sin, cos, pi = math.sin, math.cos, math.pi


def baslik(c, t, ust, alt, bitis=2.1, y=310, b1=100, b2=124):
    """Açılış yazısı (ebeveyn ve kapak için)."""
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
