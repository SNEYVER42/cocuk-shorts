"""B05-B21 eşyaları ve konuk karakterlerin gövdeleri. Yüzler yuz() ile her karede üstüne çizilir."""
import math
from functools import lru_cache

import cairocffi as cairo

from dunya import _pul, _r
from kagit import Parca, boya, elips, kat, kutu, renk, yol
from kuklalar import agiz_ciz, goz


def yuz(c, x, y, b=1.0, agiz=0, bak=(0, 0), kirp=0, duygu="gul", ten="#ffffff", ara=30, q=17, yanak="#f49a9a", asagi=26, g=38):
    """Konuk karakter yüzü: iki göz, ağız, yanak."""
    if abs(b) < 1e-3:
        return
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    for s in (-1, 1):
        if yanak:
            elips(c, s * (ara + q * 1.1), asagi * .75, q * .72, q * .5)
            c.set_source_rgba(*renk(yanak, .6))
            c.fill()
        goz(c, s * ara, 0, q, q * 1.16, bak, kirp, ten)
    agiz_ciz(c, 0, asagi, g, agiz, duygu)
    c.restore()


def cizgi(c, pts, kal, r):
    c.set_line_width(kal)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*renk(r))
    yol(c, pts, kapali=False)
    c.stroke()


def P(w, h, ox, oy, **kw):
    """Parca'yı önbellekli bir işleve çeviren süs."""
    def sus(f):
        @lru_cache(None)
        def yap(*a, k=1.3):
            return Parca(w, h, ox, oy, lambda c: f(c, *a), k, **kw)
        return yap
    return sus


# ---------- B05 ----------
@P(200, 150, 100, 130)
def salyangoz(c, sapka=True):
    yol(c, [(-86, 0), (-90, -20), (-60, -26), (30, -24), (54, -40), (60, -80), (84, -84), (90, -50), (70, -8), (40, 4)])
    boya(c, "#f0c98d")
    kat(c, lambda c: elips(c, -16, -52, 46, 44), "#c2643a", 4)
    for q, r in ((32, "#e08a5a"), (20, "#c2643a"), (9, "#f7d08a")):
        elips(c, -16, -50, q, q * .95)
        boya(c, r)
    for x in (64, 82):
        cizgi(c, [(x, -78), (x + 3, -98)], 5, "#e0b271")
        elips(c, x + 3, -100, 6, 6)
        boya(c, "#c98f50")
    if sapka:
        kat(c, lambda c: yol(c, [(56, -88), (74, -122), (94, -88)], False), "#4c79b4", 3)


# ---------- B06, B14 ----------
@P(440, 440, 220, 220)
def gunes_buyuk(c):
    for i in range(16):
        a = i * math.pi / 8
        c.save()
        c.rotate(a)
        kat(c, lambda c: yol(c, [(-30, -120), (0, -200), (30, -120)]), "#f5a92c" if i % 2 else "#f8c03a", 4)
        c.restore()
    kat(c, lambda c: elips(c, 0, 0, 136, 136), "#ffd75c", 6)


@P(420, 420, 210, 210)
def ay_buyuk(c, bere=False):
    elips(c, 0, 0, 170, 170)
    boya(c, "#f7ecc4")
    for x, y, q in ((-90, -80, 26), (100, -50, 18), (80, 96, 24), (-110, 40, 15), (10, -130, 13)):
        elips(c, x, y, q, q * .9)
        boya(c, "#e8d8a2")


@P(130, 130, 65, 65)
def yildiz(c, r="#ffd95c"):
    for i in range(10):
        q = 56 if i % 2 == 0 else 32
        a = i * math.pi / 5 - math.pi / 2
        (c.move_to if i == 0 else c.line_to)(q * math.cos(a), q * math.sin(a))
    c.close_path()
    boya(c, r)


# ---------- B07 ----------
@P(360, 270, 180, 200)
def gemi(c):
    kat(c, lambda c: yol(c, [(0, -180), (86, -50), (-86, -50)], False), "#f4f8fb", 4)
    yol(c, [(0, -180), (0, -50), (-86, -50)], False)
    boya(c, "#dbe8f2")
    kat(c, lambda c: yol(c, [(-168, -70), (168, -70), (104, 46), (-104, 46)], False), "#fdfefe", 5)
    yol(c, [(-168, -70), (0, -70), (-104, 46)], False)
    c.set_source_rgba(.4, .55, .7, .13)
    c.fill()


@P(60, 80, 30, 46)
def damla(c, r="#5fa9d6"):
    yol(c, [(0, -38), (14, -8), (18, 10), (0, 26), (-18, 10), (-14, -8)])
    boya(c, r)
    elips(c, -6, 8, 4, 7, .3)
    c.set_source_rgba(1, 1, 1, .7)
    c.fill()


@P(120, 90, 60, 66)
def ugur(c):
    elips(c, 34, -22, 17, 17)
    boya(c, "#2b2430")
    elips(c, 40, -27, 5, 6)
    boya(c, "#ffffff")
    elips(c, 41, -27, 2.5, 3)
    boya(c, "#2b2430")
    kat(c, lambda c: elips(c, -4, -24, 38, 30), "#d8322f", 3)
    c.rectangle(-6, -53, 4, 58)
    boya(c, "#2b2430")
    for x, y in ((-22, -34), (12, -36), (-20, -12), (14, -12)):
        elips(c, x, y, 7, 7)
        boya(c, "#2b2430")


# ---------- B08 ----------
@P(460, 460, 230, 230)
def dugme(c, r="#d8322f"):
    elips(c, 0, 0, 200, 200)
    boya(c, r)
    kat(c, lambda c: elips(c, 0, 0, 160, 160), "#e8504a", 6)
    for x in (-44, 44):
        for y in (-44, 44):
            elips(c, x, y, 23, 23)
            boya(c, "#7a1a1a")


@P(1060, 470, 530, 400)
def battaniye(c):
    def d(c):
        c.move_to(-490, 30)
        c.curve_to(-480, -240, -260, -372, 0, -372)
        c.curve_to(260, -372, 480, -240, 500, 30)
        for i in range(12):
            x = 500 - i * 82.5
            c.curve_to(x - 14, 58, x - 68, 58, x - 82.5, 30)
        c.close_path()
    d(c)
    boya(c, "#7a5bb0")
    c.save()
    d(c)
    c.clip()
    g = _r(4)
    for i in range(-6, 7):
        for j in range(6):
            kat(c, lambda c: kutu(c, i * 84 - 38, -380 + j * 84, 76, 76, 8), ("#e8a93c", "#d8655a", "#5fb3b4", "#f0dfb8", "#8fb95e")[int(g.integers(0, 5))], 3)
    c.restore()


# ---------- B10 ----------
@P(420, 660, 210, 630)
def kardan(c):
    for s in (-1, 1):
        cizgi(c, [(s * 90, -300), (s * 150, -350), (s * 186, -400)], 12, "#6b3f2a")
        cizgi(c, [(s * 160, -362), (s * 192, -362)], 8, "#6b3f2a")
    elips(c, 0, -120, 160, 136)
    boya(c, "#f7f9fd")
    kat(c, lambda c: elips(c, 0, -300, 112, 104), "#fbfcfe", 5)
    for y in (-330, -290, -250):
        elips(c, 0, y, 10, 10)
        boya(c, "#4a3a35")
    kat(c, lambda c: elips(c, 0, -448, 98, 92), "#ffffff", 5)


@P(110, 60, 20, 30)
def havuc(c):
    yol(c, [(0, -15), (78, 4), (0, 16)])
    boya(c, "#ee8a2c")


# ---------- B11 ----------
@P(360, 330, 180, 290)
def kutu_(c):
    kutu(c, -150, -230, 300, 232, 6)
    boya(c, "#5fb3b4")
    c.rectangle(-26, -230, 52, 232)
    boya(c, "#f7c548")
    for x, y in ((-96, -170), (92, -120), (-84, -60), (100, -40)):
        elips(c, x, y, 15, 15)
        boya(c, "#fdf6e6")


@P(380, 110, 190, 80)
def kapak(c):
    kutu(c, -168, -46, 336, 56, 8)
    boya(c, "#469a9b")
    c.rectangle(-28, -46, 56, 56)
    boya(c, "#f7c548")
    for s in (-1, 1):
        kat(c, lambda c: yol(c, [(0, -44), (s * 50, -76), (s * 62, -50), (s * 40, -34)]), "#f9d870", 3)


@P(330, 360, 165, 330)
def ejderha(c):
    for s in (-1, 1):
        kat(c, lambda c: yol(c, [(s * 50, -130), (s * 120, -210), (s * 150, -150), (s * 124, -130), (s * 128, -92), (s * 92, -100)], False), "#f2a04a", 4)
    yol(c, [(60, -20), (120, -30), (150, -80), (140, -100), (112, -60), (60, -60)])
    boya(c, "#5cab6a")
    yol(c, [(0, -170), (70, -120), (80, -30), (50, 4), (-50, 4), (-80, -30), (-70, -120)])
    boya(c, "#5cab6a")
    kat(c, lambda c: elips(c, 0, -62, 44, 56), "#f7ecc4", 3)
    for s in (-1, 1):
        elips(c, s * 38, 0, 28, 15)
        boya(c, "#4a9257")
        yol(c, [(s * 30, -290), (s * 52, -326), (s * 58, -276)])
        boya(c, "#f7ecc4")
    kat(c, lambda c: yol(c, [(0, -300), (76, -276), (92, -214), (54, -164), (0, -154), (-54, -164), (-92, -214), (-76, -276)]), "#6dbd7a", 5)
    kat(c, lambda c: elips(c, 0, -186, 52, 28), "#8fd09a", 3)


@P(560, 460, 280, 230)
def resim(c, dolu=True):
    kutu(c, -250, -190, 500, 380, 10)
    boya(c, "#dcae49")
    kutu(c, -222, -162, 444, 324, 4)
    boya(c, "#fdfaf2")
    if dolu:
        c.save()
        kutu(c, -222, -162, 444, 324, 4)
        c.clip()
        g = _r(3)
        for i, r in enumerate(("#e8505b", "#f2943c", "#f7c548", "#67b35a", "#4c8fd0", "#8d6cc0")):
            for j in range(26):
                a = math.pi * (j + .5) / 26
                q = 210 - i * 24
                kutu(c, math.cos(a) * q - 14 + g.uniform(-4, 4), 120 - math.sin(a) * q - 10 + g.uniform(-4, 4), 28, 20, 4)
                boya(c, r)
        c.restore()


@P(520, 500, 260, 460)
def calisma_masa(c):
    for x in (-210, 180):
        kutu(c, x, -260, 30, 262, 5)
        boya(c, "#8a5a34")
    kat(c, lambda c: kutu(c, -250, -290, 500, 44, 10), "#b9774a", 6)


# ---------- B13 ----------
@P(620, 480, 300, 420)
def deniz_kabugu(c):
    yol(c, [(-250, 0), (-262, -120), (-170, -260), (-20, -330), (140, -330), (250, -390), (236, -300), (262, -180), (210, -40), (120, 10)])
    boya(c, "#f0a58c")
    for i, (x, q) in enumerate(((120, 150), (170, 104), (206, 62))):
        kat(c, lambda c: elips(c, x, -190 - i * 48, q, q * .8, -.5), ("#f6bba4", "#f0a58c", "#f9cdb9")[i], 5)
    kat(c, lambda c: elips(c, -120, -110, 132, 104, .12), "#fbe3d3", 6)
    elips(c, -122, -106, 108, 82, .12)
    boya(c, "#5a3240")


@P(280, 260, 140, 230)
def fare(c):
    cizgi(c, [(70, -20), (118, -30), (120, -80), (96, -100)], 10, "#d99a9a")
    yol(c, [(0, -120), (56, -80), (62, -20), (34, 4), (-34, 4), (-62, -20), (-56, -80)])
    boya(c, "#a9a4b0")
    elips(c, 0, -42, 34, 40)
    boya(c, "#e4e0e8")
    for s in (-1, 1):
        kat(c, lambda c: elips(c, s * 62, -186, 38, 38), "#a9a4b0", 4)
        elips(c, s * 62, -184, 23, 23)
        boya(c, "#f0b8bc")
    kat(c, lambda c: yol(c, [(0, -80), (50, -100), (62, -146), (0, -190), (-62, -146), (-50, -100)]), "#b8b3be", 4)


# ---------- B15 ----------
@lru_cache(None)
def gokkusagi(eksik=-1, k=.9):
    """(0,0) taban ortası; eksik: 0..5 dışarıdan içeriye boş bant (3 = mavi, 1 = turuncu)."""
    R = ("#e8505b", "#f2943c", "#f7c548", "#4c8fd0", "#67b35a", "#8d6cc0")

    def f(c):
        for i, r in enumerate(R):
            if i == eksik:
                continue
            c.new_sub_path()
            c.arc(0, 0, 470 - i * 46, math.pi, 0)
            c.set_line_width(45)
            c.set_source_rgba(*renk(r))
            c.stroke()
    return Parca(1060, 540, 530, 520, f, k, golge=9)


@P(300, 240, 150, 170)
def yuva(c, r="#4c8fd0"):
    g = _r(9)
    for i in range(46):
        a = g.uniform(0, 6.28)
        cizgi(c, [(math.cos(a) * 118, math.sin(a) * 34), (math.cos(a + .5) * 112, math.sin(a + .5) * 40 + 8), (math.cos(a + 1) * 118, math.sin(a + 1) * 34)], 9, ("#8a5a34", "#a8743f", "#6b4426")[i % 3])
    if r:
        for i in range(5):
            cizgi(c, [(-104 + i * 12, -10 + i * 9), (0, 16 + i * 8), (106 - i * 10, -8 + i * 9)], 12, r)


@P(260, 230, 130, 190)
def serce(c):
    yol(c, [(90, -40), (128, -72), (122, -24), (84, -6)])
    boya(c, "#8c8791")
    yol(c, [(-20, -150), (40, -120), (92, -50), (70, 0), (0, 14), (-60, -10), (-76, -70), (-62, -126)])
    boya(c, "#a8a3ad")
    elips(c, -24, -24, 48, 36)
    boya(c, "#ece8ee")
    kat(c, lambda c: yol(c, [(10, -76), (76, -60), (84, -24), (30, -20)]), "#8c8791", 4)


# ---------- B16 ----------
@P(260, 330, 130, 250)
def yumurta(c, yari=0):
    """yari 0 bütün, 1 alt yarım, 2 üst yarım (şapka)."""
    if yari:
        z = [(-112, -96), (-74, -124), (-40, -92), (0, -126), (40, -92), (74, -124), (112, -96)]
        yol(c, z + ([(130, 60), (-130, 60)] if yari == 1 else [(130, -300), (-130, -300)]), False)
        c.clip()
    yol(c, [(0, -236), (74, -190), (106, -90), (80, -14), (0, 10), (-80, -14), (-106, -90), (-74, -190)])
    boya(c, "#fbf3dc")
    for x, y, q in ((-48, -150, .5), (36, -110, 2.2), (-30, -50, 1.2), (52, -38, -.4), (30, -190, .2)):
        elips(c, x, y, 13, 25, q)
        boya(c, "#7fb457")


@P(100, 70, 50, 14)
def yum_ayak(c):
    cizgi(c, [(0, 0), (0, 26)], 13, "#7fb457")
    elips(c, 10, 34, 24, 12)
    boya(c, "#6aa043")


@P(330, 330, 165, 290)
def yavru(c, yaprak=0):
    for s in (-1, 1):
        elips(c, s * 66, -14, 26, 22)
        boya(c, "#7fb457")
    kat(c, lambda c: yol(c, [(-112, -20), (-96, -96), (0, -138), (96, -96), (112, -20), (0, 4)]), "#3f8046", 4)
    for x, y in ((-46, -66), (0, -96), (46, -66), (0, -44)):
        elips(c, x, y, 20, 17)
        boya(c, "#5c9a50")
    cizgi(c, [(20, -130), (24, -178)], 9, "#7a5232")
    for i in range(2 + yaprak):
        c.save()
        c.translate(24, -178)
        c.rotate((-.8, .8, 0)[i])
        yol(c, [(0, 0), (-14, -28), (0, -60), (14, -28)])
        boya(c, "#86c35a")
        c.restore()
    kat(c, lambda c: elips(c, -70, -110, 62, 56), "#9ccb68", 5)


# ---------- B17 ----------
@P(560, 380, 280, 200)
def bulut_buyuk(c, r="#fbfcff"):
    for x, y, q in ((-140, 20, 92), (140, 24, 90), (-70, -56, 96), (66, -64, 104), (0, 30, 120)):
        elips(c, x, y, q, q * .92)
        boya(c, r)
    for x, y, q in ((-140, 60, 80), (140, 62, 80), (0, 84, 104)):
        elips(c, x, y, q, q * .55)
        c.set_source_rgba(.62, .72, .86, .28)
        c.fill()


@P(170, 330, 85, 300)
def saksi_cicek(c, r="#e8505b", ac=True):
    cizgi(c, [(0, -90), (4, -150), (0, -200)], 9, "#4f8c49")
    elips(c, 26, -140, 26, 11, -.5)
    boya(c, "#67a653")
    if ac:
        for j in range(7):
            elips(c, 36 * math.cos(j * .898), -218 + 36 * math.sin(j * .898), 25, 25)
            boya(c, r)
        elips(c, 0, -218, 23, 23)
        boya(c, "#f7c548")
    else:
        elips(c, 0, -206, 14, 20)
        boya(c, "#67a653")
    kat(c, lambda c: yol(c, [(-56, -96), (56, -96), (42, 2), (-42, 2)], False), "#c2643a", 5)
    kat(c, lambda c: kutu(c, -64, -112, 128, 28, 6), "#d9773a", 4)


# ---------- B18 ----------
@P(760, 520, 380, 290)
def denizalti(c, r="#f5b936"):
    kutu(c, -70, -230, 120, 100, 20)
    boya(c, "#e09a26")
    cizgi(c, [(10, -220), (10, -272), (56, -272)], 20, "#e09a26")
    kat(c, lambda c: yol(c, [(-300, -130), (-300, 130), (-352, 90), (-340, 0), (-352, -90)]), "#d8453a", 4)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    kutu(c, -310, -160, 640, 320, 155)
    elips(c, 90, -6, 128, 112)
    elips(c, -150, -6, 112, 104)
    boya(c, r)
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for x, a, b2 in ((90, 128, 112), (-150, 112, 104)):
        elips(c, x, -6, a, b2)
        c.set_line_width(20)
        c.set_source_rgba(*renk("#fdf6e6"))
        c.stroke()
    for i in range(9):
        elips(c, -250 + i * 62, 132, 8, 8)
        boya(c, "#dc941f")
    elips(c, 336, 60, 30, 34)
    boya(c, "#fff3c0")


@P(480, 460, 240, 430)
def mercan(c, r="#f0746a", tur=0):
    if tur == 0:
        for p in ([(0, 0), (-10, -160), (-60, -300)], [(0, -60), (60, -170), (70, -330)], [(-6, -120), (20, -250), (0, -390)], [(-20, -170), (-100, -200), (-120, -280)], [(40, -140), (110, -170), (130, -230)]):
            cizgi(c, p, 40, r)
    else:
        for i in range(7):
            a = -1.05 + i * .35
            kat(c, lambda c: elips(c, math.sin(a) * 90, -math.cos(a) * 150, 42, 150, a), r if i % 2 else "#f7a3b5", 4)


@P(110, 520, 55, 500)
def yosun(c, r="#4a9a6a"):
    cizgi(c, [(0, 0), (-22, -130), (14, -250), (-18, -370), (4, -470)], 34, r)


@P(220, 160, 110, 80)
def balik(c, r="#f2943c", r2="#fdf6e6"):
    kat(c, lambda c: yol(c, [(48, 0), (100, -46), (90, 0), (100, 46)], False), r, 3)
    kat(c, lambda c: elips(c, -10, 0, 74, 48), r, 4)
    for x in (-18, 18):
        elips(c, x, 0, 9, 42)
        boya(c, r2)
    elips(c, -52, -10, 11, 12)
    boya(c, "#ffffff")
    elips(c, -54, -10, 6, 7)
    boya(c, "#231a1c")


@P(420, 380, 200, 220)
def fener_balik(c):
    kat(c, lambda c: yol(c, [(110, 0), (190, -70), (176, 0), (190, 76)], False), "#7a5bb0", 4)
    yol(c, [(-20, -110), (70, -140), (90, -80)])
    boya(c, "#7a5bb0")
    cizgi(c, [(-30, -110), (-60, -180), (-130, -176)], 10, "#7a5bb0")
    kat(c, lambda c: elips(c, 0, 0, 136, 116), "#8f6fc6", 5)
    kat(c, lambda c: elips(c, -20, 50, 86, 52), "#c4aee6", 3)


# ---------- B19 ----------
@P(200, 200, 100, 100)
def kar_tanesi(c, r="#ffffff"):
    for i in range(6):
        c.save()
        c.rotate(i * math.pi / 3)
        cizgi(c, [(0, 0), (0, -84)], 15, r)
        for y in (-48, -70):
            cizgi(c, [(-20, y - 14), (0, y), (20, y - 14)], 9, r)
        c.restore()
    elips(c, 0, 0, 44, 44)
    boya(c, r)


@P(200, 330, 100, 310)
def kardelen(c):
    cizgi(c, [(0, 0), (-6, -120), (0, -190)], 12, "#5c9a50")
    for s in (-1, 1):
        kat(c, lambda c: yol(c, [(0, 0), (s * 40, -70), (s * 34, -160), (s * 12, -90)]), "#6fb35a", 3)
    for a in (-1.0, 1.0, -.5, .5, 0):
        c.save()
        c.translate(0, -226)
        c.rotate(a)
        kat(c, lambda c: yol(c, [(0, 20), (-30, -20), (0, -78), (30, -20)]), "#fdfeff", 3)
        c.restore()
    kat(c, lambda c: elips(c, 0, -214, 46, 42), "#f4fbee", 4)


# ---------- B20 ----------
@P(150, 240, 75, 30)
def fener(c, yanik=True):
    cizgi(c, [(-34, 26), (0, -16), (34, 26)], 7, "#5a3423")
    kutu(c, -46, 22, 92, 20, 6)
    boya(c, "#5a3423")
    kutu(c, -40, 42, 80, 110, 8)
    boya(c, "#ffdf7a" if yanik else "#7d86a6")
    for x in (-40, -4, 32):
        kutu(c, x, 42, 8, 110)
        boya(c, "#5a3423")
    kutu(c, -50, 150, 100, 22, 6)
    boya(c, "#5a3423")


@P(130, 120, 65, 60)
def bocek(c):
    for s in (-1, 1):
        elips(c, 8, -26, 17, 36, s * .5 + .2)
        c.set_source_rgba(.9, .96, 1, .85)
        c.fill()
    kat(c, lambda c: elips(c, 12, 8, 34, 21), "#ffd84a", 3)
    elips(c, -4, 6, 7, 20)
    boya(c, "#6b4a2a")
    elips(c, -28, 0, 22, 21)
    boya(c, "#6b4a2a")


@P(230, 270, 115, 250)
def kagit_ev(c, yanik=True):
    kutu(c, -76, -120, 152, 122, 4)
    boya(c, "#fdf6e6")
    kat(c, lambda c: yol(c, [(-100, -114), (0, -220), (100, -114)], False), "#8d6cc0", 5)
    for x in (-52, 16):
        kutu(c, x, -92, 36, 40, 4)
        boya(c, "#ffd34a" if yanik else "#8b93b5")
    kutu(c, -15, -46, 30, 48, 8)
    boya(c, "#ffd34a" if yanik else "#8b93b5")


def isik(c, x, y, q, r="#ffe37a", al=.8):
    """Yumuşak ışık halesi."""
    g = cairo.RadialGradient(x, y, 1, x, y, q)
    g.add_color_stop_rgba(0, *renk(r, al))
    g.add_color_stop_rgba(.35, *renk(r, al * .42))
    g.add_color_stop_rgba(1, *renk(r, 0))
    c.set_source(g)
    c.arc(x, y, q, 0, 7)
    c.fill()


# ================= B22-B41 =================
def boyan(c, ciz, r, tam=False, al=1.0, ac=0.0):
    """ciz()'in rengini değiştirir; tam=False beyazları korur (yalnız renk tonu)."""
    c.push_group()
    ciz()
    g = c.pop_group()
    c.save()
    c.set_source(g)
    c.paint()
    c.set_operator(cairo.OPERATOR_HSL_COLOR if tam else cairo.OPERATOR_HSL_HUE)
    c.set_source_rgba(*renk(r, al))
    c.mask(g)
    if ac:  # koyu tüyleri aydınlatır
        c.set_operator(cairo.OPERATOR_SCREEN)
        c.set_source_rgba(*renk(r, ac))
        c.mask(g)
    c.restore()


@P(300, 260, 150, 200)
def delgec(c):
    kat(c, lambda c: kutu(c, -120, -40, 240, 56, 18), "#4c79b4", 5)
    kat(c, lambda c: yol(c, [(-116, -60), (-90, -150), (60, -170), (124, -110), (116, -56)]), "#e8505b", 5)
    for x in (-60, 60):
        kutu(c, x - 12, -64, 24, 34, 4)
        boya(c, "#cfd6de")


@P(300, 420, 120, 60)
def corap(c, r="#e8505b", r2="#fdf6e6"):
    sk = lambda c: yol(c, [(-62, -20), (54, -20), (54, 170), (120, 230), (110, 300), (-10, 306), (-60, 240)])
    kat(c, sk, r, 6)
    c.save()
    sk(c)
    c.clip()
    for y in (30, 90, 150):
        c.rectangle(-90, y, 200, 26)
        boya(c, r2)
    elips(c, 116, 276, 52, 46)
    boya(c, r2)
    c.restore()
    kat(c, lambda c: kutu(c, -70, -40, 134, 44, 10), r2, 3)


@P(220, 330, 110, 150)
def balon(c, r="#e8505b"):
    kat(c, lambda c: yol(c, [(0, -130), (84, -80), (76, 20), (0, 86), (-76, 20), (-84, -80)]), r, 5)
    yol(c, [(-15, 102), (0, 80), (15, 102)], False)
    boya(c, r)
    elips(c, -34, -70, 13, 25, .4)
    c.set_source_rgba(1, 1, 1, .55)
    c.fill()


@P(280, 280, 140, 140)
def kagit_balon(c):
    kat(c, lambda c: elips(c, 0, 0, 116, 112), "#fdf6e6", 6)
    c.save()
    elips(c, 0, 0, 116, 112)
    c.clip()
    for i, r in enumerate(("#e8505b", "#f7c548", "#5fb3b4")):
        for s in (-1, 1):
            q = 26 + i * 38
            c.save()
            c.translate(s * q * 1.0, 0)
            elips(c, 0, 0, 11 + 2 * i, 118)
            boya(c, r)
            c.restore()
    c.restore()
    elips(c, 0, -104, 18, 9)
    boya(c, "#c9a77c")


@P(320, 330, 160, 300)
def kostebek(c):
    kat(c, lambda c: yol(c, [(-110, 10), (-112, -140), (-50, -246), (50, -246), (112, -140), (110, 10)]), "#6b5a63", 6)
    kat(c, lambda c: elips(c, 0, -60, 66, 74), "#9a8790", 3)
    for s in (-1, 1):
        kat(c, lambda c: elips(c, s * 108, -70, 40, 32), "#f2b8a8", 4)
        for i in range(3):
            elips(c, s * (128 + i * 6), -92 + i * 20, 11, 8)
            boya(c, "#fdf6e6")
    kat(c, lambda c: yol(c, [(-84, -196), (-64, -262), (64, -262), (84, -196)]), "#f7c548", 4)
    elips(c, 0, -232, 21, 21)
    boya(c, "#fffbe0")


@P(330, 420, 165, 390)
def penguen(c):
    for s in (-1, 1):
        elips(c, s * 48, 4, 46, 18)
        boya(c, "#f2943c")
        kat(c, lambda c: yol(c, [(s * 96, -210), (s * 150, -110), (s * 128, -76), (s * 92, -120)]), "#2f4468", 4)
    kat(c, lambda c: yol(c, [(-100, 0), (-118, -150), (-84, -310), (0, -366), (84, -310), (118, -150), (100, 0)]), "#3a5482", 6)
    kat(c, lambda c: yol(c, [(-70, -6), (-84, -130), (-66, -280), (-20, -300), (0, -270), (20, -300), (66, -280), (84, -130), (70, -6)]), "#fdfeff", 3)
    kat(c, lambda c: yol(c, [(-26, -226), (26, -226), (0, -192)]), "#f2943c", 3)


@P(420, 300, 210, 260)
def sepet(c, ortu=True):
    kat(c, lambda c: yol(c, [(-160, -130), (160, -130), (130, 10), (-130, 10)], False), "#c08a4e", 6)
    for j in range(4):
        for i in range(8):
            kutu(c, -138 + i * 33 + (j % 2) * 10 + j * 2, -122 + j * 32, 24, 16, 5)
            boya(c, ("#a8743f", "#d9a868")[(i + j) % 2])
    kat(c, lambda c: kutu(c, -172, -150, 344, 32, 14), "#a8743f", 4)
    if ortu:
        kat(c, lambda c: yol(c, [(-176, -120), (-150, -176), (0, -208), (150, -176), (176, -120), (110, -96), (50, -124), (-10, -92), (-80, -122), (-130, -94)]), "#e8505b", 5)
        for x, y in ((-90, -152), (-20, -170), (60, -160), (120, -140), (20, -134), (-60, -126)):
            elips(c, x, y, 12, 12)
            boya(c, "#fdf6e6")


@P(260, 260, 130, 140)
def tirtil_bas(c):
    for s in (-1, 1):
        cizgi(c, [(s * 34, -70), (s * 52, -112)], 8, "#5c9a50")
        elips(c, s * 53, -114, 13, 13)
        boya(c, "#e8505b")
    kat(c, lambda c: elips(c, 0, 0, 92, 88), "#9ccb68", 6)


@P(200, 200, 100, 90)
def tirtil_halka(c, r="#7fb457"):
    for s in (-1, 1):
        cizgi(c, [(s * 26, 50), (s * 32, 84)], 13, "#5a3423")
    kat(c, lambda c: elips(c, 0, 0, 70, 68), r, 5)
    elips(c, 0, -8, 24, 22)
    c.set_source_rgba(1, 1, 1, .35)
    c.fill()


@P(420, 360, 210, 190)
def kelebek(c, r="#f2943c", r2="#8d6cc0"):
    for s in (-1, 1):
        kat(c, lambda c: yol(c, [(s * 8, -10), (s * 70, -160), (s * 184, -140), (s * 176, -30), (s * 60, 16)]), r, 5)
        kat(c, lambda c: yol(c, [(s * 8, 6), (s * 80, 16), (s * 140, 80), (s * 90, 148), (s * 30, 90)]), r2, 5)
        elips(c, s * 118, -92, 27, 25)
        boya(c, "#fff3c4")
        elips(c, s * 84, 78, 18, 18)
        boya(c, "#fff3c4")
        cizgi(c, [(s * 6, -90), (s * 34, -150)], 6, "#5a3423")
    kat(c, lambda c: elips(c, 0, 0, 21, 96), "#5a3423", 4)


@P(460, 420, 230, 220)
def makine(c):
    for s in (-1, 1):
        cizgi(c, [(s * 30, 100), (s * 90, 190)], 15, "#8a5a34")
    kat(c, lambda c: kutu(c, -170, -110, 340, 226, 34), "#5fb3b4", 7)
    kat(c, lambda c: kutu(c, -84, -150, 168, 48, 14), "#3f8f8a", 4)
    kat(c, lambda c: kutu(c, 106, -136, 46, 30, 8), "#e8505b", 3)
    c.rectangle(-170, -30, 340, 24)
    boya(c, "#fdf6e6")
    kat(c, lambda c: elips(c, 0, 30, 82, 78), "#fdf6e6", 4)
    elips(c, 0, 30, 58, 55)
    boya(c, "#33456e")
    elips(c, -18, 12, 15, 13)
    c.set_source_rgba(1, 1, 1, .7)
    c.fill()


def yapboz(c, x, y, q):
    """Yapboz parçası yolu, (x,y) ortası, q yarım kenar."""
    h, t = q, q * .34
    c.move_to(x - h, y - h)
    c.line_to(x - t, y - h)
    c.arc(x, y - h - t * .6, t * 1.05, 2.4, .74)
    c.line_to(x + h, y - h)
    c.line_to(x + h, y - t)
    c.arc(x + h + t * .6, y, t * 1.05, -2.4, 2.4)
    c.line_to(x + h, y + h)
    c.line_to(x + t, y + h)
    c.arc_negative(x, y + h - t * .6, t * 1.05, .74, 2.4)
    c.line_to(x - h, y + h)
    c.line_to(x - h, y + t)
    c.arc_negative(x - h + t * .6, y, t * 1.05, 2.4, -2.4)
    c.close_path()


@P(420, 420, 200, 215)
def parca_gok(c, r="#6fb7dd", bulut=True):
    kat(c, lambda c: yapboz(c, 0, 0, 110), r, 8)
    if bulut:
        for x, y, q in ((-44, 16, 34), (0, -6, 44), (46, 16, 34)):
            elips(c, x, y, q, q * .8)
            boya(c, "#ffffff")


def baloncuk(c, x, y, q, t=0.0, al=1.0):
    """Gökkuşağı parıltılı saydam baloncuk."""
    c.save()
    g = cairo.RadialGradient(x, y, q * .55, x, y, q)
    g.add_color_stop_rgba(0, 1, 1, 1, .02 * al)
    g.add_color_stop_rgba(.8, .75, .93, 1, .16 * al)
    g.add_color_stop_rgba(1, 1, .82, .95, .42 * al)
    c.arc(x, y, q, 0, 7)
    c.set_source(g)
    c.fill()
    for i, r in enumerate(("#ff9ac0", "#ffe37a", "#8ee0ff", "#b9f0b0")):
        c.new_sub_path()
        c.arc(x, y, q - 7 - i * 8, t * .8 + i * 1.5, t * .8 + i * 1.5 + 1.5)
        c.set_line_width(9)
        c.set_source_rgba(*renk(r, .75 * al))
        c.stroke()
    elips(c, x - q * .45, y - q * .52, q * .13, q * .22, .7)
    c.set_source_rgba(1, 1, 1, .8 * al)
    c.fill()
    c.restore()


@lru_cache(None)
def paket(w, h, r="#e8505b", r2="#ffd23f", k=1.3):
    """Hediye paketi, (0,0) taban ortası."""
    def f(c):
        kat(c, lambda c: kutu(c, -w / 2, -h, w, h, 12), r, 7)
        for j in range(int(h / 60)):
            for i in range(int(w / 60)):
                elips(c, -w / 2 + 34 + i * 60 + (j % 2) * 18, -h + 34 + j * 60, 9, 9)
                c.set_source_rgba(1, 1, 1, .55)
                c.fill()
        for a in ((-20, -h, 40, h), (-w / 2, -h * .55 - 18, w, 36)):
            c.rectangle(*a)
            boya(c, r2)
        for s in (-1, 1):
            kat(c, lambda c: yol(c, [(0, -h), (s * 74, -h - 62), (s * 92, -h - 14), (s * 60, -h + 10)]), r2, 5)
        elips(c, 0, -h, 21, 21)
        boya(c, "#fff3c4")
    return Parca(w + 80, h + 120, w / 2 + 40, h + 90, f, k, golge=9)
