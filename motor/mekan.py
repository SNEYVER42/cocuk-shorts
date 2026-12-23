"""Hazır kağıt mekânlar: m(c, t, z, x, y, kay). z,x,y kamera; kay sola kayma (px). Kuklalar 1450-1700 arasında durur."""
import math

import cairocffi as cairo

import dunya as d
import esyalar as e
from kagit import W, boya, elips, renk
from sahne import kam

GUZ = [("#d8a83a", "#e6c25a", "#c98f2c"), ("#c2643a", "#d9773a", "#b4552f"), ("#8a9a4e", "#a5b35e", "#6f8a46")]
CAM_R, CAM_K = ("#2c5140", "#38644b", "#467a55"), ("#24453a", "#2f5644", "#3b6a50")
YE = ("#4f9a45", "#74bd52", "#a2dc6a")
s_ = lambda t, i, g=.012: g * math.sin(t * 1.5 + i)


def lekeler(c, r, y0, n=22, al=.6):
    for i in range(n):
        elips(c, (i * 197) % 1080, y0 + (i * 61) % (1960 - y0), 46, 14)
        c.set_source_rgba(*renk(r, al))
        c.fill()


def yildizlar(c, t, n=38, ust=0, alt=1000):
    for i in range(n):
        q = 3 + (i * 7) % 5
        elips(c, (i * 283) % 1080, ust + (i * 167) % (alt - ust), q, q)
        c.set_source_rgba(1, 1, .86, .55 + .4 * math.sin(t * 2 + i * 1.7))
        c.fill()


def meydan(c, t, z=1, x=540, y=960, kay=0):
    with kam(c, z, x, y, .25):
        d.gok(("#8fd3e8", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
        d.gunes(True, 13).koy(c, 880, 330, t * .05)
        d.bulut(cikartma=12, ip=False).koy(c, 260 + t * 8, 360)
    with kam(c, z, x, y, .6):
        d.tepe(4, "#9fd184", cikartma=12).koy(c, 540, 1010)
        for xx, yy, b, r in ((110, 1060, 1.9, "#4c79b4"), (420, 1020, 1.5, "#c8372f"), (690, 1030, 1.6, "#e9a93c"), (990, 1060, 1.9, "#3f8f8a")):
            d.kucuk_ev(r, cikartma=11, k=1.5).koy(c, xx - kay * .4, yy, 0, b)
    with kam(c, z, x, y):
        d.tepe(12, "#ecd9ad", dalga=8).koy(c, 540, 1180)
        lekeler(c, "#d8bf8a", 1240)


def guz(c, t, z=1, x=540, y=960, kay=0):
    with kam(c, z, x, y, .2):
        d.gok(("#f4b56a", "#fbd99a", "#fdf0cf"), boyali=.03).koy(c, 540, 960)
        d.bulut("#fff3dd", ip=False).koy(c, 260 + 7 * t, 380, 0, .95)
    with kam(c, z, x, y, .5):
        d.tepe(4, "#e2a95a", w=2600).koy(c, 640 - kay * .25, 1020)
    with kam(c, z, x, y):
        for i, (xx, yy, b) in enumerate(((40, 1270, 1.6), (1010, 1260, 1.7), (1420, 1270, 1.5))):
            d.agac(i + 2, GUZ[i % 3], k=1.5).koy(c, xx - kay * .6, yy, s_(t, i), b)
        d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740 - kay, 1290)
        for i in range(16):
            d.yaprak(("#c2643a", "#e6c25a", "#8a9a4e")[i % 3], tur=i % 2).koy(c, (i * 191) % 1900 - kay, 1400 + (i * 83) % 420, i * 1.3, .8, .5, golge=.4)


def cam(c, t, z=1, x=540, y=960, kay=0, egim=0):
    d.gok(("#bcd9c8", "#e9ecc6", "#f6dfa6"), k=.8).koy(c, 540, 960)
    with kam(c, z, x, y, .4):
        d.tepe(4, "#a9c489", bulanik=3, k=.7).koy(c, 540, 1000)
        for i, xx in enumerate((120, 330, 560, 780, 980)):
            d.cam(i + 1, ("#7fa58a", "#8fb399", "#a0c0a6"), bulanik=1.5).koy(c, xx - kay * .3, 1080, egim * .6, 1.0 + .15 * (i % 2))
    with kam(c, z, x, y):
        for i, (xx, yy, b) in enumerate(((60, 1300, 1.9), (1030, 1300, 2.0), (1400, 1300, 1.8), (250, 1220, 1.2), (850, 1220, 1.2))):
            d.cam(i + 3, CAM_R if i > 2 else CAM_K, k=1.8).koy(c, xx - kay * .7, yy, s_(t, i) + egim, b)
        d.tepe(12, "#5f8a56", w=2600, ot="#48734f", dalga=30).koy(c, 640 - kay, 1290)
        d.mantar(k=1.4).koy(c, 930 - kay, 1420, egim, .75)
        d.mantar("#e08a3c", k=1.1).koy(c, 130 - kay, 1400, egim, .6)


def boyama(c, t, z=1, x=540, y=960, kay=0, gok=("#5fa9d6", "#a9d4e4", "#ffe2b0")):
    with kam(c, z, x, y, .3):
        d.gok(gok, boyali=.085).koy(c, 540, 960)
        d.bulut(boyali=.07, ip=False).koy(c, 250 + 12 * t, 430, 0, .9)
        d.tepe(4, "#a8cd7c", boyali=.10).koy(c, 540, 1100)
    with kam(c, z, x, y):
        d.tepe(9, "#86c065", w=2600, boyali=.10, ot="#5e9442").koy(c, 640 - kay, 1230)
        for i, (xx, b) in enumerate(((50, 1.5), (1040, 1.4))):
            d.agac(i + 4, ("#4f8c49", "#67a653", "#86bf62"), boyali=.1, k=1.4).koy(c, xx - kay * .7, 1260, s_(t, i), b)


def cayir(c, t, z=1, x=540, y=960, kay=0):
    with kam(c, z, x, y, .3):
        d.gok(("#4f9fe0", "#a5dbef", "#eafbe0"), boyali=.04).koy(c, 540, 960)
        d.bulut(ip=False).koy(c, 250 + 8 * t, 380, 0, 1.0)
        d.tepe(4, "#9fd67c", boyali=.07).koy(c, 540, 1050)
    with kam(c, z, x, y, .65):
        for i, (xx, yy, b) in enumerate(((40, 1290, 1.9), (1060, 1260, 1.9))):
            d.agac(i + 5, YE, govde="#8a6a4a", k=1.9).koy(c, xx - kay * .5, yy, s_(t, i), b)
    with kam(c, z, x, y):
        d.tepe(12, "#7cc155", w=2600, ot="#549a3e", dalga=25, boyali=.06).koy(c, 640 - kay, 1330)


def aksam(c, t, z=1, x=540, y=960, kay=0, gunes=True):
    with kam(c, z, x, y, .2):
        d.gok(("#8a6fb8", "#ef9f8f", "#ffd99a"), boyali=.06).koy(c, 540, 960)
        if gunes:
            d.gunes(True, k=1.8).koy(c, 540, 700, t * .08, 2.1)
        for i, (xx, yy) in enumerate(((160, 380), (900, 480))):
            d.bulut("#ffe9d6", ip=False).koy(c, xx + 10 * t, yy, 0, .85)
    with kam(c, z, x, y, .5):
        d.tepe(4, "#b98a9c", boyali=.07).koy(c, 540, 1080)
        for i, xx in enumerate((120, 330, 760, 960)):
            d.cam(i + 1, ("#5d5578", "#6d6588", "#7d7698"), govde="#4a3f55").koy(c, xx, 1130, 0, .7 + .1 * (i % 2))
    with kam(c, z, x, y):
        d.tepe(12, "#8fae62", ot="#6d8d4b", dalga=22, boyali=.07).koy(c, 540, 1290)


def kasaba(c, t, z=1, x=540, y=960, kay=0, gece=0.0):
    """Kağıt kasaba: önde büyük evler. gece 0..1 koyulaştırma (lacivert)."""
    with kam(c, z, x, y, .2):
        d.gok(("#7cc6dd", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
        if gece < 1:
            d.bulut(ip=False).koy(c, 830 + 8 * t, 330, 0, .8)
    with kam(c, z, x, y, .5):
        d.tepe(4, "#9fd184").koy(c, 540, 1040)
        for xx, yy, b, r in ((200, 1070, 1.2, "#e9a93c"), (560, 1040, 1.0, "#4c79b4"), (860, 1070, 1.2, "#c8372f")):
            d.kucuk_ev(r, k=1.3).koy(c, xx, yy, 0, b)
    if gece:
        with kam(c, z, x, y, .2):
            c.set_source_rgba(.10, .13, .33, .80 * gece)
            c.paint()
            c.push_group()
            yildizlar(c, t)
            c.pop_group_to_source()
            c.paint_with_alpha(gece)
    with kam(c, z, x, y):
        if gece:
            c.push_group()
        d.tepe(9, "#79bb62", ot="#569350").koy(c, 540, 1230)
        for xx, yy, b, r in ((90, 1330, 2.3, "#c8372f"), (1000, 1330, 2.4, "#3f8f8a")):
            d.kucuk_ev(r, isik=gece > .5, k=2.4).koy(c, xx, yy, 0, b)
        d.tepe(15, "#e9d3a2", dalga=14).koy(c, 540, 1370)
        lekeler(c, "#d3b87f", 1430)
        if gece:  # yalnız çizilmiş yerler koyulaşır, gökyüzünde kenar kalmaz
            c.set_operator(cairo.OPERATOR_ATOP)
            c.set_source_rgba(.10, .13, .33, .42 * gece)
            c.paint()
            c.set_operator(cairo.OPERATOR_OVER)
            c.pop_group_to_source()
            c.paint()


def kar(c, t, z=1, x=540, y=960, kay=0, gece=False, yagis=True):
    with kam(c, z, x, y, .2):
        d.gok(("#1d2a55", "#3d4f8a", "#8d86b8") if gece else ("#8fb7dc", "#c9dff0", "#fbeee0"), boyali=.07).koy(c, 540, 960)
        if gece:
            yildizlar(c, t)
    with kam(c, z, x, y, .4):
        d.dag("#5a6ba0" if gece else "#8fa9cf").koy(c, 230, 1010, 0, .9)
        d.dag("#4f5f94" if gece else "#7f9ac6").koy(c, 830, 1020, 0, .8)
        d.tepe(4, "#aebbe0" if gece else "#eef2f8", boyali=.05).koy(c, 540, 1050)
        for i, (xx, r) in enumerate(((170, "#c8372f"), (420, "#e9a93c"), (690, "#4c79b4"), (930, "#3f8f8a"))):
            d.kucuk_ev(r, kar=True, isik=True, k=1.2).koy(c, xx, 1085 + 12 * (i % 2), 0, .95)
    with kam(c, z, x, y):
        for i, (xx, b) in enumerate(((40, 1.7), (1040, 1.8))):
            d.cam(i + 2, CAM_K, kar=True, k=1.6).koy(c, xx - kay * .6, 1330, s_(t, i, .006), b)
        d.tepe(12, "#c9d2ee" if gece else "#f4f7fc", dalga=22, boyali=.04).koy(c, 540, 1320)
    if yagis:
        for i in range(34):
            yy = ((i * 131) + (60 + i % 5 * 16) * t) % 1980 - 10
            elips(c, (i * 211) % 1100 + 22 * math.sin(t + i), yy, 5 + i % 4, 5 + i % 4)
            c.set_source_rgba(1, 1, 1, .85)
            c.fill()


def ciftlik(c, t, z=1, x=540, y=960, kay=0):
    with kam(c, z, x, y, .25):
        d.gok(("#8ccfe6", "#d3edea", "#fdf0cf")).koy(c, 540, 960)
        d.gunes(k=1.2).koy(c, 850, 360, t * .1, 1.1)
        d.bulut(ip=False).koy(c, 250 + 9 * t, 330, 0, .9)
    with kam(c, z, x, y, .55):
        d.tepe(4, "#e4dc94").koy(c, 540 - kay * .4, 1010)
        d.degirmen(k=1.5).koy(c, 250 - kay * .4, 1030, 0, 1.3)
        d.pervane(k=1.3).koy(c, 250 - kay * .4, 806, t * 1.5, 1.2)
        d.ahir(k=1.6).koy(c, 800 - kay * .4, 1050, 0, 1.4)
    with kam(c, z, x, y):
        d.tepe(9, "#a9cc74", dalga=20).koy(c, 540, 1190)
        d.tepe(17, "#8fbd5e", ot="#6a9a45", dalga=10).koy(c, 540, 1500)


def oda(c, t, z=1, x=540, y=960, kay=0, disari=None):
    """Pıtır'ın odası; zemin 1400. disari(c): pencerenin içi, (0,0) ortası 330x300."""
    with kam(c, z, x, y):
        d.oda_duvar().koy(c, 540, 430)
        c.save()
        c.translate(540, 830)
        c.save()
        c.rectangle(-165, -150, 330, 300)
        c.clip()
        d.gok(("#7cc6dd", "#cdebea", "#fdf3d8"), w=900, h=900).koy(c, 0, 0)
        d.tepe(9, "#79bb62", w=1100, h=420, dalga=14).koy(c, 0, 90)
        if disari:
            disari(c)
        c.restore()
        d.pencere_cam(330, 300).koy(c)
        c.restore()
        for s in (-1, 1):
            d.perde(430).koy(c, 540 + s * 250, 640, 0, -s * 1.0, 1.0)
        d.tablo().koy(c, 150, 700, .03, 1.0)
        d.raf().koy(c, 930, 760, 0, .95)
        d.oda_tavan().koy(c, 540, 430)
        d.lamba(k=1.2).koy(c, 880, 430, .03 * math.sin(t * 2.2), .8)
        d.oda_zemin().koy(c, 540, 1400)
        d.hali().koy(c, 540, 1530, 0, 1.05)


def atolye(c, t, z=1, x=540, y=960, kay=0):
    """Defne'nin kağıt atölyesi; zemin 1400."""
    with kam(c, z, x, y):
        d.gok(("#4f8f95", "#74b3b0", "#c6dcc4"), w=1500, h=2300).koy(c, 540, 960)
        for i, (xx, yy, r, b) in enumerate(((150, 430, "#f7c548", .9), (930, 400, "#e8505b", 1.0), (720, 300, "#fdf6e6", .75), (380, 320, "#f27a93", .8))):
            a = .06 * math.sin(t * 1.5 + i)
            c.save()
            c.translate(xx, -60)
            c.rotate(a)
            c.set_line_width(3)
            c.set_source_rgba(1, 1, 1, .6)
            c.move_to(0, 0)
            c.line_to(0, yy + 60)
            c.stroke()
            d.turna(r).koy(c, 0, yy + 60, a * 2, b)
            c.restore()
        d.raf().koy(c, 200, 820, 0, 1.2)
        d.tablo().koy(c, 880, 780, -.03, 1.2)
        d.oda_zemin().koy(c, 540, 1400)


def deniz(c, t, z=1, x=540, y=960, kay=0):
    """Aydınlık kağıt deniz altı."""
    with kam(c, z, x, y, .2):
        d.gok(("#bdeee6", "#5fc3cf", "#2f8fb0", "#2a6f9c"), boyali=.05).koy(c, 540, 960)
        for x0, gen, al in ((180, 90, .20), (470, 140, .16), (780, 80, .18)):
            c.move_to(x0, -100)
            c.line_to(x0 + gen, -100)
            c.line_to(x0 + gen * 2.2 - 260, 1700)
            c.line_to(x0 - 330, 1700)
            c.close_path()
            c.set_source_rgba(1, 1, .85, al * (.8 + .2 * math.sin(t * 1.3 + x0)))
            c.fill()
    with kam(c, z, x, y, .5):
        d.tepe(4, "#3f8fa8", dalga=60).koy(c, 540 - kay * .3, 1420)
        for i, (xx, r, tur) in enumerate(((130, "#e58aa0", 1), (520, "#f2a65a", 0), (930, "#c88ad0", 1))):
            e.mercan(r, tur).koy(c, xx - kay * .5, 1470, s_(t, i, .03), .9)
    with kam(c, z, x, y):
        d.tepe(12, "#ecd9ad", w=2600, dalga=26).koy(c, 640 - kay, 1640)
        for i, xx in enumerate((40, 150, 960, 1050)):
            e.yosun(("#4a9a6a", "#67b37e")[i % 2]).koy(c, xx - kay, 1720, .10 * math.sin(t * 1.4 + i), 1.0 + .2 * (i % 2))
        e.mercan("#f0746a", 0).koy(c, 250 - kay, 1760, s_(t, 1, .02), .8)
        e.mercan("#f2943c", 1).koy(c, 860 - kay, 1790, s_(t, 2, .02), .85)
    for i in range(12):
        yy = 1900 - ((i * 171) + (80 + i % 3 * 26) * t) % 1980
        elips(c, (i * 197) % 1080 + 16 * math.sin(t * 2 + i), yy, 8 + i % 4 * 3, 8 + i % 4 * 3)
        c.set_source_rgba(1, 1, 1, .45)
        c.set_line_width(4)
        c.stroke()


def yazgece(c, t, z=1, x=540, y=960, kay=0, ay=True):
    """Ay ışıklı, aydınlık yaz akşamı."""
    with kam(c, z, x, y, .2):
        d.gok(("#3a4f8f", "#6f7fb8", "#c9a9c4", "#f4cfa8"), boyali=.04).koy(c, 540, 960)
        yildizlar(c, t, 30, 0, 700)
        if ay:
            e.isik(c, 820, 370, 330, "#fff6d0", .5)
            e.ay_buyuk().koy(c, 820, 370, 0, .62)
    with kam(c, z, x, y, .5):
        d.tepe(4, "#6f8fa0").koy(c, 540, 1070)
        for i, xx in enumerate((110, 330, 620, 900)):
            d.cam(i + 1, ("#4c6f7c", "#5a7f8a", "#6b909a"), govde="#4a3f55").koy(c, xx, 1130, 0, .9 + .1 * (i % 2))
    with kam(c, z, x, y):
        for i, (xx, b) in enumerate(((30, 1.6), (1060, 1.6))):
            d.agac(i + 3, ("#3f6f6a", "#4f8577", "#669a80"), k=1.5).koy(c, xx - kay * .6, 1300, s_(t, i), b)
        d.tepe(12, "#5f9470", w=2600, ot="#4a7a5c", dalga=22).koy(c, 640 - kay, 1300)


def on_cali(c, t, renkler=("#4c8544", "#67a653"), cicek=True, boyali=0.0):
    """Ekranın altını kapatan ön çalılar."""
    for i, x in enumerate((20, 380, 760, 1090)):
        d.cali(i + 3, renkler, boyali=boyali, cicek=("#fdf6e6", "#f7c548", "#e8505b", "#b58ad6")[i] if cicek else None, k=1.4).koy(c, x, 1985, .02 * math.sin(t * 2 + i), 1.35)


def yagmur(c, t, n=46, al=.75, hiz=1500, y1=1960):
    for i in range(n):
        x, y = (i * 233) % 1130 - 20, ((i * 317) + hiz * t) % (y1 + 100) - 60
        c.set_source_rgba(*renk("#4f8fc4", al))
        c.set_line_width(6)
        c.set_line_cap(1)
        c.move_to(x, y)
        c.line_to(x - 7, y + 34)
        c.stroke()


def konfeti(c, t, x, y, n=26, guc=1.0, r=("#e8505b", "#ffd23f", "#fdf6e6", "#5fb3b4", "#8d6cc0")):
    """t: patlamadan beri saniye."""
    n += n % 7 == 0  # açı i*7 ile dağılır, 7'nin katı tek sütuna düşer
    for i in range(n):
        u = t - i * .01
        if 0 < u < 2.2:
            a = -math.pi * (.08 + .84 * ((i * 7) % n) / (n - 1))
            m = guc * (420 + 70 * ((i * 5) % 6)) * (1 - math.exp(-2.6 * u))
            d.yaprak(r[i % len(r)], 1.4, i % 2).koy(c, x + math.cos(a) * m, y + math.sin(a) * m + 210 * u * u, u * (i % 5 - 2) * 2.4, .9)


def toz(c, u, x, y, gen=240):
    """u: 0..0.6 sn, yere çarpma tozu."""
    if 0 < u < .6:
        for i in range(8):
            s = -1 if i % 2 else 1
            d.bulut("#fdf6e6", ip=False, k=.7).koy(c, x + s * (gen * .5 + (gen * 1.4 + 40 * i) * u), y - 30 * i * u, 0, .3 + .5 * u, al=1 - u / .6)
