"""B02 Bütün Ev Neden Baş Aşağı? Oda bir kitap sayfasıdır: kitap ters tutulunca ev de ters döner."""
import math
import sys
from pathlib import Path

import cairocffi as cairo

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
import dunya as d  # noqa: E402
from kagit import H, W, ara, elips, boya, gecis, renk, sinir, yay, yazi_parca, yumusak  # noqa: E402
from kuklalar import defne, hayvan, mavi, pitir  # noqa: E402
from sahne import Bolum, kam, kirp, yer_golge, zipla  # noqa: E402

B = Bolum(__file__, [
    ("tavan", .45, [("s01", .55), ("s02", .45)]),
    ("cam", .55, [("s03", .15), ("a1", .35)]),
    ("kitap", 1.15, [("s04", .25)]),
    ("don", .15, [("a2", .10)]),
    ("minder", .08, [("a3", .30), ("s05", .25), ("s06", .55)]),
    ("dongu", 1.25, [("a4", .75)]),
])
TOPLAM, by, ses = B.toplam, B.by, B.ses
TAVAN, ZEMIN = 430, 1400  # düz odada tavan ve zemin çizgisi
MX, MY = 540, 960


def disarisi(c, t, w, h, koyun=True):
    """Pencereden görünen dünya (düz hali), (0,0) pencere ortası."""
    c.save()
    c.rectangle(-w / 2, -h / 2, w, h)
    c.clip()
    d.gok(("#7cc6dd", "#cdebea", "#fdf3d8"), w=900, h=900).koy(c, 0, 0)
    s = h / 420
    d.gunes(True, 9).koy(c, w * .28, -h * .28, t * .2, .7 * s)
    for i, (x, y, b) in enumerate(((-.25, -.30, .55), (.18, -.12, .42))):
        d.bulut(ip=False, cikartma=9).koy(c, w * x + 14 * t, h * y, 0, b * s)
    d.tepe(4, "#9fd184", w=1100, h=420, dalga=30).koy(c, 0, h * .14)
    for x, r in ((-.3, "#c8372f"), (.33, "#4c79b4")):
        d.kucuk_ev(r).koy(c, w * x, h * .24, 0, .55 * s)
    d.tepe(9, "#79bb62", w=1100, h=420, dalga=14, ot="#569350").koy(c, 0, h * .30)
    if koyun:
        x = ara(-w * .7, w * .75, sinir((t - .1) / 3.6))
        hayvan(c, "koyun", x, h * .50, .62 * s, yon=-1, zip=16 * abs(math.sin(t * 9)), agiz=.35 * (math.sin(t * 5) > .2), bak=(.3, .2), kirp=kirp(t, .8), k=1.2)
    c.restore()


def oda(c, t, ac=1.0, koyun=False):
    """Düz duran oda. ac: eşyaların katlanıp açılması (0..1)."""
    d.oda_duvar().koy(c, 540, TAVAN)
    disari_h = 300
    c.save()
    c.translate(540, 830)
    disarisi(c, t, 330, disari_h, koyun)
    d.pencere_cam(330, disari_h).koy(c)
    c.restore()
    for s in (-1, 1):
        d.perde(430).koy(c, 540 + s * 250, 640, 0, -s * 1.0, 1.0)
    d.tablo().koy(c, 170, 700, .03, 1.1)
    d.raf().koy(c, 905, 760, 0, 1.0)
    d.oda_tavan().koy(c, 540, TAVAN)
    d.oda_zemin().koy(c, 540, ZEMIN)
    d.hali().koy(c, 560, ZEMIN + 130, 0, 1.0)
    k = lambda g: max(.001, yay((ac - g) * 1.5, 11, 6.5)) if ac < 1 else 1
    d.koltuk(k=1.2).koy(c, 210, ZEMIN + 30, 0, 1.12, 1.12 * k(.05))
    d.masa(k=1.2).koy(c, 890, ZEMIN + 24, 0, 1.1, 1.1 * k(.18))
    d.lamba(k=1.2).koy(c, 925, TAVAN, .03 * math.sin(t * 2.2), 1.0, k(.3))


def ters(c, ciz):
    c.save()
    c.translate(MX, MY)
    c.rotate(math.pi)
    c.translate(-MX, -MY)
    ciz(c)
    c.restore()


YER = 2 * MY - TAVAN  # ters odada ayak basılan tavan


# ---------------- 1: tavanda yürüyüş ----------------
def tavan(c, t, D, T):
    s2 = by("s02")
    u = t - .30                                  # elma elden kurtulur
    kork = gecis(t, s2 - .15, s2 + .1)
    sars = 7 * math.exp(-6 * (u - .75)) * math.sin((u - .75) * 40) if u > .75 else 0
    with kam(c, 1.0 + .05 * gecis(t, 0, D), 540, 1000 + sars):
        ters(c, lambda c: oda(c, t))
        lx = 2 * MX - 925  # ters odada lambanın yeri
        # Mavi lambaya sarılı
        sal = .035 * math.sin(t * 5)
        yer_golge(c, lx + 170, YER + 52, 150)
        mavi(c, lx + 176, YER + 48, 1.0, bas=-.10 + sal, agiz=ses("mavi", T), duygu="saskin" if t < s2 else "uzgun", bak=(ara(.5, .0, kork), -.8), kasa=.9, kirp=kirp(t, 1.2),
             kol1=1.45 + sal, kol2=-.5 - 1.3 * kork, titre=2.4 * math.sin(t * 38), egim=-.05 + sal)
        # Pıtır yürür
        yur = 1 - gecis(t, .30, .55)
        px = ara(650, 775, gecis(t, -.4, .5))
        ad = math.sin(t * 14) * .38 * yur
        yuk = gecis(t, .30, .55)
        yer_golge(c, px, YER + 86, 170)
        pitir(c, px, YER + 84, 1.0, bas=.05 * math.sin(t * 2.4) - .05 * yuk, agiz=ses("pitir", T), duygu="saskin" if t > .3 and t < s2 else "gul", bak=(ara(.5, .15, yuk), ara(.1, -1, yuk) * (1 - .8 * kork) - .1 * kork), kasa=.5 * yuk,
              kol1=(.35 + .9 * yuk, .4 + .5 * yuk), kol2=(ara(-1.2, -2.35, yuk), ara(-.7, -.35, yuk)), kirp=kirp(t, 2.0), bacak=(ad, -ad), kuyruk=.12 * math.sin(t * 6))
        # elma yukarı "düşer", zemine (tepeye) çarpıp seker
        x0, y0, ust = px + 178, YER - 250, 2 * MY - ZEMIN + 44
        if u < 0:
            ex, ey, er = x0 - 22, y0 + 8 * math.sin(t * 14), 0
        else:
            y = y0 - 1700 * u * u
            ex, er = x0 - 22 - 60 * min(u, .9), u * 5
            if y < ust:
                v = u - math.sqrt((y0 - ust) / 1700)
                y = ust + 150 * abs(math.sin(min(v * 4.6, math.pi * 2))) * math.exp(-2.2 * v)
                er = 3.6 + 1.2 * math.exp(-3 * v)
            ey = y
        d.elma(k=1.4).koy(c, ex, ey, er, 1.15)
    q = 1 + .05 * math.sin(min(t, .6) / .6 * math.pi)
    sol = 1 - gecis(t, 2.1, 2.4)
    if sol > 0:
        yazi_parca("Ev neden", 104, "#fff6dc").koy(c, 540, 300, -.03, q, al=sol)
        yazi_parca("TERS DÖNDÜ?", 118, "#ffd23f").koy(c, 540, 418, -.03, q, al=sol)


# ---------------- 2: pencereden bakış ----------------
def cam(c, t, D, T):
    s3 = by("s03")
    with kam(c, 1.0 + .06 * gecis(t, 0, D), 540, 860):
        d.oda_duvar(k=1.7).koy(c, 540, 2330, math.pi, 1.75, 2.0)
        d.oda_zemin().koy(c, 540, 330, math.pi)
        c.save()
        c.translate(540, 760)
        c.rotate(math.pi)
        disarisi(c, t * .85, 760, 760)
        d.pencere_cam(760, 760, k=1.0).koy(c)
        for s in (-1, 1):
            d.perde(980, "#4c79b4").koy(c, s * 520, -480, 0, -s * 1.2, 1.0)
        c.restore()
        yuk = gecis(t, .05, .4)
        mavi(c, 270, ara(2200, 1900, yay(t, 9, 7)), 1.22, bas=-.12 + .03 * math.sin(t * 3), duygu="saskin", bak=(ara(-.4, .8, sinir(t / D)), -.7), kasa=.8, kol1=.5, kol2=-1.4, kirp=kirp(t, 2.2), agiz=ses("mavi", T), zip=zipla(t, by("a1"), 1, .3, 30), k=1.25)
        pitir(c, 790, ara(2300, 1960, yay(t - .08, 9, 7)), 1.18, bas=.08 + .05 * math.sin(t * 2.6), agiz=ses("pitir", T), bak=(ara(-.9, .3, sinir(t / D)), -.75), kasa=.5, kol1=(ara(.6, 2.2, gecis(t, s3 - .1, s3 + .2)), .5 * yuk),
              kol2=(ara(-.5, -2.3, gecis(t, s3 - .1, s3 + .2)), -.5), kirp=kirp(t, .9), kuyruk=.1 * math.sin(t * 7), zip=zipla(t, s3 + .3, 3, .28, 26), k=1.2)


# ---------------- 3, 4, 6: Defne ve kitap ----------------
Q = .40  # kitabın içindeki sayfanın küçüklüğü
KX, KY = 540, 1250


def el_uzak(a):
    """Kitap a kadar dönükken yan kenarının merkeze uzaklığı."""
    return min(276 / max(.01, abs(math.cos(a))), 436 / max(.01, abs(math.sin(a))))


def defne_kitap(c, t, T, z, icerik, aci=0.0, cevir=1.0, tut=None, **yuz):
    """z: 0 = kitap ekranda küçük, 1 = sayfa ekranı doldurur. icerik(c) sayfanın içi."""
    kat_ = Q ** -z  # z=1'de sayfa tam ekran olur
    c.save()
    c.translate(MX, MY)
    c.scale(kat_, kat_)
    c.translate(-ara(MX, KX, z), -ara(MY, KY, z))
    if z < .995:
        d.gok(("#4f8f95", "#74b3b0", "#c6dcc4"), w=1500, h=2300).koy(c, 540, 960)
        for i, (x, y, r, b) in enumerate(((150, 330, "#f7c548", .9), (930, 300, "#e8505b", 1.0), (985, 640, "#fdf6e6", .75), (90, 700, "#f27a93", .8))):
            a = .06 * math.sin(t * 1.5 + i)
            c.save()
            c.translate(x, -60)
            c.rotate(a)
            c.set_line_width(3)
            c.set_source_rgba(1, 1, 1, .6)
            c.move_to(0, 0)
            c.line_to(0, y + 60)
            c.stroke()
            d.turna(r).koy(c, 0, y + 60, a * 2, b)
            c.restore()
        defne(c, 540, 1560, 2.0, k=2.0, kol1=(.3, 0), kol2=(-.3, 0), **yuz)
        d.oda_zemin(k=.8).koy(c, 540, 1660, 0, 1.0)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in (-1, 1):  # omuzdan kitabın kenarına uzanan kollar
            a = tut or 0
            r_ = el_uzak(aci - a) + 24
            ex, ey = KX + s * r_ * math.cos(a) - 60 * math.sin(a), KY + 60 * math.cos(a) + s * r_ * math.sin(a)
            for kal, r in ((86, "#9a7bc2"), (76, "#b79ad9")):
                c.move_to(540 + s * 120, 870)
                c.curve_to(540 + s * 300, 930, ex + s * 70, ey - 190, ex, ey)
                c.set_line_width(kal)
                c.set_source_rgba(*renk(r))
                c.stroke()
    c.save()
    c.translate(KX, KY)
    c.rotate(aci)
    c.scale(Q, Q)
    d.buyuk_kitap(k=.9, w=1090, h=1940).koy(c, 0, 40)
    c.save()
    c.scale(max(.02, cevir), 1)
    c.rectangle(-545, -930, 1090, 1940)
    c.clip()
    c.translate(-MX, -MY)
    icerik(c)
    c.restore()
    if cevir < .999:
        c.set_source_rgba(.2, .1, .05, .35 * (1 - cevir))
        c.rectangle(-545, -930, 1090, 1940)
        c.fill()
    c.restore()
    if z < .995:  # kitabı tutan parmaklar
        for s in (-1, 1):
            r = el_uzak(aci - (tut or 0))
            a = (tut if tut is not None else 0)
            c.save()
            c.translate(KX, KY + 60)
            c.rotate(a)
            c.translate(s * r, 0)
            for i in range(4):
                elips(c, -s * 20, -48 + i * 34, 40, 17)
                boya(c, ("#f3c9a3", "#efc198")[i % 2])
            kol = lambda c: elips(c, s * 28, 6, 34, 62)
            kol(c)
            boya(c, "#ab8dcf")
            c.restore()
    c.restore()


def kitap(c, t, D, T):
    s = by("s04")
    z = 1 - yumusak(sinir((t - .05) / 1.0))
    a, on = B.sahneler[0][1], B.sahneler[0][2]
    gor = gecis(t, s - .15, s + .1)
    defne_kitap(c, t, T, z, lambda c: tavan(c, on - a - .3 + min(t, .25), on - a, a + 100), agiz=ses("defne", T), duygu="saskin" if t < s + 1.0 else "gul", bas=.10 * gor + .02 * math.sin(t * 3),
                bak=(0, ara(.7, .95, gor)), kasa=.8 * gor * (t < s + 1.0), kirp=kirp(t, 1.4) if t < s - .2 or t > s + .5 else 0)


def don(c, t, D, T):
    q = yumusak(sinir((t - .12) / .95))
    aci = math.pi * q + .10 * math.exp(-7 * max(0, t - 1.0)) * math.sin(max(0, t - 1.0) * 30)
    a, on = B.sahneler[0][1], B.sahneler[0][2]
    defne_kitap(c, t, T, 0, lambda c: tavan(c, on - a - .05, on - a, T), aci=aci, tut=.35 * math.sin(math.pi * q), agiz=0, bas=.18 * math.sin(math.pi * q), bak=(.6 * math.sin(2 * math.pi * q), .8), kirp=0)


# ---------------- 5: düz ev, minderler ----------------
def minder(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    P1, P2 = 1.35, 1.52
    dus = lambda g: ara(-700, 0, sinir(t / g) ** 2)
    sar = sum(9 * math.exp(-8 * (t - p)) * math.sin((t - p) * 44) for p in (P1, P2) if t > p)
    with kam(c, 1.0 + .05 * gecis(t, .6, D), 540, 1040 + sar):
        oda(c, t + 1, ac=sinir(t / 1.0))
        ez = lambda p: 1 - .28 * math.exp(-7 * (t - p)) * math.cos((t - p) * 16) if t > p else 1
        yer_golge(c, 300, 1545, 200)
        d.minder("#e9a93c", k=1.2).koy(c, 300, 1530, 0, 1.05 + .5 * (1 - ez(P1)), 1.1 * ez(P1))
        yer_golge(c, 780, 1585, 210)
        zp = zipla(t, s6, 5, .30, 95)
        d.minder("#4c79b4", k=1.2).koy(c, 780, 1570, 0, 1.1, 1.1 * ez(P2) * (1 - .25 * (s6 < t < s6 + 1.5) * (zp < 25)))
        kz = gecis(t, s5 - .1, s5 + .1)
        bas_ = 1.35 * math.exp(-3 * max(0, t - P1))  # başı dönüyor
        mavi(c, 300, 1500 + dus(P1), 1.0, bas=.16 * bas_ * math.sin(t * 9) + .05, agiz=ses("mavi", T), duygu="uzgun" if t > P1 else "saskin", bak=(ara(.8 * math.sin(t * 9) * bas_, .3, kz), ara(0, -.7, kz)), kasa=.8,
             kol1=ara(2.0, .5, gecis(t, P1, P1 + .2)), kol2=ara(-2.0, -.5, gecis(t, P1, P1 + .2)) - 1.5 * kz, kirp=kirp(t, 1.1), bacak=(.5, -.5))
        gul = gecis(t, s6 - .1, s6 + .1)
        pitir(c, 780, 1535 + dus(P2), 1.0, zip=zp, bas=.05 * math.sin(t * 10) * gul, agiz=ses("pitir", T), duygu="saskin" if t < P2 else "gul", bak=(ara(-.4, 0, gul), ara(0, -.8, gul)), kasa=.4,
              kol1=(ara(2.2, .5, gecis(t, P2, P2 + .2)) + 1.8 * gul, .5), kol2=(ara(-2.2, -.5, gecis(t, P2, P2 + .2)) - 1.8 * gul, -.5), kirp=kirp(t, .2), bacak=(.35, -.35), kuyruk=.18 * math.sin(t * ara(5, 13, gul)))
        for p, x, y in ((P1, 300, 1540), (P2, 780, 1580)):
            u = t - p
            if 0 < u < .5:
                for s in (-1, 1):
                    d.bulut("#fdf6e6", ip=False, k=.6).koy(c, x + s * (130 + 260 * u), y - 40 * u, 0, .35 + .4 * u, al=1 - u / .5)


def dongu(c, t, D, T):
    q = sinir((t - .55) / .75)
    cev = abs(math.cos(math.pi * q))
    a5, z5 = B.sahneler[4][1], B.sahneler[4][2]
    duz = q < .5
    z = yumusak(sinir((t - 2.95) / (D - 3.05)))
    saskin = gecis(t, 1.05, 1.2)
    defne_kitap(c, t, T, z, (lambda c: minder(c, z5 - a5 - .02, z5 - a5, z5 + 100)) if duz else (lambda c: tavan(c, 0, 1, 200)), cevir=cev, bas=.08 * math.sin(math.pi * q) + .10 * saskin, agiz=max(ses("defne", T), .3 * saskin * (t < 1.25)),
                duygu="saskin" if saskin > .5 else "gul", bak=(0, .85), kasa=.8 * saskin, kirp=kirp(t, 2.6))


ISLER = dict(tavan=tavan, cam=cam, kitap=kitap, don=don, minder=minder, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"cam"})
