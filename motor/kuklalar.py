"""Kıpır Kukla kadrosu: Pıtır (tilki), Mavi (kirpi), Koca Çınar (kaplumbağa). Hepsi eklemli kağıt kukla.

Açılar radyan. 0 = kol/bacak aşağı sarkar, + açı ekranın soluna, - açı sağına kaldırır.
agiz 0..1 (ses zarfından), duygu: gul | uzgun | saskin.
"""
import math
from functools import lru_cache

import cairocffi as cairo

from kagit import Parca, boya, elips, kat, kutu, renk, sinir, yol

TUR, KOYU, KREM = "#e2702a", "#7c4128", "#f7ead2"
LAC, MAV, ACIK = "#2f4672", "#3f5f95", "#a9cdec"
YES, YESK, KAB = "#8bbf5a", "#5e9442", "#3f7d46"


def civi(c, x, y, r=9):
    """Pirinç eklem çivisi."""
    elips(c, x + 1.5, y + 3, r, r)
    c.set_source_rgba(.15, .08, .02, .4)
    c.fill()
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r)
    g.add_color_stop_rgba(0, *renk("#fff3c0"))
    g.add_color_stop_rgba(.45, *renk("#dcae49"))
    g.add_color_stop_rgba(1, *renk("#8f6420"))
    elips(c, x, y, r, r)
    c.set_source(g)
    c.fill()


def goz(c, x, y, rx, ry, bak=(0, 0), kirp=0.0, kapak=TUR, beyaz=True):
    c.save()
    if beyaz:
        elips(c, x, y + 2, rx + 1.5, ry + 1.5)
        c.set_source_rgba(.15, .08, .05, .3)
        c.fill()
    elips(c, x, y, rx, ry)
    c.clip()
    if beyaz:
        c.set_source_rgb(1, .995, .98)
        c.paint()
    px, py = x + bak[0] * rx * .3, y + bak[1] * ry * .28
    q = .72 if beyaz else 1
    elips(c, px, py, rx * q, ry * q)
    boya(c, "#231a1c")
    elips(c, px + rx * .22, py - ry * .28, rx * .24, ry * .24)
    c.set_source_rgb(1, 1, 1)
    c.fill()
    elips(c, px - rx * .24, py + ry * .26, rx * .1, ry * .1)
    c.set_source_rgba(1, 1, 1, .8)
    c.fill()
    if kirp > 0:
        c.rectangle(x - rx * 1.2, y - ry * 1.2, rx * 2.4, ry * 2.4 * min(1, kirp))
        boya(c, kapak)
    c.restore()
    if kirp > .85:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(max(3, rx * .16))
        c.set_source_rgba(*renk("#3a2018"))
        c.move_to(x - rx * .85, y + ry * .25)
        c.curve_to(x - rx * .4, y + ry * .75, x + rx * .4, y + ry * .75, x + rx * .85, y + ry * .25)
        c.stroke()


def agiz_ciz(c, x, y, g, ac, duygu="gul"):
    c.save()
    c.translate(x, y)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ac < .06:
        c.set_line_width(max(3.5, g * .075))
        c.set_source_rgba(*renk("#4a2519"))
        u = {"gul": .34, "uzgun": -.3, "saskin": .02}[duygu]
        c.move_to(-g * .5, 0)
        c.curve_to(-g * .25, g * u, g * .25, g * u, g * .5, 0)
        c.stroke()
    else:
        d = g * (.2 + .62 * ac)
        if duygu == "gul":
            c.move_to(-g * .52, -2)
            c.curve_to(-g * .2, g * .13, g * .2, g * .13, g * .52, -2)
            c.curve_to(g * .46, d * 1.18, -g * .46, d * 1.18, -g * .52, -2)
        else:
            elips(c, 0, d * .42, g * (.24 + .13 * ac), d * .62)
        c.save()
        c.clip_preserve()
        boya(c, "#5a1f1c")
        elips(c, 0, d * 1.02, g * .3, d * .42)
        boya(c, "#e8737a")
        c.restore()
        c.new_path()
    c.restore()


def kas(c, x, y, g, aci, r="#6b3520"):
    c.save()
    c.translate(x, y)
    c.rotate(aci)
    c.move_to(-g, 3)
    c.curve_to(-g * .4, -g * .42, g * .4, -g * .42, g, 3)
    c.curve_to(g * .4, -g * .12, -g * .4, -g * .12, -g, 3)
    boya(c, r)
    c.restore()


def diken(c, pts, boy, r):
    """Kenar boyunca tırtık (kürk/kesik kağıt) çizer: pts düz çizgi noktaları."""
    c.move_to(*pts[0])
    for a, b in zip(pts, pts[1:]):
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        c.line_to(mx - (b[1] - a[1]) / n * boy, my + (b[0] - a[0]) / n * boy)
        c.line_to(*b)
    c.close_path()
    boya(c, r)


# ---------------- PITIR ----------------
@lru_cache(None)
def _pitir(k):
    P = {}

    def govde(c):
        yol(c, [(0, -205), (72, -160), (98, -60), (92, 30), (50, 84), (0, 94), (-50, 84), (-92, 30), (-98, -60), (-72, -160)])
        boya(c, TUR)
        kat(c, lambda c: yol(c, [(0, -185), (44, -140), (60, -50), (54, 24), (0, 64), (-54, 24), (-60, -50), (-44, -140)]), KREM, 4)
    P["govde"] = Parca(230, 330, 115, 225, govde, k)

    def ust(c):
        kutu(c, -25, -26, 50, 118, 25)
        boya(c, TUR)
        civi(c, 0, 0)
    P["ust"] = Parca(80, 160, 40, 40, ust, k, golge=5)

    def alt(c):
        kutu(c, -23, -23, 46, 92, 22)
        boya(c, "#dc6824")
        c.move_to(-24, 42)
        for i in range(5):
            c.line_to(-24 + 9.6 * i + 4.8, 30 if i % 2 == 0 else 44)
            c.line_to(-24 + 9.6 * (i + 1), 42)
        c.line_to(22, 70)
        c.line_to(-22, 70)
        c.close_path()
        boya(c, KOYU)
        for x, y, a in ((-20, 88, .45), (-7, 97, .12), (8, 97, -.15), (21, 84, -.6)):
            elips(c, x, y, 9.5, 21, a)
            boya(c, KOYU)
        elips(c, 0, 72, 24, 20)
        boya(c, KOYU)
        civi(c, 0, 0)
    P["alt"] = Parca(100, 170, 50, 35, alt, k, golge=5)

    def bacak(c):
        kutu(c, -30, -30, 60, 122, 26)
        boya(c, TUR)
        c.move_to(-30, 58)
        for i in range(6):
            c.line_to(-30 + 10 * i + 5, 44 if i % 2 == 0 else 60)
            c.line_to(-30 + 10 * (i + 1), 57)
        c.line_to(28, 112)
        c.line_to(-28, 112)
        c.close_path()
        boya(c, KOYU)
        yol(c, [(-34, 126), (-30, 104), (0, 98), (30, 104), (38, 122), (28, 133), (-26, 133)])
        boya(c, KOYU)
        c.set_source_rgba(.25, .1, .05, .5)
        c.set_line_width(3)
        for x in (-9, 11):
            c.move_to(x, 132)
            c.line_to(x + 1, 119)
            c.stroke()
    P["bacak"] = Parca(110, 190, 55, 40, bacak, k, golge=5)

    def kuyruk(c):
        yol(c, [(6, 14), (-60, 22), (-128, -20), (-150, -100), (-118, -176), (-78, -196), (-84, -130), (-66, -72), (-20, -36), (14, -20)])
        boya(c, "#d9641f")
        c.move_to(-151, -92)
        for i, p in enumerate(((-138, -112), (-124, -88), (-112, -116), (-98, -96), (-82, -122))):
            c.line_to(*p)
        c.line_to(-76, -200)
        c.curve_to(-120, -188, -150, -150, -151, -92)
        c.close_path()
        boya(c, KREM)
    P["kuyruk"] = Parca(200, 260, 170, 215, kuyruk, k)

    def bas(c):
        for s in (-1, 1):
            c.save()
            c.scale(s, 1)
            yol(c, [(44, -232), (92, -318), (140, -362), (158, -300), (158, -228), (138, -168)])
            boya(c, TUR)
            c.move_to(92, -318)
            c.curve_to(110, -345, 128, -360, 142, -364)
            c.curve_to(160, -330, 162, -290, 158, -262)
            for p in ((148, -284), (140, -270), (128, -296), (116, -282), (106, -306)):
                c.line_to(*p)
            c.close_path()
            boya(c, KOYU)
            kat(c, lambda c: yol(c, [(78, -226), (108, -290), (132, -318), (140, -270), (128, -196)]), KREM, 3)
            c.restore()

        def yuz(c):
            c.move_to(0, 4)
            c.curve_to(60, 4, 112, -14, 150, -52)
            for p in ((172, -52), (162, -66), (186, -78)):
                c.line_to(*p)
            c.curve_to(158, -96, 156, -132, 142, -168)
            c.curve_to(122, -222, 76, -246, 22, -248)
            for p in ((14, -270), (4, -254), (-12, -272), (-20, -248)):
                c.line_to(*p)
            c.curve_to(-76, -246, -122, -222, -142, -168)
            c.curve_to(-156, -132, -158, -96, -186, -78)
            for p in ((-162, -66), (-172, -52), (-150, -52)):
                c.line_to(*p)
            c.curve_to(-112, -14, -60, 4, 0, 4)
            c.close_path()
        kat(c, yuz, TUR, 5)
        for s in (-1, 1):
            c.save()
            c.scale(s, 1)
            kat(c, lambda c: yol(c, [(12, -110), (30, -196), (84, -206), (116, -160), (104, -104), (60, -84)]), "#ea7c35", 2.5)
            c.restore()

        def yanak(c):
            c.move_to(0, 8)
            c.curve_to(56, 8, 112, -10, 148, -48)
            for p in ((172, -50), (160, -63), (187, -78)):
                c.line_to(*p)
            c.curve_to(140, -72, 96, -82, 52, -84)
            c.curve_to(36, -100, 18, -106, 0, -106)
            c.curve_to(-18, -106, -36, -100, -52, -84)
            c.curve_to(-96, -82, -140, -72, -187, -78)
            for p in ((-160, -63), (-172, -50), (-148, -48)):
                c.line_to(*p)
            c.curve_to(-112, -10, -56, 8, 0, 8)
            c.close_path()
        kat(c, yanak, KREM, 4)
        for s in (-1, 1):
            elips(c, s * 104, -58, 22, 14)
            c.set_source_rgba(*renk("#f2a08a", .6))
            c.fill()
    P["bas"] = Parca(420, 420, 210, 385, bas, k, golge=9)

    def atki(c):
        def uc(c):
            yol(c, [(10, -8), (62, -6), (72, 112), (24, 118)], False)
        kat(c, uc, "#cf3540", 4)
        c.save()
        uc(c)
        c.clip()
        for y in (14, 52, 90):
            c.rectangle(0, y, 90, 17)
            boya(c, KREM)
        c.restore()
        for i in range(5):
            c.move_to(27 + i * 10, 112)
            c.line_to(28 + i * 10, 134)
            c.set_line_width(5)
            c.set_source_rgba(*renk("#cf3540"))
            c.stroke()

        def bant(c):
            yol(c, [(-96, -28), (0, -14), (96, -28), (104, 6), (60, 28), (0, 34), (-60, 28), (-104, 6)])
        kat(c, bant, "#d63b45", 4)
        c.save()
        bant(c)
        c.clip()
        for x in (-78, -36, 6, 48, 88):
            yol(c, [(x - 8, -40), (x + 10, -40), (x + 6, 44), (x - 12, 44)], False)
            boya(c, KREM)
        c.restore()
    P["atki"] = Parca(240, 200, 120, 50, atki, k)
    return P


def pitir(c, x, y, b=1.0, yon=1, k=1.0, bas=0, kol1=(.25, .2), kol2=(-.25, -.2), bacak=(0, 0), kuyruk=0, zip=0,
          agiz=0, duygu="gul", bak=(0, 0), kirp=0, kasa=0, egim=0, yarim=False):
    """x, y ayak tabanı."""
    P = _pitir(k)
    c.save()
    c.translate(x, y)
    c.scale(b * yon, b)
    c.translate(0, -zip)
    c.rotate(egim)
    c.translate(0, -172)
    P["kuyruk"].koy(c, -56, 46, kuyruk)
    if not yarim:
        P["bacak"].koy(c, -46, 48, bacak[0])
        P["bacak"].koy(c, 46, 48, bacak[1])
    P["govde"].koy(c)
    for sx, (u, a) in ((-82, kol1), (82, kol2)):
        c.save()
        c.translate(sx, -140)
        c.rotate(u)
        P["ust"].koy(c)
        c.translate(0, 74)
        c.rotate(a)
        P["alt"].koy(c)
        c.restore()
    P["atki"].koy(c, 0, -178, -bas * .3)
    c.translate(0, -178)
    c.rotate(bas)
    P["bas"].koy(c)
    for s in (-1, 1):
        goz(c, s * 68, -128, 34, 38, bak, kirp)
        kas(c, s * 72, -188 - 6 * abs(kasa), 20, s * kasa * .5)
    agiz_ciz(c, 0, -50, 62, agiz, duygu)
    elips(c, 0, -92, 25, 17)
    boya(c, "#2a1c1c")
    elips(c, -7, -98, 8, 4.5, -.2)
    c.set_source_rgba(1, 1, 1, .45)
    c.fill()
    c.restore()


# ---------------- MAVİ ----------------
@lru_cache(None)
def _mavi(k):
    P = {}

    def sirt(c):
        for halka, (rx, ry, n, boy, r) in enumerate(((158, 176, 23, 46, "#263a62"), (130, 148, 19, 42, "#31497a"), (100, 116, 15, 38, "#3b588e"))):
            def dis(c, rx=rx, ry=ry, n=n, boy=boy, halka=halka):
                for i in range(n):
                    a0 = math.pi * .62 + (i + halka * .5) / n * math.pi * 1.86 - math.pi * .05
                    a1 = a0 + math.pi * 1.86 / n
                    am = (a0 + a1) / 2 + .05
                    f = lambda a, e=0: (math.cos(a) * (rx + e), math.sin(a) * (ry + e))
                    (c.move_to if i == 0 else c.line_to)(*f(a0))
                    c.line_to(*f(am, boy))
                    c.line_to(*f(a1))
                c.close_path()
            kat(c, dis, r, 5)
    P["sirt"] = Parca(500, 600, 250, 300, sirt, k)

    def govde(c):
        yol(c, [(0, -120), (66, -90), (88, 0), (72, 78), (0, 100), (-72, 78), (-88, 0), (-66, -90)])
        boya(c, MAV)
        kat(c, lambda c: yol(c, [(0, -92), (42, -62), (58, 6), (44, 58), (0, 74), (-44, 58), (-58, 6), (-42, -62)]), ACIK, 4)
    P["govde"] = Parca(210, 260, 105, 135, govde, k)

    def kol(c):
        kutu(c, -20, -20, 40, 92, 20)
        boya(c, "#38558a")
        for x, y, a in ((-13, 76, .3), (0, 82, 0), (13, 75, -.3)):
            elips(c, x, y, 7.5, 14, a)
            boya(c, "#263a62")
        elips(c, 0, 64, 20, 17)
        boya(c, "#263a62")
        civi(c, 0, 0, 8)
    P["kol"] = Parca(80, 140, 40, 30, kol, k, golge=5)

    def bacak(c):
        kutu(c, -26, -24, 52, 80, 24)
        boya(c, "#38558a")
        yol(c, [(-30, 70), (-26, 48), (0, 42), (28, 48), (36, 66), (26, 76), (-22, 76)])
        boya(c, "#263a62")
    P["bacak"] = Parca(90, 120, 45, 30, bacak, k, golge=5)

    def bas(c):
        for s in (-1, 1):
            elips(c, s * 104, -186, 31, 31)
            boya(c, "#7fa9d4")
            elips(c, s * 104, -184, 18, 18)
            boya(c, "#4f74aa")

        def yuz(c):
            yol(c, [(0, 0), (80, -16), (128, -78), (118, -154), (66, -198), (0, -206), (-66, -198), (-118, -154), (-128, -78), (-80, -16)])
        kat(c, yuz, ACIK, 5)

        def percem(c):
            c.move_to(-118, -150)
            for p in ((-96, -214), (-78, -168), (-52, -236), (-30, -176), (0, -244), (30, -176), (52, -236), (78, -168), (96, -214), (118, -150)):
                c.line_to(*p)
            c.curve_to(70, -196, -70, -196, -118, -150)
            c.close_path()
        kat(c, percem, "#31497a", 4)
        kat(c, lambda c: elips(c, 0, -58, 52, 38), "#c5e0f5", 3)
        for s in (-1, 1):
            elips(c, s * 90, -62, 23, 16)
            c.set_source_rgba(*renk("#f49a9a", .7))
            c.fill()
    P["bas"] = Parca(340, 310, 170, 270, bas, k, golge=8)
    return P


def mavi(c, x, y, b=1.0, yon=1, k=1.0, bas=0, kol1=(.3), kol2=(-.3), bacak=(0, 0), zip=0, agiz=0, duygu="gul",
         bak=(0, 0), kirp=0, kasa=0, egim=0, titre=0, yarim=False):
    P = _mavi(k)
    c.save()
    c.translate(x + titre, y)
    c.scale(b * yon, b)
    c.translate(0, -zip)
    c.rotate(egim)
    c.translate(0, -124)
    P["sirt"].koy(c, 0, -112, bas * .5)
    if not yarim:
        P["bacak"].koy(c, -38, 50, bacak[0])
        P["bacak"].koy(c, 38, 50, bacak[1])
    P["govde"].koy(c)
    P["kol"].koy(c, -66, -62, kol1)
    P["kol"].koy(c, 66, -62, kol2)
    c.translate(0, -84)
    c.rotate(bas)
    P["bas"].koy(c)
    for s in (-1, 1):
        goz(c, s * 54, -108, 25, 29, bak, kirp, ACIK)
        kas(c, s * 56, -152 - 5 * abs(kasa), 17, s * kasa * .5, "#31497a")
    agiz_ciz(c, 0, -42, 44, agiz, duygu)
    elips(c, 0, -76, 19, 14)
    boya(c, "#1f2233")
    elips(c, -5, -81, 6, 3.6, -.2)
    c.set_source_rgba(1, 1, 1, .5)
    c.fill()
    c.restore()


# ---------------- KOCA ÇINAR ----------------
@lru_cache(None)
def _cinar(k):
    P = {}

    def kabuk(c):
        def dis(c):
            c.move_to(-470, 0)
            c.curve_to(-450, -210, -250, -345, 0, -345)
            c.curve_to(250, -345, 450, -210, 480, 0)
            c.curve_to(300, 46, -300, 46, -470, 0)
            c.close_path()
        dis(c)
        boya(c, "#2f6338")
        c.save()
        dis(c)
        c.clip()
        for sat, (y0, y1, n, rs) in enumerate(((-335, -205, 4, ("#5c9a50", "#4f8c49")), (-198, -78, 6, ("#4a8547", "#569350")), (-70, 34, 9, ("#6ba457", "#5c954e")))):
            g0, g1 = (270, 350, 440)[sat], (360, 440, 500)[sat]
            for i in range(n):
                a, b2 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n
                p = [(a * g0 + 8, y0 + abs(a) ** 2 * 60), (b2 * g0 - 8, y0 + abs(b2) ** 2 * 60), (b2 * g1 - 8, y1 + abs(b2) ** 2 * 30), (a * g1 + 8, y1 + abs(a) ** 2 * 30)]
                kat(c, lambda c, p=p: yol(c, p, False), rs[i % 2], 5)
                m = (sum(q[0] for q in p) / 4, sum(q[1] for q in p) / 4)
                c.set_source_rgba(1, 1, .8, .13)
                yol(c, [(m[0] + (q[0] - m[0]) * .55, m[1] + (q[1] - m[1]) * .55) for q in p])
                c.fill()
        c.restore()
    P["kabuk"] = Parca(1010, 420, 500, 365, kabuk, k, golge=10)

    def karin(c):
        yol(c, [(-440, -20), (440, -20), (400, 58), (0, 84), (-400, 58)])
        boya(c, "#dcc188")
        c.set_line_width(4)
        c.set_source_rgba(*renk("#b3945a"))
        for x in range(-330, 400, 110):
            c.move_to(x, 0)
            c.line_to(x * .92, 74)
            c.stroke()
    P["karin"] = Parca(960, 140, 480, 40, karin, k)

    def bacak(c):
        yol(c, [(-62, -40), (0, -72), (62, -40), (66, 60), (78, 190), (0, 204), (-78, 190), (-66, 60)])
        boya(c, YES)
        for x, y, r in ((-24, 40, 15), (18, 70, 11), (-12, 100, 9), (30, 20, 9)):
            elips(c, x, y, r, r * .85)
            boya(c, "#75ab49")
        for x in (-50, -17, 17, 50):
            yol(c, [(x - 16, 204), (x - 13, 178), (x, 170), (x + 13, 178), (x + 16, 204)])
            boya(c, "#f3e3b8")
        civi(c, 0, -12, 15)
    P["bacak"] = Parca(200, 310, 100, 90, bacak, k, golge=9)

    def boyun(c):
        yol(c, [(60, -60), (90, 60), (-60, 70), (-190, 20), (-250, -70), (-170, -140), (-60, -110)])
        boya(c, "#7fb452")
    P["boyun"] = Parca(400, 260, 280, 165, boyun, k)

    def bas(c):
        def d(c):
            yol(c, [(110, -40), (120, -140), (60, -215), (-50, -225), (-140, -180), (-190, -110), (-192, -40), (-140, 6), (-20, 22), (70, 10)])
        d(c)
        boya(c, YES)
        kat(c, lambda c: yol(c, [(-188, -62), (-150, -84), (-60, -76), (20, -50), (30, -8), (-40, 20), (-140, 6), (-188, -26)]), "#a5d074", 4)
        for x, y, r in ((60, -170, 15), (30, -196, 11), (84, -132, 10), (0, -206, 8), (62, -118, 7)):
            elips(c, x, y, r, r * .8)
            boya(c, "#6fa545")
        elips(c, 12, -58, 27, 18)
        c.set_source_rgba(*renk("#f29a86", .7))
        c.fill()
        for x in (-158, -136):
            elips(c, x, -88, 5, 6.5)
            boya(c, "#4b7434")

        def yaprak(c):
            for a in (-.9, -.2, .5):
                c.save()
                c.translate(-28, -218)
                c.rotate(a)
                yol(c, [(0, 0), (-13, -24), (0, -56), (13, -24)])
                c.restore()
        kat(c, yaprak, "#4f8c49", 3)
    P["bas"] = Parca(370, 340, 220, 295, bas, k, golge=9)
    return P


def cinar_bas(c, x, y, b=1.0, k=1.0, don=0, agiz=0, duygu="gul", bak=(0, 0), kirp=0, kasa=0, boyun=True):
    """Baş; sola bakar. x, y boynun kabuğa girdiği yer."""
    P = _cinar(k)
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    c.rotate(don)
    if boyun:
        P["boyun"].koy(c)
    c.translate(-190, -60)
    c.rotate(-don * .5)
    P["bas"].koy(c)
    goz(c, -92, -132, 34, 39, bak, kirp, YES)
    goz(c, 12, -138, 37, 42, bak, kirp, YES)
    kas(c, -94, -186 - 6 * abs(kasa), 22, -kasa * .5, "#4b7434")
    kas(c, 14, -196 - 6 * abs(kasa), 24, kasa * .5, "#4b7434")
    agiz_ciz(c, -88, -34, 108, agiz, duygu)
    c.restore()


def cinar_bacak(c, i, faz, genlik, k=1.0):
    P = _cinar(k)
    x = (-330, -130, 170, 350)[i]
    f = faz + (0, math.pi, math.pi, 0)[i]
    P["bacak"].koy(c, x, 74 - max(0, math.sin(f)) * 34 * sinir(genlik * 4), math.cos(f) * genlik)


def cinar_govde(c, ustu=None, faz=0.0, genlik=0.0, k=1.0):
    """Kabuk + bacaklar. Baş ayrı çizilir. ustu(c): kabuğun üstündeki orman (kabuğun arkasında kalır)."""
    P = _cinar(k)
    cinar_bacak(c, 1, faz, genlik, k)
    cinar_bacak(c, 3, faz, genlik, k)
    P["karin"].koy(c)
    if ustu:
        ustu(c)
    P["kabuk"].koy(c)
    cinar_bacak(c, 0, faz, genlik, k)
    cinar_bacak(c, 2, faz, genlik, k)


# ---------------- DEFNE ----------------
TEN, SAC, LILA_R = "#f3c9a3", "#4e3128", "#b79ad9"


@lru_cache(None)
def _defne(k):
    P = {}

    def elbise(c):
        yol(c, [(-52, -200), (52, -200), (64, -120), (84, -20), (128, 92), (0, 104), (-128, 92), (-84, -20), (-64, -120)])
        boya(c, LILA_R)
        kat(c, lambda c: yol(c, [(-112, 58), (0, 72), (112, 58), (128, 92), (0, 104), (-128, 92)], False), "#a384c9", 3)
        kat(c, lambda c: kutu(c, -34, -8, 68, 58, 12), "#c9b1e6", 3)
        for s in (-1, 1):
            kat(c, lambda c: yol(c, [(0, -196), (s * 48, -202), (s * 40, -164), (s * 8, -168)]), "#f8efe0", 3)
    P["elbise"] = Parca(300, 330, 150, 215, elbise, k)

    def ust(c):
        kutu(c, -25, -26, 50, 108, 25)
        boya(c, LILA_R)
        civi(c, 0, 0)
    P["ust"] = Parca(80, 150, 40, 40, ust, k, golge=5)

    def alt(c):
        for x, y, a in ((-13, 82, .35), (0, 89, 0), (13, 84, -.3)):
            elips(c, x, y, 8.5, 18, a)
            boya(c, TEN)
        elips(c, -20, 66, 8, 15, .7)
        boya(c, TEN)
        elips(c, 0, 68, 19, 20)
        boya(c, TEN)
        kutu(c, -22, -22, 44, 84, 18)
        boya(c, "#ab8dcf")
        civi(c, 0, 0)
    P["alt"] = Parca(100, 160, 50, 35, alt, k, golge=5)

    def bacak(c):
        kutu(c, -20, -20, 40, 104, 16)
        boya(c, "#f8efe0")
        yol(c, [(-26, 98), (-24, 74), (0, 68), (24, 74), (32, 92), (24, 102), (-20, 102)])
        boya(c, "#7a4636")
    P["bacak"] = Parca(90, 150, 45, 30, bacak, k, golge=5)

    def sac_arka(c):
        yol(c, [(0, -276), (104, -248), (152, -160), (156, -50), (170, 6), (112, 22), (0, 6), (-112, 22), (-170, 6), (-156, -50), (-152, -160), (-104, -248)])
        boya(c, "#432920")
    P["sac"] = Parca(380, 330, 190, 290, sac_arka, k)

    def bas(c):
        for s in (-1, 1):
            elips(c, s * 126, -108, 20, 25)
            boya(c, TEN)
        kat(c, lambda c: yol(c, [(0, 6), (74, -12), (122, -72), (128, -140), (100, -206), (0, -236), (-100, -206), (-128, -140), (-122, -72), (-74, -12)]), TEN, 5)
        for s in (-1, 1):
            elips(c, s * 82, -56, 23, 15)
            c.set_source_rgba(*renk("#ee8f80", .55))
            c.fill()

        def percem(c):
            c.move_to(-138, -108)
            c.curve_to(-160, -230, -90, -284, 0, -284)
            c.curve_to(90, -284, 160, -230, 138, -108)
            c.curve_to(124, -150, 104, -172, 78, -182)
            c.line_to(66, -160)
            c.curve_to(40, -178, 16, -190, -14, -204)
            c.curve_to(-50, -186, -96, -168, -138, -108)
            c.close_path()
        kat(c, percem, SAC, 5)
        c.set_line_width(3)
        c.set_source_rgba(1, .9, .8, .16)
        for a, b2 in (((-20, -262), (-92, -190)), ((4, -266), (-50, -204)), ((30, -262), (96, -200))):
            c.move_to(*a)
            c.curve_to(a[0] + (b2[0] - a[0]) * .5, a[1] + 6, b2[0], b2[1] - 26, *b2)
            c.stroke()
        for j in range(5):  # saçındaki kağıt çiçek
            elips(c, 104 + 13 * math.cos(j * 1.257), -214 + 13 * math.sin(j * 1.257), 11, 11)
            boya(c, "#f7c548")
        elips(c, 104, -214, 8, 8)
        boya(c, "#fdf6e6")
    P["bas"] = Parca(340, 330, 170, 300, bas, k, golge=8)
    return P


def defne(c, x, y, b=1.0, yon=1, k=1.0, bas=0, kol1=(.25, .1), kol2=(-.25, -.1), bacak=(0, 0), zip=0, agiz=0, duygu="gul",
          bak=(0, 0), kirp=0, kasa=0, egim=0, yarim=False, eller=None):
    """x, y ayak tabanı. eller(c): kollardan önce, gövdenin önüne çizilecek şey (elindeki kitap gibi)."""
    P = _defne(k)
    c.save()
    c.translate(x, y)
    c.scale(b * yon, b)
    c.translate(0, -zip)
    c.rotate(egim)
    c.translate(0, -192)
    if not yarim:
        P["bacak"].koy(c, -34, 88, bacak[0])
        P["bacak"].koy(c, 34, 88, bacak[1])
    c.save()
    c.translate(0, -196)
    c.rotate(bas)
    P["sac"].koy(c)
    c.restore()
    P["elbise"].koy(c)
    if eller:
        eller(c)
    for sx, (u, a) in ((-58, kol1), (58, kol2)):
        c.save()
        c.translate(sx, -164)
        c.rotate(u)
        P["ust"].koy(c)
        c.translate(0, 70)
        c.rotate(a)
        P["alt"].koy(c)
        c.restore()
    c.translate(0, -196)
    c.rotate(bas)
    P["bas"].koy(c)
    for s in (-1, 1):
        goz(c, s * 54, -106, 23, 28, bak, kirp, TEN)
        kas(c, s * 56, -148 - 6 * abs(kasa), 18, s * kasa * .5, SAC)
    agiz_ciz(c, 0, -46, 50, agiz, duygu)
    elips(c, 0, -76, 8, 6)
    boya(c, "#dfa37c")
    c.restore()


# ---------------- KASABA HALKI ----------------
@lru_cache(None)
def _hayvan(tur, k):
    P = {}
    if tur == "koyun":
        def govde(c):
            for x in (-46, 46):
                kutu(c, x - 13, 40, 26, 82, 8)
                boya(c, "#4a3a35")
            c.move_to(118, -20)
            for i in range(13):
                a0, a1 = 2 * math.pi * i / 13, 2 * math.pi * (i + 1) / 13
                f = lambda a, q: (118 * q * math.cos(a), -20 + 96 * q * math.sin(a))
                c.curve_to(*f(a0 + .08, 1.24), *f(a1 - .08, 1.24), *f(a1, 1))
            c.close_path()
            boya(c, "#fbf4e6")
            c.set_line_width(5)
            c.set_source_rgba(.55, .45, .35, .25)
            for x, y in ((-58, 0), (-10, 26), (46, 4), (70, -40)):
                c.new_sub_path()
                c.arc(x, y, 20, .3, 2.8)
                c.stroke()
        P["govde"] = Parca(320, 290, 160, 155, govde, k)

        def bas(c):
            for s in (-1, 1):
                elips(c, s * 78, -78, 34, 17, s * .45)
                boya(c, "#4a3a35")
            kat(c, lambda c: yol(c, [(0, 8), (46, -10), (62, -70), (44, -122), (0, -134), (-44, -122), (-62, -70), (-46, -10)]), "#5c4941", 4)
            for x, y, q in ((-34, -128, 24), (0, -142, 30), (34, -128, 24)):
                kat(c, lambda c: elips(c, x, y, q, q * .85), "#fbf4e6", 3)
        P["bas"] = Parca(250, 210, 125, 185, bas, k, golge=7)
    else:
        def govde(c):
            c.set_line_width(9)
            c.set_source_rgba(*renk("#e39a2c"))
            for s in (-1, 1):
                c.move_to(s * 26, 60)
                c.line_to(s * 26, 118)
                c.line_to(s * 26 - 20, 122)
                c.move_to(s * 26, 118)
                c.line_to(s * 26 + 22, 122)
                c.stroke()
            yol(c, [(0, -96), (74, -50), (112, -84), (120, 10), (66, 72), (0, 84), (-66, 72), (-94, 6), (-70, -60)])
            boya(c, "#fdf6e6")
            kat(c, lambda c: yol(c, [(20, -26), (76, -34), (70, 26), (22, 34), (0, 8)]), "#e9d6b4", 4)
        P["govde"] = Parca(260, 260, 130, 120, govde, k)

        def bas(c):
            for x, y, q in ((-22, -122, 17), (4, -134, 20), (28, -120, 16)):
                elips(c, x, y, q, q * 1.2)
                boya(c, "#d63b45")
            kat(c, lambda c: elips(c, 0, -62, 56, 60), "#fdf6e6", 4)
            for s in (-1, 1):
                elips(c, s * 13, -14, 11, 17)
                boya(c, "#d63b45")
        P["bas"] = Parca(180, 190, 90, 165, bas, k, golge=7)
    return P


def hayvan(c, tur, x, y, b=1.0, yon=1, k=1.0, bas=0, zip=0, agiz=0, bak=(0, 0), kirp=0, egim=0, ustune=None):
    """tur: koyun | tavuk. ustune(c): başın üstüne/boynuna eşya (0,0 boyun)."""
    P = _hayvan(tur, k)
    c.save()
    c.translate(x, y - zip * b)
    c.scale(b * yon, b)
    c.rotate(egim)
    c.translate(0, -122)
    P["govde"].koy(c)
    c.translate(*((-30, -70) if tur == "koyun" else (-28, -74)))
    c.rotate(bas)
    P["bas"].koy(c)
    if tur == "koyun":
        for s in (-1, 1):
            goz(c, s * 25, -80, 17, 20, bak, kirp, "#5c4941")
        agiz_ciz(c, 0, -26, 40, agiz, "gul")
    else:
        for s in (-1, 1):
            goz(c, s * 23, -76, 15, 18, bak, kirp, "#fdf6e6")
        for s, r in ((1, "#c97f1c"), (-1, "#e9a93c")):
            c.move_to(-17, -52)
            c.line_to(17, -52)
            c.line_to(0, -52 + (s * (6 + 16 * agiz) + (14 if s > 0 else -8)))
            c.close_path()
            boya(c, r)
    if ustune:
        ustune(c)
    c.restore()
