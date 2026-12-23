"""Kağıt dünya parçaları. Her işlev önbellekli bir Parca döndürür; dönme noktası taban ortasıdır.

Stil adları galerideki seçimlerden esinlenir, çizimlerin hepsi özgündür:
çıkartma kasaba, karton çam ormanı, sonbahar kağıdı, açılır kitap/çiftlik, pastel boyama, yeşil dere, karlı köy.
"""
import math
from functools import lru_cache

import cairocffi as cairo
import numpy as np

from kagit import Parca, boya, elips, kat, kutu, renk, yol


def _r(t):
    return np.random.default_rng(t)


def _pul(c, x, y, q, n, tas=1.18, d=.14):
    """Kenarı yaprak yaprak kabarık daire yolu."""
    for j in range(n):
        a0, a1 = 2 * math.pi * j / n, 2 * math.pi * (j + 1) / n
        if j == 0:
            c.move_to(x + q, y)
        am = (a0 + a1) / 2
        c.curve_to(x + q * tas * math.cos(am - d), y + q * tas * math.sin(am - d),
                   x + q * tas * math.cos(am + d), y + q * tas * math.sin(am + d),
                   x + q * math.cos(a1), y + q * math.sin(a1))
    c.close_path()


@lru_cache(None)
def gok(renkler, boyali=0.0, k=1.0, w=1500, h=2300, doku=.03):
    """Ortası (0,0) olan büyük gök kağıdı."""
    def f(c):
        g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
        for i, r in enumerate(renkler):
            g.add_color_stop_rgba(i / (len(renkler) - 1), *renk(r))
        c.set_source(g)
        c.paint()
    return Parca(w, h, w / 2, h / 2, f, k, doku=doku, boya=boyali, kenar=0, golge=0)


@lru_cache(None)
def tepe(tohum, r, w=1700, h=900, dalga=70, boyali=0.0, bulanik=0, ot=None, cikartma=0, k=1.0):
    """Üst kenarı dalgalı zemin; (0,0) üst kenarın ortası."""
    g = _r(tohum)
    n = 7
    ys = g.uniform(-dalga, dalga, n + 3)

    def f(c):
        yol(c, [(-w / 2 + w * (i - 1) / n, ys[i]) for i in range(n + 3)], kapali=False)
        c.line_to(w, h)
        c.line_to(-w, h)
        c.close_path()
        c.clip_preserve()
        boya(c, r)
        if ot:
            for _ in range(46):
                x, y = g.uniform(-w / 2, w / 2), g.uniform(50, h * .8)
                for a in (-.45, -.1, .3):
                    c.save()
                    c.translate(x, y)
                    c.rotate(a)
                    c.move_to(-4, 0)
                    c.line_to(0, -g.uniform(16, 34))
                    c.line_to(4, 0)
                    boya(c, ot)
                    c.restore()
    return Parca(w, h + dalga + 40, w / 2, dalga + 30, f, k, boya=boyali, bulanik=bulanik, cikartma=cikartma, golge=12)


@lru_cache(None)
def cam(tohum=1, r=("#2f4f38", "#3b6144", "#48734f"), govde="#6b3f2a", kar=False, boyali=0.0, bulanik=0, cikartma=0, k=1.0):
    """Kat kat, saçaklı karton çam. Boy ~520."""
    def f(c):
        kutu(c, -17, -90, 34, 92, 4)
        boya(c, govde)
        for i in range(6):
            y1, gen = -60 - i * 74, 150 - i * 21
            tep = y1 - 128 + i * 4

            def dal(c):
                rr = _r(tohum * 31 + i)
                c.move_to(0, tep)
                c.curve_to(gen * .22, y1 - 60, gen * .6, y1 - 20, gen, y1)
                m = 9
                for j in range(m):
                    x = gen - 2 * gen * (j + .5) / m
                    c.line_to(x + gen / m * .3, y1 + rr.uniform(12, 24) - abs(x) * .04)
                    c.line_to(gen - 2 * gen * (j + 1) / m, y1 - 4 + (6 if j % 2 else 0))
                c.curve_to(-gen * .6, y1 - 20, -gen * .22, y1 - 60, 0, tep)
                c.close_path()
            kat(c, dal, r[i % len(r)], 6)
            if kar:
                def ortu(c):
                    c.move_to(0, tep)
                    c.curve_to(gen * .2, y1 - 66, gen * .5, y1 - 40, gen * .78, y1 - 22)
                    c.curve_to(gen * .4, y1 - 44, gen * .2, y1 - 20, 0, y1 - 40)
                    c.curve_to(-gen * .2, y1 - 20, -gen * .4, y1 - 44, -gen * .78, y1 - 22)
                    c.curve_to(-gen * .5, y1 - 40, -gen * .2, y1 - 66, 0, tep)
                    c.close_path()
                kat(c, ortu, "#f2f3f7", 3)
            else:
                c.set_source_rgba(1, 1, .8, .10)
                c.set_line_width(3)
                for s in (-1, 1):
                    c.move_to(0, tep + 24)
                    c.line_to(s * gen * .55, y1 - 14)
                    c.stroke()
    return Parca(360, 600, 180, 575, f, k, boya=boyali, bulanik=bulanik, cikartma=cikartma, golge=10)


@lru_cache(None)
def agac(tohum=1, r=("#4f8c49", "#67a653", "#86bf62"), govde="#7a5232", meyve=None, boyali=0.0, bulanik=0, cikartma=0, k=1.0):
    """Yuvarlak taçlı, yaprak kat kat ağaç. Boy ~490."""
    g = _r(tohum)

    def f(c):
        yol(c, [(-24, 4), (-15, -110), (-20, -240), (0, -300), (20, -240), (15, -110), (26, 4)])
        boya(c, govde)
        c.set_line_width(12)
        c.set_source_rgba(*renk(govde))
        for s, y in ((-1, -170), (1, -200)):
            c.move_to(0, y)
            c.curve_to(s * 30, y - 30, s * 50, y - 50, s * 66, y - 90)
            c.stroke()
        for i, (x, y, q) in enumerate(((-82, -290, 84), (84, -300, 82), (0, -372, 104), (-46, -318, 74), (48, -346, 72))):
            kat(c, lambda c: _pul(c, x, y, q, 13, 1.16, .13), r[i % len(r)], 6)
        for _ in range(38):
            a, q = g.uniform(0, 6.28), g.uniform(0, 1) ** .5
            elips(c, math.cos(a) * 140 * q, -335 + math.sin(a) * 100 * q, 13, 6, g.uniform(-.9, .9))
            boya(c, r[int(g.integers(0, len(r)))])
        if meyve:
            for _ in range(12):
                a, q = g.uniform(0, 6.28), g.uniform(0, 1) ** .5
                x, y = math.cos(a) * 130 * q, -335 + math.sin(a) * 90 * q
                kat(c, lambda c: elips(c, x, y, 12, 12), meyve, 3)
    return Parca(420, 560, 210, 520, f, k, boya=boyali, bulanik=bulanik, cikartma=cikartma, golge=10)


@lru_cache(None)
def mantar(r="#d2402f", bulanik=0, k=1.0):
    def f(c):
        yol(c, [(-26, 4), (-18, -70), (0, -96), (18, -70), (28, 4)])
        boya(c, "#f0dfbd")

        def sapka(c):
            c.move_to(-94, -72)
            c.curve_to(-90, -150, -40, -182, 0, -182)
            c.curve_to(40, -182, 90, -150, 94, -72)
            c.curve_to(40, -54, -40, -54, -94, -72)
            c.close_path()
        kat(c, sapka, r, 6)
        for x, y, q in ((-48, -108, 15), (4, -148, 18), (52, -104, 14), (6, -92, 11), (-24, -146, 8)):
            elips(c, x, y, q, q * .85)
            boya(c, "#fbf1de")
    return Parca(230, 220, 115, 200, f, k, bulanik=bulanik, golge=7)


@lru_cache(None)
def cali(tohum=1, r=("#3f7446", "#569350"), boyali=0.0, bulanik=0, cikartma=0, cicek=None, k=1.0):
    g = _r(tohum)

    def f(c):
        c.save()
        c.rectangle(-250, -250, 500, 254)
        c.clip()
        for i, (x, y, q) in enumerate(((-110, -46, 62), (112, -44, 60), (-46, -76, 74), (52, -80, 72), (0, -46, 64))):
            kat(c, lambda c: _pul(c, x, y, q, 11, 1.2, .15), r[i % len(r)], 5)
        c.restore()
        if cicek:
            for _ in range(11):
                x, y = g.uniform(-140, 140), g.uniform(-110, -20)
                for j in range(5):
                    elips(c, x + 9 * math.cos(j * 1.257), y + 9 * math.sin(j * 1.257), 7, 7)
                    boya(c, cicek)
                elips(c, x, y, 5, 5)
                boya(c, "#f6d255")
    return Parca(420, 210, 210, 185, f, k, boya=boyali, bulanik=bulanik, cikartma=cikartma, golge=9)


@lru_cache(None)
def egrelti(r="#4f7a45", bulanik=0, k=1.0):
    def f(c):
        for a in (-1.15, -.75, -.35, .05, .45, .85, 1.2):
            c.save()
            c.rotate(a)
            for i in range(9):
                for s in (-1, 1):
                    elips(c, s * (24 - i * 2), -26 - i * 21, 22 - i * 1.7, 7.5, s * -.5)
                    boya(c, r)
            c.set_line_width(5)
            c.set_source_rgba(*renk("#365a34"))
            c.move_to(0, 0)
            c.line_to(0, -212)
            c.stroke()
            c.restore()
    return Parca(520, 270, 260, 250, f, k, bulanik=bulanik, golge=7)


@lru_cache(None)
def bulut(r="#fdfaf3", ip=True, boyali=0.0, cikartma=0, k=1.0):
    def f(c):
        if ip:
            c.set_line_width(2.5)
            c.set_source_rgba(1, 1, 1, .8)
            c.move_to(0, -40)
            c.line_to(0, -900)
            c.stroke()
        c.move_to(-150, 44)
        c.curve_to(-196, 40, -190, -26, -140, -22)
        c.curve_to(-136, -74, -76, -88, -52, -54)
        c.curve_to(-30, -112, 52, -108, 60, -50)
        c.curve_to(98, -80, 150, -48, 138, -14)
        c.curve_to(190, -14, 186, 44, 146, 44)
        c.curve_to(110, 62, 80, 58, 60, 44)
        c.curve_to(30, 66, -20, 64, -44, 44)
        c.curve_to(-80, 62, -120, 60, -150, 44)
        c.close_path()
        boya(c, r)
    return Parca(430, 990, 215, 900, f, k, boya=boyali, cikartma=cikartma, golge=13, koyu=.26)


@lru_cache(None)
def gunes(yuz=False, cikartma=0, boyali=0.0, k=1.0):
    def f(c):
        for i in range(24):
            q = 118 if i % 2 == 0 else 80
            a = i * math.pi / 12
            (c.move_to if i == 0 else c.line_to)(q * math.cos(a), q * math.sin(a))
        c.close_path()
        boya(c, "#f5b936")
        kat(c, lambda c: elips(c, 0, 0, 76, 76), "#fbd155", 4)
        if yuz:
            c.set_line_width(6)
            c.set_source_rgba(*renk("#9a5a1c"))
            for s in (-1, 1):
                c.new_sub_path()
                c.arc(s * 27, -4, 12, math.pi, 0)
                c.stroke()
            c.new_sub_path()
            c.arc(0, 12, 24, .2, math.pi - .2)
            c.stroke()
    return Parca(290, 290, 145, 145, f, k, cikartma=cikartma, boya=boyali, golge=10, koyu=.26)


# ---------- Pıtır'ın evi (pencere 0,0 merkezli) ----------
@lru_cache(None)
def ev_duvar(k=1.0):
    def f(c):
        kutu(c, -320, -330, 640, 940, 8)
        boya(c, "#f6e3bd")
        c.set_source_rgba(.55, .36, .18, .16)
        c.set_line_width(4)
        for i in range(12):
            c.move_to(-320, -250 + i * 72)
            c.line_to(320, -250 + i * 72)
            c.stroke()
        for x in (-320, 276):
            kat(c, lambda c: kutu(c, x, -330, 44, 940, 4), "#d79a5b", 5)
        kat(c, lambda c: kutu(c, -320, 540, 640, 70, 4), "#b98a5e", 5)
        for x in range(-308, 300, 104):
            kutu(c, x, 552, 90, 46, 12)
            boya(c, "#c99d72")
        kat(c, lambda c: yol(c, [(70, 610), (70, 380), (90, 330), (160, 306), (230, 330), (250, 380), (250, 610)], False), "#7a4a2b", 6)
        kat(c, lambda c: yol(c, [(88, 610), (88, 388), (104, 348), (160, 328), (216, 348), (232, 388), (232, 610)], False), "#c9543f", 4)
        elips(c, 212, 480, 9, 9)
        boya(c, "#e9bd50")
    return Parca(920, 1000, 460, 355, f, k, golge=14)


@lru_cache(None)
def ev_cati(k=1.0):
    def f(c):
        kat(c, lambda c: kutu(c, 180, -300, 96, 200, 4), "#c98f63", 5)
        kat(c, lambda c: kutu(c, 168, -318, 120, 34, 4), "#a86b45", 5)

        def d(c):
            yol(c, [(-540, 60), (-360, -270), (360, -270), (540, 60)], False)
        d(c)
        boya(c, "#c8372f")
        c.save()
        d(c)
        c.clip()
        for i in range(6):
            y = 70 - i * 58
            for j in range(-8, 9):
                x = j * 78 + (39 if i % 2 else 0)
                kat(c, lambda c: yol(c, [(x - 38, y - 66), (x + 38, y - 66), (x + 38, y - 14), (x, y + 6), (x - 38, y - 14)], False),
                    ("#d8453a", "#c93c33", "#e05548")[(i + j) % 3], 4)
        c.restore()
    return Parca(1130, 440, 565, 350, f, k, golge=16)


@lru_cache(None)
def pencere_ic(k=1.0):
    def f(c):
        kutu(c, -190, -200, 380, 400, 14)
        c.clip()
        g = cairo.LinearGradient(0, -200, 0, 200)
        g.add_color_stop_rgba(0, *renk("#7b4a33"))
        g.add_color_stop_rgba(1, *renk("#a5673f"))
        c.set_source(g)
        c.paint()
        kutu(c, -170, -30, 120, 12)
        boya(c, "#6b3f2a")
        for x, r in ((-160, "#d8453a"), (-138, "#e9bd50"), (-116, "#4f8c49"), (-94, "#3f5f95")):
            kutu(c, x, -92, 18, 62, 3)
            boya(c, r)
    return Parca(400, 420, 200, 210, f, k, kenar=0, golge=0)


@lru_cache(None)
def pencere_cerceve(k=1.0):
    def f(c):
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        kutu(c, -218, -228, 436, 456, 18)
        kutu(c, -186, -196, 372, 392, 10)
        boya(c, "#fdf6e6")
    return Parca(470, 490, 235, 245, f, k, golge=9)


@lru_cache(None)
def kepenk(k=1.0):
    """Dönme noktası menteşe (sol kenar ortası)."""
    def f(c):
        kutu(c, 0, -214, 206, 428, 8)
        boya(c, "#3f8f8a")
        for i in range(9):
            kat(c, lambda c: kutu(c, 22, -188 + i * 43, 162, 27, 5), "#57aba3", 3)
        c.save()
        c.translate(103, 0)
        c.move_to(0, 24)
        c.curve_to(-50, -12, -26, -46, 0, -18)
        c.curve_to(26, -46, 50, -12, 0, 24)
        boya(c, "#f7ead2")
        c.restore()
    return Parca(240, 470, 16, 235, f, k, golge=8)


@lru_cache(None)
def saksi(k=1.0):
    def f(c):
        g = _r(5)
        for i in range(15):
            elips(c, -190 + i * 27, -46 - (i % 3) * 8, 26, 24)
            boya(c, "#4f8c49" if i % 2 else "#67a653")
        for i in range(11):
            x, y = -182 + i * 37, -58 - g.uniform(0, 30)
            for j in range(6):
                elips(c, x + 12 * math.cos(j * 1.047), y + 12 * math.sin(j * 1.047), 9, 9)
                boya(c, ("#e8505b", "#f7c548", "#f7f0e6", "#b58ad6")[i % 4])
            elips(c, x, y, 7, 7)
            boya(c, "#fbd155" if i % 4 != 1 else "#c9543f")
        kat(c, lambda c: yol(c, [(-226, -34), (226, -34), (206, 48), (-206, 48)], False), "#b5673e", 6)
        c.set_source_rgba(1, 1, 1, .18)
        kutu(c, -214, -28, 428, 14, 5)
        c.fill()
    return Parca(500, 190, 250, 125, f, k, golge=9)


@lru_cache(None)
def kucuk_ev(cati="#c8372f", duvar="#f6e3bd", kar=False, isik=False, boyali=0.0, bulanik=0, cikartma=0, k=1.0):
    def f(c):
        kutu(c, -74, -112, 148, 114, 3)
        boya(c, duvar)
        kat(c, lambda c: kutu(c, 34, -218, 26, 66, 2), "#b5764c", 3)
        kat(c, lambda c: yol(c, [(-98, -104), (-62, -192), (62, -192), (98, -104)], False), cati, 5)
        if kar:
            kat(c, lambda c: yol(c, [(-98, -112), (-62, -200), (62, -200), (98, -112), (60, -128), (30, -112), (0, -130), (-30, -112), (-60, -130)], False), "#f5f6fa", 3)
        for x in (-46, 14):
            kutu(c, x - 5, -80, 42, 42, 3)
            boya(c, "#fdf6e6")
            kutu(c, x, -75, 32, 32, 2)
            boya(c, "#ffd97a" if isik else "#7fc0d8")
        kutu(c, -14, -44, 26, 46, 6)
        boya(c, "#7a4a2b")
    return Parca(240, 260, 120, 236, f, k, boya=boyali, bulanik=bulanik, cikartma=cikartma, golge=8)


# ---------- açılır kitap / çiftlik ----------
@lru_cache(None)
def degirmen(k=1.0):
    def f(c):
        yol(c, [(-60, 2), (-38, -180), (38, -180), (60, 2)], False)
        boya(c, "#f3e2bf")
        kat(c, lambda c: yol(c, [(-50, -172), (0, -244), (50, -172)], False), "#c9543f", 5)
        kutu(c, -16, -56, 32, 58, 12)
        boya(c, "#8a5a34")
        elips(c, 0, -118, 14, 14)
        boya(c, "#7fc0d8")
    return Parca(150, 270, 75, 256, f, k)


@lru_cache(None)
def pervane(k=1.0):
    def f(c):
        for i in range(4):
            c.save()
            c.rotate(i * math.pi / 2)
            kutu(c, -4, -128, 8, 128)
            boya(c, "#8a5a34")
            for j in range(4):
                kutu(c, 4, -124 + j * 25, 26, 20, 2)
                boya(c, "#fbf1de")
            c.restore()
        elips(c, 0, 0, 11, 11)
        boya(c, "#dcae49")
    return Parca(290, 290, 145, 145, f, k, golge=6)


@lru_cache(None)
def ahir(k=1.0):
    def f(c):
        yol(c, [(-110, 2), (-110, -100), (0, -170), (110, -100), (110, 2)], False)
        boya(c, "#c23b30")
        kat(c, lambda c: yol(c, [(-128, -88), (-112, -112), (0, -192), (112, -112), (128, -88), (0, -164)], False), "#8d8a86", 4)
        kutu(c, -44, -74, 88, 76)
        boya(c, "#fdf6e6")
        kutu(c, -37, -67, 74, 69)
        boya(c, "#a93128")
        c.set_line_width(7)
        c.set_source_rgba(*renk("#fdf6e6"))
        for a, b in (((-37, -67), (37, 2)), ((37, -67), (-37, 2))):
            c.move_to(*a)
            c.line_to(*b)
            c.stroke()
        elips(c, 0, -118, 15, 15)
        boya(c, "#fdf6e6")
    return Parca(280, 220, 140, 204, f, k)


@lru_cache(None)
def tren(k=1.0):
    def f(c):
        def teker(x, q=14):
            elips(c, x, -q, q, q)
            boya(c, "#5a3423")
            elips(c, x, -q, q * .5, q * .5)
            boya(c, "#dcae49")
        for x, r in ((-250, "#4c79b4"), (-130, "#e9a93c"), (-10, "#5c9a50")):
            kat(c, lambda c: kutu(c, x - 50, -84, 100, 66, 6), r, 4)
            kat(c, lambda c: kutu(c, x - 56, -94, 112, 16, 6), "#f7ead2", 3)
            for d in (-28, 6):
                kutu(c, x + d, -68, 24, 24, 3)
                boya(c, "#fdf6e6")
            teker(x - 28)
            teker(x + 28)
            kutu(c, x + 50, -34, 22, 7)
            boya(c, "#5a3423")
        kat(c, lambda c: kutu(c, 70, -110, 56, 92, 5), "#c8372f", 4)
        kat(c, lambda c: kutu(c, 120, -76, 96, 58, 22), "#d8453a", 4)
        kat(c, lambda c: yol(c, [(172, -74), (164, -112), (204, -112), (196, -74)], False), "#5a3423", 3)
        kat(c, lambda c: kutu(c, 60, -122, 76, 16, 5), "#5a3423", 3)
        kutu(c, 82, -98, 32, 30, 3)
        boya(c, "#fdf6e6")
        yol(c, [(214, -36), (246, -6), (210, -6)], False)
        boya(c, "#dcae49")
        teker(98, 20)
        teker(150)
        teker(192)
    return Parca(620, 160, 330, 140, f, k, golge=6)


@lru_cache(None)
def koyun(k=1.0):
    def f(c):
        for x in (-20, 14):
            kutu(c, x, -18, 8, 20, 3)
            boya(c, "#4a3a35")
        for x, y in ((-22, -34), (0, -42), (22, -34), (-12, -24), (12, -24)):
            elips(c, x, y, 18, 15)
            boya(c, "#fbf4e6")
        elips(c, -38, -36, 12, 10)
        boya(c, "#4a3a35")
    return Parca(110, 80, 60, 70, f, k, golge=5)


@lru_cache(None)
def kitap_sayfa(k=1.0):
    """Açık kitabın alt sayfası; (0,0) cilt ortası."""
    def f(c):
        for i, r in enumerate(("#e2cfa4", "#f0dfb8", "#e8d6ac", "#f8ecd0")):
            kat(c, lambda c: yol(c, [(-520, 18 - i * 6), (0, -i * 6), (520, 18 - i * 6), (560, 720 - i * 7), (0, 700 - i * 7), (-560, 720 - i * 7)], False), r, 4)
    return Parca(1180, 800, 590, 40, f, k, golge=16)


# ---------- pastel boyama / dere ----------
@lru_cache(None)
def dere(k=1.0, boyali=.10):
    def f(c):
        g = _r(8)
        c.rectangle(-900, 0, 1800, 900)
        c.clip()
        gr = cairo.LinearGradient(0, 0, 0, 700)
        gr.add_color_stop_rgba(0, *renk("#8fd0cf"))
        gr.add_color_stop_rgba(1, *renk("#3c94a0"))
        c.set_source(gr)
        c.paint()
        for _ in range(150):
            elips(c, g.uniform(-800, 800), g.uniform(10, 700), g.uniform(20, 70), g.uniform(3, 7))
            c.set_source_rgba(*renk(("#c9efe6", "#5fb3b4", "#2f8390", "#e8fbf2")[int(g.integers(0, 4))], .5))
            c.fill()
    return Parca(1700, 720, 850, 10, f, k, boya=boyali, kenar=0, golge=0)


@lru_cache(None)
def tas(k=1.0, boyali=.08):
    def f(c):
        yol(c, [(-90, 0), (-70, -44), (-10, -62), (56, -48), (92, -6), (60, 16), (-60, 18)])
        boya(c, "#d9d0c4")
        yol(c, [(-60, -20), (-40, -44), (0, -54), (40, -42), (10, -28)])
        boya(c, "#f1eadf")
        yol(c, [(20, 6), (70, -20), (88, -4), (58, 14)])
        boya(c, "#a99fae")
    return Parca(220, 110, 110, 76, f, k, boya=boyali, golge=8)


@lru_cache(None)
def orman_sirti(k=1.0):
    """Koca Çınar'ın kabuğundan taşan çalı örtüsü; (0,0) kabuk tabanı ortası."""
    def f(c):
        g = _r(21)
        for sat in range(4):
            for i in range(26):
                a = math.pi * (i + g.uniform(-.3, .3)) / 25
                q = 1.02 - sat * .05
                elips(c, math.cos(a) * 440 * q, -math.sin(a) * 356 * q + 12, g.uniform(34, 54), g.uniform(28, 44))
                boya(c, ("#3a6a3a", "#4c8544", "#64a04e", "#82b85c")[sat])
    return Parca(1060, 470, 530, 430, f, k, boya=.12, golge=8)


@lru_cache(None)
def orman_ici(k=1.0):
    def f(c):
        c.scale(1, .82)
        c.arc(0, 0, 430, math.pi, 0)
        c.close_path()
        boya(c, "#5c9a4a")
    return Parca(900, 420, 450, 400, f, k, boya=.12)


@lru_cache(None)
def yaprak(r="#d8a83a", k=1.0, tur=0):
    def f(c):
        if tur == 0:
            yol(c, [(0, -26), (15, -8), (10, 14), (0, 26), (-10, 14), (-15, -8)])
        else:
            for i in range(10):
                q = 27 if i % 2 == 0 else 13
                a = i * math.pi / 5 - math.pi / 2
                (c.move_to if i == 0 else c.line_to)(q * math.cos(a), q * math.sin(a))
            c.close_path()
        boya(c, r)
        c.set_line_width(2.5)
        c.set_source_rgba(.3, .15, .05, .45)
        c.move_to(0, -18)
        c.line_to(0, 30)
        c.stroke()
    return Parca(70, 76, 35, 36, f, k, golge=5)


@lru_cache(None)
def isin(n=26, r="#fff3c4", tohum=3):
    """Hapşırık patlaması için kağıt hız çizgileri; merkez (0,0)."""
    def f(c):
        g = _r(tohum)
        for i in range(n):
            a = 2 * math.pi * i / n + g.uniform(-.06, .06)
            b, q0 = g.uniform(.03, .075), g.uniform(330, 520)
            c.move_to(math.cos(a) * q0, math.sin(a) * q0)
            c.line_to(math.cos(a - b) * 1500, math.sin(a - b) * 1500)
            c.line_to(math.cos(a + b) * 1500, math.sin(a + b) * 1500)
            c.close_path()
            boya(c, r)
    return Parca(2000, 2600, 1000, 1300, f, golge=9, koyu=.2)


@lru_cache(None)
def dag(r, k=1.0, bulanik=0):
    def f(c):
        yol(c, [(-520, 4), (-300, -220), (-210, -170), (0, -430), (150, -230), (240, -300), (520, 4)], False)
        boya(c, r)
        for p in ([(-88, -322), (0, -430), (84, -318), (40, -340), (14, -300), (-20, -336), (-48, -300)],
                  [(196, -266), (240, -300), (296, -238), (260, -252), (238, -230), (220, -256)],
                  [(-346, -168), (-300, -220), (-246, -190), (-280, -186), (-300, -160)]):
            kat(c, lambda c: yol(c, p, False), "#f4f6fb", 4)
    return Parca(1080, 460, 540, 445, f, k, bulanik=bulanik)
