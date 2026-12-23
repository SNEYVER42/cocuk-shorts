"""B18 Denizde El Sallayan Işık"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("gel", .55, [("s01", .20), ("s02", .35)]),
    ("isaret", .45, [("s03", .55)]),
    ("kuyruk", .45, [("s04", .45)]),
    ("gosteri", .75, [("s05", .25), ("s06", .25), ("s07", .55)]),
    ("dongu", .95, [("s08", .65)]),
])
TOPLAM, by = B.toplam, B.by


def sub(c, t, T, x, y, b=1.0, r=0.0, bak=(.6, 0), duygu="saskin", kasa=.5, mavi_icerde=True):
    """Denizaltı; yuvarlak camlarda Mavi (arka) ve Pıtır (ön)."""
    y += 14 * sin(t * 2.1)
    c.save()
    c.translate(x, y)
    c.rotate(r + .02 * sin(t * 1.7))
    c.scale(b, b)
    for px, rx, ry, kim in ((-150, 118, 110, "mavi"), (90, 134, 118, "pitir")):
        c.save()
        elips(c, px, -6, rx, ry)
        c.set_source_rgba(*renk("#bfe9ee"))
        c.fill_preserve()
        c.clip()
        if kim == "pitir" or mavi_icerde:
            oyna(B, c, t, T, kim, [(0, dict(x=px, y=250 if kim == "mavi" else 318, b=.86 if kim == "mavi" else .64, bak=bak, duygu=duygu, kasa=kasa))], golge=False, faz=1 if kim == "mavi" else 0, k=1.2)
        c.restore()
    e.denizalti(k=1.6).koy(c)
    c.save()  # pervane
    c.translate(-372, 0)
    c.scale(1, sin(t * 26 + .4) or .01)
    for s in (-1, 1):
        elips(c, 0, s * 52, 17, 52)
        boya(c, "#e09a26")
    c.restore()
    c.restore()


def huzme(c, x, y, guc=1.0, aci=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(aci)
    c.move_to(0, -20)
    c.line_to(620, -190)
    c.line_to(620, 190)
    c.line_to(0, 20)
    c.close_path()
    c.set_source_rgba(1, .97, .7, .38 * guc)
    c.fill()
    c.restore()


def fener_(c, t, T, x, y, b=1.0, yak=1.0, bak=(0, 0), duygu="gul"):
    y += 10 * sin(t * 2.4)
    sal = 26 * sin(t * 5)
    isik(c, x + (-130 + sal) * b, y - 176 * b, 250 * b, "#fff08a", .95 * yak)
    e.fener_balik(k=1.6 * max(1, b)).koy(c, x, y, .04 * sin(t * 3), b)
    elips(c, x + (-130 + sal * .4) * b, y - 176 * b, 30 * b, 30 * b)
    boya(c, "#fff3a0" if yak > .3 else "#6f7fa8")
    yuz(c, x - 34 * b, y - 18 * b, 1.0 * b, B.ses("balik", T), bak, kirp(t, .8), duygu, "#8f6fc6", ara=38, q=22, yanak="#f2a0c0", asagi=52, g=44)


def koyu(c, al):
    c.set_source_rgba(.05, .12, .30, al)
    c.paint()


def gel(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.deniz(c, t, 1.0 + .03 * gecis(t, 0, D))
    koyu(c, .30)
    lx, ly = 850 + 60 * sin(t * 5), 700 - 30 * abs(cos(t * 5))
    isik(c, lx, ly, 270, "#fff08a", .95)
    elips(c, lx, ly, 34, 34)
    boya(c, "#fff3a0")
    x = ara(-300, 440, 1 - (1 - sinir(t / .9)) ** 2)
    huzme(c, x + 330, 1230, .8, -.45)
    sub(c, t, T, x, 1200, 1.0, bak=(.7, -.6))
    baslik(c, t, "Denizde bir ışık", "EL SALLADI!", b2=114, y=270)


def isaret(c, t, D, T):
    s = by("s03")
    m.deniz(c, t, 1.12, 640, 1000)
    koyu(c, .38)
    n = [s + .05, s + .48, s + .90]
    bizim = max(math.exp(-7 * max(0, t - a)) if t > a else 0 for a in n)
    ce = B.son("s03") - .55
    onun = max(math.exp(-6 * max(0, t - ce - .22 * i)) if t > ce + .22 * i else 0 for i in range(3))
    huzme(c, 660, 1310, .25 + 1.6 * bizim, -.35)
    sub(c, t, T, 330, 1280, 1.05, bak=(.8, -.4), duygu="gul")
    isik(c, 860, 640, 200 + 200 * onun, "#fff08a", .3 + .7 * onun)
    elips(c, 860, 640, 36, 36)
    boya(c, "#fff3a0" if onun > .2 else "#8d99b8")
    for i, a in enumerate(n):
        if a < t < a + .5:
            yazi_parca(str(i + 1), 210, "#ffd23f").koy(c, 340 + i * 200, 420, 0, yay(t - a, 13, 7))


def kuyruk(c, t, D, T):
    s = by("s04")
    m.deniz(c, t, 1.0)
    koyu(c, .20)
    c.save()
    c.translate(850, 960)
    c.rotate(.2 * sin(t * 5))
    kat(c, lambda c: yol(c, [(-60, 0), (60, -130), (190, -190), (130, 0), (190, 190), (60, 130)]), "#7a5bb0", 7)
    kat(c, lambda c: elips(c, -50, 0, 120, 84), "#8f6fc6", 6)
    c.restore()
    e.mercan("#f0746a", 0, k=2).koy(c, 640, 1500, .02 * sin(t * 2), 1.75)
    e.mercan("#e58aa0", 1, k=2).koy(c, 860, 1560, .02 * sin(t * 2 + 1), 1.3)
    sub(c, t, T, ara(200, 270, gecis(t, 0, D)), 830, .9, .08, bak=(.8, .5))


def surü(c, t, x, y, n=8, q=260):
    for i in range(n):
        a = t * 1.8 + i * 2 * pi / n
        e.balik(("#f2943c", "#ffd23f", "#e8505b", "#5fb3b4")[i % 4], k=1.2).koy(c, x + cos(a) * q, y + sin(a) * q * .55, .3 * cos(a), .8 * (1 if sin(a) > 0 else -1), .8)


def gosteri(c, t, D, T):
    s5, s6, s7 = by("s05"), by("s06"), by("s07")
    m.deniz(c, t, 1.0)
    for i, (x, r) in enumerate(((230, "#ff9ac0"), (540, "#ffe37a"), (850, "#8ee0ff"))):  # sahne ışıkları
        c.move_to(x - 30, -20)
        c.line_to(x + 30, -20)
        s = 90 * sin(t * 2.4 + i * 2)
        c.line_to(x + 210 + s, 1350)
        c.line_to(x - 210 + s, 1350)
        c.close_path()
        c.set_source_rgba(*renk(r, .28))
        c.fill()
    surü(c, t, 540, 760)
    fener_(c, t, T, 540, 790, 1.15, bak=(0, .3))
    for i, x in enumerate((180, 900)):
        e.mercan(("#f0746a", "#c88ad0")[i], i, k=1.6).koy(c, x, 1330, .12 * sin(t * 6 + i), 1.05)
    sub(c, t, T, 420, 1590, .95, bak=(.2, -.9), duygu="gul", kasa=.2, mavi_icerde=t < s7 - .15)
    if t > s7 - .15:  # Mavi de dışarı çıkıp dans eder (kağıt dalgıç başlığıyla)
        q = yay(t - s7 + .15, 9, 6)
        x, y = 890, ara(1900, 1770, q)
        oyna(B, c, t, T, "mavi", [(0, dict(x=x, y=y, b=.9, poz="tasi", zip=50, bak=(-.3, -.6)))], golge=False, faz=1, bas=.2 * sin(t * 9))
        yy = y - 50 * abs(sin(t * 9 + 1)) * .9 - 300
        elips(c, x, yy, 150, 148)
        c.set_source_rgba(.85, .97, 1, .25)
        c.fill_preserve()
        c.set_line_width(12)
        c.set_source_rgba(1, 1, 1, .8)
        c.stroke()


def dongu(c, t, D, T):
    s = by("s08")
    K = .55
    m.deniz(c, t, 1.0)
    k = gecis(t, K, K + .15)
    surü(c, t, 540, 760, 6)
    fener_(c, t, T, 540, 790, 1.0, 1 - k, bak=(-.4, .6), duygu="saskin" if t > K else "gul")
    huzme(c, 720, 1500, .5 * (1 - k), -.4)
    sub(c, t, T, 400, 1500, 1.0, bak=(.3, -.6), kasa=.8)
    koyu(c, .62 * k)
    for i in range(3):  # karanlıkta yeni bir ışık göz kırpar
        a = s + 1.35 + i * .2
        if t > a:
            isik(c, 900, 420, 180, "#fff08a", .8 * math.exp(-7 * (t - a)))


ISLER = dict(gel=gel, isaret=isaret, kuyruk=kuyruk, gosteri=gosteri, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"kuyruk"})
